# Cambodia Personal Data Protection Readiness on Cloudflare Workers + D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-25 against the draft Law on Personal Data Protection of the Ministry of Post and Telecommunications (unofficial English translation dated 31 July 2026), Cambodia's existing sectoral instruments (Constitution, Civil Code, Penal Code, Law on Telecommunications 2015, Law on Electronic Commerce 2019, Sub-Decree No. 252 of 2021), and DLA Piper's Cambodia summary (last modified 13 February 2026).

Earlier revisions said Cambodia's "Sub-Decree No. 56 on Personal Data Protection (adopted May 2022)" imposed consent, cross-border transfer, breach notification and data-subject rights obligations, enforced by the Ministry of Interior and the Ministry of Digital Economy and Society; that it was issued under Article 94 of the Digital Economy and Digital Society Policy; that controllers processing sensitive categories must notify the relevant ministry before starting; that an NBC Prakas requires payment and financial data to be processed or mirrored within Cambodia; and that an adequacy list of 15 countries applied. No such Sub-Decree No. 56, dual-ministry enforcement, Article 94 basis, notification duty, NBC localisation rule or adequacy list was found in the sources checked. Those claims and the `ADEQUATE_COUNTRIES`, `NBC_DB_URL` and `NBC_DB_TOKEN` code are withdrawn. Corrected positions:

- **No comprehensive data protection law in force**: as of 2026-12-25 Cambodia has not enacted a comprehensive personal data protection law and there is no dedicated data protection regulator. DLA Piper's country summary (last modified 13 February 2026) states the Law on Personal Data Protection has not been enacted; the draft was released for consultation, and a validation workshop on the 31 July 2026 draft was held on 5 August 2026 before the formal legislative process.
- **Instruments in force today**: Constitution Art. 40 (privacy of residence and confidentiality of correspondence); general privacy and computer provisions of the Civil Code and Penal Code; Law on Telecommunications 2015 Art. 65(b) (subscribers' privacy, security and safety in using telecommunications services); Law on Electronic Commerce 2019 Art. 32 (a person holding personal information in electronic form must use all means to protect it against loss, access, use, modification, leak or disclosure without permission; Art. 32(2) prohibits bad-faith or unauthorised access, copying, deletion or modification) and Art. 22 (prohibition on dishonest use of another person's identity, record, signature, address or password); Sub-Decree No. 252 of 22 December 2021 on the Management, Use, and Protection of Personal Identification Data, which applies only to personal identification data held by the Ministry of Interior and not to private-sector processing.
- **Draft Law on Personal Data Protection (not law)**: the 31 July 2026 draft is an unofficial English translation published by Open Development Cambodia. Under draft Art. 4 the Ministry of Post and Telecommunications (MPTC) is the competent authority; draft Art. 5 allows an optional Personal Data Protection Unit. Draft Art. 57 states that the law "shall be implemented 2 (two) years following its entry into force".
- **Draft scope (Art. 2)**: controllers and processors located in Cambodia, and those outside Cambodia that supply goods or services to, or monitor, data subjects in Cambodia; public authorities acting within their jurisdiction and personal or household processing are excluded.
- **Draft lawful bases and consent (Arts. 10–11)**: consent; contract or pre-contract steps; legal obligation; protection of life; public-interest task; legitimate interests. Consent must be freely given, specific, informed, clear and demonstrable, with the controller bearing the burden of proof.
- **Draft sensitive personal data (Art. 18; Annex)**: racial origin, political opinions, religious or philosophical beliefs, trade-union membership, biometric data, genetic data, health data, and data concerning sex life or sexual orientation; processing is prohibited unless it has an Art. 10 basis and complies with the common guidelines.
- **Draft rights and response period (Arts. 22–23)**: information; access and rectification, erasure or updating; consent and objection; portability, information about transfers and human intervention for automated decisions; complaints and remedies. The controller must respond without undue delay and at the latest within one month; for complex or numerous requests it may extend by up to two additional months and must inform the data subject of the reasons.
- **Draft DPO (Art. 25)**: controllers and processors shall appoint a personal data protection officer and notify the MPTC within 30 working days of appointment (15 working days for a change); criteria are to be set by Prakas.
- **Draft breach notification (Arts. 28–29)**: notify the MPTC immediately and no later than 72 hours after becoming aware where the breach may pose a risk, with reasons for any delay; notify data subjects immediately where the breach may pose a high risk, subject to exceptions (encryption, subsequent measures, disproportionate effort); the MPTC may require subject notice.
- **Draft transfers (Art. 31)**: the recipient must provide a level of protection equivalent to or higher than the draft law; the controller remains accountable after transfer; the MPTC may suspend or prohibit a transfer that poses a serious risk or violates the law. No fixed adequacy list appears in the draft; detailed conditions are left to common guidelines.
- **Draft penalties (Arts. 44–46)**: administrative penalties (warning, fine, restriction, suspension or revocation) and criminal penalties are contemplated, but fine amounts are left to a Prakas and a Sub-Decree rather than fixed in the draft text.

