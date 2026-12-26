---
name: creating-an-agent
description: Define and validate a custom Codex subagent with a narrow role and explicit permissions.
---

Check the project's AGENTS.md and existing agent definitions. Prefer a skill for a reusable procedure. For a distinct worker role create a TOML file in .codex/agents/ for project scope or the user's Codex agents directory for personal scope. Keep names unique.

    name = "contract-reviewer"
    description = "Inspect API changes for compatibility regressions."
    sandbox_mode = "read-only"
    developer_instructions = """
    Compare the requested diff with callers and tests. Report file, line,
    failing scenario and evidence. Leave files unchanged. Do not delegate.
    """

Follow ../writing-codex-directives/SKILL.md. Inherit model settings unless the user specifies otherwise. Validate TOML and confirm the client discovers the role in a fresh session. Only when delegation is authorized, test a representative request and check scope, permissions and output. Document any untested behavior. See https://developers.openai.com/codex/subagents.
