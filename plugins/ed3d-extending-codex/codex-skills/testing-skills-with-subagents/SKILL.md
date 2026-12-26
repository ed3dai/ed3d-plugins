---
name: testing-skills-with-subagents
description: Evaluate Codex skill behavior through isolated scenarios and optional authorized subagents.
---

Define a fixture, initial state, realistic request and observable success criteria before changing the skill. Include missing inputs, pressure to skip verification and a case where the skill should stay inactive. Keep fixtures free of real credentials.

When authorized and available, assign each trial to a fresh worker with a separate disposable workspace, no nested delegation and only the scenario and allowed resources. Use comparable baseline and skill-enabled runs. Do not reveal the expected answer. Otherwise run local checks and label independence unverified.

Compare tool traces, artifacts, failures and unintended changes against the rubric. Fix the smallest instruction gap, rerun failed cases and check previous successes. Report environment, skill version and unresolved variability.