## Symptom / Use-case

Example serves Cambodian users (payments, e-commerce, fintech or gaming) and wants a data-protection design that will hold up when Cambodia enacts its draft Law on Personal Data Protection. As of 2026-12-25 there is **no comprehensive data protection law in force in Cambodia** and no dedicated regulator. The obligations that exist today come from sectoral and general law — most importantly the Law on Electronic Commerce 2019 Art. 32 security duty for electronic personal information and the Law on Telecommunications 2015 Art. 65(b). This card shows the controls to implement now under those instruments and the readiness controls keyed to the 31 July 2026 draft, each labelled as draft so they are not mistaken for binding law.

---

## Context

| Topic | In force now (2026-12-25) | Draft Law on Personal Data Protection (31 July 2026, not law) |
|---|---|---|
| Comprehensive law | None enacted | Draft; MPTC validation workshop 5 Aug 2026; not before the National Assembly |
| Regulator | No dedicated data protection authority | MPTC (Art. 4); optional Personal Data Protection Unit (Art. 5) |
| Security duty | E-Commerce Law 2019 Art. 32 (reasonable safeguards for electronic personal information); Telecommunications Law 2015 Art. 65(b) | Art. 27 security; Art. 19 DPIA; common guidelines |
| Lawful basis | Sectoral rules only | Art. 10 (consent, contract, legal obligation, life, public interest, legitimate interests) |
| Sensitive data | No dedicated private-sector regime | Art. 18; Annex definition; common guidelines |
| Data subject rights | Limited consumer and e-commerce provisions; no general access/correction right | Arts. 22–23; one-month response, up to two-month extension |
| DPO | No general duty | Art. 25; notify MPTC within 30 working days of appointment |
| Breach notification | No general breach notification duty identified | Arts. 28–29; 72 hours to MPTC, immediate subject notice for high risk |
| Cross-border transfers | No general transfer restriction in the instruments reviewed | Art. 31; equivalence, accountability, MPTC suspension power |
| Data localisation | No general private-sector localisation rule verified | No localisation rule in the draft; Art. 31 transfer controls instead |
| Penalties | E-Commerce Law and other sectoral penalties | Arts. 44–46; amounts left to Prakas/Sub-Decree |

The draft was released by the Ministry of Post and Telecommunications and published by Open Development Cambodia with the version date 31 July 2026. The ODC record classifies it as "Draft", lists the issuing agency as the Ministry of Posts and Telecommunications, and was uploaded on 6 August 2026. DLA Piper's February 2026 summary likewise states the law has not been enacted. Because the text may change before enactment and takes effect two years after entry into force (draft Art. 57), treat every draft article reference below as a readiness baseline, not an obligation.

---

## 1. Detecting Cambodian Data Subjects

```typescript
// src/middleware/cambodia-subject-detector.ts

export interface CambodiaSignals {
  cfCountry: boolean;
  phonePrefix: boolean;
  locale: boolean;
}

export function detectCambodiaSubject(request: Request): CambodiaSignals {
  const country = request.cf?.country ?? '';
  const phone = request.headers.get('x-user-phone') ?? '';
  const acceptLang = request.headers.get('accept-language') ?? '';

  return {
    cfCountry: country === 'KH',
    phonePrefix: /^\+855/.test(phone),
    locale: /km(?:-KH)?/i.test(acceptLang),
  };
}

export function isCambodiaSubject(signals: CambodiaSignals): boolean {
  return signals.cfCountry || signals.phonePrefix || signals.locale;
}
```

