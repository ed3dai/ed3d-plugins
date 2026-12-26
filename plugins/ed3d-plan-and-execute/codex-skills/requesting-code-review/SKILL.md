---
name: requesting-code-review
description: Review a phase, branch or working tree for defects and missing acceptance coverage.
---

Identify the requested scope, base revision, current state and design. Inspect status, staged and unstaged diffs, relevant commits and new files. Separate pre-existing changes. Trace affected callers and failure paths. Check each acceptance case, compatibility, data loss risks, concurrency and whether tests would catch a regression. Run focused checks where feasible.

When authorized and available, give an independent reviewer the exact scope, requirements and verification commands, with read-only ownership and no further delegation. Otherwise perform a separate local review pass and label it self-review. If independence is required and unavailable, mark it pending.

Lead with findings ordered by severity. Give file and line, trigger, impact, evidence and suggested correction. Validate disputed findings against code. State when there are no findings and identify coverage gaps. For review-only requests leave files unchanged. During execution fix confirmed defects, add regression coverage, rerun checks and review the resulting diff.
