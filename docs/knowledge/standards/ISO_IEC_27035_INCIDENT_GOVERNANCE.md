---
title: ISO/IEC 27035 Incident Management Governance
owner: Knowledge Engineering
status: approved
classification: public
last-reviewed: 2026-09-05
review-cycle: 180 days
next-review: 2027-03-04
source: ISO/IEC 27035 series — Information security incident management; ISO/IEC 27035-1:2023 (Principles and process); ISO/IEC 27035-2:2023 (Guidelines to plan and prepare for incident response); ISO/IEC 27035-3:2020 (Guidelines for ICT incident response operations); https://www.iso.org/standard/78973.html
---

# ISO/IEC 27035 Incident Management Governance

## Status correction

Earlier revisions of this card cited "ISO/IEC 27035:2022" and parts -1:2022, -2:2022, and -3:2022. No such editions exist, and the series has never been published as a single 2022 document. The current parts are ISO/IEC 27035-1:2023 (second edition), ISO/IEC 27035-2:2023 (second edition), and ISO/IEC 27035-3:2020 (first edition). The earlier revision also described a four-phase model; ISO/IEC 27035-1:2023 sets out five phases. Corrected on 2026-12-12.

## Scope

This card governs how `orchords-docs` evaluates information security incident management against the ISO/IEC 27035 series. It is the reference input for any KB card that touches incident handling, IR plan structure, or incident coordination.

## Why this card exists

The original single-part ISO/IEC 27035:2011 was replaced by a three-part series. The current editions are 2023 (Part 1), 2023 (Part 2), and 2020 (Part 3). Without an explicit card, the KB cites incident stages that no longer map cleanly to the current plan-and-prepare, detect-and-report, assess-and-decide, respond, and learn-lessons model.

## Document set

- **ISO/IEC 27035-1:2023** — Principles and process (second edition; replaces ISO/IEC 27035-1:2016).
- **ISO/IEC 27035-2:2023** — Guidelines to plan and prepare for incident response (second edition; replaces ISO/IEC 27035-2:2016).
- **ISO/IEC 27035-3:2020** — Guidelines for ICT incident response operations (first edition).

References: `https://www.iso.org/standard/78973.html`.

The superseded 2016 editions are documented in `ISO_IEC_27035_2016_INCIDENT_GOVERNANCE.md`.

## Process overview

ISO/IEC 27035-1:2023 sets out the incident management process in Clause 5 as five phases:

1. **Plan and prepare** (5.2) — policy, plan, team, training, technical support.
2. **Detect and report** (5.3) — detection, triage, reporting.
3. **Assess and decide** (5.4) — analysis, classification, decision.
4. **Respond** (5.5) — containment, eradication, recovery, communication.
5. **Learn lessons** (5.6) — post-incident review, corrective actions, improvement.

ISO's catalogue entry for ISO/IEC 27035-2:2023 states that the part is based on the "plan and prepare" and "learn lessons" phases of the phases model presented in ISO/IEC 27035-1:2023, 5.2 and 5.6.

## Roles

| Role | Responsibility |
|---|---|
| Incident manager | coordinate |
| Incident responder | execute |
| Communications lead | internal / external comms |
| Legal / privacy | regulatory impact |
| Forensic analyst | evidence |

## Severity classification

| Severity | Example |
|---|---|
| Critical | mass PII breach, ransomware with exfiltration |
| High | targeted intrusion, data destruction |
| Medium | isolated malware, contained leak |
| Low | phishing attempt, scan |

## Cross-reference

| Domain | Card |
|---|---|
| NIST IR | `NIST_SP_800_61_REV3_INCIDENT_GOVERNANCE.md` |
| Privacy | `ISO_IEC_27701_2019_PIMS_GOVERNANCE.md` |
| ISMS | `ISO_IEC_27001_2022_ISMS_GOVERNANCE.md` |
| Playbook | `PRIVACY_INCIDENT_RESPONSE_PLAYBOOK.md`, `SUPPLY_CHAIN_INCIDENT_PLAYBOOK.md` |

## Self-attestation cycle

Every 180 days:

1. Walk every KB reference card that touches IR.
2. Confirm the 27035 phase is identified.
3. Update the next-review date.

## Sources

- ISO/IEC 27035-1:2023: `https://www.iso.org/standard/78973.html`
- ISO/IEC 27035-2:2023: `https://www.iso.org/standard/78974.html`
- ISO/IEC 27035-3:2020: `https://www.iso.org/standard/74033.html`
