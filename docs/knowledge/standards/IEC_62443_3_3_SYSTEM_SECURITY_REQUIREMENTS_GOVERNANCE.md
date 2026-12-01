# IEC 62443-3-3 System Security Requirements and Security Levels Governance

## 1. Scope

This card governs the use of IEC 62443-3-3, "Security for industrial automation and control systems — Part 3-3: System security requirements and security levels", when an organisation assesses, designs, or operates an industrial automation and control system (IACS). The part defines the system security requirements (SRs) associated with the seven foundational requirements (FRs) of IEC 62443-1-1 and the capability security levels (SL-C) used to express the security capability of a control system. It applies to system integrators and asset owners who must justify a target security level for a zone, show the capability of the system that realises it, and record the level actually achieved in operation. Part 3-3 does not cover component requirements, which are specified in Part 4-2, nor supplier development processes, which are specified in Part 4-1.

## 2. Normative references

- IEC 62443-1-1, Terminology, concepts and modules, for the seven foundational requirements.
- IEC 62443-2-1, Security program requirements for asset owners (revised 2024).
- IEC 62443-3-2, Security risk assessment, system partitioning and security levels (2020).
- IEC 62443-3-3, System security requirements and security levels (edition 1.0, 2013, with the 2014 corrigendum).
- IEC 62443-4-1, Secure product development lifecycle requirements (2018).
- IEC 62443-4-2, Technical security requirements for IACS components (2019).
- NIST SP 800-82 Rev. 3, Guide to Operational Security in the Environment of OT (28 September 2023), which is complementary guidance rather than a competing framework.

## 3. Terms and definitions

- **FR**: Foundational requirement. The seven areas of Part 3-3 coverage: identification and authentication control (IAC), use control (UC), system integrity (SI), data confidentiality (DC), restricted data flow (RDF), timely response to events (TRE), and resource availability (RA).
- **SR**: System security requirement. The testable control statement derived from an FR.
- **RE**: Requirement enhancement. The additional SR that becomes applicable at a higher security level.
- **SL-T**: Target security level. The level a zone or conduit is designed to meet, derived from the risk assessment.
- **SL-C**: Capability security level. The level the control system demonstrates against the FRs.
- **SL-A**: Achieved security level. The level reached in operation, which can be lower than the target.
- **Zone and conduit**: The partitioning model in which assets are grouped into zones and the communication paths between them are conduits, each with an assigned level.

## 4. Source status

Part 3-3 is published as edition 1.0 dated 7 August 2013, with a corrigendum issued in April 2014; it remains the current published edition of the system requirements part. Explanatory material published before that edition often refers to a range of "SL 0 to SL 4"; SL 0 is an informal baseline meaning that no specific requirements are in place, and it is not one of the four formal levels defined by the standard. This card therefore uses SL 1 to SL 4 only.

## 5. Security levels and their threat profiles

| Level | Protects against | Means | Resources | Motivation |
|---|---|---|---|---|
| SL 1 | Casual or coincidental violation | Not applicable | Not applicable | Not applicable |
| SL 2 | Intentional violation | Simple | Low | Low |
| SL 3 | Intentional violation | Sophisticated | Moderate, with IACS-specific skills | Moderate |
| SL 4 | Intentional violation | Sophisticated | Extended | High |

The level a zone targets follows from the consequence of compromise and the risk assessment; published risk-to-level mappings place low risk at SL 1, medium-low at SL 2, medium at SL 3, and anything above medium at SL 4. Security levels are expressed per foundational requirement, because a system may hold a different capability level for each of the seven areas.

## 6. Requirement structure and derivation

1. Define the system under assessment: assets, boundaries, and the zones and conduits that partition it.
2. Perform the risk assessment in Part 3-2 and assign an SL-T per zone and per FR.
3. Map each FR to the SRs of Part 3-3 and to the REs that activate as the target level rises.
4. Confirm that the system satisfies the base requirements and the enhancements required at SL-T.
5. Record the capability level (SL-C) demonstrated by the system and the level achieved in operation (SL-A), and record the gap between SL-T and SL-C as risk-accepted or remediated.

## 7. Governance workflow and controls

- The asset owner owns the risk assessment and the target level; the system integrator owns the design that meets it; the supplier owns the component capability that supports it.
- Each zone and conduit shall carry an assigned level, an owner, and a maintenance plan for the controls that realise it.
- Zone and conduit assignments shall be reviewed at every change to the system, and after any incident or audit finding.
- Levels shall be expressed per FR. A single aggregate number for the whole system shall not be used as evidence of conformance.
- Evidence shall record, per FR, which SRs and REs are satisfied and how.

## 8. Validation and evidence

- A conformance assessment covering the SRs and REs applicable at the target level, with the SR identifier and the level claimed for each.
- Zone and conduit model with the assigned SL-T per zone.
- A separate SL-C and SL-A record per FR, with the shortfall between target, capability, and achieved level explained.
- The independent assurance routes described in the series: security development lifecycle assurance against Part 4-1, component security assurance against Part 4-2, and system security assurance against Part 3-3, with operational assurance against Parts 2-1, 2-4, 3-2, and 3-3.
- Alignment with the OT overlay of NIST SP 800-82 Rev. 3 for the general security controls that apply regardless of the IACS context.

## 9. Failure correction

Common defects in a conformance claim are a single system-wide level quoted instead of a level per FR, a target level set without a documented risk rationale, REs counted towards the level while the base SR they extend is not met, and an achieved level that is never measured after deployment. Corrective actions are to rebuild the per-FR matrix, re-run the risk assessment for each zone, verify base requirements before enhancements, and schedule periodic measurement of the achieved level in operation.

This card is reviewed every 180 days. The next scheduled review is 2027-05-30.
