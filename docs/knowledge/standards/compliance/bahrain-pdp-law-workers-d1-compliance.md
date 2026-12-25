# Bahrain Personal Data Protection Law (PDPL) Compliance on Cloudflare Workers + D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-25 against Law No. 30 of 2018 with respect to Personal Data Protection (in force 1 August 2019), its executive orders (Orders No. 42–48 of 2022 and Decision No. 80 of 2025), and the Personal Data Protection Authority pages at pdp.gov.bh.

Earlier revisions listed six lawful bases including a standalone public-interest ground, described a mandatory "controller registration" and a registration fee, said a DPO is required for public bodies and high-risk processing, described breach notification as "without undue delay" with 72 hours as guidance only, used a blanket 30-day deadline for every rights request, hardcoded a 17-country adequacy list, claimed Bahrain is listed as adequate by several jurisdictions, claimed Arabic-language notices are required, and said the PDPL has a wide public-interest exception. Corrected positions:

- **Authority**: Law No. 30 of 2018 establishes the Personal Data Protection Authority (PDPA); Decree No. 78 of 2019 designates the administrative entity that exercises its duties and powers, and the Authority's pages are published under the Ministry of Justice, Islamic Affairs and Waqf at https://www.pdp.gov.bh/.
- **Lawful basis (Art. 4)**: consent is the default. Processing without consent is permitted only where necessary for (1) performance of a contract to which the data subject is a party; (2) steps at the data subject's request before entering into a contract; (3) compliance with a legal obligation other than a contractual one, or with an order of a competent court or the Public Prosecution; (4) protecting the vital interests of the data subject; or (5) pursuing the legitimate interests of the controller or a third party, provided such interests do not conflict with the data subject's fundamental rights and freedoms. There is no standalone public-interest basis in Art. 4; a public body's legitimate duties appear in Art. 5(7) for sensitive data.
- **Sensitive personal data (Art. 1)**: race, ethnic origin, political or philosophical opinions, religious beliefs, trade-union affiliation, personal criminal record, health, or sexual status. Processing requires consent except for the Art. 5 exceptions (employment-law obligations; vital interests of a legally incapable person with prior authorisation; data made public by the data subject; legal claims or defences; preventive medicine, diagnosis, healthcare or treatment by a licensed professional; non-profit associations; public-body duties; equality monitoring), with procedures in Order No. 45 of 2022.
- **Prior notification (Art. 14)** applies to wholly or partly automated processing; no notification is needed where a Data Protection Guardian is appointed or another Art. 14(1) exemption applies. Changes are notified within 30 days (Art. 14(6)); procedures are in Order No. 44 of 2022. **Prior authorisation (Art. 15)** is required for automatic processing of sensitive data under Art. 5(2), biometric data for identity verification, genetic data (except physicians in licensed medical establishments), linkage of files from two or more controllers, and visual recording for surveillance. There is no general controller register or controller registration fee: the Authority keeps a Notifications and Authorisations Register (Art. 16) and a Data Protection Guardians Register (Art. 10(2)); fees apply to Guardian enrolment and renewal (Order No. 47 of 2022) and to register printouts (Art. 16(4)).
- **Data Protection Guardian (Art. 10)**: the controller may appoint one; the Board may require categories of controllers to appoint one. The appointment is notified to the Authority within three working days. Orders No. 46 and 47 of 2022 govern accreditation, registration (one year, renewable) and fees. The claim that a Guardian/DPO is required for public bodies and high-risk processing is withdrawn.
- **Rights**: access/notification within 15 working days, free of charge (Art. 18); objection to direct marketing within 10 working days (Art. 20); objection to processing causing unwarranted material or moral damage within 10 working days (Art. 21); rectification, blocking or erasure within 10 working days (Art. 23); automated-decision objection (Art. 22); information duties (Art. 17). Decision No. 80 of 2025 added Article 3 bis to Order No. 48 of 2022, adding a data portability right (structured, machine-readable copy and transfer to another controller where necessary and technically feasible). The blanket 30-day deadline is replaced by these per-right periods.
- **Cross-border transfers (Arts. 12–13; Order No. 42 of 2022)**: transfer outside Bahrain is prohibited unless the destination is listed in the Authority's record or is authorised case-by-case by the Authority. The record attached to Order No. 42 has 83 entries; transfers to listed destinations need no prior authorisation. Art. 13 lists exemptions (consent, public register, contract with the data subject or in the data subject's interest, vital interests, legal obligation or court order, legal claim). A contract-based transfer to a recipient located outside the listed countries requires prior authorisation under Order No. 42. The hardcoded 17-country list and the claim that Bahrain is listed as adequate by several jurisdictions are withdrawn.
- **Breach notification (Order No. 43 of 2022, Art. 4)**: notify the Authority within 72 hours of discovery unless the breach is unlikely to affect the rights of data subjects; a late notice must carry the reasons for delay; the Authority may require data-subject notice where the incident poses high risk. Data-subject notice is not required where the data is unintelligible (for example encrypted), where subsequent measures remove the high risk, or where individual notice would be disproportionate (public communication instead). Breaches, causes, effects and remediation are documented.
- **Penalties**: Art. 55 administrative measures (stop and remedy order; withdrawal of authorisation; daily penalty up to BD 1,000 for a first violation and BD 2,000 for a second violation within three years; administrative penalty up to BD 20,000); Art. 58 criminal offences (imprisonment up to one year and/or fine BD 1,000–20,000 for breach of Art. 5, unlawful transfer, processing without notification or prior authorisation, and other listed acts); Art. 59 doubles fines for legal persons; Art. 57 compensation.

