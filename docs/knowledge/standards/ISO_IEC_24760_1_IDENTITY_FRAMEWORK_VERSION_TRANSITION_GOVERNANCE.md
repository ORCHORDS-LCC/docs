---
title: "ISO/IEC 24760-1:2025 Identity Framework Version Transition Governance"
owner: Standards Governance
standard: "ISO/IEC 24760-1:2025"
publisher: "International Organization for Standardization (ISO) and International Electrotechnical Commission (IEC)"
category: "standards"
subcategory: "identity-management"
canonical_url: "https://www.iso.org/standard/87485.html"
status: "approved"
classification: "public"
audience: "IAM architects, identity governance leads, identity assurance auditors"
last-reviewed: "2026-09-04"
review-cycle: "180 days"
next-review: "2027-03-03"

---

# ISO/IEC 24760-1:2025 Identity Framework Version Transition Governance

## Status correction

Earlier revisions of this card cited ISO/IEC 24760-1:2022 as a second edition. No 2022 edition exists. The current edition is ISO/IEC 24760-1:2025 (third edition, 2025-09, catalogue ID 87485), and its title changed from *Information technology — Security techniques — A framework for identity management — Part 1: Terminology and concepts* to *Information security, cybersecurity and privacy protection — A framework for identity management — Part 1: Core concepts and terminology*.

The previous edition is ISO/IEC 24760-1:2019 (second edition, catalogue ID 77582), which ISO records as withdrawn and replaced by the 2025 edition; the first edition was ISO/IEC 24760-1:2011. Corrected on 2026-12-12.

## Profile

ISO/IEC 24760-1:2025 is the foundational part of the ISO/IEC 24760 series. It defines the core terminology and concepts of identity management in the context of information security, cybersecurity, and privacy protection, and it clarifies the distinction between terms such as identity, identifier, and attributes. It applies to any information system that processes identity information.

The 24760 series provides the conceptual basis used by identity-related standards, including ISO/IEC TS 29003:2018 (identity proofing), ISO/IEC 29115:2013 (entity authentication assurance), and ISO/IEC 29100 (privacy framework).

## Identifier

| Field | Value |
| --- | --- |
| Standard | ISO/IEC 24760-1:2025 (3rd edition) |
| Title | Information security, cybersecurity and privacy protection — A framework for identity management — Part 1: Core concepts and terminology |
| Previous edition | ISO/IEC 24760-1:2019 (2nd edition, withdrawn) |
| Family | ISO/IEC 24760 (3 parts): Part 1 core concepts and terminology (2025); Part 2 reference architecture and requirements (2025); Part 3 practice (2025) |
| Companion | ISO/IEC TS 29003:2018 (identity proofing); ISO/IEC 29115:2013 (entity authentication assurance); ISO/IEC 29100 (privacy framework) |
| Cross-reference | NIST SP 800-63 (digital identity guidelines), NIST SP 800-63A through 63C |

## Identity reference model

The two tables below are this card's working summary. Where a term is defined in ISO/IEC 24760-1:2025, the standard's definition governs.

| Component | Intent |
| --- | --- |
| Identity information | Attributes that identify an entity. |
| Identity information holder | Party who holds the identity information. |
| Identity information verifier | Party who consumes identity information for verification. |
| Identity management system | System that issues, manages, and revokes identity information. |
| Identity assertions | Statements about an identity (claims), including signed assertions. |

## Identity lifecycle

| Stage | Activity |
| --- | --- |
| Enrolment | Establish identity, collect and verify initial identity information. |
| Provisioning | Issue credentials, register in target systems. |
| Maintenance | Update identity information; revoke, reissue, refresh credentials. |
| Dissolution | Retire the identity; revoke all credentials and references. |

## ORCHORDS Profile

| Field | ORCHORDS convention |
| --- | --- |
| Adoption | Cite as the terminology and conceptual framework for identity management governance. |
| Identifier design | Use stable, non-sequential, non-recyclable identifiers for human and machine identities. |
| Assurance level | Select identity assurance levels per NIST SP 800-63 / ISO/IEC 29115; record in the identity record. |
| Lifecycle | Enforce enrolment, provisioning, maintenance, and dissolution controls in identity governance. |
| Federation | Document federation partners, trust frameworks, and correspondence mappings. |
| Privacy | Pair identity management with privacy controls per ISO/IEC 29100 and applicable privacy laws. |
| Audit | Audit identity records for staleness, duplicate identities, and orphaned credentials. |

## Implementation Notes

- The 2025 edition supersedes ISO/IEC 24760-1:2019, which superseded ISO/IEC 24760-1:2011. Artefacts that cite an earlier edition keep that edition label; do not relabel historical evidence.
- Pair with NIST SP 800-63 for U.S. alignment and with ISO/IEC 29115 for assurance levels.
- Federated identity requires explicit trust framework documentation; align with Kantara Initiative, eIDAS, or applicable regional frameworks.
- Decentralized and self-sovereign identity (SSI) use identity-related concepts; map carefully and treat verifiability with cross-framework care.
- ISO/IEC 24760-2:2025 and ISO/IEC 24760-3:2025 were published alongside Part 1; review the whole series when the architecture or practice guidance is in scope.

## Companion Documents

- [ISO/IEC TS 29003 Identity Proofing](ISO_IEC_29003_IDENTITY_PROOFING_GOVERNANCE.md)
- [ISO/IEC 29115 Entity Authentication Assurance](ISO_IEC_29115_ENTITY_AUTH_ASSURANCE_GOVERNANCE.md)
- [NIST SP 800-63 Digital Identity Guidelines](NIST_SP_800_63_DIGITAL_IDENTITY_GOVERNANCE.md)
- [OAuth 2.1 Client Integration Response](../playbooks/OAUTH_2_1_CLIENT_INTEGRATION_RESPONSE.md)

## Sources

- ISO/IEC 24760-1:2025: https://www.iso.org/standard/87485.html
- ISO/IEC 24760-1:2019 (withdrawn): https://www.iso.org/standard/77582.html
- ISO/IEC 24760-2:2025: https://www.iso.org/standard/24760-2
- ISO/IEC 24760-3:2025: https://www.iso.org/standard/24760-3
- ISO/IEC TS 29003:2018: https://www.iso.org/standard/62290.html
- ISO/IEC 29115:2013: https://www.iso.org/standard/45138.html
