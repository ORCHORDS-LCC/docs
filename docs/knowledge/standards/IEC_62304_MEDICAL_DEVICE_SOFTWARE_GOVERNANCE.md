# IEC 62304 Medical Device Software Life Cycle Governance

## 1. Scope

This card governs the use of IEC 62304, "Medical device software - Software life cycle processes", by organisations that develop or maintain medical device software. The standard defines the life cycle requirements for medical device software; the set of processes, activities and tasks it describes establishes a common framework for medical device software life cycle processes. It applies to the development and maintenance of medical device software when the software is itself a medical device or when it is embedded in, or integral to, the final medical device. The standard states that it does not cover validation and final release of the medical device, even when the medical device consists entirely of software. It does not prescribe a specific life cycle model, and it does not prescribe the name, format or explicit content of the documentation produced: the users of the standard select the life cycle model and map the processes, activities and tasks onto it. This card does not cover the security life cycle activities of IEC 81001-5-1, which map onto the same processes.

## 2. Normative references

- IEC 62304:2006, edition 1.0, published 2006-05-09: https://webstore.iec.ch/en/publication/6792
- IEC 62304:2006/AMD1:2015, Amendment 1, published 2015-06-26: https://webstore.iec.ch/en/publication/22790
- IEC 62304:2006+AMD1:2015 CSV, consolidated edition 1.1, published 2015-06-26: https://webstore.iec.ch/en/publication/22794
- IEC 62304:2006, publisher preview carrying the table of contents, foreword and introduction (IEC text): https://www.isystem.com/files/content/downloads/info_iec62304%7Bed1.0%7Den_d.pdf
- IEC 62304:2006/AMD1:2015, publisher preview of the amendment text (IEC text): https://cdn.standards.iteh.ai/samples/21252/f7905e39d6514a4da0bb6592596afd44/IEC-62304-2006-AMD1-2015.pdf
- IEC TR 80002-1:2009, guidance on the application of ISO 14971 to medical device software: https://webstore.iec.ch/en/publication/7488
- IEC TR 80002-3:2014, the process reference model of medical device software life cycle processes: https://webstore.iec.ch/en/publication/7489
- ISO 14971, medical devices - application of risk management to medical devices, the sole normative reference of IEC 62304.

## 3. Terms and definitions

- **Process**: a set of activities that transforms inputs into outputs, each further divided into activities and mostly into tasks.
- **Software safety class**: the class A, B or C that the manufacturer assigns to each software system, and which sets the tasks that apply.
- **Software item**: any identifiable part of a computer program, that is source code, object code, control code, control data, or a collection of these items. The top level is the software system and the lowest is the software unit.
- **SOUP**: software of unknown provenance. A medical device software system in itself cannot be claimed to be SOUP.
- **Deliverable**: a required result or output of an activity or task, including documentation.
- **Legacy software**: medical device software legally placed on the market and still marketed, but for which there is insufficient objective evidence that it was developed in compliance with the current version of the standard.
- **Risk management file**: the record set in which the risk management work is held.

## 4. Source status

IEC 62304:2006 is an International Standard, edition 1.0, published 9 May 2006, classified under ICS 11.040.01, with 155 pages and a stability date of 2028. It was prepared by a joint working group of IEC subcommittee 62A and ISO technical committee 210, and it is published as a dual logo standard. Amendment 1 was published on 26 June 2015, so the current published consolidated version is edition 1.1 of that date. The amendment was intended to add requirements to deal with legacy software, where the software design predates the current version, and it clarified the requirements and updated the software safety classification to include a risk-based approach. Edition 2.0 is at stage code ACD, approved for committee draft, with a forecast publication date of 26 October 2028. The clause list, the scope text and the amendment text in this card were read from the public publisher previews on 1 December 2026; the publication page and the amendment page were read the same day.

## 5. Clause structure

