---
name: writing-design-plans
description: Write a validated design with measurable acceptance criteria and ordered implementation phases.
---

Write docs/design-plans/YYYY-MM-DD-<slug>.md in the requested repository. Use a short lowercase hyphenated slug. Preserve prior work and update an existing design only when intended.

Include Summary, Definition of Done, Acceptance Criteria, Glossary, Architecture, Existing Patterns, Implementation Phases and Additional Considerations. Cover interfaces, data flow, errors, compatibility, exclusions and risks. Cite actual paths. Keep task-level code for implementation planning.

Group criteria under headings such as "### export.AC1 Download". Give every observable success, boundary and failure case a stable ID such as export.AC1.1, substituting the file slug for export. Specify the input, expected result and how to verify it. Distinguish automated and manual checks.

Wrap each consecutively numbered phase with matching markers, for example:

    <!-- START_PHASE_1 -->
    ### Phase 1 — Download endpoint
    ...
    <!-- END_PHASE_1 -->

Specify dependencies, deliverables, covered case IDs and a runnable check for each phase. Check for missing cases, contradictory requirements and cycles. Report the path and remaining decisions.
