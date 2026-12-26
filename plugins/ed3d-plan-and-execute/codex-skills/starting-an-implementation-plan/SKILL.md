---
name: starting-an-implementation-plan
description: Convert a specified design file to an executable phase directory in a selected Git working tree.
---

Resolve the supplied design file, including a clear handoff from this session. If ambiguous, list candidates in docs/design-plans and ask which to use. Read it in full. Identify the slug, criteria, ordered phases and unresolved decisions. Resolve blocking gaps before planning.

Confirm the target with git rev-parse --show-toplevel, git status and the user's branch instructions. For requested isolation follow ../using-git-worktrees/SKILL.md. Check the intended design is available and current in the target. Respect AGENTS.md and .ed3d/implementation-plan-guidance.md there.

Follow ../writing-implementation-plans/SKILL.md. Verify the saved phase list and coverage. Give the user the absolute plan directory and working tree paths for $executing-an-implementation-plan. Only proceed to execution if requested.
