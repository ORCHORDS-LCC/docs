# pipeda-canada-compliance

**Issue:** Canada PIPEDA and Quebec Law 25 (Bill 64) privacy compliance requirements
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-25 against PIPEDA (S.C. 2000, c. 5), the Breach of Security Safeguards Regulations (SOR/2018-64), the Quebec private-sector Act (CQLR c. P-39.1) as amended by Law 25 (S.Q. 2021, c. 25), and Parliament's records for Bills C-27 and C-36.

Earlier revisions said PIPEDA breach reporting runs on a 72-hour target, that all Law 25 changes were in force in September 2023 (including portability), that the privacy officer must be publicly identified by name, and that Bill C-27 may replace PIPEDA. Corrected positions:

- PIPEDA has no statutory 72-hour deadline. A breach must be reported to the OPC as soon as feasible after the organisation determines that it has occurred when it is reasonable to believe the breach creates a real risk of significant harm (RROSH) (s.10.1(1)–(3), s.10.1(6)); breach records are kept for 24 months after that determination (SOR/2018-64 s.6(1)).
- Law 25 commenced in three stages: 22 September 2022 (person in charge and confidentiality incidents), 22 September 2023 (most governance, PIA, consent, notice, automated-decision and cross-border rules), and 22 September 2024 (data portability under s.27). There is no 72-hour CAI notification deadline: notification is required "promptly" when the incident presents a risk of serious injury (s.3.5).
- The person in charge is the person exercising the highest authority, who may delegate in writing; the title and contact information must be published on the enterprise's website or made available by another appropriate means (s.3.1).
- Bill C-27 died on the Order Paper when Parliament was prorogued on 6 January 2025. Bill C-36, introduced 15 June 2026, would enact the Protecting Privacy and Consumer Data Act and replace Part 1 of PIPEDA, but it was not law as at 25 December 2026.

## Symptom / Context
PIPEDA governs private-sector personal information in the course of commercial activity. Quebec Law 25 (Bill 64) adds GDPR-like requirements including PIAs, breach reporting, and data portability. Bill C-27 did not become law — monitor Bill C-36 for enactment.

## Pattern / Solution
PIPEDA 10 Fair Information Principles (Schedule 1):
1. Accountability — designate a privacy officer; make their name and contact information available (clause 4.1)
2. Identifying purposes — state purpose before or at collection
3. Consent — obtain meaningful, informed consent (express for sensitive data)
4. Limiting collection — collect only what is necessary
5. Limiting use, disclosure, and retention — do not repurpose without consent
6. Accuracy — keep data accurate, complete, up to date
7. Safeguards — technical, physical, and administrative security
8. Openness — publish accessible privacy policy
9. Individual access — respond within 30 days (s.8(3)); may extend up to 30 days with notice sent no later than 30 days after the request (s.8(4)); may charge only after informing the approximate cost and the individual confirms the request is not withdrawn (s.8(6)); Schedule 1 clause 4.9.4 requires a response within a reasonable time at minimal or no cost
10. Challenging compliance — maintain complaints process; investigate and address

Quebec Law 25 additions (phased commencement):
- Privacy Impact Assessment (PIA): required before any project to acquire, develop or overhaul an information system or electronic service delivery system involving personal information (s.3.3), and before communicating personal information outside Quebec, together with a written agreement taking the assessment into account (s.17)
- Breach notification: to the Commission d'accès à l'information (CAI) "promptly" when the incident presents a risk of serious injury, and to affected persons (failing which the CAI may order it); keep a register of incidents (ss.3.5–3.8). No 72-hour deadline.
- Data portability: from 22 September 2024, computerized personal information collected from the applicant (not created or inferred) must, unless serious practical difficulties, be communicated in a structured, commonly used technological format on request (s.27)
- Automated decision-making: inform the person no later than when informing them of a decision based exclusively on automated processing; on request give the personal information used, the reasons and principal factors/parameters, and the right to correction; give the person an opportunity to submit observations to a staff member in a position to review the decision (s.12.1)
- Person in charge: the person exercising the highest authority (may delegate in writing); title and contact information published on the enterprise's website (s.3.1)

## Gotchas
- PIPEDA may not apply for intra-provincial activities in Alberta, BC, and Quebec (substantially similar provincial laws)
- Meaningful consent is contextual: obvious purposes need less formality; sensitive data needs express consent
- Bill C-27 died on 6 January 2025; Bill C-36 (introduced 15 June 2026) is not law as at 25 December 2026 — track Parliament progress
- OPC (federal) and provincial commissioners have concurrent jurisdiction in some cases
- PIPEDA has no administrative monetary penalties: enforcement is through OPC investigation, a hearing in the Federal Court on application by a complainant or the Commissioner (s.14), Federal Court remedies including corrective orders, publication of notice and damages including humiliation (s.16), and the s.28 offence for knowingly contravening ss.8(8), 10.1 or 10.3(1) (summary conviction fine up to CAD 10,000; indictable up to CAD 100,000)

## Related
- [GDPR privacy notice template](gdpr-privacy-notice-template.md)
- [LGPD Brazil compliance](lgpd-brazil-compliance.md)

## Sources
- PIPEDA (S.C. 2000, c. 5): https://laws-lois.justice.gc.ca/eng/acts/P-8.6/
- Breach of Security Safeguards Regulations (SOR/2018-64): https://laws.justice.gc.ca/eng/regulations/SOR-2018-64/page-1.html
- OPC — Report a privacy breach at your business: https://www.priv.gc.ca/en/report-a-concern/report-a-privacy-breach-at-your-organization/report-a-privacy-breach-at-your-business/
- Act respecting the protection of personal information in the private sector (CQLR c. P-39.1): https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1
- Law 25 (S.Q. 2021, c. 25): https://www.publicationsduquebec.gouv.qc.ca/fileadmin/Fichiers_client/lois_et_reglements/LoisAnnuelles/en/2021/2021C25A.PDF
- CAI — Incidents de confidentialité et mesures de sécurité (entreprises privées): https://www.cai.gouv.qc.ca/protection-renseignements-personnels/information-entreprises-privees/incidents-confidentialite-mesures-securite-entreprises
- Bill C-36 (45-1) LegisInfo: https://www.parl.ca/LegisInfo/en/bill/45-1/C-36
- Bill C-36 Legislative Summary: https://bdp.parl.ca/sites/default/files/researchpublications/legislativesummaries/pdf/45-1/pv_45-1-c36-e.pdf