## Symptom / Use-case

Example processes personal data of Bahraini residents for an e-commerce and payments platform. The Bahrain Personal Data Protection Law (PDPL — Law No. 30 of 2018, in force 1 August 2019) requires a lawful basis, prior notification or authorisation for listed processing, controls on transfers outside the Kingdom, breach notification within 72 hours under Order No. 43 of 2022, and per-right response periods. You need to map these obligations to a Cloudflare Workers + D1 architecture before onboarding Bahraini customers.

---

## Context

The PDPL is administered by the Personal Data Protection Authority (PDPA), whose functions are exercised by the Ministry of Justice, Islamic Affairs and Waqf under Decree No. 78 of 2019. Key requirements:

| Requirement | Detail |
|---|---|
| Lawful basis | Consent by default; Art. 4 lists five necessity grounds (contract, pre-contract steps, legal obligation or court/Public Prosecution order, vital interests, legitimate interests without conflict with fundamental rights) |
| Sensitive data | Art. 1 list (race, ethnic origin, political/philosophical opinions, religious beliefs, trade-union affiliation, criminal record, health, sexual status); consent except the Art. 5 exceptions; Order No. 45 of 2022 procedures |
| Prior notification | Art. 14 prior notice before automated processing (exempt where a Data Protection Guardian is appointed or other Art. 14(1) exemptions apply); changes within 30 days; Order No. 44 of 2022 |
| Prior authorisation | Art. 15 for automatic processing of sensitive data (Art. 5(2)), biometrics for identity verification, genetic data, cross-controller file linkage, visual surveillance recording |
| Data Protection Guardian | Art. 10: optional unless a Board resolution requires it for a category of controllers; notify the Authority within 3 working days of appointment; Orders No. 46–47 of 2022 |
| Cross-border transfers | Arts. 12–13; Order No. 42 of 2022 record of 83 countries and territories; case-by-case authorisation otherwise |
| Breach notification | Order No. 43 of 2022 Art. 4: 72 hours to the Authority unless unlikely to affect data subjects' rights; late notice with reasons; Authority may require subject notice for high risk |
| Data subject rights | Access 15 working days (Art. 18); objection 10 working days (Arts. 20–21); rectification/blocking/erasure 10 working days (Art. 23); portability via Decision No. 80 of 2025 (Art. 3 bis, Order No. 48 of 2022) |
| Retention | Personal data not kept longer than the purpose requires; longer retention for historical, statistical or scientific use only in anonymous form or with encrypted identity |

---

## 1. Detecting Bahraini Data Subjects and Residents

