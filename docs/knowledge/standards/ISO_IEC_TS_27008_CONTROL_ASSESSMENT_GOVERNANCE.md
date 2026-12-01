# ISO/IEC TS 27008 Information Security Control Assessment Governance

## 1. Scope

This card governs the use of ISO/IEC TS 27008 by organisations and auditors that review and assess information security controls, including the technical assessment of information system controls, against an organisation's own established information security requirements. The document offers guidance on how to review and assess information security controls managed through an ISMS specified by ISO/IEC 27001. It is applicable to all types and sizes of organizations, including public and private companies, government entities and not-for-profit organizations conducting information security reviews and technical compliance checks.

It is a Technical Specification, not a full International Standard, and it is guidance rather than a requirement. Its Introduction points readers to ISO/IEC 27007 for guidelines on ISMS auditing and to ISO/IEC 27006 for requirements for bodies providing audit and certification of ISMS.

## 2. Normative references

The document names two normative references:

- ISO/IEC 27000, Information technology — Security techniques — Information security management systems — Overview and vocabulary, which also supplies the terms and definitions used in clause 3.
- ISO/IEC 27017:2015, Information technology — Security techniques — Code of practice for information security controls based on ISO/IEC 27002 for cloud services.

## 3. Terms and definitions

- **Information security control assessment**: the review and assessment of the implementation and operation of controls, including technical assessment, against criteria the organisation has established.
- **Review method**: one of the four methods the document defines for reviewing controls, being process analysis, examination, testing and validation techniques, and sampling techniques.
- **Process analysis**: deducing the effectiveness and suitability of a control by analysing the associated processes or activities, used when direct examination and testing cannot establish that a control is effective.
- **Blind, double blind, grey box, double grey box, tandem and reversal testing**: the named testing approaches set out in Clause 7.4, each defined by what the reviewer knows before the test and what the review object knows.
- **Control checklist**: the working paper that lays out the planned areas of assessment work and records the results of pre-work and fieldwork.
- **Depth of investigation**: the low-depth, medium-depth and in-depth combinations of the review methods.

## 4. Source status

- ISO catalogue page for the current edition, read 2026-12-01: `https://www.iso.org/standard/67397.html`. It gives edition 1, 2019-01, Published, 91 pages, status "International Standard to be revised" at stage 90.92, and that ISO/IEC CD TS 27008.3 will replace it. It also records that this edition cancels and replaces ISO/IEC TR 27008:2011.
- IEC webstore entry, read 2026-12-01: `https://webstore.iec.ch/en/publication/64565`. It gives publication type Technical Specification, publication date 2019-01-14, edition 1.0, ICS 35.030.
- Published preview of the standard text, read 2026-12-01: `https://cdn.standards.iteh.ai/samples/67397/0cb035e6dfdf41ad9788e70469b80ae5/ISO-IEC-TS-27008-2019.pdf`. It gives the reference number ISO/IEC TS 27008:2019(E), first edition, 2019-01.
- ISO catalogue page for the replacement committee draft, read 2026-12-01: `https://www.iso.org/standard/84242.html`. It gives ISO/IEC CD TS 27008.3, edition 2, under development, to replace ISO/IEC TS 27008:2019.
- ISO catalogue page for the withdrawn predecessor, read 2026-12-01: `https://www.iso.org/standard/45244.html`. It gives ISO/IEC TR 27008:2011, withdrawn, "Guidelines for auditors on information security controls".

## 5. Structure of the document

Clause 1 is the scope and clause 2 the normative references. Clause 4 states the structure: clause 5 provides background information, clause 6 an overview of information security control assessments, clause 7 the review methods, and clause 8 the control assessment process. Annex A supports initial information gathering, annex B supports technical assessment as a practice guide, and annex C supports technical assessment for cloud services.

Clause 6 covers the assessment process, with 6.1.1 general, 6.1.2 preliminary information, 6.1.3 assessment checklists, 6.1.4 review fieldwork and 6.1.5 the analysis process, and with 6.2 covering resourcing and competence. Clause 7 sets out the four review methods. Clause 8 covers the control assessment process, with 8.1 preparations, 8.2 planning the assessment, 8.3 conducting reviews and 8.4 analysis and reporting results.

## 6. Review methods and depth

Clause 7.1 names the four review methods: process analysis, examination, testing and validation techniques, and sampling techniques. It states that review methods may be combined as appropriate depending on the nature of the review and the level of assurance required, and gives three depth levels: low-depth assessment is process analysis alone; medium-depth adds examination or tests on a representative sample; in-depth adds examination and tests on extended or exhaustive samples.

The same clause states that test and validate is mandatory for a named list of ISO/IEC 27002:2013 controls when they are marked partially operational or fully operational. That list is: 9.1 business requirements of access control, 9.2 user access management, 9.3 user responsibilities, 9.4 system and application access control, 10.1.1 policy on the use of cryptographic controls, 12.4.2 protection of log information, 13.1 network security management, 14.1.2 securing application services on public networks and 14.1.3 protecting application services transactions.

Clause 6.2 requires the reviewer to have an appreciation of information systems risks and security architectures, knowledge of good information security practices including the controls promoted by ISO/IEC 27002, the ability to examine complex technical information, broad and deep knowledge of security testing tools, operating systems, system administration, communication protocols and application security, the ability to examine physical security requirements and to understand social engineering security requirements. It recommends familiarity with the audit professionalism fundamentals of ISO 19011, and recommends that a person leading an assessment have at least three years of verified experience conducting technical information security assessments.

## 7. Governance workflow

1. Prepare the assessment: gather preliminary information, review the planned scope, and liaise with the managers and contacts in the parts of the organisation under review.
2. Build the assessment checklist that lays out the planned areas of work, and record the evidence and findings against it.
3. Plan the assessment: scope it, define the review procedures, take account of object-related considerations and previous findings, assign the work, and cover external systems and information assets.
4. Select the review methods and the depth of investigation that the assurance level requires, and record that choice.
5. Conduct the reviews, applying the mandatory test and validate for the controls listed in Clause 7.1 where they are partially or fully operational.
6. Analyse and report the results, quality-review the report, and discuss the findings with the management of the parts of the organisation reviewed.
7. Confirm that the evidence supports a factual basis for every finding, that the findings are relevant to the scope, and that the evidence is recent and valid for the systems and controls in scope.

## 8. Validation and evidence

- The assessment plan and the scoping decision, with the review procedures and the depth chosen.
- The completed assessment checklist, the collected review evidence and the recorded findings.
- The competence record of the reviewers and the lead reviewer, with the external subject-matter experts engaged where internal skills were not available.
- The report, its quality review, and the record of discussion with management.
- The confirmation that the evidence is sufficient for each finding, that non-essential matters are excluded, and that the evidence is recent.

## 9. Failure correction

Recurring defects are an assessment that records pass results with no evidence, findings that fall outside the agreed scope, evidence that has gone stale relative to the systems in scope, a testing approach chosen without regard to what the reviewer and the review object each know, and a review that treated examination of controls as sufficient without the process analysis that shows a control is administered, monitored and managed. Corrective actions are to attach evidence to every finding, to restate the scope and exclude what it does not cover, to date the evidence and re-collect it where it has aged, to select the testing approach deliberately, and to add the process analysis where the direct test cannot establish effectiveness.

This card is reviewed every 180 days. The next scheduled review is 2027-05-30.
