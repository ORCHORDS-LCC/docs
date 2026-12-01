# ISO/IEC 42005:2025 AI System Impact Assessment Governance

## 1. Scope

This card governs the use of ISO/IEC 42005:2025, "Information technology — Artificial intelligence (AI) — AI system impact assessment", by organisations that develop, provide or use AI systems and that need a documented, repeatable way to consider what those systems do to individuals, groups of individuals and societies.

The standard's own Scope clause states that it provides guidance for organisations performing AI system impact assessments for individuals and societies that can be affected by an AI system and its foreseeable applications. It covers how and when to perform such assessments, at what stages of the AI system life cycle, guidance for the documentation of the assessment, and how the assessment process can be integrated into an organisation's AI risk management and AI management system. The document is applicable to any organisation, regardless of size, type and nature.

The standard is guidance, not a requirements standard. It is not certifiable on its own, and it does not replace ISO/IEC 42001.

## 2. Normative references

- ISO/IEC 42005:2025, Information technology — Artificial intelligence (AI) — AI system impact assessment.
- ISO/IEC 22989, Information technology — Artificial intelligence — Artificial intelligence concepts and terminology, cited normatively by ISO/IEC 42005.
- ISO/IEC 23053, Framework for Artificial Intelligence (AI) Systems Using Machine Learning (ML), cited normatively by ISO/IEC 42005.
- ISO/IEC 42001, Artificial intelligence management system, referenced in Annex A.
- ISO/IEC 23894, Artificial intelligence risk management, referenced in Annex B.

## 3. Terms and definitions

ISO/IEC 42005 takes its terms and definitions from ISO/IEC 22989, ISO/IEC 23053 and its own Clause 3. The definitions read in the published preview are:

- **AI system impact assessment**: formal, documented process by which the impacts to individuals, groups of individuals and societies are considered by an organization developing, providing, or using products or services utilizing artificial intelligence.
- **Intended use**: use for which an AI system is designed.
- **Unintended use**: use for which an AI system is not designed.

## 4. Source status

- ISO catalogue entry, read 2026-12-01: `https://www.iso.org/standard/44545.html`. It gives "ISO/IEC 42005:2025", Edition 1, publication 2025-05, status Published at stage 60.60 with publication on 2025-05-28, 39 pages, technical committee ISO/IEC JTC 1/SC 42, ICS 35.020. The ISO site returns HTTP 403 to a plain command-line request because it filters non-browser clients; the page itself resolves and was read through a browser-equivalent fetch.
- IEC webstore entry, read 2026-12-01: `https://webstore.iec.ch/en/publication/107659`. It gives publication type International Standard, publication date 2025-05-28, edition 1.0, ICS 35.020, 39 pages, technical committee ISO/IEC JTC 1/ISO/IEC JTC 1/SC 42.
- Published preview excerpt, read 2026-12-01: `https://www.vde-verlag.de/iec-normen/preview-pdf/info_isoiec42005%7Bed1.0%7Den.pdf`. It carries the foreword, introduction, contents, Clause 1, Clause 2 and the start of Clause 3. The preview is a publisher excerpt for information only; the purchased standard is the authority.

## 5. Clause structure

The published preview lists the following structure, which is the structure an implementation should be built against:

- Clause 1 Scope, Clause 2 Normative references, Clause 3 Terms and definitions, Clause 4 Abbreviated terms.
- Clause 5, Developing and implementing an AI system impact assessment process, with subclauses 5.1 General, 5.2 Documenting the process, 5.3 Integration with other organizational management processes, 5.4 Timing of AI system impact assessment, 5.5 Scope of the AI system impact assessment, 5.6 Allocating responsibilities, 5.7 Establishing thresholds for sensitive uses, restricted uses and impact scales, 5.8 Performing the AI system impact assessment, 5.9 Analysing the results, 5.10 Recording and reporting, 5.11 Approval process, 5.12 Monitoring and review.
- Clause 6, Documenting the AI system impact assessment, with subclauses 6.1 General, 6.2 Scope, 6.3 AI system information (description, functionalities and capabilities, purpose, intended uses, unintended uses), 6.4 Data information and quality, 6.5 Algorithm and model information, 6.6 Deployment environment, 6.7 Relevant interested parties, 6.8 Actual and reasonably foreseeable impacts (benefits and harms, AI system failures and reasonably foreseeable misuse), 6.9 Measures to address harms and benefits.
- Annex A (informative) Guidance for use with ISO/IEC 42001, Annex B (informative) Guidance for use with ISO/IEC 23894, Annex C (informative) Harms and benefits taxonomy, Annex D (informative) Aligning AI system impact assessment with other assessments, Annex E (informative) Example of an AI system impact assessment template. The Bibliography ends on page 38.

## 6. Where the assessment sits

The standard's introduction places ISO/IEC 42005 inside a wider ecosystem: ISO/IEC 38507 for governance, ISO/IEC 23894 for risk management, and ISO/IEC 42001 for conformity assessment through a management system. An organisation performing risk management activities uses the assessment to bring reasonably foreseeable impacts to individuals and societies into its organisational risk assessment; an organisation running a management system records the impacts and their documentation inside that system. The Introduction is explicit that the assessment looks outward at effects on people and society, not at the model's internal behaviour.

Clause 5.3 handles the integration question directly, and Clause 5.4 fixes the timing question: the assessment is performed throughout the AI system life cycle, from design and development through deployment to post-market monitoring, and is updated when the system changes.

## 7. Governance rules

1. Run the assessment as a formal, documented process with a named owner, and record the clause 5.6 responsibility allocation rather than leaving it implicit.
2. Fix the thresholds for sensitive uses, restricted uses and impact scales (Clause 5.7) before the assessment, and apply them consistently across systems, so that two assessments of similar systems are comparable.
3. Cover the full Clause 6 documentation set: the system description and its purpose, the intended and unintended uses, the data and its quality, the algorithms and models, the deployment environment and languages, the interested parties, the actual and reasonably foreseeable impacts, and the measures taken against the harms.
4. Use Annex C as the harms and benefits taxonomy and Annex E as the template baseline, so the assessment output is comparable with other assessments and with the risk record.
5. Integrate the output into the AI management system and the AI risk management record (Clause 5.3, Annexes A and B) instead of keeping it as a separate parallel document.
6. Put the assessment on a review cycle that matches the life cycle stage (Clause 5.12) and repeat it when the intended purpose, the data, or the deployment environment changes.
7. Record the approval step (Clause 5.11) with the approving role and the date, so the assessment has an owner who can be held to it.

## 8. Validation and evidence

- The completed impact assessment record, with the Clause 6 subsections evidenced rather than asserted.
- The threshold table from Clause 5.7, with the date it was set and the date it was last reviewed.
- The responsibility allocation from Clause 5.6, naming roles rather than individuals where the organisation prefers.
- The approval record from Clause 5.11 and the monitoring and review log from Clause 5.12.
- The mapping of the assessment into the AI risk management record and into the AI management system, following Annexes A and B.
- The date the assessment was performed and the life cycle stage it covers, so a stale assessment is visible.

## 9. Failure correction

Recurring defects are an assessment performed once at design time and never revisited, an assessment with no defined thresholds so that its conclusions cannot be compared with another assessment, a documentation set that records only intended uses, an impact section that lists harms without linking them to measures, and an assessment file that never reaches the risk record. Corrective actions are to re-run the assessment at the current life cycle stage, set and publish the thresholds before the next assessment, complete the Clause 6 subsections, pair every identified harm with a measure, and fold the output into the risk and management-system records.

This card is reviewed every 180 days. The next scheduled review is 2027-05-30.
