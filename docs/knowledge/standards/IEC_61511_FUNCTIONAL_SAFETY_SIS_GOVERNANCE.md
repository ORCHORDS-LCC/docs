# IEC 61511 Functional Safety of Safety Instrumented Systems Governance

## 1. Scope

This card governs the use of the IEC 61511 series, "Functional safety - Safety instrumented systems for the process industry sector", by organisations that design, operate, modify or audit process plant. The series has three published normative parts: Part 1, "Framework, definitions, system, hardware and application programming requirements"; Part 2, "Guidelines for the application of IEC 61511-1:2016"; and Part 3, "Guidance for the determination of the required safety integrity levels". Part 1 carries the requirements for the specification, design, installation, operation and maintenance of a safety instrumented system (SIS), so that it can be entrusted to achieve or maintain a safe state of the process. IEC 61511-1 states that it has been developed as a process sector implementation of IEC 61508:2010. This card does not cover the security of the same systems, which is governed by the IEC 62443 series.

## 2. Normative references

- IEC 61511-1:2016, Part 1, edition 2.0, published 2016-02-24: https://webstore.iec.ch/en/publication/24241
- IEC 61511-1:2016+AMD1:2017 CSV, consolidated edition 2.1, published 2017-08-16: https://webstore.iec.ch/en/publication/61289
- IEC 61511-2:2016, Part 2, guidelines for the application of Part 1: https://webstore.iec.ch/en/publication/25510
- IEC 61511-3:2016, Part 3, guidance for the determination of the required safety integrity levels: https://webstore.iec.ch/en/publication/25480
- IEC TR 61511-0:2018, overview of the series: https://webstore.iec.ch/en/publication/60766
- IEC TR 61511-4:2020, explanation of the changes from edition 1 to edition 2: https://webstore.iec.ch/en/publication/64497
- Public preview of the consolidated Part 1 (publisher preview, IEC text): https://cdn.standards.iteh.ai/sist-preview/20175/7fb652270626406d9e2e83711b1fe5e4/IEC-61511-1-2016.pdf
- Public preview of Part 3 (publisher preview, IEC text): https://preview.sist.si/sist-preview/20181/69ae5df7b2824458afedb676aba6f837/IEC-61511-3-2016.pdf

## 3. Terms and definitions

- **SIS**: Safety instrumented system. The set of devices needed to carry out each safety instrumented function, from sensor to final element.
- **SIF**: Safety instrumented function. The specific function the SIS is built to perform.
- **SIL**: Safety integrity level. Part 1 defines SIL 1 to SIL 4, where SIL 4 is the highest level of safety integrity and SIL 1 the lowest. Part 1 states that it defines a maximum level of functional safety performance (SIL 4) for a SIF implemented according to the standard, and a minimum level (SIL 1) below which it does not apply.
- **Mode of operation**: Part 1 recognises low demand mode, high demand mode and continuous mode of operation, and Part 3 notes that the methods it illustrates may require additional factors for high demand or continuous mode.
- **H&RA**: Process hazard and risk assessment, from which the safety requirements for the SIS are derived.
- **Protection layer**: An independent means of risk reduction, to which safety functions may be allocated.
- **SRS**: Safety requirements specification, the output of the design phase.
- **Proof test**: A test performed at defined intervals to detect dangerous hidden failures in the SIS.

## 4. Source status

Part 1 is an International Standard, edition 2.0, dated 24 February 2016, prepared by IEC technical committee 65 subcommittee 65A, with 175 pages and a stability date of 2029 (publication page read 1 December 2026). Amendment 1 was published on 16 August 2017 and the consolidated edition 2.1 is the current published version. Part 3 is edition 2.0, dated 21 July 2016, 224 pages, with a stability date of 2027. The clause structure of Part 1 and the scope and method list of Part 3 were read from the public publisher previews of the IEC documents listed above; the numerical SIL bands are given in Part 1 in tables that are not part of the public preview, so this card does not quote them.

## 5. Part 1 clause structure

The consolidated Part 1 carries the requirements in these clauses:

