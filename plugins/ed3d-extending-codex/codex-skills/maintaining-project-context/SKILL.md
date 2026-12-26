---
name: maintaining-project-context
description: Review changed contracts and update the applicable AGENTS.md files at a phase or branch boundary.
---

Identify the comparison baseline and affected directories. Inspect committed changes, staged and unstaged edits and new files in scope. Trace public interfaces, dependencies, build commands, data ownership and architectural boundaries through callers and tests.

For each affected directory resolve the applicable AGENTS.md chain using ../writing-agents-md-files/SKILL.md. Compare documented guidance against evidence. Update the narrowest relevant file for durable changes when authorized. Preserve unrelated guidance. Skip edits for implementation details with no lasting effect.

Verify commands and paths in the documented working directory. Report which instructions changed, why and what remains unverified. For review-only tasks provide suggested edits without changing files.
