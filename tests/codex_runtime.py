"""Exercise Codex event payloads and private exports using synthetic data."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from codex_install import package


def hook(plugin, event, **fields):
    script = package("ed3d-" + plugin) / "codex-hooks/handle.py"
    payload = {"hook_event_name": event, **fields}
    result = subprocess.run([sys.executable, script], input=json.dumps(payload),
                            capture_output=True, text=True, check=True, timeout=5)
    if result.stdout:
        return json.loads(result.stdout)["hookSpecificOutput"]


class HooksTest(unittest.TestCase):
    def test_reminders(self):
        for command in ("git status", "git -C 'a b' log -1", "git diff --cached"):
            response = hook("hook-agentsmd-reminder", "PostToolUse", tool_name="Bash",
                            tool_input={"command": command})
            self.assertIn("AGENTS.md", response["additionalContext"])
        self.assertIsNone(hook("hook-agentsmd-reminder", "PostToolUse", tool_name="Bash",
                               tool_input={"command": "echo git status"}))
        skill = hook("hook-skill-reinforcement", "UserPromptSubmit", prompt="PRIVATE")
        self.assertIn("SKILL.md", skill["additionalContext"])
        self.assertNotIn("PRIVATE", str(skill))
        agents = hook("basic-agents", "SessionStart")
        self.assertIn("using-generic-agents", agents["additionalContext"])

    def test_session_locator(self):
        self.assertIsNone(hook("session-reflection", "SessionStart"))
        result = hook("session-reflection", "SessionStart", transcript_path="/tmp/not real.jsonl")
        self.assertIn("/tmp/not real.jsonl", result["additionalContext"])

    def test_secret_checks(self):
        for command in ("echo $DEMO_API_TOKEN", "cat .env", "printenv DEMO_PASSWORD"):
            decision = hook("hook-security-hardening", "PreToolUse", tool_name="Bash",
                            tool_input={"command": command})
            self.assertEqual(decision["permissionDecision"], "deny")
            self.assertNotIn(command, str(decision))
        self.assertIsNone(hook("hook-security-hardening", "PreToolUse", tool_name="Bash",
                               tool_input={"command": "git status"}))

    def test_patch(self):
        patch = "*** Begin Patch\n*** Update File: docs.md\n+PRIVATE\n"
        for change in ("Add File", "Update File", "Move to"):
            event = {"command": patch + f"*** {change}: app/.env.local\n*** End Patch"}
            response = hook("hook-security-hardening", "PostToolUse", tool_name="apply_patch",
                            tool_input=event)
            self.assertIn("permissions", response["additionalContext"])
            self.assertNotIn("PRIVATE", str(response))
        self.assertIsNone(hook("hook-security-hardening", "PostToolUse", tool_name="apply_patch",
                               tool_input={"command": patch + "*** End Patch"}))


def message(role, text):
    kind = "output_text" if role == "assistant" else "input_text"
    return {"type": "response_item", "payload": {
        "role": role, "type": "message", "content": [{"type": kind, "text": text}],
    }}


class SessionTest(unittest.TestCase):
    def setUp(self):
        home = tempfile.TemporaryDirectory()
        self.addCleanup(home.cleanup)
        self.home = Path(home.name)
        self.sessions = self.home / "sessions" / "2026"
        self.sessions.mkdir(parents=True)

    def rollout(self, name, cwd, *events):
        path = self.sessions / f"rollout-{name}.jsonl"
        meta = {"type": "session_meta", "payload": {"cwd": str(cwd)}}
        path.write_text("".join(json.dumps(e) + "\n" for e in (meta, *events)))
        return path

    def invoke(self, *args, check=True):
        script = package("ed3d-session-reflection") / "scripts/codex_session.py"
        return subprocess.run([sys.executable, script, *args], cwd=self.home,
                              env=dict(os.environ, CODEX_HOME=str(self.home)),
                              text=True, capture_output=True, timeout=5, check=check)

    def test_recent_project_scope(self):
        self.rollout("01", self.home)
        latest = self.rollout("02", self.home)
        self.rollout("03", self.home / "elsewhere")
        self.assertEqual(json.loads(self.invoke("--recent", "1").stdout), [str(latest)])
        self.assertNotEqual(self.invoke("--recent", "0", check=False).returncode, 0)

    def test_private_export(self):
        path = self.rollout("01", self.home,
                            message("user", "Hello\nDEMO_TOKEN=PRIVATE"),
                            message("developer", "PRIVATE"),
                            message("user", "<environment_context>PRIVATE"),
                            {"type": "response_item", "payload": {
                                "type": "function_call_output", "output": "PRIVATE"}},
                            {"type": "response_item", "payload": {
                                "type": "reasoning", "text": "PRIVATE"}},
                            message("assistant", "Done\nBearer PRIVATE"))
        dest = self.home / "out.md"
        self.invoke("--session", path, "--output", dest)
        text = dest.read_text()
        self.assertIn("Hello", text)
        self.assertIn("Done", text)
        self.assertNotIn("PRIVATE", text)
        self.assertEqual(dest.stat().st_mode & 0o077, 0)
        self.assertNotEqual(self.invoke("--session", path, "--output", dest,
                                        check=False).returncode, 0)
        self.assertEqual(dest.read_text(), text)

    def test_empty_session(self):
        path = self.rollout("empty", self.home)
        self.assertNotEqual(self.invoke("--session", path, check=False).returncode, 0)


if __name__ == "__main__":
    unittest.main()
