# IEC 81001-5-1 Health Software Security Life Cycle Governance

## 1. Scope

This card governs the use of IEC 81001-5-1, "Health software and health IT systems safety, effectiveness and security - Part 5-1: Security - Activities in the product life cycle", by organisations that develop or maintain health software, including software incorporated into a medical device. The standard defines the life cycle requirements for development and maintenance of health software needed to support conformance to IEC 62443-4-1, taking the specific needs for health software into account. Its set of processes, activities and tasks establishes a common framework for secure health software life cycle processes, and its stated purpose is to increase the cybersecurity of health software by establishing activities and tasks in the life cycle processes and also by increasing the security of the software life cycle processes themselves. The standard states that it is important to maintain an appropriate balance of the key properties safety, effectiveness and security as discussed in ISO 81001-1, and that it excludes specification of accompanying documentation contents. This card does not cover the generic industrial security programme of IEC 62443, which the standard is mapped to rather than replaced.

## 2. Normative references

- IEC 81001-5-1:2021, edition 1.0, published 2021-12-16: https://webstore.iec.ch/en/publication/63293
- IEC 81001-5-1:2021/ISH1:2025, Interpretation Sheet 1, published 2025-12-04: https://webstore.iec.ch/en/publication/108664
- IEC 81001-5-1:2021, publisher preview carrying the full table of contents and foreword (IEC text): https://webstore.ansi.org/preview-pages/ISO/preview_IEC+81001-5-1-2021.pdf
- IEC 62443-4-1:2018, the secure product development life cycle standard that Part 5-1 supports and maps to.
- ISO 81001-1, the general standard on the balance of safety, effectiveness and security for health software and health IT systems.
- FDA recognition record for IEC 81001-5-1: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfStandards/detail.cfm?standard__identification_no=43889
- FDA guidance, "Cybersecurity in Medical Devices: Quality Management System Considerations and Content of Premarket Submissions", issued February 2026: https://www.fda.gov/media/119933/download

## 3. Terms and definitions

- **Health software**: the software and software systems the standard governs, including software incorporated into a medical device.
- **Security risk management**: the process of identifying vulnerabilities and threats, estimating and evaluating security risk, controlling security risks and monitoring the effectiveness of risk controls.
- **Supported software**: software still receiving security updates; the standard distinguishes it from maintained and required software in its risk-transfer concepts.
- **Transitional health software**: software covered by the normative transitional provisions of the standard, with its own development assessment, gap closure and post-release activity requirements.
- **Defence in depth**: layered architecture and design so that a control failure does not expose the whole product.
- **Threat modelling**: covered in the informative annex that names the available methods, including attack-defence trees, CAPEC, OWASP, SANS, CWSS, DREAD, OCTAVE, STRIDE, Trike and VAST.

## 4. Source status

IEC 81001-5-1:2021 is an International Standard, edition 1.0, published 16 December 2021, classified under ICS 11.040.01 and 35.240.80, with 114 pages and a stability date of 2028. It was prepared by a joint working group of IEC subcommittee 62A and ISO technical committee 215, Health informatics, and is published as a double logo standard. The publication page records a corrected version dated December 2025 whose copy incorporates the contents of Interpretation Sheet 1, and that Interpretation Sheet 1 was published on 4 December 2025. Edition 2.0 is at stage code ACD, approved for committee draft, with a forecast publication date of 25 August 2028. The clause and annex structure in this card was read from the public publisher preview of IEC 81001-5-1:2021 on 1 December 2026; the normative requirements themselves are behind the publisher paywall and are therefore not quoted here. The publication page and the Interpretation Sheet were also read on 1 December 2026.

## 5. Clause structure

The standard carries an introduction with a structure subsection, a field of application subsection and a conformance subsection, then these clauses:

