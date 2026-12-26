---
name: systematic-debugging
description: Diagnose a failing test, build or unexpected behavior before applying fixes.
---

1. Reproduce with a minimal command. Capture inputs, exact failure, environment and recent changes. For intermittent failures measure frequency.
2. Compare a working case. Trace incorrect data upstream across boundaries until the first divergence. Collect narrow diagnostics without exposing secrets.
3. State a falsifiable cause and predicted observation. Change one variable, rerun and discard disproved hypotheses. After repeated failures reconsider the underlying design and assumptions.
4. Follow ../test-driven-development/SKILL.md to capture the regression. Fix the cause, remove temporary instrumentation, rerun the original reproduction and adjacent checks. Report residual uncertainty.
