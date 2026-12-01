# ISO 13849-1 Safety-Related Parts of Control Systems Governance

## 1. Scope

This card governs the use of ISO 13849-1, "Safety of machinery - Safety-related parts of control systems - Part 1: General principles for design", by organisations that design, integrate or assess the safety-related parts of control systems (SRP/CS) of machines. The standard specifies a methodology, with related requirements, recommendations and guidance, for the design and integration of SRP/CS that perform safety functions, including the design of software. It applies to SRP/CS for high demand and continuous modes of operation, including their subsystems, regardless of the type of technology and energy, for example electrical, hydraulic, pneumatic and mechanical. It does not specify the safety functions or the required performance levels (PLr) that are to be used in particular applications. This card does not cover the functional safety of machinery under IEC 62061, which rates safety functions by safety integrity level.

## 2. Normative references

- ISO 12100:2010, Safety of machinery - General principles for design - Risk assessment and risk reduction, the base standard whose Clause 6 risk reduction sequence the SRP/CS supports.
- ISO 13849-2:2012, Safety of machinery - Safety-related parts of control systems - Part 2: Validation. The requirements of Clause 10 of ISO 13849-1:2023 supersede the requirements of ISO 13849-2:2012, excluding its informative annexes.
- IEC 61508, all parts, the functional safety framework for the low demand mode of operation that ISO 13849-1 does not cover.
- ISO catalogue entry for ISO 13849-1:2023: https://www.iso.org/standard/73481.html
- Public preview of ISO 13849-1:2023(E), fourth edition 2023-04: https://webstore.ansi.org/preview-pages/ISO/preview_ISO+13849-1-2023.pdf
- Publisher preview of the same document, IEC/ISO text: https://cdn.standards.iteh.ai/samples/73481/53161c0051c842dfa32a139fd0729a4c/ISO-13849-1-2023.pdf

## 3. Terms and definitions

- **SRP/CS**: Safety-related parts of control systems. The parts of machinery control systems assigned to provide safety functions, made of hardware or of a combination of hardware and software, separate from or integral to the machine control system. Only the safety-related part of the control system falls under the scope of the standard.
- **Safety function**: A function performed by the SRP/CS to achieve the required risk reduction.
- **PL**: Performance level. One of five levels, a to e, allocated to the ability of the SRP/CS to perform a safety function under foreseeable conditions, defined in terms of the probability of dangerous failure per hour.
- **PLr**: Required performance level, the performance level required to achieve the required risk reduction for a safety function, determined by risk estimation.
- **Category**: One of five architecture levels, B, 1, 2, 3 and 4, allocated to architectures with specific design criteria such as MTTFD and average diagnostic coverage and with specified behaviour under fault conditions.
- **MTTFD**: Mean time to dangerous failure of a channel. **DCavg**: average diagnostic coverage. **CCF**: common cause failure.
- **PFH**: The frequency of dangerous failure of the safety function, in failures per hour.
- **SRS**: Safety requirements specification.
- **LVL and FVL**: Limited variability language and full variability language, used in the software safety requirements of Clause 7.
- **SRESW and SRASW**: Safety-related embedded software and safety-related application software.

## 4. Source status

ISO 13849-1:2023 is the fourth edition, dated 2023-04, and it cancels and replaces the third edition, ISO 13849-1:2015, which it technically revises. It was prepared by ISO technical committee 199, Safety of machinery, in collaboration with CEN technical committee 114 under the Vienna Agreement. The ISO catalogue records publication on 26 April 2023 and classifies the document under ICS 13.110. The document is a type-B1 standard as defined in ISO 12100:2010. The foreword lists the main changes: the document was reorganised to follow the design and development process for control systems; Clause 4 on risk assessment was added; the specification of safety functions in Clause 5 was updated; the combination of subsystems in Clause 6 was updated; Clause 7 on software safety requirements, Clause 9 on ergonomic aspects of design, Annex L on electromagnetic interference immunity, Annex M on the safety requirements specification, Annex N on fault-avoiding measures for safety related software, and Annex O on safety-related values of components were added; validation was updated and moved to Clause 10; and G.5 on management of functional safety was added. The clause structure and the abstract in this card were read from the public preview of ISO 13849-1:2023(E) on 1 December 2026.

## 5. Structure of the standard

