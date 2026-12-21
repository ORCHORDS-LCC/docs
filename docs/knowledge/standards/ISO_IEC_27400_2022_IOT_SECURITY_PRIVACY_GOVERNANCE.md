---
title: "ISO/IEC 27400:2022 IoT Security & Privacy Guidelines — Version Transition Governance"
owner: "Documentation Maintainer"
status: "approved"
classification: "public"
last-reviewed: "2026-09-05"
review-cycle: "180 days"
next-review: "2027-03-04"
source: "ISO/IEC 27400:2022 (Cybersecurity — IoT security and privacy — Guidelines); https://www.iso.org/standard/44373.html"
---

# ISO/IEC 27400:2022 IoT Security & Privacy Guidelines — Version Transition Governance

## Status correction

Earlier revisions of this card cited ISO/IEC 27402:2023 as the companion baseline-controls standard, described it as "formerly ISO/IEC 27402 PDTS, ISO/IEC TS 27402", and referred to a 2024 amendment of ISO/IEC 27400:2022. None of those exist. ISO/IEC 27402:2023 is *Cybersecurity — IoT security and privacy — Device baseline requirements* (first edition, 2023-11, catalogue ID 80136), and ISO/IEC 27400:2022 remains the first and current edition.

The clause list in earlier revisions did not match the published structure of ISO/IEC 27400:2022, and the comparison table asserted control-level requirements of ISO/IEC 27402 that could not be verified against the published text. Both are corrected below. Corrected on 2026-12-12.

## Purpose

This card governs how the knowledge base references ISO/IEC 27400:2022 — the IoT security and privacy guidelines standard from ISO/IEC JTC 1/SC 27. It complements ISO/IEC 27402:2023 (device baseline requirements) and ISO/IEC 30141 (IoT reference architecture), and provides a layered, device-to-cloud privacy and security model.

## Canonical Reference

- ISO/IEC 27400:2022, *Cybersecurity — IoT security and privacy — Guidelines*, first edition, 2022-06.
- Companion: ISO/IEC 27402:2023 (device baseline requirements), ISO/IEC 30141:2018 (IoT reference architecture), ISO/IEC 27001:2022, ISO/IEC 27002:2022, ISO/IEC 27018:2019, ISO/IEC 29184 (privacy notices), ISO/IEC TS 27570 (PII de-identification techniques).
- Regional: NIST IR 8259A (US IoT baseline), ETSI EN 303 645 (Europe), GB/T 36951 (China).

## Core clauses

- **Clause 5: IoT concepts** — general, characteristics of IoT systems, stakeholders of IoT systems (IoT service provider, IoT service developer, IoT user), IoT ecosystem, IoT service life cycles, and a domain-based reference model.
- **Clause 6: Risk sources for IoT systems** — general, risk sources related to IoT domains, risk sources from outside the IoT domains, and privacy-related risk sources.
- **Clause 7: Security and privacy controls** — security controls (7.1) and privacy controls (7.2), each split into controls for the IoT service developer and IoT service provider and controls for the IoT user.
- **Annex A (informative)** — IoT monitoring camera sample risk scenario.

## Migration and version drift

ISO/IEC 27400:2022 is the first edition and remains current. ISO/IEC 27402:2023 is the most material follow-up to track: it provides the baseline ICT requirements that IoT devices need in order to support the controls described in ISO/IEC 27400.

| Aspect | ISO/IEC 27400:2022 | ISO/IEC 27402:2023 |
| --- | --- | --- |
| Document type | Guidelines | Requirements (baseline) |
| Object | IoT systems and their stakeholders | IoT devices made available to the market |
| Security and privacy content | Clause 7, security controls (7.1) and privacy controls (7.2), split by stakeholder | Clause 5, requirements for IoT device policies and documentation (5.1) and for IoT device capabilities and operations (5.2) |
| Risk management | Clause 6, risk sources for IoT systems | Clause 5.1.1, device-level risk assessment documented in the context of a system-level risk assessment; Annex A gives risk management guidance |
| Vulnerability handling | Covered within the security controls | Clause 5.1.3, vulnerability disclosure and handling processes |
| Updates | Life-cycle guidance in Clause 5.5 | Clause 5.2.7, software and firmware updates |

Read ISO/IEC 27402:2023 Clause 5.2 before treating a specific mechanism — signed manifests, anti-rollback, a hardware root of trust, or a particular cipher suite — as a requirement of that standard. This card does not reproduce its requirement-level text.

## Usage

- Treat ISO/IEC 27400:2022 as the governance and controls layer and ISO/IEC 27402:2023 as the device-capability layer for IoT deployments.
- For consumer IoT and B2C devices, pair with ETSI EN 303 645 conformance.
- For industrial IoT (IIoT) and OT environments, pair with the IEC 62443 series and ISO/IEC 27019.
- For fleet management of supplied IoT devices, verify that the OTA infrastructure meets the update requirements in ISO/IEC 27402:2023 Clause 5.2.7.
- Privacy impact assessments for IoT deployments should consult ISO/IEC 27400:2022 Clause 7.2 in addition to the standard PIA template.

## Open items

- Monitor ISO/IEC JTC 1/SC 42 AI work for IoT and AI overlap (model inference at the edge).
- Re-evaluate alignment with ISO/IEC 27402:2023 after each device firmware release.
- Track the EU Cyber Resilience Act obligations that apply to products with digital elements, and map them to ISO/IEC 27402:2023 explicitly rather than assuming the two are aligned.

## Sources

- ISO/IEC 27400:2022: https://www.iso.org/standard/44373.html
- ISO/IEC 27402:2023: https://www.iso.org/standard/80136.html