1. Scope, 2. Normative references, 3. Terms, definitions and abbreviations, 4. Conformance to the standard.
2. Clause 5, management of functional safety, with requirements on organisation and resources, risk evaluation and risk management, and safety planning.
3. Clauses 6 and 7, the SIS safety life-cycle and the application program safety life-cycle, with Tables 2 and 3 giving the life-cycle overviews.
4. Clause 8, process H&RA.
5. Clause 9, allocation of safety functions to protection layers, including additional requirements for SIL 4 and requirements for preventing common cause, common mode and dependent failures.
6. Clause 10, the SIS safety requirements specification: objective, general requirements and SIS safety requirements.
7. Clause 11, SIS design and engineering, including system behaviour on detection of a fault, hardware fault tolerance, selection of devices including programmable devices, field devices, interfaces, maintenance and testing design, and quantification of random failure.
8. Clause 12, SIS application program development, covering design, implementation, verification and testing, and methodology and tools.
9. Clauses 13 to 15, factory acceptance test, installation and commissioning, and SIS safety validation.
10. Clauses 16 to 19, operation and maintenance including proof testing and inspection, modification, decommissioning, and information and documentation requirements.

## 6. Part 3 and the determination of the required SIL

Part 3 gives information on the underlying concepts of risk and the relationship of risk to safety integrity, on the determination of tolerable risk, on the methods that enable the SIL of a SIF to be determined, and on the impact of multiple safety systems on risk-reduction calculations. It applies when functional safety is achieved using one or more SIF for the protection of personnel, the general public or the environment, may be applied in non-safety applications such as asset protection, and provides a framework for establishing the SIL without specifying the SIL required for a specific application. The methods are given in the annexes: Annex A holds information common to the methods; Annex B a semi-quantitative method; Annex C a safety matrix method; Annex D a semi-qualitative risk graph method; Annex E a qualitative risk graph method; Annex F an overview of layer of protection analysis; Annex G layer of protection analysis using a risk matrix; Annex H a qualitative approach for risk estimation and SIL assignment; Annex I the basic steps for designing and calibrating a risk graph; Annex J the impact of multiple safety systems; and Annex K the determination of tolerable risk.

## 7. Governance workflow and controls

1. Carry out the process H&RA and record the overall safety requirements it produces.
2. Allocate safety functions to protection layers, and record the independence and common cause reasoning.
3. Write the SIS safety requirements specification, including the SIL and the mode of operation for each SIF.
4. Design the SIS and select devices against the hardware fault tolerance and quantification requirements, with special attention to the additional requirements for SIL 4.
5. Develop the application program under the application program safety life-cycle, with verification and testing of the program.
6. Prove the SIS by factory acceptance test, installation and commissioning, and SIS safety validation.
7. Operate with proof testing and inspection at the defined intervals, and record the proof test and inspection documentation.
8. Control change through the modification, decommissioning and documentation clauses, and re-run the affected steps when the process, the demand rate or the SIL changes.

## 8. Relationship to the security programme

Part 3 of IEC 62443 expects the initial cyber security risk assessment to reference the process hazard analysis and the functional safety assessments of IEC 61511 for potentially hazardous processes. A safety instrumented system therefore carries two independent sets of evidence, a safety case from IEC 61511 and a security case from IEC 62443, and neither substitutes for the other.

## 9. Validation and evidence

- The process hazard and risk assessment, with the tolerable risk and the resulting safety requirements.
- The allocation of safety functions to protection layers, with the independence and common cause arguments.
- The SIS safety requirements specification, with the SIL and mode of operation stated for each SIF.
- The design and engineering records of clause 11, including the hardware fault tolerance and random failure quantification.
- The application program development and verification records of clause 12.
- The factory acceptance test, commissioning and SIS safety validation records.
- The proof test and inspection records, with their intervals and results, and the modification and decommissioning records.

## 10. Failure correction

Recurring defects are a SIL assigned without a documented hazard and risk assessment, safety functions allocated to protection layers that are not independent, a SRS that omits the SIL or the mode of operation of a SIF, a SIL 4 application treated without the additional requirements of clause 9, proof testing performed without a recorded interval or result, and a modification carried out without re-running the affected life-cycle steps. Corrective actions are to rebuild the H&RA and allocation records, restate the SIL and the mode of operation per SIF, repeat the design and validation steps that the change touches, and restore the proof test and inspection regime.

This card is reviewed every 180 days. The next scheduled review is 2027-05-31.
