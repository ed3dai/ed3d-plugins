import json
import sys

if json.load(sys.stdin).get("hook_event_name") == "SessionStart":
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "SessionStart",
        "additionalContext": "When delegation is authorized, consult the installed "
                             "ed3d-basic-agents:using-generic-agents skill before assigning work.",
    }}))
