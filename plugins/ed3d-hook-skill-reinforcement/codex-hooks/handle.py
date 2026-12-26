"""Provide a prompt reminder without processing user content."""

import json
import sys

if json.load(sys.stdin).get("hook_event_name") == "UserPromptSubmit":
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "UserPromptSubmit",
        "additionalContext": "Check available Codex skills for this request. Follow relevant "
                             "SKILL.md instructions and avoid repeating completed steps.",
    }}))