Country detection is a practical routing signal; the draft law's scope (Art. 2) also reaches controllers and processors outside Cambodia that supply goods or services to, or monitor, data subjects in Cambodia.

---

## 2. Consent Management (Draft-Keyed Readiness)

Under the draft (Art. 11), consent must be freely given, specific, informed, clear and demonstrable, and the controller bears the burden of proof. There is no equivalent consent rule in force generally today; sectoral rules and the E-Commerce Law apply instead.

```typescript
// src/services/cambodia-consent.ts

type CambodiaSensitiveCategory =
  | 'racial_origin'
  | 'political_opinions'
  | 'religious_or_philosophical_beliefs'
  | 'trade_union_membership'
  | 'biometric'
  | 'genetic'
  | 'health'
  | 'sex_life_or_sexual_orientation';

type CambodiaDraftLegalBasis = // Draft Art. 10; not in force
  | 'consent'
  | 'contract_or_pre_contract'
  | 'legal_obligation'
  | 'protect_life'
  | 'public_interest'
  | 'legitimate_interests';

interface CambodiaConsentRecord {
  consentId: string;
  subjectId: string;
  draftLegalBasis: CambodiaDraftLegalBasis;
  purposes: string[];
  sensitiveCategories: CambodiaSensitiveCategory[];
  grantedAt: string;
  withdrawnAt?: string;
  language: 'km' | 'en';
  noticeVersion: string;
  ipAddress?: string;
}

export async function recordCambodiaConsent(
  db: D1Database,
  record: CambodiaConsentRecord,
): Promise<void> {
  // Draft Art. 18: sensitive data needs an Art. 10 basis and the common guidelines.
  // The draft does not make consent the only possible basis, but record why sensitive data was processed.
  if (record.sensitiveCategories.length > 0 && !record.draftLegalBasis) {
    throw new Error(
      'Draft Law on Personal Data Protection Art. 18: sensitive data requires an Art. 10 legal basis',
    );
  }

  await db
    .prepare(
      `INSERT INTO cambodia_consents
        (consent_id, subject_id, draft_legal_basis, purposes, sensitive_categories,
         granted_at, language, notice_version, ip_address)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      record.consentId,
      record.subjectId,
      record.draftLegalBasis,
      JSON.stringify(record.purposes),
      JSON.stringify(record.sensitiveCategories),
      record.grantedAt,
      record.language,
      record.noticeVersion,
      record.ipAddress ?? null,
    )
    .run();
}

export async function withdrawCambodiaConsent(
  db: D1Database,
  consentId: string,
): Promise<void> {
  const withdrawnAt = new Date().toISOString();
  await db
    .prepare(
      `UPDATE cambodia_consents
       SET withdrawn_at = ?
       WHERE consent_id = ?`,
    )
    .bind(withdrawnAt, consentId)
    .run();
}
```

---

## 3. Security of Electronic Personal Information (In Force Today)

The E-Commerce Law 2019 Art. 32 applies now: a person holding personal information in electronic form must use all means to ensure it is reasonably protected in all circumstances against loss, access, use, modification, leak or disclosure without the owner's permission, and Art. 32(2) prohibits bad-faith or unauthorised interference, access, retrieval, copying, extraction, leaking, deletion or modification of another person's data. Art. 22 prohibits dishonest or unauthorised use of another person's identity, record, electronic signature, electronic address or password in electronic transactions. No private-sector data localisation rule was verified, so do not route or mirror data on the assumption that one exists.

```typescript
// src/services/cambodia-security-controls.ts

interface ProcessingRecord {
  recordId: string;
  subjectId: string;
  email?: string;
  phone?: string;
  nationalId?: string;
  createdAt: string;
}

