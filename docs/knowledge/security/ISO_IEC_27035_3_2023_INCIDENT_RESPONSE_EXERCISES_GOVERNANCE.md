# Incident Response Exercise Governance

## Status correction

The file name of this card retains `27035_3`, `2023`, and `EXERCISES` so that existing cross-references keep resolving. Three source facts in earlier revisions were wrong.

- There is no ISO/IEC 27035-3:2023. The current edition is ISO/IEC 27035-3:2020, *Information technology — Information security incident management — Part 3: Guidelines for ICT incident response operations*: https://www.iso.org/standard/74033.html. Part 3 covers ICT incident response operations, not exercises.
- The three catalogue ids cited for the series belonged to unrelated standards: 78975 is ISO 15864:2021 (space systems), 78976 is ISO 17401:2023 (space systems), and 78977 is ISO 14625:2023 (space systems). The correct ids are 78973 for Part 1:2023, 78974 for Part 2:2023, and 74033 for Part 3:2020.
- The NIST SP 800-61 Rev. 3 citation pointed at the initial public draft. Rev. 3 was published in April 2025: https://csrc.nist.gov/pubs/sp/800/61/r3/final.

The exercise methodology in this card follows ISO 22398:2013, NIST SP 800-84, and HSEEP. Corrected on 2026-12-12.

## Purpose

Establish the governance pattern for designing, executing, and learning from security incident response exercises. Exercises test the incident response operations described in ISO/IEC 27035-3:2020; the exercise methodology comes from ISO 22398:2013, NIST SP 800-84, and HSEEP.

## Scope

Applies to every exercise — tabletop, walk-through, partial simulation, full simulation — used to validate the incident response capability, regardless of the exercise scope or participant count.

## Workflow

1. Define exercise objectives using SMART (specific, measurable, achievable, relevant, time-bound) criteria, and record which incident response operation each objective tests.
2. Design the exercise scenario with documented inputs, expected actions, success criteria, and injects.
3. Conduct the exercise with an experienced facilitator; capture all participant actions, decisions, and communications.
4. After the exercise, run a structured debrief within 5 business days and produce an after-action report with findings, root causes, and remediation actions.
5. Track remediation actions to closure with owner, due date, and verification; report closure status in the next quarterly security review.

## Controls and evidence

- Exercise plan with objectives, scope, scenario, success criteria, participants, and schedule.
- Exercise log capturing actions, decisions, communications, and timing against the scenario.
- After-action report with findings, root causes, and remediation actions.
- Remediation action tracker with owner, due date, status, and verification evidence.

## Validation

- Verify that every exercise has an objective tied to a documented incident response operation.
- Confirm that after-action reports are produced within 5 business days of the exercise.
- Validate that remediation actions from the previous two exercises are closed or have documented acceptance rationale.

## Failure correction

- **After-action report delayed beyond 5 business days** → escalate to the exercise sponsor and produce the report within 10 business days; document the cause of delay.
- **Remediation action open beyond target date** → escalate to the action owner and document the impact or compensating controls.
- **Exercise objectives not met** → plan a follow-up exercise addressing the unachieved objectives; document the lessons from the prior exercise in the follow-up plan.

## Limitations

- ISO/IEC 27035-3:2020 gives guidelines for ICT incident response operations. It does not define exercise categories, and this card does not claim conformance to it.
- Exercises test the documented process; they do not necessarily reveal gaps in undocumented processes.
- Some exercises require sensitive test data and live infrastructure; the associated risk must be managed.

## Scope note

This article is part of the security leaf. Cross-reference: NIST_SP_800_61_R3_INCIDENT_LEGAL_COORDINATION_GOVERNANCE.md, NCSC_UK_ACTIVE_CYBER_DEFENCE_KNOWLEDGE_GOVERNANCE.md, FIRST_TRAFFIC_LIGHT_PROTOCOL_TLP_2_0_GOVERNANCE.md.

## Canonical sources

- ISO 22398:2013 — Societal security — Guidelines for exercises: https://www.iso.org/standard/50294.html
- NIST SP 800-84 — Guide to Test, Training, and Exercise Programs for IT Plans and Capabilities: https://csrc.nist.gov/pubs/sp/800/84/final
- ISO/IEC 27035-3:2020 — Information security incident management — Part 3: Guidelines for ICT incident response operations: https://www.iso.org/standard/74033.html
- ISO/IEC 27035-1:2023 — Part 1: Principles and process: https://www.iso.org/standard/78973.html
- ISO/IEC 27035-2:2023 — Part 2: Guidelines to plan and prepare for incident response: https://www.iso.org/standard/78974.html
- NIST SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations for Cybersecurity Risk Management: https://csrc.nist.gov/pubs/sp/800/61/r3/final
