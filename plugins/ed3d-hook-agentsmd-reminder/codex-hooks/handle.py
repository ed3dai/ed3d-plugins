"""Remind the operator about project instructions after Git inspection."""

import json
import shlex
import sys


def inspects_changes(command):
    try:
        args = shlex.split(command)
    except ValueError:
        return False
    if not args or args.pop(0) != "git":
        return False
    while args and args[0] in ("-C", "-c", "--no-pager"):
        del args[:1 if args[0] == "--no-pager" else 2]
    return bool(args and args[0] in ("status", "log", "diff"))


event = json.load(sys.stdin)
if (event.get("hook_event_name") == "PostToolUse" and event.get("tool_name") == "Bash"
        and inspects_changes(event.get("tool_input", {}).get("command", ""))):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PostToolUse",
        "additionalContext": "If the changes affect contracts, commands or architecture, "
                             "check the relevant AGENTS.md files before committing. "
                             "Use maintaining-project-context if available.",
    }}))
