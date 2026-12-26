---
name: test-driven-development
description: Implement behavior changes with a failing regression test, a minimal fix and verified refactoring.
---

For each behavior identify an observable input and outcome from the acceptance case. Write the smallest test through a real public boundary. Run it first. Confirm the failure is caused by missing behavior, correcting setup errors or an already-passing assertion. Save the evidence.

Implement only what is needed, run the focused test and related suite, then refactor with tests green. Repeat for boundary and error cases. Avoid tests that only confirm mock calls. For changes without a runnable harness use a reproducible before/after check and state the coverage gap.
