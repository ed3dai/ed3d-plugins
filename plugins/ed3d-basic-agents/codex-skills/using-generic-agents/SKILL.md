---
name: using-generic-agents
description: Decide whether to delegate a Codex task, define ownership and verify results.
---

Check user instructions, authorization, available tools and the need for independent judgment. Work locally when delegation is unavailable, unauthorized or unlikely to help. State any unmet independence requirement. Use the user's requested agent if available. Otherwise use default model settings and describe the role in the prompt.

1. Split by independent findings or disjoint file ownership. Keep integration and shared edits with the parent. Identify prerequisites and review boundaries.
2. Give each worker its goal, absolute working directory, permitted files, constraints, acceptance criteria, verification commands and report format. Tell workers to preserve concurrent edits, avoid nested delegation, and report blockers directly. Use read-only scope for reviewers.
3. Dispatch through available Codex delegation tools within concurrency limits. Track ownership and progress. Do independent work while waiting. Reassign failed tasks only after prior writers stop.
4. Check reports against source and diffs, resolve disagreements using evidence and run integrated checks. Distinguish independently reviewed changes from self-review. Report open risks.
