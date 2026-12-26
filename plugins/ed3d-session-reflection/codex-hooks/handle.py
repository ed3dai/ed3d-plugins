"""Provide only the session locator. Never load the transcript on startup."""

import json
import sys

event = json.load(sys.stdin)
path = event.get("transcript_path")
if event.get("hook_event_name") == "SessionStart" and isinstance(path, str) and path:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "SessionStart",
        "additionalContext": "Only for an explicitly requested session review or export, "
                             "the current Codex transcript path is " + json.dumps(path),
    }}))