export async function storePersonalInformation(
  db: D1Database,
  record: ProcessingRecord,
): Promise<void> {
  // E-Commerce Law 2019 Art. 32: keep the minimum needed and avoid storing
  // national identifiers where a less sensitive key can identify the user.
  await db
    .prepare(
      `INSERT INTO cambodia_user_data
        (record_id, subject_id, email, phone, national_id, created_at)
       VALUES (?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      record.recordId,
      record.subjectId,
      record.email ?? null,
      record.phone ?? null,
      record.nationalId ?? null,
      record.createdAt,
    )
    .run();
}

export async function deletePersonalInformation(
  db: D1Database,
  subjectId: string,
): Promise<void> {
  await db
    .prepare(
      `UPDATE cambodia_user_data
       SET email = NULL, phone = NULL, national_id = NULL, deleted_at = ?
       WHERE subject_id = ?`,
    )
    .bind(new Date().toISOString(), subjectId)
    .run();
}
```

---

## 4. Cross-Border Transfer Controls (Draft-Keyed Readiness)

The instruments reviewed do not impose a general cross-border transfer restriction on private-sector personal data today, and the E-Commerce Law 2019 Art. 32 places no transfer restriction. The draft (Art. 31) would require the recipient to provide protection equivalent to or higher than the draft law, keep the controller accountable after transfer, and allow the MPTC to suspend or prohibit a transfer posing a serious risk. The draft leaves detailed conditions to common guidelines, so no adequacy list or automatic destination check is appropriate.

```typescript
// src/services/cambodia-cross-border.ts

type CambodiaDraftTransferBasis = // Draft Art. 31; not in force
  | 'equivalence_assessment'
  | 'recipient_controller_processor_obligations';

interface TransferEntry {
  entryId: string;
  subjectId: string;
  destinationCountry: string;
  draftBasis: CambodiaDraftTransferBasis;
  equivalenceAssessmentRef: string; // record of the recipient protection review
  guidelinesVersion?: string;
  dataCategories: string[];
  transferredAt: string;
}

export async function validateAndLogCambodiaTransfer(
  db: D1Database,
  entry: TransferEntry,
): Promise<void> {
  // Draft Art. 31: the controller must ensure the recipient provides equivalent or
  // higher protection and remains accountable after the transfer. No adequacy list exists.
  if (!entry.equivalenceAssessmentRef) {
    throw new Error(
      'Draft Law on Personal Data Protection Art. 31: record the recipient equivalence assessment',
    );
  }

  await db
    .prepare(
      `INSERT INTO cambodia_transfer_log
        (entry_id, subject_id, destination_country, draft_basis,
         equivalence_assessment_ref, guidelines_version, data_categories, transferred_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      entry.entryId,
      entry.subjectId,
      entry.destinationCountry,
      entry.draftBasis,
      entry.equivalenceAssessmentRef,
      entry.guidelinesVersion ?? null,
      JSON.stringify(entry.dataCategories),
      entry.transferredAt,
    )
    .run();
}
```

---

## 5. Breach Notification (Draft-Keyed Readiness)

No general breach notification duty was identified in the instruments in force today. The draft imposes one: notify the MPTC immediately and no later than 72 hours after becoming aware where the breach may pose a risk (Art. 28), with valid reasons for any delay; notify data subjects immediately where the breach may pose a high risk, subject to exceptions for encrypted data, subsequent measures removing the risk, or disproportionate effort (Art. 29). Build the pipeline now but mark the 72-hour deadline as draft-keyed.

```typescript
// src/services/cambodia-breach.ts

type CambodiaBreachRisk = 'low' | 'medium' | 'high' | 'critical';

interface CambodiaBreachRecord {
  breachId: string;
  discoveredAt: string;
  affectedSubjects: number;
  dataCategories: string[];
  sensitiveDataInvolved: boolean;
  riskLevel: CambodiaBreachRisk;
  cause: string;
  remediationSteps: string;
  mayPoseRisk: boolean;          // draft Art. 28: notify MPTC where breach may pose a risk
  mayPoseHighRisk: boolean;      // draft Art. 29: notify data subjects
  encryptedUnintelligible: boolean;
  measuresRemovedRisk: boolean;
  disproportionateEffort: boolean;
}

export async function logCambodiaBreach(
  db: D1Database,
  breach: CambodiaBreachRecord,
): Promise<void> {
  const notificationTarget = new Date(breach.discoveredAt);
  notificationTarget.setHours(notificationTarget.getHours() + 72); // draft Art. 28, not in force

  const subjectNoticeRequired =
    breach.mayPoseHighRisk &&
    !breach.encryptedUnintelligible &&
    !breach.measuresRemovedRisk
      ? 1
      : 0;

  await db
    .prepare(
      `INSERT INTO cambodia_breach_log
        (breach_id, discovered_at, notification_target, affected_subjects,
         data_categories, sensitive_data_involved, risk_level, cause,
         remediation_steps, mptc_notice_required, subject_notice_required,
         disproportionate_effort, mptc_notified_at, subjects_notified_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, NULL)`,
    )
    .bind(
      breach.breachId,
      breach.discoveredAt,
      notificationTarget.toISOString(),
      breach.affectedSubjects,
      JSON.stringify(breach.dataCategories),
      breach.sensitiveDataInvolved ? 1 : 0,
      breach.riskLevel,
      breach.cause,
      breach.remediationSteps,
      breach.mayPoseRisk ? 1 : 0,
      subjectNoticeRequired,
      breach.disproportionateEffort ? 1 : 0,
    )
    .run();
}
```

---

## 6. Data Subject Rights Handler (Draft-Keyed Readiness)

The draft (Art. 22) lists rights to information, access, rectification, erasure, updating, consent and objection, portability, information about transfers, human intervention for automated decisions, and complaint and remedies. The controller must respond without undue delay and at the latest within **one month**; for complex or numerous requests it may extend by up to **two additional months** and must inform the data subject of the extension and the reasons (Art. 23(c)). No general access or correction right is in force today.

```typescript
// src/handlers/cambodia-dsr.ts

type CambodiaDSRType = 'access' | 'correction' | 'deletion' | 'objection' | 'portability';

export async function createCambodiaDSRTicket(
  db: D1Database,
  requestId: string,
  type: CambodiaDSRType,
  subjectId: string,
): Promise<{ deadline: string }> {
  const receivedAt = new Date();
  // Draft Art. 23(c): respond at the latest within 1 month; up to 2 more months for complex or numerous requests
  const deadline = new Date(receivedAt);
  deadline.setMonth(deadline.getMonth() + 1);

  await db
    .prepare(
      `INSERT INTO cambodia_dsr_log
        (request_id, type, subject_id, received_at, deadline, status)
       VALUES (?, ?, ?, ?, ?, 'pending')`,
    )
    .bind(requestId, type, subjectId, receivedAt.toISOString(), deadline.toISOString())
    .run();

  if (type === 'deletion') {
    await db
      .prepare(
        `UPDATE cambodia_user_data
         SET email = NULL, phone = NULL, national_id = NULL, deleted_at = ?
         WHERE subject_id = ?`,
      )
      .bind(receivedAt.toISOString(), subjectId)
      .run();

    await db
      .prepare(
        `UPDATE cambodia_consents
         SET withdrawn_at = ?
         WHERE subject_id = ? AND withdrawn_at IS NULL`,
      )
      .bind(receivedAt.toISOString(), subjectId)
      .run();

    await db
      .prepare(
        `UPDATE cambodia_dsr_log
         SET status = 'completed', completed_at = ?
         WHERE request_id = ?`,
      )
      .bind(receivedAt.toISOString(), requestId)
      .run();
  }

  return { deadline: deadline.toISOString() };
}
```

---

## Anti-patterns

- **Treating the 2026 draft law as in force** — the 31 July 2026 draft is an unofficial translation; MPTC held a validation workshop on 5 August 2026 and the text still has to go through the Council of Ministers, National Assembly and Senate. Draft Art. 57 implements the law two years after entry into force.
- **Citing "Sub-Decree No. 56 (2022)" or dual Ministry of Interior/MDES oversight** — no such instrument or regulator was found; the draft names the MPTC (Art. 4), and there is no dedicated data protection authority today.
- **Assuming a breach notification duty exists today** — the 72-hour MPTC deadline and immediate data-subject notice are draft Arts. 28–29 only.
- **Hardcoding an adequacy list** — the draft Art. 31 sets an equivalence standard and leaves details to guidelines; no list exists.
- **Assuming an NBC data-localisation rule** — no National Bank of Cambodia localisation requirement was verified on the facts in the earlier revision; do not route or mirror on that assumption.
- **Ignoring the E-Commerce Law 2019 Art. 32** — the security duty for electronic personal information and the Art. 22 prohibition on dishonest use of another's identity, record, signature, address or password apply now.

---

## Gotchas

- **Sub-Decree No. 252 is narrow**: it covers personal identification data held by the Ministry of Interior and does not regulate private-sector personal data.
- **Electronic Commerce Law coverage is limited**: Art. 32 imposes security duties but no general access or correction right, and it places no restriction on transfers abroad.
- **No DPO or DPIA duty today**: the draft's Art. 25 DPO requirement and Art. 19 DPIA are not in force.
- **Telecommunications privacy**: Law on Telecommunications 2015 Art. 65(b) gives subscribers privacy, security and safety in using telecommunications services.
- **Constitution, Civil Code and Penal Code**: general privacy protections remain in force; the Penal Code contains computer and privacy offences.
- **Draft text may change**: the ODC record (uploaded 6 August 2026) is the 31 July 2026 version; re-check the version and official Khmer text before relying on any draft article.

---

## Verification

```bash
# Breach log entries awaiting MPTC notification under the draft 72-hour target
wrangler d1 execute example-db --command \
  "SELECT breach_id, discovered_at, notification_target
   FROM cambodia_breach_log
   WHERE mptc_notice_required = 1
     AND mptc_notified_at IS NULL
     AND notification_target < datetime('now')"

# Sensitive-data consent coverage
wrangler d1 execute example-db --command \
  "SELECT COUNT(*) FROM cambodia_consents
   WHERE json_array_length(sensitive_categories) > 0
     AND withdrawn_at IS NULL"

# Draft-keyed transfer log entries missing a recorded equivalence assessment
wrangler d1 execute example-db --command \
  "SELECT destination_country, COUNT(*)
   FROM cambodia_transfer_log
   WHERE equivalence_assessment_ref IS NULL
   GROUP BY destination_country"

# DSR ticket aging against the draft one-month period
wrangler d1 execute example-db --command \
  "SELECT type, status,
     AVG(julianday(completed_at) - julianday(received_at)) AS avg_days
   FROM cambodia_dsr_log GROUP BY type, status"
```

---

## Related

- [Vietnam Decree 13 Workers D1 Compliance](vietnam-decree-13-workers-d1-compliance.md)
- [Indonesia PDP Law Workers D1](indonesia-pdp-law-workers-d1.md)
- [Thailand PDPA Workers D1](thailand-pdpa-workers-d1.md)
- [Cross-Border Data Transfer on Cloudflare Workers](cross-border-data-transfer-cloudflare-workers.md)
- [Data Localization Requirements](data-localization-requirements.md)

---

## Sources

- Draft Law on Personal Data Protection (Ministry of Post and Telecommunications, unofficial English translation dated 31 July 2026), Open Development Cambodia: https://data.opendevelopmentcambodia.net/dataset/07874915-c3ca-49fb-8c82-330007244f70/resource/86615fc7-8c2d-448b-a150-24d076875f1a/download/draft_law_on_personal_data_protection_eng__00.00.2026.pdf.pdf
- Open Development Mekong — Draft law on personal data protection record: https://data.opendevelopmentmekong.net/laws_record/draft-personal-data-protection-law
- Ministry of Post and Telecommunications — validation workshop on the draft Law on Personal Data Protection (5 August 2026): https://mptc.gov.kh/en/2026/08/ministry-of-post-and-telecommunications-holds-validation-workshop-on-the-draft-law-on-personal-data-protection/
- DLA Piper — Data protection laws in Cambodia (last modified 13 February 2026): https://www.dlapiperdataprotection.com/?c=KH&t=law
- Law on Electronic Commerce (2019), English text: https://commerce-cambodia.com/wp-content/uploads/2021/06/eCommerceLawEN.pdf
- Law on Telecommunications (2015), English text: https://trc.gov.kh/wp-content/uploads/law/law-on-telecommunications.pdf
- Sub-Decree No. 252 of 22 December 2021 on the Management, Use, and Protection of Personal Identification Data (Khmer only; scope described in the DLA Piper summary above)
- Cloudflare D1 data location: https://developers.cloudflare.com/d1/configuration/data-location/
