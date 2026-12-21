---
title: NIST SP 800-161 Rev. 1 (updated 11-01-2024) Cybersecurity Supply Chain Risk Management (C-SCRM) Governance
owner: Knowledge Engineering
status: approved
classification: public
last-reviewed: 2026-09-05
review-cycle: 180 days
next-review: 2027-03-04
source: NIST SP 800-161 Rev. 1 (May 2022, includes updates as of 11-01-2024) — Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations; NIST IR 8276 (Key Practices); https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final
---

# NIST SP 800-161 Rev. 1 (updated 11-01-2024) Cybersecurity Supply Chain Risk Management (C-SCRM) Governance

## Scope

This card governs how `orchords-docs` evaluates Cybersecurity Supply Chain Risk Management (C-SCRM) against NIST SP 800-161 Rev. 1 (May 2022, including updates as of 11-01-2024). It is the reference input for any KB card that touches vendor risk, third-party assessment, or component security.

## Status correction

An earlier revision of this card described "NIST SP 800-161 Rev. 1 (May 2024)". NIST has not published SP 800-161 Rev. 2. The current publication is NIST SP 800-161 Rev. 11-upd1, *Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations* (May 2022, including updates as of 11-01-2024); NIST withdrew the original May 2022 version on 1 November 2024 and reissued it with those updates.

Two structural claims that the earlier revision attributed to Rev. 2 do not appear in the publication and have been removed: a four-domain C-SCRM model, and a supplier-tier model. The earlier revision also listed six "SC" categories as NIST CSF 2.0 supply-chain categories; CSF 2.0 defines one, GV.SC. Corrected on 2026-12-12.

## Why this card exists

SP 800-161 Rev. 1 is the current NIST practice set for C-SCRM and covers software, hardware, services, and ICT supply chains. Without an explicit card, the KB cites vendor-risk practices that do not survive a federal-aligned audit.

## Document set

- **NIST SP 800-161 Rev. 1** (May 2022, includes updates as of 11-01-2024) — Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations.
- **NIST SP 800-161 Rev. 1** (5 May 2022) — withdrawn on 1 November 2024; retained only for citations that name the original edition.
- **NIST IR 8276** — Key Practices in Cyber Supply Chain Risk Management.
- **NIST SP 800-218 SSDF v1.1** — software-specific counterpart.

References: `https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final`.

## Publication structure

The current edition is organised as follows:

| Part | Content |
|---|---|
| 1 — Introduction | purpose, audience, the enterprise's supply chain, supplier relationships within enterprises |
| 2 — Integration of C-SCRM into enterprise-wide risk management | roles and responsibilities across three levels — enterprise, mission and business process, operational — plus the C-SCRM PMO |
| 3 — Critical success factors | acquisition, foundational / sustaining / enhancing practices, performance measures |
| Appendix A | C-SCRM security controls, organised by SP 800-53 control family, including the supply chain risk management (SR) family |
| Appendix B | C-SCRM control summary |
| Appendix C | risk exposure framework and six worked scenarios |
| Appendix D | C-SCRM strategy, policy, and plan templates |
| Appendix E | Federal Acquisition Supply Chain Security Act (FASCSA) |
| Appendix F | response to Executive Order 14028 |
| Appendix G | C-SCRM activities in the risk management process |
| Appendices H–K | glossary, abbreviations, resources, revision history |

## Enterprise-level practices

NIST CSF 2.0 defines a single supply-chain category, **GV.SC — Cybersecurity Supply Chain Risk Management**, within the GOVERN function, and the 11-01-2024 update of SP 800-161 Rev. 1 aligns its references to CSF 2.0. A programme that wants a CSF-aligned view maps its practices to the GV.SC subcategories and to the SP 800-53 control families in Appendix A, rather than to a parallel set of per-function supply-chain categories.

## Supplier scoping

The publication describes supplier relationships within enterprises (Section 1.5.2) and uses the NIST CSF Tiers to gauge C-SCRM capability. It does not define a supplier-tier model. The tiering below is an internal scoping practice for this knowledge base, not a NIST construct:

- **Tier 1** — direct supplier (first-party).
- **Tier 2** — supplier of Tier 1.
- **Tier 3+** — supplier of Tier 2, etc.

The project tracks at least Tier 1 and Tier 2 suppliers; Tier 3 is best-effort.

## Key practices

Per NIST IR 8276 and SP 800-161 Rev. 1:

1. **Establish a formal C-SCRM program**.
2. **Identify suppliers and components**.
3. **Assess supplier risk**.
4. **Define contractual controls** (SLAs, security obligations).
5. **Implement protective controls** at the supplier boundary.
6. **Monitor supplier security posture** continuously.
7. **Respond to supplier incidents** in coordination with the supplier.
8. **Recover** from supplier-driven disruptions.

## Component-level practices

For software components:

- Pin dependencies by commit SHA (per `TERRAFORM_VERSION_GOVERNANCE.md`).
- Sign SBOM and provenance (per `SLSA_VERSION_GOVERNANCE.md`).
- Validate signatures on adoption.
- Continuously monitor for CVEs.

For hardware components:

- Tamper-evident packaging.
- Hardware bill of materials (HBOM).
- Trusted supply chain attestation.

For services:

- SOC 2 Type II or ISO 27001 attestation.
- Penetration test report.
- Subprocessor register.

## Mandatory pre-flight (before adopting a new supplier)

1. The supplier is in the vendor inventory.
2. The supplier tier is documented.
3. The supplier risk assessment is documented.
4. The contractual controls are agreed.
5. The supplier attestation is on file.

## Cross-reference

| Domain | Card |
|---|---|
| Software | `SLSA_VERSION_GOVERNANCE.md` |
| SSDF | `NIST_SP_800_218_SSDF_GOVERNANCE.md` |
| Risk | `ISO_IEC_27005_2022_RISK_GOVERNANCE.md` |
| Vendor risk | (deferred) |

## Self-attestation cycle

Every 180 days:

1. Walk every KB reference card that touches a supplier.
2. Confirm supplier risk assessment is current.
3. Confirm attestation is on file.
4. Update the next-review date.

## Sources

- NIST SP 800-161 Rev. 1 (includes updates as of 11-01-2024): `https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final`
- NIST SP 800-161 Rev. 1 (May 2022, withdrawn 1 November 2024): `https://csrc.nist.gov/pubs/sp/800/161/r1/final`
- NIST IR 8276: `https://csrc.nist.gov/pubs/ir/8276/final`
- NIST SSDF: `https://csrc.nist.gov/pubs/sp/800/218/final`
- CISA ICT Supply Chain: `https://www.cisa.gov/ict-supply-chain-toolkit`