1. Clause 1 Scope, with 1.1 Purpose, 1.2 Field of application, 1.3 Relationship to other standards and 1.4 Compliance; Clause 2 Normative references; Clause 3 Terms and definitions.
2. Clause 4 General requirements, with 4.1 Quality management system, 4.2 Risk management and 4.3 Software safety classification.
3. Clause 5 Software development process, with software development planning, software requirements analysis, software architectural design, software detailed design, software unit implementation and verification, software integration and integration testing, software system testing and software release.
4. Clause 6 Software maintenance process, with the software maintenance plan, problem and modification analysis and modification implementation.
5. Clause 7 Software risk management process, with the analysis of software contributing to hazardous situations, risk control measures, verification of risk control measures and risk management of software changes.
6. Clause 8 Software configuration management process, with configuration identification, change control and configuration status accounting.
7. Clause 9 Software problem resolution process, from preparing problem reports through analysing problems for trends and verifying the resolution.
8. Annexes A to D are informative: rationale, guidance on the provisions, relationship to other standards and implementation.

## 6. The software safety classes

Clause 4.3 assigns each software system a class of A, B or C according to the risk of harm to the patient, operator or other people resulting from a hazardous situation to which the software system can contribute in a worst-case scenario. Class A applies when the software system cannot contribute to a hazardous situation, or can contribute to one that does not result in unacceptable risk once risk control measures external to the software system are taken into account. Class B applies when the software system can contribute to a hazardous situation that results in unacceptable risk after the external risk control measures are considered, and the resulting possible harm is non-serious injury. Class C applies when the possible harm is death or serious injury. For a system initially classified as B or C, the manufacturer may implement further risk control measures external to the software system and then assign a new class. When the standard is applied to a group of software items, the processes and tasks required by the highest-classified item in the group apply unless the manufacturer documents a rationale for a lower classification in the risk management file. Amendment 1 also added 4.4, legacy software, with its risk management activities, gap analysis, gap closure activities and the rationale for continued use.

## 7. Governance workflow and controls

1. Place the software development and maintenance work inside a quality management system and a risk management system.
2. Assign a software safety class to each software system under 4.3, and record it in the risk management file.
3. Plan the development, including the reference to system design and development required by 5.1.3 and the common software defect procedure added at 5.1.12.
4. Derive the software requirements, including the risk control measures, and verify them.
5. Perform the architectural design, identifying any segregation necessary for risk control, and verify the architecture.
6. Subdivide the software into software units, detail the design for each unit and for the interfaces, and verify the detailed design.
7. Implement and verify the units, then integrate them and run the integration testing.
8. Run software system testing, evaluate the verification strategies and test procedures, and record the traceability between requirements and tests.
9. Release the software only after all verification activities are complete and evaluated, and document the known residual anomalies and the released versions.
10. Maintain the software under the maintenance process, and route every problem through the problem resolution process and every change through the change control process.
11. Apply the software risk management process, and verify the risk control measures.

## 8. Validation and evidence

- The software safety class decision for each software system, and the rationale for any lower classification of a group.
- The software development plan and its reference to system design and development.
- The software requirements, the risk control measures included in them, and the requirements verification records.
- The architectural design, the segregation identified for risk control, and the architecture verification.
- The software unit subdivision, the detailed design with its interfaces, and the detailed design verification.
- The unit verification records and the integration verification records.
- The software system test records, which Amendment 1 sets out as the test case reference, the result with the list of anomalies, the version of software tested, the hardware and software test configurations, the test tools, the date, and the identity of the person who executed the test and recorded the result.
- The release records, the known residual anomalies, and the archived released version.
- The configuration identification, change control and configuration status accounting records of Clause 8.
- The problem reports and their trend analysis under Clause 9.

## 9. Failure correction

Recurring defects are a software system released without a recorded safety class, a class claimed below what the hazard analysis supports, requirements without the risk control measures included, an architectural design with no segregation recorded for risk control, a release made before the verification activities were complete, a change made without change control, and a problem closed without the trend analysis. Corrective actions are to reassign the class from the hazard analysis and re-apply the tasks the class requires, rebuild the requirement and design records for the affected parts, repeat the system testing that was skipped, and restore the change control and problem resolution records.

This card is reviewed every 180 days. The next scheduled review is 2027-05-31.
