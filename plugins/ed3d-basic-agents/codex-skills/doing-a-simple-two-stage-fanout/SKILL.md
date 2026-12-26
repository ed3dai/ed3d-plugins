---
name: doing-a-simple-two-stage-fanout
description: Analyze a large corpus in segments, cross-check findings and synthesize an evidence-backed report.
---

Follow ../using-generic-agents/SKILL.md for authorization, ownership and limits. When working alone perform each pass sequentially and identify the lack of independent review.

Inventory inputs and agree on the goal and depth. Split along logical boundaries with stable IDs. Track each segment, worker, reviewer and output path in a checklist. Default to three segments per worker and two reviews per segment when capacity permits. Use a private temporary directory for intermediate reports and avoid copying sensitive input.

1. Workers inspect assigned segments and write separate reports with evidence locations, findings, uncertainties and omissions. Check coverage and retry missing work.
2. Assign critics to segments they did not analyze. Give them the original material and reports. Check missed cases, contradictions, unsupported claims and overlaps. Record corrections with citations. Mark incomplete coverage explicitly.
3. Synthesize validated findings, deduplicate, resolve conflicts against original evidence and report confidence and coverage. Keep the final report separate from intermediate files.