```typescript
// src/middleware/bahrain-subject-detector.ts

export interface BahrainSignals {
  cfCountry: boolean;
  phonePrefix: boolean;
  cpr: boolean;  // Bahrain personal number (CPR): 9 digits
  locale: boolean;
}

export function detectBahrainSubject(request: Request): BahrainSignals {
  const country = request.cf?.country ?? '';
  const phone = request.headers.get('x-user-phone') ?? '';
  const cpr = request.headers.get('x-user-cpr') ?? '';
  const acceptLang = request.headers.get('accept-language') ?? '';

  return {
    cfCountry: country === 'BH',
    phonePrefix: /^\+973/.test(phone),
    // Bahrain personal number (CPR): 9 digits, YYMM + serial + check digit.
    // YYMM is the birth year and month without a century indicator.
    cpr: /^\d{9}$/.test(cpr),
    locale: /ar(?:-BH)?/i.test(acceptLang),
  };
}

export function isBahrainSubject(signals: BahrainSignals): boolean {
  return signals.cfCountry || signals.cpr || signals.phonePrefix;
}
```

---

## 2. Consent Management for PDPL

Under Art. 4, consent is the default basis. Under Art. 24, consent must be given by a person with full legal capacity, in writing, explicit, clear and specific to the data and processing, freely given after being advised of the purpose, and may be withdrawn at any time. Sensitive categories also need explicit consent unless an Art. 5 exception applies.

```typescript
// src/services/bahrain-consent.ts

type SensitiveCategory =
  | 'health'
  | 'religious_beliefs'
  | 'political_opinion'
  | 'philosophical_opinion'
  | 'criminal_record'
  | 'sexual_status'
  | 'race'
  | 'ethnic_origin'
  | 'trade_union';

interface PDPLConsentRecord {
  consentId: string;
  dataSubjectId: string;
  purposes: string[];
  sensitiveCategories: SensitiveCategory[];
  grantedAt: string;
  withdrawnAt?: string;
  ipAddress?: string;
  userAgent?: string;
  version: string; // consent notice version
}

export async function recordConsent(
  db: D1Database,
  record: PDPLConsentRecord,
): Promise<void> {
  await db
    .prepare(
      `INSERT INTO pdpl_consents
        (consent_id, data_subject_id, purposes, sensitive_categories,
         granted_at, ip_address, user_agent, notice_version)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      record.consentId,
      record.dataSubjectId,
      JSON.stringify(record.purposes),
      JSON.stringify(record.sensitiveCategories),
      record.grantedAt,
      record.ipAddress ?? null,
      record.userAgent ?? null,
      record.version,
    )
    .run();
}

export async function withdrawConsent(
  db: D1Database,
  consentId: string,
  withdrawnAt: string,
): Promise<void> {
  await db
    .prepare(
      `UPDATE pdpl_consents SET withdrawn_at = ? WHERE consent_id = ?`,
    )
    .bind(withdrawnAt, consentId)
    .run();
}

export async function hasValidConsent(
  db: D1Database,
  dataSubjectId: string,
  purpose: string,
): Promise<boolean> {
  const row = await db
    .prepare(
      `SELECT c.consent_id
       FROM pdpl_consents c, json_each(c.purposes) p
       WHERE c.data_subject_id = ?
         AND p.value = ?
         AND c.withdrawn_at IS NULL
       LIMIT 1`,
    )
    .bind(dataSubjectId, purpose)
    .first();
  return row !== null;
}
```

---

## 3. Lawful Basis Register

```typescript
// src/services/lawful-basis-register.ts

type PDPLLawfulBasis =
  | 'consent'                  // Art. 4 default
  | 'contract'                 // Art. 4(1)
  | 'pre_contract'             // Art. 4(2)
  | 'legal_obligation_or_court_order' // Art. 4(3)
  | 'vital_interests'          // Art. 4(4)
  | 'legitimate_interests';    // Art. 4(5), must not conflict with fundamental rights

