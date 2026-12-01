# IEC 62443-3-2 Security Risk Assessment for System Design Governance

## 1. Scope

This card governs the use of IEC 62443-3-2, "Security for industrial automation and control systems — Part 3-2: Security risk assessment for system design", when an organisation defines the scope of an industrial automation and control system (IACS), partitions it, assesses cyber security risk and derives a target security level (SL-T) for each zone and conduit. The part states requirements for defining a system under consideration (SUC), partitioning the SUC into zones and conduits, assessing risk for each zone and conduit, establishing the SL-T for each zone and conduit, and documenting the security requirements. The stated audience is the asset owner, the system integrator, the product supplier, the service provider and the compliance authority. Part 3-2 does not state the system security requirements themselves, which are in Part 3-3, nor the component requirements, which are in Part 4-2.

## 2. Normative references

- IEC 62443-3-3:2013, "Industrial communication networks — Network and system security — Part 3-3: System security requirements and security levels". This is the single normative reference of Part 3-2.
- IEC TS 62443-1-1:2009, Terminology, concepts and models, for the zone and conduit model.
- IEC 62443-2-1:2024, Security program requirements for IACS asset owners.
- IEC 62443-4-2:2019, Technical security requirements for IACS components.
- IEC TS 62443-6-2:2025, Security evaluation methodology for IEC 62443-4-2, for the evaluation of the components that realise a target level.
- Part 3-2 publication page: https://webstore.iec.ch/en/publication/30727
- Part 3-2 preview PDF (publisher preview, distributed by a national member body): https://preview.sist.si/sist-preview/19487/bea4b5b38c1f4f7a99733044ccf82500/IEC-62443-3-2-2020.pdf

## 3. Terms and definitions

- **SUC**: System under consideration. A defined collection of IACS assets needed to provide a complete automation solution, including relevant network infrastructure assets. An SUC consists of one or more zones and related conduits, and every asset in the SUC belongs to a zone or a conduit.
- **Zone**: Grouping of logical or physical assets based on risk or other criteria such as criticality, operational function, physical or logical location, required access or responsible organisation.
- **Conduit**: Logical grouping of communication channels that share common security requirements, connecting two or more zones.
- **Security level (SL)**: Measure of confidence that the SUC, security zone or conduit is free from vulnerabilities and functions in the intended manner.
- **Tolerable risk**: Level of risk deemed acceptable to the organisation, established with consideration of legal requirements.
- **Unmitigated cyber security risk**: Level of risk present before any cyber security countermeasure is considered.
- **Residual risk**: Risk that remains after existing countermeasures are implemented.
- **ZCR**: Zone and conduit requirement, the identifier used for the requirements of clause 4.
- **CRS**: Cyber security requirements specification, the document produced by the last requirement group of clause 4.

## 4. Source status

Part 3-2 is published as an International Standard, edition 1.0, dated 24 June 2020, prepared by IEC technical committee 65, with a stability date of 2027 and 31 pages (publication page read 1 December 2026). The document was developed in cooperation with the ISA99 liaison. It remains the current published edition of the risk assessment part. The public preview of the document lists the full clause structure, and the statements in this card are drawn from that preview and from the publication page.

## 5. The zone and conduit requirement groups

Clause 4 carries the requirements, in seven groups:

1. ZCR 1 — identify the SUC, including the security perimeter and all access points.
2. ZCR 2 — perform an initial cyber security risk assessment, or confirm that a previous initial assessment is still applicable.
3. ZCR 3 — partition the SUC into zones and conduits, with separate sub-requirements for separating business and IACS assets, safety related assets, temporarily connected devices, wireless devices and devices connected through external networks.
4. ZCR 4 — compare the initial risk against the tolerable risk.
5. ZCR 5 — perform a detailed cyber security risk assessment per zone or conduit, running from identifying threats and vulnerabilities, through consequence, impact, unmitigated likelihood and unmitigated risk, to determining the SL-T, comparing residual risk with tolerable risk, identifying and evaluating existing countermeasures, re-evaluating likelihood and impact, and identifying additional countermeasures.
6. ZCR 6 — document the cyber security requirements, assumptions and constraints.
7. ZCR 7 — attain asset owner approval.

## 6. Risk assessment method

- The assessment is a two-stage process. The initial assessment establishes the worst case unmitigated risk of the SUC and prioritises the detailed work; the detailed assessment runs per zone or conduit.
- The initial assessment is expected to reference the process hazard analysis and functional safety assessments of IEC 61511 for potentially hazardous processes, and to take threat intelligence from government and sector sources into account.
- Risk is expressed with likelihood, impact and consequence. The document's Annex B gives example risk matrices, likelihood scales and consequence scales; the matrices shown are examples, and an organisation's own matrix governs its assessment.
- The SL-T for a zone or conduit is determined inside the detailed assessment, and the residual risk after countermeasures is compared again with the tolerable risk.
- Part 3-2 aligns the SL-T it derives with the capability security levels (SL-C) specified in Part 3-3, so the target level and the capability the system must show are stated on the same scale.

## 7. Documented outputs

The final requirement group of clause 4 requires the following to be documented: the cyber security requirements specification, the SUC description, the zone and conduit drawings, the zone and conduit characteristics, the operating environment assumptions, the threat environment, the organisational security policies, the tolerable risk, and the regulatory requirements. Asset owner approval is a separate requirement, not an optional sign-off on the assessment.

## 8. Governance workflow and controls

1. Define the SUC boundary and its access points, and record the definition.
2. Perform or refresh the initial risk assessment, and record the worst case unmitigated risk.
3. Partition the SUC into zones and conduits, applying every separation in ZCR 3.
4. Compare initial risk with tolerable risk, and prioritise the zones and conduits that need detailed work.
5. Run the detailed assessment per zone or conduit, and record the threats, vulnerabilities, consequences, likelihood and impact.
6. Determine the SL-T per zone and conduit and record the rationale that connects the risk to the level.
7. Identify countermeasures, re-evaluate likelihood and impact, and record the residual risk against the tolerable risk.
8. Issue the documented outputs of clause 4 and obtain asset owner approval.

Each zone and conduit shall carry an assigned SL-T, an owner and a review trigger. The assignment shall be revisited whenever the system, the tolerable risk or the threat environment changes, and after any incident.

## 9. Validation and evidence

- The SUC definition with the perimeter, the access points and the asset inventory that supports it.
- Zone and conduit drawings, the characteristics of each zone and conduit, and the separation evidence for business, safety related, temporary, wireless and externally connected assets.
- The initial and detailed risk assessment records per zone and conduit, with the risk matrix, the scales and the tolerable risk used.
- The SL-T per zone and conduit with the documented risk rationale, and the mapping from SL-T to the capability levels required from the components.
- The cyber security requirements specification and the assumptions, constraints, threat environment, policies and regulatory requirements recorded with it.
- The record of asset owner approval.

## 10. Failure correction

Recurring defects are a target level quoted for the whole system instead of per zone and conduit, a partition that leaves business, safety related or temporary assets inside an IACS zone, an SL-T with no documented risk rationale, a tolerable risk that was never defined, a residual risk that was accepted without a comparison against the tolerable risk, and documentation that stops before the approval step. Corrective actions are to rebuild the zone and conduit model, re-run the assessment for the affected zones, derive each SL-T from the recorded risk, and record the approval.

This card is reviewed every 180 days. The next scheduled review is 2027-05-30.
