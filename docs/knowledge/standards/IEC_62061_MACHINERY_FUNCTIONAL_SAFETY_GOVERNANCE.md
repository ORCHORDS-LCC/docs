# IEC 62061 Machinery Functional Safety Governance

## 1. Scope

This card governs the use of IEC 62061, "Safety of machinery - Functional safety of safety-related control systems", by organisations that design, integrate or assess the safety-related control systems (SCS) of machines. The standard specifies requirements and makes recommendations for the design, integration and validation of safety-related control systems for machines. It is applicable to control systems used, either singly or in combination, to carry out safety functions on machines that are not portable by hand while working, including a group of machines working together in a coordinated manner. It is a machinery sector specific standard within the framework of IEC 61508 (all parts). This card does not cover the performance level method of ISO 13849-1, which rates the same machinery safety functions on a performance level scale.

## 2. Normative references

- IEC 61508, all parts, the functional safety framework within which IEC 62061 sits as a machinery sector standard.
- IEC 60204-1, the machinery electrical equipment standard, which covers the electrical hazards of the control equipment that IEC 62061 excludes.
- IEC TR 63074, the machinery security report, which covers the security aspects that IEC 62061 excludes.
- IEC 61511, the process industry functional safety series, which carries the additional information where machines are part of a process activity.
- IEC 62061:2021, edition 2.0, published 2021-03-22: https://webstore.iec.ch/en/publication/59927
- IEC 62061:2021/AMD1:2024, Amendment 1, published 2024-03-28: https://webstore.iec.ch/en/publication/71331
- IEC 62061:2021+AMD1:2024 CSV, consolidated edition 2.1, published 2024-03-28: https://webstore.iec.ch/en/publication/93654
- IEC 62061:2021/AMD2:2026, Amendment 2, published 2026-03-20: https://webstore.iec.ch/en/publication/92835
- IEC 62061:2021+AMD1:2024+AMD2:2026 CSV, consolidated edition 2.2, published 2026-03-20: https://webstore.iec.ch/en/publication/112847
- Public preview of IEC 62061:2021 (publisher preview, IEC text): https://preview.sist.si/sist-preview/100331/f60ea607ab4e48268e2b8fbddc83e9e8/IEC-62061-2021.pdf

## 3. Terms and definitions

- **SCS**: Safety-related control system, the control system of a machine that carries out safety functions.
- **Safety function**: The function the SCS performs to reduce the risk of hazardous situations.
- **SIL**: Safety integrity level, the level by which IEC 62061 rates a safety function.
- **PFH**: The average frequency of dangerous failure per hour of the safety function, the measure that carries the SIL claim.
- **Subsystem**: A part of the SCS to which a pre-designed architecture and its failure rate are assigned.
- **Basic subsystem architecture**: The architecture pattern of a subsystem, for example single channel without a diagnostic or dual channel with a diagnostic.
- **Architectural constraint**: The maximum SIL that can be claimed for an SCS using a given subsystem, given in Table 6 of the standard.
- **Cl**: The class of probability of harm, computed in the risk method of Annex A from the risk parameters.
- **Se, Fr, Pr, Av**: The risk parameters of Annex A, the severity classification, the frequency and duration of exposure classification, the probability of occurrence of a hazardous event classification, and the probability of avoiding or limiting harm classification.

## 4. Source status

IEC 62061:2021 is an International Standard, edition 2.0, published 22 March 2021, classified under ICS 13.110, 25.040.99 and 29.020. It cancels and replaces the first edition of 2005 together with Amendment 1:2012 and Amendment 2:2015, and it constitutes a technical revision. Amendment 1 was published on 28 March 2024 and Amendment 2 on 20 March 2026, so the current published consolidated version is edition 2.2 of 20 March 2026. The amendment 1 preview records the technical changes of that amendment: the structure was changed and the contents updated to reflect the design process of the safety function; the standard was extended to non-electrical technologies; the definitions were updated to align with IEC 61508-4; a functional safety plan was introduced and configuration management updated in Clause 4; the requirements on parametrization were expanded in Clause 6; a reference to requirements on security was added in Subclause 6.8; and requirements on periodic testing were added in Subclause 6.9. The scope, the clause list and the table list in this card were read from the public publisher preview of IEC 62061:2021 on 1 December 2026. The numeric probability ranges of Table 3 were not read from a primary source in this pass and are therefore not quoted here.

