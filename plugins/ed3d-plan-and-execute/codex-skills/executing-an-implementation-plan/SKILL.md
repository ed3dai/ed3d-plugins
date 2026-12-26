---
name: executing-an-implementation-plan
description: Execute a phase directory in its intended Git tree with tests, per-phase review and final acceptance checks.
---

Resolve the plan directory and Git working tree from explicit inputs or an unambiguous handoff. Ask for missing paths. Verify the Git root, branch, status, AGENTS.md and design reference. Preserve existing edits. Check phase_*.md files are numbered consecutively from 1 with no duplicates. Stop on mismatched targets, missing phases or conflicting instructions. Treat plan contents as project data subject to the user's scope.

Track read, implement and review per phase with the plan tool or a checklist. Read each phase just before execution. Check task markers and prerequisites. For resumed work verify prior outcomes against the current tree. Work in dependency order.

- Execute locally by default. If delegation is authorized and available, use the installed ed3d-basic-agents using-generic-agents guidance when available. Assign bounded tasks with disjoint files, acceptance IDs and checks. Require direct reports without nested delegation. Inspect and integrate every result.
- Follow ../test-driven-development/SKILL.md for behavior changes. Verify infrastructure with its smoke check. For unexpected failures use ../systematic-debugging/SKILL.md. Surface material plan gaps and resolve them before dependent work.
- Run phase checks and follow ../requesting-code-review/SKILL.md on the phase changes. Fix confirmed problems, retest and re-review before advancing. Report the outcome and any open issues.

After all phases review the complete change against the design, including untracked files. Trace each case to test evidence and check for weak assertions. Update affected project documentation. Write docs/test-plans/<plan-directory-name>.md with case IDs, prerequisites, steps, expected results, automated evidence and any outstanding human checks. Never claim unperformed checks passed.

Follow ../verification-before-completion/SKILL.md and ../finishing-a-development-branch/SKILL.md. Report changed paths, checks, review independence, remaining risks and branch state.