1. Clause 1 Scope, 2 Normative references, 3 Terms and definitions.
2. Clause 4 General requirements, with 4.1 Quality management (quality management system, identification of responsibilities, identification of applicability, security expertise, software items from third-party suppliers, continuous improvement, disclosing security-related issues, periodic review of security defect management, accompanying documentation review), 4.2 Security risk management and 4.3 software item classification relating to risk transfer.
3. Clause 5 Software development process, covering development planning, health software requirements analysis, software architectural design, software design, software unit implementation and verification, software integration testing and software system testing, and software release.
4. Clause 6 Software maintenance process, covering the software maintenance plan, problem and modification analysis and modification implementation.
5. Clause 7 Security risk management process, covering the risk management context, identification of vulnerabilities and threats, estimation and evaluation of security risk, controlling security risks and monitoring the effectiveness of risk controls.
6. Clause 8 Software configuration management process and Clause 9 Software problem resolution process.

## 6. Annexes and their status

Annexes A to F are informative, except that Annex F, transitional health software, is normative. Annex A carries the rationale and the relationship to IEC 62443, to IEC 62304 and to risk transfer. Annex B gives guidance on implementation of the security life cycle activities. Annex C gives threat modelling and names the methods available for it. Annex D maps the standard to the practices of IEC 62443-4-1:2018 in both directions. Annex E lists the documents specified in IEC 62443-4-1, including release documentation and the documents for decommissioning health software. Annex F sets out the transitional provisions for software that predates the current edition. Annex G is normative and gives the object identifiers for the conformance concepts of the document.

## 7. Relationship to the quality system and the regulator

The FDA recognition record for IEC 81001-5-1 states that the extent of recognition is the complete standard, and it records the rationale that the standard is relevant to medical devices and is recognized on its scientific and technical merit and or because it supports existing regulatory policies. The same record carries a note that conformance to this standard may not satisfy all the cybersecurity requirements of Section 524B of the FD&C Act, and that manufacturers should consider the guidance listed alongside it. FDA guidance on cybersecurity in medical devices, issued February 2026, names IEC 81001-5-1 among the medical device specific secure product development frameworks available, alongside AAMI/ISA 62443-4-1, and names IEC 81001-5-1 again among the standards that may partially meet the security testing recommendations. Both were read on 1 December 2026.

## 8. Governance workflow and controls

1. Establish the quality management arrangements the standard expects, including security expertise and the treatment of software items from third-party suppliers.
2. Classify each software item by its risk transfer role, and apply the resulting obligations.
3. Plan the software development process, including the development environment security and the secure coding standards.
4. Derive health software security requirements, review them, and record the security risks for required software.
5. Apply defence in depth and secure design practices in the architectural design and the detailed design, and verify the detailed design for security.
6. Implement secure coding standards, review the implementation for security, and run integration testing.
7. Run system testing that covers security requirements testing, threat mitigation testing, vulnerability testing and penetration testing, and manage any conflict of interest between testers and developers.
8. Resolve findings before release, and record release documentation, file integrity, controls for private keys and secure decommissioning guidance.
9. Maintain the product through the maintenance process, with timely delivery of security updates and the integrity of maintained software security updates.
10. Run the security risk management process, and keep the software configuration management process and the software problem resolution process active, including the receipt and review of vulnerability notifications.

## 9. Validation and evidence

- The quality management and security risk management arrangements, including the identification of responsibilities and of security expertise.
- The security requirements and the record of the security risks for required software.
- The architectural and detailed design records, and the detailed design verification for security.
- The implementation review and the coding standard evidence.
- The test records for security requirements testing, threat mitigation testing, vulnerability testing and penetration testing.
- The release documentation, the file integrity evidence and the secure decommissioning guidance.
- The maintenance plan, the security update delivery and integrity records, and the problem resolution records for received vulnerability notifications.
- The configuration management records of Clause 8.

## 10. Failure correction

Recurring defects are a release that ships with unresolved security findings, system testing that omits vulnerability or penetration testing, a security risk assessment that names no vulnerabilities or threats, maintenance that issues updates without recording their integrity, and a risk transfer classification that was never made or never revisited. Corrective actions are to re-run the system testing that was skipped, rebuild the security risk management record from the identified vulnerabilities and threats, restore the update delivery and integrity evidence, and re-run the affected development and maintenance activities for the parts that changed.

This card is reviewed every 180 days. The next scheduled review is 2027-05-31.
