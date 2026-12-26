"""Read selected Codex rollouts. Export only visible conversation text."""

import argparse
import json
import os
from pathlib import Path
import re
import sys


def records(path):
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                # A live rollout may have an incomplete final line.
                if not line.endswith("\n"):
                    break
                raise
            if isinstance(entry, dict) and isinstance(entry.get("payload"), dict):
                yield entry.get("type"), entry["payload"]


def recent(directory, cwd, count):
    paths = sorted(directory.rglob("rollout-*.jsonl"), reverse=True, key=lambda p: p.name)
    for path in paths:
        if path.is_symlink() or not path.is_file():
            continue
        try:
            kind, meta = next(records(path), (None, {}))
            if kind != "session_meta" or meta.get("cwd") != str(cwd.resolve()):
                continue
            if isinstance(meta.get("source"), dict) and "subagent" in meta["source"]:
                continue
        except (OSError, ValueError):
            continue
        yield path
        count -= 1
        if not count:
            break


def redact(text):
    text = re.sub(r"(?s)-----BEGIN [^\n]*PRIVATE KEY-----.*?(?:-----END [^\n]*PRIVATE KEY-----|\Z)",
                  "[REDACTED]", text)
    text = re.sub(r"(?i)\b(?:bearer\s+\S+|sk-[\w-]{12,}|gh[pousr]_[\w-]+)", "[REDACTED]", text)
    return re.sub(r"""(?im)\b[\w-]*(?:password|passwd|token|secret|api[_-]?key|authorization)["']?\s*[:=].*$""",
                  "[REDACTED]", text)


def messages(path):
    for kind, item in records(path):
        role = item.get("role")
        if kind != "response_item" or item.get("type") != "message" or role not in ("user", "assistant"):
            continue
        if role == "assistant" and item.get("phase") not in (None, "commentary", "final_answer"):
            continue
        content = item.get("content")
        if not isinstance(content, list):
            continue
        for part in content:
            if not isinstance(part, dict) or part.get("type") not in ("input_text", "output_text"):
                continue
            text = part.get("text")
            if not isinstance(text, str) or not text.strip():
                continue
            if text.lstrip().startswith(("<environment_context>", "# AGENTS.md instructions",
                                        "<permissions instructions>", "<skills_instructions>")):
                continue
            yield role, redact(text)


def markdown(path):
    sections = []
    for role, text in messages(path):
        # Literal blocks keep embedded HTML and external images inert.
        literal = "\n".join("    " + line for line in text.splitlines())
        sections.append(f"## {role.title()}\n\n{literal}")
    if not sections:
        raise ValueError("no visible Codex messages found")
    return "# Codex session\n\n" + "\n\n".join(sections) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--session", type=Path)
    source.add_argument("--recent", type=int)
    parser.add_argument("--cwd", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.recent is not None:
        if args.recent < 1 or args.output:
            parser.error("--recent needs a positive count and cannot use --output")
        home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
        print(json.dumps([str(p) for p in recent(home / "sessions", args.cwd, args.recent)]))
        return
    if not args.session.is_file():
        parser.error("select a local rollout JSONL file")
    document = markdown(args.session)
    if args.output:
        with open(args.output, "x", encoding="utf-8",
                  opener=lambda path, flags: os.open(path, flags, 0o600)) as stream:
            stream.write(document)
    else:
        print(document, end="")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