1. Clause 1 Scope, 2 Normative references, 3 Terms, definitions, symbols and abbreviated terms, 4 Overview, with 4.1 on the risk assessment and risk reduction process at the machine, 4.2 on the contribution to risk reduction, 4.3 on the design process of an SRP/CS, 4.4 methodology, 4.5 required information and 4.6 on safety function realisation using subsystems.
2. Clause 5 Specification of safety functions, with 5.1 identification and general description, 5.2 the safety requirements specification including 5.2.3 on minimising motivation to defeat safety functions and 5.2.4 on remote access, 5.3 the determination of the required performance level for each safety function, 5.4 the review of the SRS and 5.5 the decomposition of the SRP/CS into subsystems.
3. Clause 6 Design considerations, with 6.1 the evaluation of the achieved performance level, including 6.1.1 the general overview of performance level, 6.1.2 the correlation between performance level and safety integrity level, 6.1.3 the architecture categories in relation to MTTFD, average diagnostic coverage and common cause failure, 6.1.4 to 6.1.7 on MTTFD, diagnostic coverage, common cause failures and systematic failures, 6.1.8 and 6.1.9 the simplified and alternative procedures, 6.1.10 fault consideration and fault exclusion, 6.1.11 well-tried component, 6.2 the combination of subsystems, and 6.3 software based manual parameterization.
4. Clause 7 Software safety requirements, with 7.2 on limited and full variability language, 7.3 on safety-related embedded software and 7.4 on safety-related application software.
5. Clause 8 verification of the achieved performance level, Clause 9 ergonomic aspects of design, and Clause 10 validation, with 10.1 on validation principles and the validation plan, 10.2 on validation of the SRS, 10.3 on validation by analysis, 10.4 on validation by testing, 10.6 on validation of the safety integrity of the SRP/CS and 10.8 on the validation record.
6. Clause 11 maintainability, Clause 12 technical documentation and Clause 13 information for use.
7. The informative annexes: Annex A guidance for the determination of the required performance level, Annex B the block method, Annexes C and D the evaluation of MTTFD values, Annex E estimates of diagnostic coverage, Annex F the quantification of measures against common cause failures, Annex G systematic failure, Annex H an example of a combination of several subsystems, Annex I examples of the simplified procedure, Annex J an example of SRESW realisation, Annex K the numerical representation of the architecture figure, Annex L electromagnetic interference immunity, Annex M additional information for the SRS, Annex N avoiding systematic failure in software design, and Annex O safety-related values of components.

## 6. The performance level and category model

The ability of the SRP/CS to perform a safety function under foreseeable conditions is allocated one of five performance levels, and the required performance level for a particular safety function is determined by risk estimation. The methodology is based on the categorisation of architectures with specific design criteria, such as MTTFD and average diagnostic coverage, and on specified behaviour under fault conditions, and those architectures are allocated the five categories B, 1, 2, 3 and 4. The performance levels and the categories can be applied to an SRP/CS as a whole, for example a control unit or an electro-sensitive protective device, and to its subsystems, for example a protective device, a power control element or a sensor. Informative Annex A holds a method for risk estimation and can be used for the determination of the PLr of a safety function where that PLr is not specified in the applicable type-C standard; any risk estimation method shows variance because the evaluation criteria are subjective. The standard states that in this document only SIL 1 to SIL 3 are considered, and Clause 6.1.2 gives the correlation between performance level and safety integrity level. The numeric probability ranges of the performance levels are in Table 2 of the standard and were not read from the public preview used for this card, so they are not quoted here.

## 7. Governance workflow and controls

1. Perform the machine risk assessment of ISO 12100 and record the risks that need a safety function.
2. Specify each safety function in the safety requirements specification, including the means of defeating it, remote access and the required performance level derived from risk estimation.
3. Decompose the SRP/CS into subsystems and choose an architecture for each, so that the category and the achieved performance level can be evaluated.
4. Evaluate the achieved performance level from the category, MTTFD, diagnostic coverage and common cause measures, and record the combination of subsystems that produces the overall level.
5. Apply the software safety requirements of Clause 7, choosing the variability language and the procedures that match the software.
6. Validate the safety function: by analysis, by testing, and against the SRS, with the validation record and the validation of the safety integrity of the SRP/CS.
7. Maintain the result: maintainability under Clause 11, the technical documentation of Clause 12 and the information for use of Clause 13, each revisited after every change to the machine or the SRP/CS.

## 8. Validation and evidence

- The machine risk assessment of ISO 12100 and the risk estimation that produced each PLr.
- The safety requirements specification, its review record, and the determination of the required performance level per safety function.
- The subsystem decomposition, the architecture chosen per subsystem, and the evaluation of the achieved performance level with the category, MTTFD, diagnostic coverage and common cause evidence.
- The software safety records under Clause 7 for embedded and application software.
- The validation plan, the analysis and test records, the validation of the SRS and the validation record of Clause 10.
- The technical documentation of Clause 12 and the information for use of Clause 13.

## 9. Failure correction

Recurring defects are a performance level claimed for a control system without the risk estimation that produced the required level, an architecture described without its category and its MTTFD, diagnostic coverage and common cause figures, subsystems combined without the evaluation of the overall performance level, software treated without the variability language and procedures of Clause 7, and validation performed without the validation record. Corrective actions are to restate the required performance level from the recorded risk estimation, re-evaluate each subsystem and the combination, re-run the software and validation steps for what changed, and issue the documentation and information for use again.

This card is reviewed every 180 days. The next scheduled review is 2027-05-31.
