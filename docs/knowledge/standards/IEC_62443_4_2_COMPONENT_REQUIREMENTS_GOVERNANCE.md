# IEC 62443-4-2 Technical Security Requirements for IACS Components Governance

## 1. Scope

This card governs the use of IEC 62443-4-2, "Security for industrial automation and control systems — Part 4-2: Technical security requirements for IACS components", by organisations that build, supply or buy components of an industrial automation and control system (IACS). The part provides component requirements (CRs) associated with the seven foundational requirements (FRs) of IEC TS 62443-1-1, and defines the capability security levels of a component, SL-C(component). The goal of the document is the capability security level of the component; the target level (SL-T) and the achieved level (SL-A) are outside its scope. The part covers components, not the system that contains them, and not the supplier's development process, which is specified in Part 4-1.

## 2. Normative references

- IEC TS 62443-1-1:2009, Terminology, concepts and models, for the seven foundational requirements.
- IEC 62443-3-3:2013, System security requirements and security levels, for the system requirements that a component supports.
- IEC 62443-4-1:2018, Secure product development lifecycle requirements, the process prerequisite for component assurance.
- IEC TS 62443-6-2:2025, Security evaluation methodology for IEC 62443-4-2.
- IEC 62443-4-2:2019/COR1:2022, Corrigendum 1, issued 30 August 2022.
- IECEE TRF 62443-4-2B:2023, the test report form that applies to IEC 62443-4-2:2019.
- Part 4-2 publication page: https://webstore.iec.ch/en/publication/34421
- Corrigendum page: https://webstore.iec.ch/en/publication/77193
- Test report form page: https://webstore.iec.ch/en/publication/90117
- Part 4-2 preview PDF (publisher preview, distributed by a national member body): https://preview.sist.si/sist-preview/21919/fe56b59fa6f04b849d88a2311aa5ec15/IEC-62443-4-2-2019.pdf

## 3. Terms and definitions

- **FR**: Foundational requirement. The seven areas: identification and authentication control (IAC), use control (UC), system integrity (SI), data confidentiality (DC), restricted data flow (RDF), timely response to events (TRE) and resource availability (RA).
- **CR**: Component requirement. The testable technical requirement of this part, numbered within its FR.
- **RE**: Requirement enhancement. The additional requirement that applies at a higher capability security level.
- **CCSC**: Common component security constraint. The four constraints every component must satisfy.
- **SL-C(component)**: The capability security level the component demonstrates, stated per FR.
- **Device-type requirements**: The component requirements restated for a specific device category, using the prefixes SAR for software application, EDR for embedded device, HDR for host device and NDR for network device.

## 4. Source status

Part 4-2 is published as an International Standard, edition 1.0, dated 27 February 2019, prepared by IEC technical committee 65, with a stability date of 2027 and 192 pages (publication page read 1 December 2026). The publication page states that the corrigendum of August 2022 is included in the current copy, and the corrigendum is catalogued separately as IEC 62443-4-2:2019/COR1:2022 with a publication date of 30 August 2022. The public preview of the document lists the clause structure used in this card.

## 5. Common component security constraints

Clause 4 states four constraints that apply to every component, ahead of the foundational requirement clauses:

1. CCSC 1 — support of essential functions.
2. CCSC 2 — compensating countermeasures, where a technical requirement cannot be met by the component alone and the gap is addressed at system level and described in the component documentation.
3. CCSC 3 — least privilege.
4. CCSC 4 — software development process, which ties the component back to Part 4-1.

A component that meets the CRs of one FR but not the four constraints does not conform.

## 6. Foundational requirement clauses

Clauses 5 to 11 carry the component requirements, one clause per foundational requirement. The published table of contents numbers them as follows:

| Clause | Foundational requirement | CRs |
|---|---|---|
| 5 | Identification and authentication control | CR 1.1 to CR 1.14 |
| 6 | Use control | CR 2.1 to CR 2.13 |
| 7 | System integrity | CR 3.1 to CR 3.14 |
| 8 | Data confidentiality | CR 4.1 to CR 4.3 |
| 9 | Restricted data flow | CR 5.1 to CR 5.3 |
| 10 | Timely response to events | CR 6.1 to CR 6.2 |
| 11 | Resource availability | CR 7.1 to CR 7.8 |

That is 57 component requirements across the seven foundational requirements. Each CR is presented with a requirement statement, rationale and supplemental guidance, requirement enhancements and the security levels at which it applies. Annex B maps the CRs and REs to the foundational requirement security levels 1 to 4.

## 7. Device categories and annexes

Clauses 12 to 15 restate the applicable requirements for four device categories: software application requirements (SAR), embedded device requirements (EDR), host device requirements (HDR) and network device requirements (NDR). Annex A defines the device categories and gives examples, including programmable logic controllers and intelligent electronic devices for the embedded category, switches and VPN terminators for the network category, and operator workstations and data historians for the host category. Annex B is the mapping of CRs and REs to the foundational requirement security levels.

## 8. Governance workflow and controls

1. Determine the device category of each component in scope, because the applicable requirement set follows the category.
2. Establish the capability security level the component must reach for each FR, taken from the target levels set by the system risk assessment.
3. Evaluate each component requirement that applies at the claimed level, together with its requirement enhancements, and record the evidence.
4. Confirm the four common component security constraints separately, including the documented compensating countermeasures of CCSC 2.
5. Confirm the Part 4-1 development process that the component was built under, because CCSC 4 makes it a prerequisite of conformance.
6. Record the claimed SL-C(component) per FR, never as a single number for the product.

A capability claim is always stated per FR, because the component may reach a different level in each area. Where the component relies on a compensating countermeasure, the countermeasure and the system-level owner are recorded with the claim.

## 9. Validation and evidence

- The device category determination for each component, with the requirement set that follows from it.
- The evaluation record per CR and per RE, with the security level claimed and the evidence for each.
- The record of the four common component security constraints, including the compensating countermeasures and their documentation.
- The Part 4-1 development process evidence that supports CCSC 4.
- The SL-C(component) statement per FR, with the date of assessment and the assessor.
- The conformity assessment performed against the Part 4-2 evaluation methodology, and the test report form that applies to the edition under assessment.
- The mapping from the component capability to the system requirement of Part 3-3 that the component supports.

## 10. Failure correction

Recurring defects are a capability level quoted for the whole product instead of per FR, requirement enhancements counted while the base CR they extend is not met, a component treated as conforming while one of the four common component security constraints is unmet, a compensating countermeasure claimed without documentation or a system-level owner, and a capability claim taken from the system security level rather than measured against the component requirements. Corrective actions are to restate the capability per FR, verify the base requirement before its enhancements, evaluate the four constraints explicitly, and re-measure the capability under the evaluation methodology.

This card is reviewed every 180 days. The next scheduled review is 2027-05-30.
