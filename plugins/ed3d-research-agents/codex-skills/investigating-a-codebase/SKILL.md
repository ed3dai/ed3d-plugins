---
name: investigating-a-codebase
description: Trace behavior, evaluate design assumptions or locate implementation patterns in a repository.
---

Define the question and what evidence could falsify the working hypothesis. Read project instructions, inspect status and map relevant packages, entry points and tests. Search symbols and references with available repository tools. Trace a real input across callers, configuration, state changes, errors and outputs. Compare a second path and check counterexamples, feature flags and untested boundaries.

Keep investigation read-only unless changes were requested. Use focused reproductions where safe. For authorized parallel research assign independent questions with read-only scope and no nested delegation. Otherwise investigate locally. Verify reports against the actual checkout.

Return a direct answer with file and line references, the execution path, supporting tests, contradictions and remaining unknowns. Separate observed behavior from inference. For external dependencies verify the pinned version and consult $researching-on-the-internet if needed.
