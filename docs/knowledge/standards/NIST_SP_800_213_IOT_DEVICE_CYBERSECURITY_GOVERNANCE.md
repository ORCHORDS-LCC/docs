# NIST SP 800-213 IoT Device Cybersecurity Requirements for the Federal Government Governance

## 1. Scope

This card governs the use of NIST SP 800-213, *IoT Device Cybersecurity Guidance for the Federal Government: Establishing IoT Device Cybersecurity Requirements*, and its companion catalog SP 800-213A, by organisations that acquire, integrate or operate Internet of Things devices. The publication gives background and recommendations for how an organisation determines the cybersecurity requirements an IoT device must support when it is incorporated into an information system, and how it manages the gaps when a device does not meet them. It focuses on the information security components of the device and its supporting context; the overall system implementation and development is outside its scope.

## 2. Normative references

- NIST SP 800-213, *IoT Device Cybersecurity Guidance for the Federal Government: Establishing IoT Device Cybersecurity Requirements*, final, November 2021. https://csrc.nist.gov/pubs/sp/800/213/final
- NIST SP 800-213A, *IoT Device Cybersecurity Guidance for the Federal Government: IoT Device Cybersecurity Requirement Catalog*, final, November 2021. https://csrc.nist.gov/pubs/sp/800/213/a/final
- NIST SP 800-30 Rev. 1, *Guide for Conducting Risk Assessments*. https://csrc.nist.gov/pubs/sp/800/30/r1/final
- NIST SP 800-53 Rev. 5, *Security and Privacy Controls for Information Systems and Organizations*. https://csrc.nist.gov/pubs/sp/800/53/r5/final
- NIST SP 800-53B, *Security and Privacy Control Baselines for Information Systems and Organizations*. https://csrc.nist.gov/pubs/sp/800/53/b/final
- NIST SP 800-218, *Secure Software Development Framework (SSDF) Version 1.1*. https://csrc.nist.gov/pubs/sp/800/218/final

## 3. Terms and definitions

- **Device cybersecurity capability**: a feature or function an IoT device provides through its own technical means, that is through device hardware and software.
- **Non-technical supporting capability**: an action performed by the manufacturer or another supporting entity in support of the cybersecurity of an IoT device, for example documentation or vulnerability disclosure.
- **Key device cybersecurity requirement**: a requirement that cannot be missing from an IoT device without precluding its use; a determination of this kind may exclude a device outright.
- **Federal profile**: the subset of the SP 800-213A catalog identified for federal use, focused on device cybersecurity requirements that support the low-impact baseline set of SP 800-53 Rev. 5 controls.
- **Current Profile / Target Profile**: the terms used in SP 800-213A for the baseline and the desired state.

## 4. Source status

SP 800-213 is final, dated November 2021, and carries DOI 10.6028/NIST.SP.800-213; the document states it is 47 pages. SP 800-213A carries DOI 10.6028/NIST.SP.800-213A and is stated as 94 pages. Both were read on 2026-12-01 from https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-213.pdf and https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-213A.pdf. The publication states that it may be used by nongovernmental organisations on a voluntary basis.

## 5. Structure of the guidance

SP 800-213 has four substantive chapters. Chapter 2 gives background on systems and elements, on how IoT devices support security, and on how they may create security challenges. Chapter 3 covers identifying device cybersecurity requirements, with sections on IoT device cybersecurity considerations, on assessing risk and determining required security controls, and on identifying device cybersecurity requirements. Chapter 4 covers risk management options, with sections on the potential challenges in meeting device cybersecurity requirements and on managing gaps.

SP 800-213A holds two catalogs. The device cybersecurity capability catalog identifies seven capabilities: Device Identification (DI), Device Configuration (DC), Data Protection (DP), Logical Access to Interfaces (LA), Software Update (SU), Cybersecurity State Awareness (CS) and Device Security (DS). The non-technical supporting capability catalog identifies four: Documentation (DO), Information and Query Reception (IQ), Information Dissemination (ID) and Education and Awareness (EA). Each capability carries sub-capabilities, each sub-capability carries requirements that may be necessary, and each names the related SP 800-53 Rev. 5 controls it supports.

## 6. The federal profile

The federal profile is defined in SP 800-213A as the subset of the catalog identified for federal use. The publication states that, because the federal profile targets minimal securability for all federal government use cases, it focuses on the device cybersecurity requirements that support the low-impact baseline set of SP 800-53 Rev. 5 controls, which is a subset of the requirements in Sections 2 and 3 of SP 800-213A. Table 1 of SP 800-213A lists the device cybersecurity capabilities from the catalog identified for the federal profile together with the SP 800-53 Rev. 5 controls they support; Table 2 does the same for the non-technical supporting capabilities.

The publication is explicit that the federal profile is a starting point, not a perfect fit, and that the low-impact baseline may not be appropriate where the device is integrated into a moderate- or high-impact system.

## 7. Governance workflow and controls

1. Characterise the intended use: the benefit of the device, the data it collects, where data is stored and transmitted, the geographic areas involved, and the third parties the data is shared with.
2. Assess the risk the device introduces. SP 800-213 states that incorporating an IoT device can alter the information system's risk assessment, and that the organisation assesses risk using the organisation-defined approach based on SP 800-30, supplemented by the IoT-specific model in Section 3.2.
3. Identify the applicable device cybersecurity requirements. Use the mapping in Section 3.3.1 to determine which capabilities from SP 800-213A apply, and supplement with other resources where the catalog does not cover a need. The publication states that organisations shall identify all applicable IoT device cybersecurity requirements, including key device cybersecurity requirements, ensuring that information system security controls are supported.
4. Determine which requirements are key, that is, which cannot be missing without precluding use of the device.
5. Where the device or its manufacturer does not provide a required capability, follow the established risk management strategy to plan for the incorporation of the device into the system.
6. Evaluate the manufacturer's practices: secure development and supply chain practices, the robustness and maturity of vulnerability disclosure and remediation, and the expected delivery of software updates.
7. Record the decision, the compensating controls and the accepted residual risk.

## 8. Validation and evidence

- The device use-case record, with the data flows, storage locations, geographic areas and third parties named.
- The risk assessment for the system as modified by the device, with the SP 800-30 inputs and the IoT-specific factors applied.
- The list of applicable device cybersecurity requirements from SP 800-213A, with the sub-capabilities and requirements selected and the ones excluded with a stated reason.
- The determination of which requirements are key device cybersecurity requirements.
- The manufacturer's security posture evidence: secure development practice, vulnerability disclosure programme history, and the software update delivery commitment.
- The risk management decision for each gap, with the compensating controls and the recorded acceptance.

## 9. Failure correction

Recurring defects are an IoT device integrated into a system without the risk assessment being redone, a device accepted because most of its capabilities are present while a requirement identified as key is missing, a federal profile applied unchanged to a moderate- or high-impact system, and a gap closed with a note that no action is required. Corrective actions are to rerun the risk assessment for the modified system, restate which requirements are key and treat a missing one as blocking, re-tailor the profile to the actual impact level, and record a compensating control and a named acceptance for every remaining gap.

## 10. Relationship to related publications

SP 800-30 supplies the risk assessment method that SP 800-213 supplements for IoT, and SP 800-53 Rev. 5 supplies the control baseline that the device requirements are mapped to. SP 800-218 (SSDF) is the reference for secure development and SP 800-161 for supply chain practice, both cited by SP 800-213 as supporting manufacturer assessment.

This card is reviewed every 180 days. The next scheduled review is 2027-05-30.