interface ProcessingActivity {
  activityId: string;
  name: string;
  purpose: string;
  legalBasis: PDPLLawfulBasis;
  sensitiveData: boolean;
  sensitiveCategories?: string[];
  dataSubjectCategories: string[];
  retentionDays: number;
  crossBorderTransfer: boolean;
  destinationCountries?: string[];
  priorAuthorisationRequired: boolean; // Art. 15 or Order No. 42 outside the record
  createdAt: string;
}

export async function registerProcessingActivity(
  db: D1Database,
  activity: ProcessingActivity,
): Promise<void> {
  await db
    .prepare(
      `INSERT INTO pdpl_processing_register
        (activity_id, name, purpose, legal_basis, sensitive_data,
         sensitive_categories, data_subject_categories, retention_days,
         cross_border_transfer, destination_countries,
         prior_authorisation_required, created_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
       ON CONFLICT(activity_id) DO UPDATE SET
         purpose = excluded.purpose,
         legal_basis = excluded.legal_basis,
         retention_days = excluded.retention_days`,
    )
    .bind(
      activity.activityId,
      activity.name,
      activity.purpose,
      activity.legalBasis,
      activity.sensitiveData ? 1 : 0,
      JSON.stringify(activity.sensitiveCategories ?? []),
      JSON.stringify(activity.dataSubjectCategories),
      activity.retentionDays,
      activity.crossBorderTransfer ? 1 : 0,
      JSON.stringify(activity.destinationCountries ?? []),
      activity.priorAuthorisationRequired ? 1 : 0,
      activity.createdAt,
    )
    .run();
}
```

---

## 4. Cross-Border Transfer Safeguards

Under Art. 12 the controller may transfer personal data to countries and territories in the Authority's record without prior authorisation (Order No. 42 of 2022 attaches the record of 83 entries, published in the Official Gazette). Destinations outside the record need case-by-case authorisation from the Authority, unless an Art. 13 exemption applies. A contract-based transfer to a recipient located outside the listed countries also needs prior authorisation under Order No. 42. The record includes the United States, the United Kingdom, EU member states, Saudi Arabia, the UAE, Kuwait, Oman, Jordan and Egypt; not every country is listed, so seed the table from the official record rather than a hand-picked list.

```typescript
// src/services/bahrain-cross-border.ts

type TransferMechanism =
  | 'listed_record'
  | 'authority_authorisation'
  | 'consent'                      // Art. 13(1)(1)
  | 'public_register'              // Art. 13(1)(2)
  | 'contract'                     // Art. 13(1)(3)(a)-(b)
  | 'vital_interests'              // Art. 13(1)(3)(c)
  | 'legal_obligation_or_court_order' // Art. 13(1)(3)(d)
  | 'legal_claim';                 // Art. 13(1)(3)(e)

interface TransferAuditEntry {
  entryId: string;
  dataSubjectId: string;
  destinationCountry: string;      // ISO 3166-1 alpha-2
  mechanism: TransferMechanism;
  recordVersion: string;           // version of the Order No. 42 record checked
  consentId?: string;
  contractReference?: string;
  authorisationReference?: string;
  transferredAt: string;
  dataCategories: string[];
}

