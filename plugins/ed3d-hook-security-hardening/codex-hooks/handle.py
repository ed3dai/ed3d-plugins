"""Convert the bundled shell checks into Codex decisions without echoing input."""

import json
from pathlib import Path
import re
import runpy
import sys


def risky_command(command, checks):
    stages = checks["split_pipeline"](command)
    command_checks = (
        "check_echo_secret", "check_length_or_substring", "check_declare_secret",
        "check_polyglot_env_reader", "check_source_secret_file", "check_git_token_in_url",
        "check_curl_url_token", "check_curl_file_exfil", "check_while_read_secret_file",
    )
    pipeline_checks = ("check_printenv_secret", "check_env_grep_no_quiet", "check_cat_secret_file")
    return (any(checks[name](command) for name in command_checks)
            or any(checks[name](stages) for name in pipeline_checks)
            or checks["check_grep_config_leaks"](stages, command))


def check_event(event, checks):
    name = event.get("hook_event_name")
    tool = event.get("tool_name")
    command = event.get("tool_input", {}).get("command")
    if not isinstance(command, str) or not command:
        return
    if (name, tool) == ("PreToolUse", "Bash") and risky_command(command, checks):
        # Codex does not support an ask decision. Keep diagnostics free of command data.
        return {
            "hookEventName": name,
            "permissionDecision": "deny",
            "permissionDecisionReason": "Possible secret exposure. Check presence or metadata "
                                        "without reading or printing sensitive values.",
        }
    if (name, tool) == ("PostToolUse", "apply_patch"):
        paths = re.findall(r"^\*\*\* (?:Add File|Update File|Move to): (.+)$", command, re.M)
        if any(checks["file_looks_secret"](path.strip()) for path in paths):
            return {
                "hookEventName": name,
                "additionalContext": "A patch targeted a potentially sensitive file. Check "
                                     "Git tracking, ignore rules and access permissions "
                                     "without printing contents.",
            }


if __name__ == "__main__":
    # Load the existing detection functions without running the other client's entry point.
    library = Path(__file__).resolve().parents[1] / "hooks/check-bash-secrets.py"
    result = check_event(json.load(sys.stdin), runpy.run_path(str(library)))
    if result:
        print(json.dumps({"hookSpecificOutput": result}))
