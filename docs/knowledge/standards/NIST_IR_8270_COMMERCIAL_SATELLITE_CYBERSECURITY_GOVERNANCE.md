# NIST IR 8270 Introduction to Cybersecurity for Commercial Satellite Operations Governance

## 1. Scope

This card governs the use of NIST IR 8270, *Introduction to Cybersecurity for Commercial Satellite Operations*, by organisations that design, acquire, operate or supply commercial space systems. The report introduces the Cybersecurity Framework (CSF) to commercial space businesses and demonstrates a method for applying it to a small portion of commercial satellite operations, for example a small sensing satellite. It creates an example set of desired security outcomes based on missions and anticipated threats, and it describes an abstracted set of cybersecurity outcomes, requirements and suggested cybersecurity controls. The report focuses on uncrewed commercial space vehicles that will not dock with human-occupied spacecraft.

## 2. Normative references

- NIST IR 8270, *Introduction to Cybersecurity for Commercial Satellite Operations*, final, July 2023. https://csrc.nist.gov/pubs/ir/8270/final
- NIST Cybersecurity Framework 1.1, *Framework for Improving Critical Infrastructure Cybersecurity*, Version 1.1, DOI 10.6028/NIST.CSWP.04162018. https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.04162018.pdf
- NIST SP 800-53 Rev. 4, *Security and Privacy Controls for Information Systems and Organizations*. Cited by IR 8270 as an informative reference.
- NIST SP 800-53 Rev. 5, *Security and Privacy Controls for Information Systems and Organizations*. https://csrc.nist.gov/pubs/sp/800/53/r5/final
- NIST SP 800-218, *Secure Software Development Framework (SSDF) Version 1.1*. https://csrc.nist.gov/pubs/sp/800/218/final

## 3. Terms and definitions

- **Space segment**: the part of a space architecture that includes the space vehicles themselves.
- **Current Profile**: the description of the organisation's existing cybersecurity state, used as the baseline in the profile method.
- **Target Profile**: the description of the desired cybersecurity state, expressed as selected CSF subcategories and informative references.
- **Informing reference**: a mapping from a CSF subcategory to a control or other reference that supports it; IR 8270 presents both SP 800-53 Rev. 4 and Rev. 5 mappings.
- **Notional risk assessment**: the worked risk assessment used in the report's case study to illustrate the method.

## 4. Source status

IR 8270 is a final NIST Interagency Report dated July 2023, with DOI 10.6028/NIST.IR.8270 (https://doi.org/10.6028/NIST.IR.8270). The report states it was approved by the NIST Editorial Review Board on 2023-06-09, and the publication history records 07/25/2023 as the release date. It was read on 2026-12-01 from https://nvlpubs.nist.gov/nistpubs/ir/2023/NIST.IR.8270.pdf. The report cites the CSF version 1.1 and its figures and subcategory identifiers follow CSF 1.1.

## 5. Purpose and scope of the report

The report states that its intent is to introduce the CSF to commercial space businesses, including describing a specific method for applying the CSF to a small portion of commercial satellite operations, creating an example CSF set of desired security outcomes based on missions and anticipated threats, and describing an abstracted set of cybersecurity outcomes, requirements and suggested cybersecurity controls. NIST asks the community to use the document as an informative reference and states that the example requirements could be used to create an initial baseline, while recommending that organisations create customised outcomes, requirements and controls with NIST references and applicable standards-setter organisation materials to address their own threat models.

## 6. Satellite operations architecture and life cycle

Chapter 2 describes a conceptual high-level architecture of space operations, splitting it into space architecture segments, and describes the key communications links used in space systems. It then covers the spacecraft vehicle life cycle phases, with sections on the operational phase and on the other phases. The report describes commercial satellite operations as occurring in an inherently risky environment in which physical risks are generally quantifiable and have the most likely potential to adversely impact the businesses that operate them, usually in low-earth orbit.

## 7. The six-step profile method

Chapter 4 sets out the method for creating a cybersecurity program for space operations, using the CSF to develop a profile, and applies it in a case study. The steps are:

1. Scope the notional use case.
2. Identify relevant regulatory requirements, critical business functions and high-level cybersecurity risk issues.
3. Establish the current cybersecurity program and describe it as the Current Profile.
4. Prioritise and validate the needed cybersecurity outcomes.
5. Create a Target Profile expressing the desired satellite vehicle cybersecurity state.
6. Compare the desired state with the current state, determine a new baseline, and form the action plan from the Target Profile rows that are not adequately addressed in the Current Profile.

The report's tables carry this structure: Table 1 maps cybersecurity potential threats to business impacts, Table 2 is the Current Profile, Table 3 is the notional risk assessment example, Table 4 records the selection of subcategories against the cybersecurity potential threats, and Table 5 is the Target Profile.

## 8. Example outcomes and requirements

The report gives example requirements grouped under the CSF functions, each with an informative reference to SP 800-53 Rev. 4 and Rev. 5. The examples include, under Protect: only allowing authorised devices to communicate with the satellite and to access sensitive data within it, making the satellite's communications resilient to adverse conditions, building protections against distributed denial of service, protecting the vehicle if communications are compromised, and enhancing the ability of the vehicle to ingest and share threat data. Under Detect: logging security-related events and reviewing the logs continuously. Under Respond: investigating suspicious events, preventing an incident from continuing or expanding, for example by failing safe. Under Recover: restoring data and software. Under Identify: joining an information sharing and analysis centre and defining a protocol for consulting the relevant authorities. The report states that this example set could be used to create an initial baseline.

## 9. Governance workflow and controls

1. Scope the mission and the vehicle in use, and record the intended operational phase.
2. Identify the regulatory requirements that apply to the mission and the business functions the vehicle supports.
3. Build the Current Profile from the CSF subcategories that the existing program already addresses.
4. Perform the notional risk assessment and map the cybersecurity potential threats to the business impacts.
5. Select the subcategories for the Target Profile and validate them with the mission stakeholders.
6. Produce the action plan from the difference between the Target Profile and the Current Profile, with each item owned and scheduled.
7. Record the customised outcomes, requirements and controls, and the sources used, so that the profile can be re-derived when the mission or the threat picture changes.

## 10. Validation and evidence

- The scope record for the mission and the vehicle, with the life cycle phase identified.
- The Current Profile, with the subcategories and the evidence that each is addressed.
- The risk assessment and the mapping of cybersecurity potential threats to business impacts.
- The Target Profile, with the selected subcategories and their informative references to SP 800-53 Rev. 4 and Rev. 5.
- The action plan derived from the gap between the two profiles, with owners and dates.
- The record that the customised outcomes were built with NIST references and applicable standards-setter organisation materials, rather than adopted verbatim from the report's example.

## 11. Failure correction

Recurring defects are a profile that restates the report's example requirements as though they were the organisation's own, a Current Profile that is asserted without evidence, a Target Profile that lists subcategories without the mission and threat reasoning behind them, and an action plan that carries no owner. Corrective actions are to rebuild the outcomes from the organisation's own threat model, to evidence every Current Profile entry, to record the prioritisation reasoning next to each selected subcategory, and to attach an owner and a date to each action plan item.

## 12. Limitations

The report is an introductory and informational document. It does not make the CSF mandatory for commercial space operators, does not certify a system, and its examples are stated to be for illustration. Its CSF 1.1 subcategory identifiers predate CSF 2.0, so a programme adopting the method today must map the examples onto the current framework version it has decided to use.

This card is reviewed every 180 days. The next scheduled review is 2027-05-30.