export async function validateAndLogTransfer(
  db: D1Database,
  entry: TransferAuditEntry,
): Promise<void> {
  let listedInRecord = false;

  if (entry.mechanism === 'listed_record' || entry.mechanism === 'contract') {
    const row = await db
      .prepare(
        `SELECT country_code FROM bh_transfer_record
         WHERE record_version = ? AND country_code = ?
         LIMIT 1`,
      )
      .bind(entry.recordVersion, entry.destinationCountry)
      .first();
    listedInRecord = row !== null;
  }

  if (entry.mechanism === 'listed_record' && !listedInRecord) {
    throw new Error(
      `Country ${entry.destinationCountry} is not on Order No. 42 record ${entry.recordVersion}; ` +
        'use Authority authorisation or an Art. 13 exemption',
    );
  }

  if (entry.mechanism === 'contract' && !listedInRecord && !entry.authorisationReference) {
    throw new Error(
      'Order No. 42 of 2022 requires prior Authority authorisation for a contract-based ' +
        'transfer to a recipient outside the listed countries or territories',
    );
  }

  if (entry.mechanism === 'authority_authorisation' && !entry.authorisationReference) {
    throw new Error('Authority-authorised transfer requires an authorisationReference');
  }

  if (entry.mechanism === 'consent' && !entry.consentId) {
    throw new Error('Consent-based transfer requires a consentId reference');
  }

  await db
    .prepare(
      `INSERT INTO pdpl_transfer_log
        (entry_id, data_subject_id, destination_country, mechanism,
         record_version, consent_id, contract_reference, authorisation_reference,
         transferred_at, data_categories)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      entry.entryId,
      entry.dataSubjectId,
      entry.destinationCountry,
      entry.mechanism,
      entry.recordVersion,
      entry.consentId ?? null,
      entry.contractReference ?? null,
      entry.authorisationReference ?? null,
      entry.transferredAt,
      JSON.stringify(entry.dataCategories),
    )
    .run();
}
```

---

## 5. Breach Notification Pipeline

Order No. 43 of 2022 (Art. 4) requires the controller to notify the Authority within **72 hours** of discovering a breach unless the breach is unlikely to affect the rights of data subjects. A late notification must state the reasons for delay. The Authority may require the controller to notify data subjects where the breach poses a high risk. Data-subject notice is not required where the breached data is unintelligible (for example encrypted), where subsequent measures remove the high risk, or where individual notice would involve disproportionate effort (public communication instead).

```typescript
// src/services/bahrain-breach-notification.ts

type BreachSeverity = 'low' | 'medium' | 'high' | 'critical';

interface BreachRecord {
  breachId: string;
  discoveredAt: string;
  affectedSubjectsEstimate: number;
  affectedDataCategories: string[];
  severity: BreachSeverity;
  description: string;
  containmentActions: string;
  likelyToAffectRights: boolean; // no Authority notice where unlikely to affect rights
  subjectNoticeRequiredByAuthority: boolean;
  encryptedUnintelligible: boolean;
  measuresRemovedHighRisk: boolean;
  disproportionateEffort: boolean;
}

export async function logBreach(
  db: D1Database,
  breach: BreachRecord,
): Promise<void> {
  const authorityDeadline = new Date(breach.discoveredAt);
  authorityDeadline.setHours(authorityDeadline.getHours() + 72);

  const authorityNoticeRequired = breach.likelyToAffectRights ? 1 : 0;
  const subjectNoticeRequired =
    breach.likelyToAffectRights &&
    !breach.encryptedUnintelligible &&
    !breach.measuresRemovedHighRisk
      ? 1
      : 0;

  await db
    .prepare(
      `INSERT INTO pdpl_breach_log
        (breach_id, discovered_at, authority_deadline, affected_subjects_estimate,
         affected_data_categories, severity, description, containment_actions,
         authority_notice_required, subject_notice_required,
         disproportionate_effort, authority_notified_at, subjects_notified_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, NULL)`,
    )
    .bind(
      breach.breachId,
      breach.discoveredAt,
      authorityDeadline.toISOString(),
      breach.affectedSubjectsEstimate,
      JSON.stringify(breach.affectedDataCategories),
      breach.severity,
      breach.description,
      breach.containmentActions,
      authorityNoticeRequired,
      subjectNoticeRequired,
      breach.disproportionateEffort ? 1 : 0,
    )
    .run();
}

export async function markAuthorityNotified(
  db: D1Database,
  breachId: string,
  notifiedAt: string,
  delayReasons?: string,
): Promise<void> {
  await db
    .prepare(
      `UPDATE pdpl_breach_log
       SET authority_notified_at = ?, delay_reasons = ?
       WHERE breach_id = ?`,
    )
    .bind(notifiedAt, delayReasons ?? null, breachId)
    .run();
}

export async function getOverdueNotifications(
  db: D1Database,
): Promise<unknown[]> {
  const result = await db
    .prepare(
      `SELECT breach_id, discovered_at, authority_deadline
       FROM pdpl_breach_log
       WHERE authority_notice_required = 1
         AND authority_notified_at IS NULL
         AND authority_deadline < datetime('now')`,
    )
    .all();
  return result.results;
}
```

---

## 6. Data Subject Rights Handler

Each right has its own period: access within 15 working days (Art. 18); objection to direct marketing within 10 working days (Art. 20); objection to harmful processing within 10 working days (Art. 21); rectification, blocking or erasure within 10 working days (Art. 23). Decision No. 80 of 2025 added a portability right through Article 3 bis of Order No. 48 of 2022, but no fixed response period was verified for it, so record an internal SLA instead of a statutory deadline.

```typescript
// src/handlers/bahrain-dsr.ts

type BahrainRight =
  | 'access'
  | 'rectification'
  | 'erasure'
  | 'blocking'
  | 'objection'
  | 'direct_marketing_objection'
  | 'portability';

// Working-day response periods in the PDPL (null = no period verified)
const DEADLINE_WORKING_DAYS: Record<BahrainRight, number | null> = {
  access: 15,                       // Art. 18
  rectification: 10,                // Art. 23
  erasure: 10,                      // Art. 23
  blocking: 10,                     // Art. 23
  objection: 10,                    // Art. 21
  direct_marketing_objection: 10,   // Art. 20
  portability: null,                // Decision No. 80 of 2025 adds the right; period not verified
};

function addWorkingDays(from: Date, days: number): Date {
  const d = new Date(from);
  let added = 0;
  while (added < days) {
    d.setDate(d.getDate() + 1);
    const day = d.getUTCDay();
    if (day !== 0 && day !== 6) added++;
  }
  return d;
}

export async function handleBahrainDSR(
  env: Env,
  request: Request,
): Promise<Response> {
  const { type, subjectId } = await request.json<{
    type: BahrainRight;
    subjectId: string;
  }>();

  const receivedAt = new Date();
  const deadlineDays = DEADLINE_WORKING_DAYS[type];
  const deadline =
    deadlineDays === null ? null : addWorkingDays(receivedAt, deadlineDays);

  await env.D1.prepare(
    `INSERT INTO pdpl_dsr_log
      (request_type, subject_id, received_at, deadline, status)
     VALUES (?, ?, ?, ?, 'pending')`,
  )
    .bind(
      type,
      subjectId,
      receivedAt.toISOString(),
      deadline ? deadline.toISOString() : null,
    )
    .run();

  if (type === 'erasure') {
    await env.D1.prepare(
      `UPDATE users SET email = NULL, phone = NULL, deleted_at = ?
       WHERE id = ?`,
    )
      .bind(receivedAt.toISOString(), subjectId)
      .run();

    await env.D1.prepare(
      `UPDATE pdpl_dsr_log SET status = 'completed', completed_at = ?
       WHERE subject_id = ? AND request_type = 'erasure'`,
    )
      .bind(receivedAt.toISOString(), subjectId)
      .run();
  }

  return Response.json({
    acknowledged: true,
    deadline: deadline ? deadline.toISOString() : null,
    note:
      deadlineDays === null
        ? 'No fixed statutory period verified for this right; track against internal SLA'
        : undefined,
  });
}
```

---

## Anti-patterns

- **Treating Bahrain PDPL as identical to GDPR** — Art. 4 lists five necessity grounds beside consent and none is a standalone public-interest ground; the transfer record is country-specific and changes are published by the Authority; rights periods are 15 or 10 working days, not 30 days.
- **Assuming a general controller registration** — there is no controller register or controller registration fee; the Authority keeps the Notifications and Authorisations Register (Art. 16) and the Data Protection Guardians Register (Art. 10(2)). Assess Art. 14 notification and Art. 15 authorisation instead.
- **Processing sensitive data (health, religion, political opinion, criminal record) without consent or an Art. 5 exception** — legitimate interest is not a basis for sensitive data; some sensitive processing also needs prior authorisation under Art. 15.
- **Appointing no Guardian and ignoring prior notification** — if a Data Protection Guardian is appointed, prior notification under Art. 14(1) is not required; if none is appointed, the controller must notify the Authority before automated processing unless another exemption applies.
- **Hardcoding an adequacy list** — the Order No. 42 record has 83 entries and is published by the Authority; seed a table from the record and record the version checked.
- **Treating data-subject notice of every breach as mandatory** — Order No. 43 of 2022 lets the Authority require high-risk subject notice and provides exceptions (unintelligible data, measures removing the risk, disproportionate effort).

---

## Gotchas

- **CPR number as personal data**: the Bahraini personal number (CPR) is personal data and a national identifier; the 9-digit format is YYMM + serial + check digit with no century digit.
- **Expatriate residents**: the PDPL applies to processing in Bahrain, not only to Bahraini nationals; country detection should not rely on nationality.
- **Qatar is not on the Order No. 42 record**: verify every Gulf destination against the current record before relying on the listed-record route; other destinations need case-by-case authorisation or an Art. 13 exemption.
- **Guardian fees, not controller fees**: Order No. 47 of 2022 sets fees for enrolment and renewal in the Data Protection Guardians Register; the only other register fee is for printouts from the Notifications and Authorisations Register (Art. 16(4)).
- **Record the Order No. 42 version in your transfer log**: the record attached to Order No. 42 is published in the Official Gazette and can be updated.
- **Breach clock runs from discovery**: calculate the 72-hour deadline from discovery, and record the reasons for any late notification.

---

## Verification

```bash
# Check breach log for overdue Authority notifications
wrangler d1 execute example-db --command \
  "SELECT breach_id, discovered_at, authority_deadline
   FROM pdpl_breach_log
   WHERE authority_notice_required = 1
     AND authority_notified_at IS NULL
     AND authority_deadline < datetime('now')"

# Confirm sensitive-category consents are recorded
wrangler d1 execute example-db --command \
  "SELECT COUNT(*) FROM pdpl_consents
   WHERE json_array_length(sensitive_categories) > 0
     AND withdrawn_at IS NULL"

# Verify cross-border transfers all have a mechanism
wrangler d1 execute example-db --command \
  "SELECT mechanism, COUNT(*) FROM pdpl_transfer_log GROUP BY mechanism"

# DSR response time compliance by right type
wrangler d1 execute example-db --command \
  "SELECT request_type,
     AVG(julianday(completed_at) - julianday(received_at)) AS avg_days
   FROM pdpl_dsr_log WHERE status = 'completed' GROUP BY request_type"
```

---

## Related

- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [Cross-Border Data Transfer on Cloudflare Workers](cross-border-data-transfer-cloudflare-workers.md)
- [GDPR Breach Notification 72h](gdpr-breach-notification-72h.md)
- [Saudi Arabia PDPL Workers D1](saudi-arabia-pdpl-workers-d1.md)
- [UAE PDPL Personal Data Workers](uae-pdpl-personal-data-workers.md)

---

## Sources

- Law No. 30 of 2018 with respect to Personal Data Protection (English text): https://www.moh.gov.bh/Content/Upload/File/638240632089048194-regulations.pdf
- Law No. 30 of 2018, Ministry of Legal Affairs record: https://www.mola.gov.bh/EN/Legislation/Laws/30-2018
- Personal Data Protection Authority — the Law: https://www.pdp.gov.bh/en/regulations.html
- Personal Data Protection Authority — executive decisions and orders: https://www.pdp.gov.bh/en/executive-decisions.html
- Order No. 42 of 2022 on the transfer of personal data outside Bahrain (record of 83 countries and territories): https://www.lloc.gov.bh/en/Legislation/id/RJIW4222
- Order No. 43 of 2022 on technical and organisational measures (Art. 4 breach notification): https://www.lloc.gov.bh/Legislation/HTM/RJIW4322
- Bahrain National Portal — Personal Data Protection legislation list: https://www.bahrain.bh/wps/portal/en/BNP/HomeNationalPortal/ContentDetailsPage?current=true&urile=wcm:path:BNP_en/About+the+Kingdom/Bahraini+Legislations/Related+Topics/Personal+Data+Protection
- Decision No. 80 of 2025 adding Article 3 bis (data portability) to Order No. 48 of 2022: https://grc.plus/updates/bahrain-decision-80-2025-data-portability/
- Cloudflare D1 data location: https://developers.cloudflare.com/d1/configuration/data-location/
