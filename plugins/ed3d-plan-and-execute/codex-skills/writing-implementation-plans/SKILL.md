---
name: writing-implementation-plans
description: Break a design into ordered phase files with scoped tasks, tests and acceptance coverage.
---

Read the design and inspect the target source, test conventions and build commands. Use docs/implementation-plans/YYYY-MM-DD-<slug>/ under the target root, matching the design basename. Preserve unrelated files. Write one phase_01.md, phase_02.md and so on per design phase, in order.

Start each file with a phase title, source design path relative to the repo, dependencies, goal, and an Acceptance Criteria Coverage section. Copy the relevant criterion headings and case text with full slug.AC1.1 style IDs. Then use this structure for every task:

    <!-- START_TASK_1 -->
    ### Task 1 — Descriptive outcome
    Verifies: export.AC1.1
    ...
    <!-- END_TASK_1 -->

Number tasks consecutively within a phase. Specify exact paths, focused edits, test inputs and assertions, commands, expected failures before implementation and success afterwards. Give infrastructure tasks a concrete smoke check. Group independent tasks only where ownership is disjoint. Record integration and rollback concerns.

End each phase with its verification commands and expected results. Read the files back. Check every design case has a task and test or an explicit manual procedure, all paths match the tree, markers pair, and dependencies precede consumers. Report gaps before handing off.
