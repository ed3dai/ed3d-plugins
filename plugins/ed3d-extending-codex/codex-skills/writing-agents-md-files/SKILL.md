---
name: writing-agents-md-files
description: Create, scope and verify AGENTS.md instructions for Codex projects and subdirectories.
---

Inspect project conventions before editing. Codex checks its home first, then walks from the project root to the current working directory. At each level AGENTS.override.md takes precedence over AGENTS.md. Project fallback names may be configured. Only one file per level is selected. Closer instructions refine broader ones. Check for a shadowing override.

Put shared setup, testing and repository boundaries in the root AGENTS.md. Place directory-specific differences near their code. Include working directories, exact commands, expected outcomes, generated files to avoid and important contracts. Reference detailed docs and omit volatile inventories, secrets and session history.

Use ../writing-codex-directives/SKILL.md. Preserve user content. Verify each path and safe command. Start fresh sessions from root and relevant subdirectories when feasible and compare the effective instructions with the intended scope. See https://developers.openai.com/codex/guides/agents-md.
