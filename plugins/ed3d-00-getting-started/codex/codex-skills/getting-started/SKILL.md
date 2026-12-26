---
name: getting-started
description: Help a Codex user choose ed3d plugins and start the ed3d planning workflow.
---

Ask what the user wants to accomplish if it isn't clear. Recommend the smallest useful set of plugins. Check available skills before suggesting installation.

- For a new feature, use ed3d-plan-and-execute. Start with `$starting-a-design-plan` and the goal. Pass the resulting design path to `$starting-an-implementation-plan`. For `$executing-an-implementation-plan`, supply the plan directory and working tree. Verify the directory contains phase_*.md files and the working tree is a Git repository before starting.
- For a bug, use `$systematic-debugging` from the same plugin.
- For coding and testing conventions, use ed3d-house-style. For repository or web research, use ed3d-research-agents. For delegation patterns, use ed3d-basic-agents.
- For browser work, ed3d-playwright includes an MCP server that requires npx. For Codex extensions and AGENTS.md guidance, use ed3d-extending-codex.
- For local session reviews and Markdown exports, use ed3d-session-reflection. For optional reminders and secret checks, review the ed3d-hook-agentsmd-reminder, ed3d-hook-skill-reinforcement and ed3d-hook-security-hardening hooks before trusting them.

If a plugin is missing, show the command `codex plugin add PLUGIN@ed3d-plugins` with the actual plugin name, assuming the marketplace has been registered. Start a fresh session after installation.

Use the installed Codex skills for planning, research and delegation. Prefer the plugin-qualified skill when a name appears twice. Follow AGENTS.md and the user's instructions. Use available delegation tools only when authorized. Otherwise perform the steps locally and identify any independent review still needed. For review alone use `$requesting-code-review` from ed3d-plan-and-execute.