## 5. Scope limits stated by the standard

The main body of the sector standard specifies general requirements for the design and the verification of a safety-related control system intended to be used in high demand or continuous mode of operation. The document is concerned only with the functional safety requirements intended to reduce the risk of hazardous situations, and it is restricted to risks arising directly from the hazards of the machine itself or of a group of machines working together in a coordinated manner. The design of complex programmable electronic subsystems or subsystem elements is outside the scope, and belongs to IEC 61508 or standards linked to it; elements such as systems on chip or microcontroller boards are treated as complex programmable electronic subsystems. The document does not cover the electrical hazards arising from the electrical control equipment itself, which are covered by IEC 60204-1, other safety requirements necessary at machine level such as safeguarding, or specific measures for the security aspects, which are covered by IEC TR 63074.

## 6. The safety integrity method

1. The safety requirements specification of the SCS is written first, and the safety functions are allocated to sub-functions.
2. The SCS is decomposed into subsystems, and each subsystem is either taken as a pre-designed subsystem or built to one of the basic subsystem architectures, with the applicable architectural constraint from Table 6.
3. The safety integrity of the SCS is determined: the PFH of each subsystem is established and allocated, and the SIL and the limits of the PFH values are read from Table 3, while Table 4 gives the required SIL and the PFH of a pre-designed subsystem.
4. The subsystem architecture design and the basic subsystem architectures of Clause 7 are applied, and the PFH of the subsystems of Clause 7.6 is calculated with the methods of 7.6.2.
5. The required SIL is derived from the risk parameters in informative Annex A: Tables A.1 to A.4 classify severity, frequency and duration of exposure, probability and probability of avoiding or limiting harm; Table A.5 gives the parameters used to determine the class of probability of harm; and Table A.6 is the matrix assignment for determining the required SIL or the required performance level for a safety function.
6. The systematic integrity of the application software is handled by the levels of application software of Table 8, and the documentation of the SCS is produced against Table 9.
7. Simplified approaches to evaluate the PFH value of a subsystem are available in informative Annex H, including the table allocation approach and the simplified formulas for the basic subsystem architectures.

## 7. Governance workflow and controls

1. Record the machine risk assessment that produced the safety functions and their required SIL.
2. Write the safety requirements specification of the SCS and the functional safety plan, and keep the configuration under configuration management.
3. Decompose the SCS into subsystems and record the architecture and the architectural constraint of each.
4. Compute the PFH of each subsystem and allocate it, then determine the SIL of the SCS against the limits of Table 3.
5. Apply the parametrization requirements of Clause 6 and the software requirements, and apply the periodic testing requirements introduced in Subclause 6.9.
6. Verify the SCS: the verification by test records of Table B.3 and the systematic integrity overview of Table B.2 form part of the evidence.
7. Record the documentation of the SCS against Table 9, and keep the security requirements referenced in Subclause 6.8 traced to the machinery security report rather than duplicated inside the functional safety case.

## 8. Validation and evidence

- The machine risk assessment and the Annex A risk parameters that produced the required SIL.
- The safety requirements specification and the functional safety plan, with the configuration management records.
- The subsystem decomposition, the architecture of each subsystem and the architectural constraint applied to it.
- The PFH calculation per subsystem and the allocation of the PFH values, with the resulting SIL of the SCS.
- The software records of Clause 7 and the levels of application software claimed.
- The verification by test records and the systematic integrity overview.
- The documentation of the SCS against Table 9.

## 9. Failure correction

Recurring defects are a SIL claimed without the risk parameters of Annex A that produced it, a subsystem used without its architectural constraint, a PFH allocation that sums to more than the SIL limit of Table 3, software at an application software level that the architecture does not support, verification by test that was not performed, and a security requirement written into the functional safety case instead of being traced to the machinery security report. Corrective actions are to restate the required SIL from the recorded risk parameters, re-check every subsystem against its architectural constraint, redo the PFH allocation, and re-run the verification and documentation steps for the parts that changed.

This card is reviewed every 180 days. The next scheduled review is 2027-05-31.
