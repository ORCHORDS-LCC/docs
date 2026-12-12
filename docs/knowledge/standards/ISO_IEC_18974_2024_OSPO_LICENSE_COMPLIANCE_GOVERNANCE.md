# Open Source License Compliance and Security Assurance Governance (ISO/IEC 5230:2020 and ISO/IEC 18974:2023)

## Status correction

The file name of this card retains `18974` and `2024` so that existing cross-references keep resolving. Two source facts in earlier revisions were wrong.

- ISO/IEC 18974 is not a 2024 license-compliance standard. The published document is ISO/IEC 18974:2023, *Information technology — OpenChain security assurance specification* (first edition, 2023-12, catalogue ID 86450): https://www.iso.org/standard/86450.html. It was prepared by the Joint Development Foundation as OpenChain Security Assurance Specification 1.1, and it specifies the key requirements of a quality open source software security assurance program.
- The title quoted in earlier revisions, "Open chain of custody for open source software used in the development, deployment and support of products and services", does not match any published edition of ISO/IEC 18974, and the stated October 2024 publication date is wrong.

The open source **license compliance** requirements are in ISO/IEC 5230:2020, *Information technology — OpenChain Specification* (first edition, 2020-12, catalogue ID 81039): https://www.iso.org/standard/81039.html. ISO records the 2020 edition as confirmed in 2026, so it remains current.

The `OCC-1` to `OCC-8` labels in earlier revisions were this card's own numbering, not identifiers from either standard, and "open chain of custody (OCC)" is not vocabulary used by either document. They are renumbered `LC-1` to `LC-8` below. Corrected on 2026-12-12.

## Purpose

This card governs the open source program: the license-compliance obligations that apply to open source software consumed in products and services, and the security-assurance obligations that apply to open source software exchanged between organizations.

- ISO/IEC 5230:2020 specifies the key requirements of a quality open source license compliance program, as a benchmark that builds trust between organizations exchanging software solutions comprised of open source software.
- ISO/IEC 18974:2023 specifies the key requirements of a quality open source software security assurance program that establishes trust between organizations exchanging software solutions comprised of open source software.

Governance ensures the organization applies both as first-class compliance domains, with documented identification, attribution, license-obligation tracking, security-assurance evidence, and audit trail, distinct from — but coordinated with — the supply-chain controls in `NIST_SP_800_161_R2_CYBER_SCRM_GOVERNANCE.md` and the SDLC controls in `NIST_SP_800_218_SSDF_GOVERNANCE.md`.

## Current context and source status

Both documents originate in the OpenChain project and are published by ISO/IEC JTC 1. Treat the ISO/IEC documents as the authoritative source for program requirements; use OpenChain for conformance material, and SPDX or CycloneDX for the implementation formats. Record the format and the format version in use, and check the current specification version before citing one in an audit record. Cross-check obligations that apply to products with digital elements against the European Cyber Resilience Act.

## Governance workflow and controls

The LC identifiers below are this card's own numbering. They are not clause or requirement identifiers from ISO/IEC 5230:2020 or ISO/IEC 18974:2023.

### 1. LC-1: Scope and component identification

- Maintain an organization-wide register of open source components consumed in production builds (third-party) and produced as deliverables (first-party).
- Each component MUST carry: name, version, source, license SPDX identifier, upstream maintainer, SHA digest, and the build that first introduced it.
- Use SPDX or CycloneDX as the canonical format; declare a single format as the system of record per system, not both.

### 2. LC-2: Provenance inputs

- Provenance evidence MUST identify the source commit, the build runner identity, and the input parameter set (see `NIST_SP_800_53_R5_SCRM_OVERLAY_GOVERNANCE.md` and SLSA Build Level 2).
- Signed SBOMs (cosign or Notary v2) MUST accompany each production artifact; verification MUST be enforced at the admission boundary.

### 3. LC-3: License-obligation tracking

- For every consumed component, the compliance officer MUST record the license, the obligations (attribution, copyleft, patent grant, source disclosure), and the verification evidence (license file, SPDX expression).
- Copyleft components in distributed products MUST be flagged; review the distribution boundary (which artifacts are distributed to whom) at every release.
- License changes upstream MUST trigger a re-review of the obligation set.

### 4. LC-4: Distribution and redistribution

- Maintain a redistribution register that records which components ship with which products, the destination (customer, partner, internal), and the destination's rights under the component's license.
- Copyleft components MUST NOT be redistributed under a license that conflicts with the upstream license; if redistribution is required, obtain written guidance from legal counsel.
- Redistribution events MUST be logged for the retention period declared by the records-retention policy.

### 5. LC-5: Vulnerability and patch management

- Vulnerability signals (CVE, GHSA, vendor advisories) MUST be cross-referenced against the component inventory.
- Patch events MUST update the component inventory with the new version, the new SHA digest, and the new provenance evidence.
- End-of-life components MUST be removed from production builds within the migration lead time agreed with the system owner.

### 6. LC-6: Records and audit trail

- Records MUST be retained for the lifetime of the deliverable plus the retention period declared by the records-retention policy.
- Records MUST be tamper-evident (write-once storage or signed manifests) and MUST be queryable for audit.
- A breach of the record set MUST trigger incident response under the supply-chain and incident-response plans.

### 7. LC-7: Roles, responsibilities, and training

- Designate an OSPO lead (or equivalent role) accountable for license-compliance and security-assurance outcomes.
- Engineers MUST complete open source license training before contributing a new dependency to a production build.
- Annual refresh training covers standard updates, license-change trends, and incidents observed in the prior year.

### 8. LC-8: Continuous improvement

- Track KPIs: time to register a new component, time to re-review after a license change, percentage of components with provenance evidence, percentage of components with current vulnerability status.
- Quarterly: review the KPI dashboard and produce an improvement plan.
- Annually: re-baseline the program against ISO/IEC 5230 and ISO/IEC 18974 updates, applicable regulatory updates, and the OpenChain conformance material.

## Mapping to other cards

- `NIST_SP_800_53_R5_SCRM_OVERLAY_GOVERNANCE.md`: SR-3 (supply chain controls and processes), SR-4 (provenance), and CM-8 (system component inventory) align with LC-1, LC-2, and the component inventory.
- `NIST_SP_800_218_SSDF_GOVERNANCE.md`: PS.3.1 (securely archive the files and supporting data for each release) and PS.3.2 (collect, safeguard, maintain, and share provenance data for all components of each release, for example in an SBOM) align with LC-2 and LC-6.
- `OWASP_CICD_TOP_10_2024_GOVERNANCE.md`: CICD-SEC-3 (dependency chain abuse) and CICD-SEC-9 (improper artifact integrity validation) align with LC-2 and LC-5.

## Review cadence

- Re-baseline the program at every ISO/IEC 5230 or ISO/IEC 18974 revision.
- Quarterly: validate the component inventory and the redistribution register.
- Annually: independent audit of the records and KPI performance.

## References

- ISO/IEC 5230:2020 (license compliance): https://www.iso.org/standard/81039.html
- ISO/IEC 18974:2023 (security assurance): https://www.iso.org/standard/86450.html
- OpenChain project: https://www.openchainproject.org/
- SPDX: https://spdx.dev/
- CycloneDX: https://cyclonedx.org/
- TODO Group OSPO Guide: https://landscape.todogroup.org/guide
- European Commission, Cyber Resilience Act: https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act
