# Malaysia Personal Data Protection Act 2010 — Cloudflare Workers

Date: 2026-08-23
Author: example.com
Status: production

---

## Status correction

Earlier revisions of this card described the Personal Data Protection (Amendment) Act 2024 as
"expected" and not fully in force, treated a Ministerial whitelist as the cross-border test,
said notice may be given in Bahasa Malaysia or English, treated data processors as bound only
by contract, and listed sensitive personal data and breach duties incorrectly. Corrected on
2026-12-25 against Act 709 as reprinted on 15 September 2026, Act A1727, and the JPDP DPO and
Data Breach Notification guidelines:

- **Amendment commencement:** Act A1727 (Royal Assent 9 October 2024, gazetted 17 October 2024)
  was brought into force in stages on 1 January, 1 April and 1 June 2025. It is fully in force;
  the earlier "expected through 2025–2026" and "not fully in force mid-2026" statements are
  withdrawn.
- **Notice (s.7):** notice under s.7(1) must be given as soon as practicable under s.7(2), and
  s.7(3) requires it in the national and English languages — not "Bahasa Malaysia or English".
- **Data processors:** a data processor is directly bound by the Security Principle (s.5(1a),
  s.9) and, where the s.12A threshold is met, must appoint its own DPO (s.12A(2)). The earlier
  statement that a processor is bound only by contract is withdrawn.
- **Sensitive personal data (s.4, s.40):** the s.4 definition covers physical or mental health
  or condition, political opinions, religious beliefs or other beliefs of a similar nature, the
  commission or alleged commission of any offence, biometric data, and other data the Minister
  determines by order. Processing requires explicit consent (s.40(1)(a)), a s.40(1)(b)
  condition, or data made public by the subject (s.40(1)(c)). Genetic data and "criminal
  proceedings" are not separate statutory categories.
- **Correction and access:** s.35(1) requires the controller, within 21 days of receipt, to
  correct the data, supply a corrected copy and notify recent third-party recipients;
  s.35(2) requires written notice before expiry where it cannot comply in time, with compliance
  to the extent able; s.35(3) requires full compliance within 14 days after expiry. s.37(1)
  requires a written refusal notice with reasons within 21 days. Access requests follow the same
  21-day plus 14-day structure (ss.31–33). s.43A adds data portability on written electronic
  request, subject to technical feasibility and compatibility and a prescribed period.
- **Cross-border transfers (s.129):** Act A1727 deleted s.129(1); there is no longer a
  Ministerial whitelist. Under s.129(2) a controller may transfer where the destination has a
  substantially similar law or ensures an adequate level of protection at least equivalent to
  Act 709, or under a s.129(3) derogation (consent, contract performance, third-party contract
  at the subject's request or in the subject's interest, legal proceedings, adverse action,
  reasonable precautions and due diligence, or vital interests). Contravention is an offence
  under s.129(5): fine up to RM300,000 and/or 2 years. The 2017 whitelist set is withdrawn.
- **Data Protection Officer (s.12A):** controllers and processors must appoint one or more DPOs
  where processing involves more than 20,000 data subjects; sensitive personal data including
  financial information for more than 10,000 data subjects; or regular and systematic
  monitoring of personal data (DPO Guideline 4.2, made under Circular No. 1/2025). Notification
  is made to the Commissioner via SPDP within 21 days of appointment, and changes updated within
  14 days (Guideline 7.1, 7.4). The DPO must be resident in Malaysia (physically present at
  least 180 days in a calendar year) or easily contactable, and proficient in Bahasa Malaysia
  and English (6.10); appointment may be internal or outsourced (6.5), with a recommended
  minimum two-year term (6.6).
- **Breach notification (s.12B; DBN Guideline):** a controller with reason to believe a breach
  occurred must notify the Commissioner as soon as practicable (s.12B(1)), and notify affected
  data subjects without unnecessary delay where the breach causes or is likely to cause
  significant harm (s.12B(2)). Under the DBN Guideline only significant-harm breaches are
  notifiable to the Commissioner (5.1–5.2); significant scale means more than 1,000 affected
  data subjects (5.3). Commissioner notification is due no later than 72 hours from the
  occurrence of the breach (6.1), computed under 6.2 (where a processor notifies the controller
  or the controller obtains clear evidence, whichever is earlier). Late notification requires
  written reasons and supporting evidence (7.7); missing information may be provided in phases
  within 30 days (7.5). Data-subject notification is due no later than 7 days after the initial
  Commissioner notification (9.1); the significant-scale criterion does not apply to subject
  notification (8.2). Contravening s.12B(1) is an offence under s.12B(3): fine up to RM250,000
  and/or 2 years.
- **Penalties:** there is no single MYR 500,000 / 3-year ceiling. Contravening the principles
  is an offence under s.5(2) (fine up to RM1,000,000 and/or 3 years); other offences carry
  separate maxima (s.38(4) RM100,000/1 year; s.40(3) RM200,000/2 years; s.12B(3)
  RM250,000/2 years; s.129(5) RM300,000/2 years).
- **Registration and scope:** Division 2 registration applies to classes of data controllers
  specified by ministerial order under ss.13–14 (Personal Data Protection (Class of Data
  Controllers) Order 2013), not a "Registration of Data Processors Order". Act 709 does not
  apply to the Federal Government or State Governments (s.3(1)); s.45(1) exempts personal,
  family or household processing. There is no general internal-HR exemption.
- **Cloudflare PoP:** Cloudflare operates a Kuala Lumpur PoP (as well as Johor Bahru and
  Kuching). The "no Kuala Lumpur PoP" statement is withdrawn. The PDPA has no general
  data-residency requirement; transfers remain subject to s.129.

---

## Symptom / Use-case

Your service processes personal data in the course of **commercial transactions** involving
Malaysian residents, or your entity carries on business in Malaysia. The Personal Data
Protection Act 2010 (Act 709, as amended by Act A1727), administered by the **Department of
Personal Data Protection (JPDP)**, imposes notice and choice, security, retention, data
integrity, access and correction obligations, and (since 1 June 2025) DPO, breach notification
and data portability duties. You need to implement these controls in Cloudflare Workers and D1
without a dedicated Malaysian origin server.

---

## Context

- **Scope:** Act 709 applies to personal data processed in commercial transactions (s.4). It
  does not apply to the Federal Government or State Governments (s.3(1)), or to personal data
  processed outside Malaysia unless intended for further processing in Malaysia (s.3(2));
  individual personal, family or household processing is exempt (s.45(1)).
- **Principles (s.5):** General, Notice and Choice, Disclosure, Security, Retention, Data
  Integrity and Access. A data processor must comply with the Security Principle (s.5(1a),
  s.9(1)–(2)).
- **Sensitive personal data (s.4):** physical or mental health or condition, political
  opinions, religious beliefs or other beliefs of a similar nature, commission or alleged
  commission of any offence, biometric data, and any data the Minister determines by order.
  Processing is prohibited except with explicit consent or a s.40(1) condition, or where the
  subject has deliberately made the data public (s.40(1)(c)).
- **Notice (s.7):** written notice of the s.7(1) matters must be given as soon as practicable
  (s.7(2)) and in the national and English languages (s.7(3)).
- **Consent withdrawal (s.38):** the subject may withdraw consent by written notice; the
  controller must then cease processing (s.38(2)).
- **Access, correction and portability:** access and correction requests must be complied with
  within 21 days, with a written notice before expiry and full compliance within 14 days after
  expiry if more time is needed (ss.31–35, 37). Data portability is available on written
  electronic request, subject to technical feasibility and compatibility (s.43A).
- **Cross-border transfers (s.129):** permitted where the destination has a substantially
  similar law or adequate protection at least equivalent to Act 709 (s.129(2)), or under a
  s.129(3) derogation. There is no Ministerial whitelist.
- **Registration (ss.13–14):** only classes of data controllers specified by ministerial order
  must register; check the current order for your sector.
- **DPO (s.12A):** required above the DPO Guideline 4.2 thresholds; notify the Commissioner via
  SPDP within 21 days of appointment.
- **Breach (s.12B; DBN Guideline):** notify the Commissioner within 72 hours of a
  significant-harm breach; notify affected data subjects within 7 days after that initial
  notification where significant harm is likely.
- **Penalties:** s.5(2) up to RM1,000,000 and/or 3 years; other offences carry specific maxima
  in s.38(4), s.40(3), s.12B(3) and s.129(5).

---

## 1. Notice and Choice — Collection Point

PDPA s.7 requires written notice of the s.7(1) matters at or before collection, in the national
and English languages (s.7(3)). The Worker serves and logs the notice acknowledgement.

```typescript
// workers/malaysia-pdpa-notice.ts
import { Env } from './types';

interface NoticeAcknowledgement {
  id: string;
  dataSubjectId: string;
  noticeVersion: string;                 // version of the notice text
  noticeLanguages: ('ms' | 'en')[];      // s.7(3): national and English languages
  purposeList: string[];                 // stated collection purposes (s.7(1)(b))
  acknowledgedAt: string;
  ipAddress: string;
  userAgent: string;
}

export async function recordNoticeAck(
  env: Env,
  dataSubjectId: string,
  noticeVersion: string,
  noticeLanguages: ('ms' | 'en')[],
  purposeList: string[],
  request: Request,
): Promise<string> {
  if (!noticeLanguages.includes('ms') || !noticeLanguages.includes('en')) {
    throw new Error('Act 709 s.7(3): notice must be in Bahasa Malaysia and English');
  }

  const id = crypto.randomUUID();

  await env.DB.prepare(
    `INSERT INTO malaysia_notice_log
     (id, data_subject_id, notice_version, notice_languages, purpose_list,
      acknowledged_at, ip_address, user_agent)
     VALUES (?, ?, ?, ?, ?, datetime('now'), ?, ?)`,
  ).bind(
    id, dataSubjectId, noticeVersion,
    JSON.stringify(noticeLanguages),
    JSON.stringify(purposeList),
    request.headers.get('CF-Connecting-IP') ?? 'unknown',
    request.headers.get('User-Agent') ?? 'unknown',
  ).run();

  return id;
}
```

---

## 2. Sensitive Personal Data — Consent and Statutory Conditions

Before processing sensitive personal data (health, political opinion, religious belief,
offence, biometric data), the controller needs explicit consent or another s.40(1) condition.

```typescript
// workers/malaysia-pdpa-sensitive-consent.ts
const SENSITIVE_CATEGORIES = [
  'health_medical', 'political_opinion', 'religious_belief',
  'offence_alleged', 'biometric_data', 'minister_determined',
] as const;
type MalaysiaSensitiveCategory = typeof SENSITIVE_CATEGORIES[number];

// s.40(1): explicit consent, a listed condition, or data made public by the subject
type SensitiveCondition =
  | 'explicit_consent'
  | 'employment_law'
  | 'vital_interests'
  | 'medical'
  | 'legal_proceedings'
  | 'legal_advice'
  | 'legal_rights'
  | 'administration_of_justice'
  | 'statutory_functions'
  | 'minister_determined'
  | 'made_public_by_subject';

interface SensitiveProcessingRecord {
  id: string;
  dataSubjectId: string;
  categories: MalaysiaSensitiveCategory[];
  purpose: string;
  statutoryCondition: SensitiveCondition;
  consentText: string | null;
  grantedAt: string;
  revokedAt: string | null;
}

export async function recordSensitiveProcessing(
  env: Env,
  dataSubjectId: string,
  categories: MalaysiaSensitiveCategory[],
  purpose: string,
  statutoryCondition: SensitiveCondition,
  consentText?: string,
): Promise<string> {
  if (statutoryCondition === 'explicit_consent' && !consentText) {
    throw new Error('Act 709 s.40(1)(a): explicit consent text is required');
  }

  const id = crypto.randomUUID();

  await env.DB.prepare(
    `INSERT INTO malaysia_sensitive_consent
     (id, data_subject_id, categories, purpose, statutory_condition,
      consent_text, granted_at, revoked_at)
     VALUES (?, ?, ?, ?, ?, ?, datetime('now'), NULL)`,
  ).bind(
    id, dataSubjectId,
    JSON.stringify(categories),
    purpose, statutoryCondition,
    consentText ?? null,
  ).run();

  return id;
}

export async function withdrawSensitiveConsent(
  env: Env,
  consentId: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE malaysia_sensitive_consent
     SET revoked_at = datetime('now')
     WHERE id = ? AND statutory_condition = 'explicit_consent'
       AND revoked_at IS NULL`,
  ).bind(consentId).run();
}

export async function hasActiveSensitiveBasis(
  env: Env,
  dataSubjectId: string,
  category: MalaysiaSensitiveCategory,
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT 1 FROM malaysia_sensitive_consent
     WHERE data_subject_id = ?
       AND revoked_at IS NULL
       AND categories LIKE '%' || ? || '%'
     LIMIT 1`,
  ).bind(dataSubjectId, category).first();

  return row !== null;
}
```

---

## 3. Data Correction Request — 21-Day Window

PDPA ss.34–37: a controller must respond within 21 days; if it cannot comply in time it must
give written notice before expiry and comply to the extent able (s.35(2)), then complete
compliance within 14 days after expiry (s.35(3)). Refusals require a written notice with
reasons within 21 days (s.37(1)).

```typescript
// workers/malaysia-pdpa-correction.ts
const RESPONSE_DAYS = 21;          // s.35(1), s.37(1)
const LATE_COMPLIANCE_DAYS = 14;   // s.35(3)

interface CorrectionRequest {
  id: string;
  dataSubjectId: string;
  fieldName: string;
  currentValue: string;
  proposedValue: string;
  requestedAt: string;
  deadlineAt: string;                // 21 days from receipt
  finalDeadlineAt: string;           // 21 + 14 days if delay notice given
  status: 'pending' | 'delay_notified' | 'applied' | 'refused';
  refusalReason: string | null;
  resolvedAt: string | null;
}

export async function submitCorrectionRequest(
  env: Env,
  dataSubjectId: string,
  fieldName: string,
  currentValue: string,
  proposedValue: string,
): Promise<CorrectionRequest> {
  const id = crypto.randomUUID();
  const now = new Date();
  const deadline = new Date(now);
  deadline.setDate(deadline.getDate() + RESPONSE_DAYS);
  const finalDeadline = new Date(deadline);
  finalDeadline.setDate(finalDeadline.getDate() + LATE_COMPLIANCE_DAYS);

  const req: CorrectionRequest = {
    id, dataSubjectId, fieldName, currentValue, proposedValue,
    requestedAt: now.toISOString(),
    deadlineAt: deadline.toISOString(),
    finalDeadlineAt: finalDeadline.toISOString(),
    status: 'pending',
    refusalReason: null,
    resolvedAt: null,
  };

  await env.DB.prepare(
    `INSERT INTO malaysia_correction_requests
     (id, data_subject_id, field_name, current_value, proposed_value,
      requested_at, deadline_at, final_deadline_at, status, refusal_reason, resolved_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'pending', NULL, NULL)`,
  ).bind(
    id, dataSubjectId, fieldName, currentValue, proposedValue,
    req.requestedAt, req.deadlineAt, req.finalDeadlineAt,
  ).run();

  return req;
}

// s.35(2): written notice before the 21-day deadline expires
export async function markDelayNotified(
  env: Env,
  requestId: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE malaysia_correction_requests
     SET status = 'delay_notified'
     WHERE id = ? AND status = 'pending' AND deadline_at > datetime('now')`,
  ).bind(requestId).run();
}

// Cron check — alert when correction deadlines are within 48 h
export async function checkCorrectionDeadlines(env: Env): Promise<void> {
  const warnAt = new Date(Date.now() + 48 * 60 * 60 * 1000).toISOString();

  const { results } = await env.DB.prepare(
    `SELECT id, data_subject_id, field_name, status, deadline_at, final_deadline_at
     FROM malaysia_correction_requests
     WHERE status IN ('pending','delay_notified')
       AND (CASE WHEN status = 'pending' THEN deadline_at ELSE final_deadline_at END) <= ?`,
  ).bind(warnAt).all();

  for (const r of results) {
    await env.ALERTS_QUEUE.send({ type: 'malaysia_correction_deadline_warning', ...r });
  }
}
```

---

## 4. Cross-Border Transfer Guard (s.129)

Act A1727 deleted the s.129(1) whitelist. Assess the destination under s.129(2) or record a
s.129(3) derogation before transferring.

```typescript
// workers/malaysia-pdpa-transfer.ts
type TransferRoute =
  | 'equivalent_law'          // s.129(2)(a)
  | 'adequate_protection'     // s.129(2)(b)
  | 'consent'                 // s.129(3)(a)
  | 'contract_performance'    // s.129(3)(b)
  | 'contract_third_party'    // s.129(3)(c)
  | 'legal_proceedings'       // s.129(3)(d)
  | 'adverse_action'          // s.129(3)(e)
  | 'reasonable_precautions'  // s.129(3)(f)
  | 'vital_interests';        // s.129(3)(g)

interface TransferAttempt {
  id: string;
  dataSubjectId: string;
  destinationCountry: string;
  approved: boolean;
  route: TransferRoute | null;
  attemptedAt: string;
}

export async function checkMalaysiaTransfer(
  env: Env,
  dataSubjectId: string,
  destinationCountry: string,
  route: TransferRoute | null,
): Promise<{ approved: boolean; route: TransferRoute | null }> {
  const approved = route !== null;

  await env.DB.prepare(
    `INSERT INTO malaysia_transfer_log
     (id, data_subject_id, destination_country, approved, derogation, attempted_at)
     VALUES (?, ?, ?, ?, ?, datetime('now'))`,
  ).bind(
    crypto.randomUUID(), dataSubjectId, destinationCountry,
    approved ? 1 : 0, route,
  ).run();

  return { approved, route: approved ? route : null };
}
```

---

## 5. Breach Notification (s.12B and DBN Guideline)

Notify the Commissioner within 72 hours of the occurrence (computed under DBN Guideline 6.2)
for significant-harm breaches, and affected data subjects within 7 days after that initial
notification where significant harm is likely.

```typescript
// workers/malaysia-pdpa-breach.ts
const SENSITIVE = [
  'health_medical', 'political_opinion', 'religious_belief',
  'offence_alleged', 'biometric_data', 'minister_determined',
];
const SIGNIFICANT_SCALE_THRESHOLD = 1_000; // DBN Guideline 5.3

interface BreachAssessment {
  significantHarmToSubjects: boolean; // 5.2 criteria excluding 5.3 scale
  significantScale: boolean;          // > 1,000 data subjects
  notifyCommissioner: boolean;
  notifySubjects: boolean;
}

export function assessBreach(
  affectedCount: number,
  dataCategories: string[],
  facts: {
    physicalFinancialCreditPropertyHarm: boolean;
    illegalUseRisk: boolean;
    identityFraudRisk: boolean;
  },
): BreachAssessment {
  const sensitive = dataCategories.some(c => SENSITIVE.includes(c));
  const significantHarmToSubjects =
    sensitive ||
    facts.physicalFinancialCreditPropertyHarm ||
    facts.illegalUseRisk ||
    facts.identityFraudRisk;
  const significantScale = affectedCount > SIGNIFICANT_SCALE_THRESHOLD;

  return {
    significantHarmToSubjects,
    significantScale,
    notifyCommissioner: significantHarmToSubjects || significantScale,
    notifySubjects: significantHarmToSubjects, // 8.2: scale does not apply
  };
}

interface MalaysiaBreachRecord {
  incidentId: string;
  occurredAt: string;
  clockStartedAt: string;          // DBN Guideline 6.2 trigger
  commissionerDeadlineAt: string;  // clockStartedAt + 72 h
  subjectDeadlineAt: string | null; // commissionerNotifiedAt + 7 days
  affectedCount: number;
  dataCategories: string[];
  notifyCommissioner: boolean;
  notifySubjects: boolean;
  commissionerNotifiedAt: string | null;
  subjectsNotifiedAt: string | null;
}

export async function registerBreach(
  env: Env,
  occurredAt: string,
  clockStartedAt: string,
  affectedCount: number,
  dataCategories: string[],
  assessment: BreachAssessment,
): Promise<MalaysiaBreachRecord> {
  const deadline = new Date(
    new Date(clockStartedAt).getTime() + 72 * 60 * 60 * 1000,
  ).toISOString();

  const record: MalaysiaBreachRecord = {
    incidentId: crypto.randomUUID(),
    occurredAt,
    clockStartedAt,
    commissionerDeadlineAt: deadline,
    subjectDeadlineAt: null,
    affectedCount,
    dataCategories,
    notifyCommissioner: assessment.notifyCommissioner,
    notifySubjects: assessment.notifySubjects,
    commissionerNotifiedAt: null,
    subjectsNotifiedAt: null,
  };

  await env.DB.prepare(
    `INSERT INTO malaysia_breach_log
     (incident_id, occurred_at, clock_started_at, commissioner_deadline_at,
      subject_deadline_at, affected_count, data_categories,
      notify_commissioner, notify_subjects,
      commissioner_notified_at, subjects_notified_at)
     VALUES (?, ?, ?, ?, NULL, ?, ?, ?, ?, NULL, NULL)`,
  ).bind(
    record.incidentId, record.occurredAt, record.clockStartedAt,
    record.commissionerDeadlineAt, record.affectedCount,
    JSON.stringify(record.dataCategories),
    record.notifyCommissioner ? 1 : 0,
    record.notifySubjects ? 1 : 0,
  ).run();

  return record;
}

// Call once the Commissioner notification is actually submitted (not a reminder).
export async function recordCommissionerNotification(
  env: Env,
  incidentId: string,
  notifiedAt: string,
): Promise<void> {
  const subjectDeadline = new Date(
    new Date(notifiedAt).getTime() + 7 * 24 * 60 * 60 * 1000,
  ).toISOString();

  await env.DB.prepare(
    `UPDATE malaysia_breach_log
     SET commissioner_notified_at = ?, subject_deadline_at = ?
     WHERE incident_id = ?`,
  ).bind(notifiedAt, subjectDeadline, incidentId).run();
}
```

---

## Anti-patterns

- **Treating notice as satisfied by English alone, or by either language.** s.7(3) requires the
  national and English languages; log and serve both versions.
- **Assuming a whitelist still controls transfers.** s.129(1) was deleted by Act A1727; assess
  the destination's law/protection under s.129(2) or document a s.129(3) derogation.
- **Treating the 21-day correction window as the whole deadline.** If you cannot comply within
  21 days, give written notice before expiry (s.35(2)) and complete within 14 days after
  expiry (s.35(3)). Refusals also require a s.37(1) notice within 21 days.
- **Assuming processors owe no direct duties.** Processors must comply with the Security
  Principle (s.5(1a), s.9) and appoint a DPO when s.12A thresholds are met.
- **Treating every breach as notifiable to the Commissioner.** Only significant-harm breaches
  are notifiable (DBN Guideline 5.1–5.2), including breaches of significant scale above 1,000
  data subjects (5.3); data-subject notification does not use the scale criterion (8.2).
- **Waiting for "discovery" before starting the 72-hour clock.** The clock runs under DBN
  Guideline 6.1–6.2 from the occurrence, or earlier notice/clear evidence where 6.2 applies.

---

## Gotchas

- **Exemptions:** Act 709 does not apply to the Federal Government or State Governments
  (s.3(1)); personal, family and household processing is exempt (s.45(1)). There is no general
  internal-HR exemption.
- **Registration:** only data controllers in a class specified by ministerial order under
  ss.13–14 must register. Check the current Personal Data Protection (Class of Data Controllers)
  Order rather than assuming every sector is covered.
- **DPO threshold:** s.12A applies above the DPO Guideline 4.2 thresholds (20,000 data
  subjects; 10,000 for sensitive data including financial information; or regular and
  systematic monitoring). It is not universal.
- **Breach threshold:** significant harm includes sensitive data, identity-fraud risk,
  financial loss or property harm, illegal-use risk, or more than 1,000 affected data
  subjects for Commissioner notification.
- **Cloudflare PoP:** Kuala Lumpur (along with Johor Bahru and Kuching) is a Cloudflare PoP.
  The PDPA has no general data-residency mandate, but cross-border transfers must satisfy
  s.129.

---

## Verification

```bash
# 1. Pending correction requests past the 21-day response deadline
wrangler d1 execute DB --command \
  "SELECT id, field_name, deadline_at FROM malaysia_correction_requests
   WHERE status = 'pending' AND deadline_at < datetime('now');"

# 2. Delay-notified corrections past the 14-day completion deadline
wrangler d1 execute DB --command \
  "SELECT id, field_name, final_deadline_at FROM malaysia_correction_requests
   WHERE status = 'delay_notified' AND final_deadline_at < datetime('now');"

# 3. Transfers without a route
wrangler d1 execute DB --command \
  "SELECT * FROM malaysia_transfer_log WHERE approved = 0;"

# 4. Notifiable breaches where the 72-hour Commissioner deadline passed
wrangler d1 execute DB --command \
  "SELECT incident_id, clock_started_at, commissioner_deadline_at
   FROM malaysia_breach_log
   WHERE notify_commissioner = 1 AND commissioner_notified_at IS NULL
     AND commissioner_deadline_at < datetime('now');"

# 5. Subject notices overdue after the Commissioner notification
wrangler d1 execute DB --command \
  "SELECT incident_id, subject_deadline_at FROM malaysia_breach_log
   WHERE notify_subjects = 1 AND subjects_notified_at IS NULL
     AND subject_deadline_at IS NOT NULL AND subject_deadline_at < datetime('now');"

# 6. Active sensitive-data bases by category
wrangler d1 execute DB --command \
  "SELECT data_subject_id, statutory_condition, categories
   FROM malaysia_sensitive_consent WHERE revoked_at IS NULL;"
```

---

## Related

- `singapore-pdpa-workers-d1.md`
- `indonesia-pdp-law-workers-d1.md`
- `philippines-dpa-workers-d1.md`
- `cross-border-data-transfer-mechanisms.md`
- `data-retention-automated-deletion-workers.md`

---

## Sources

- Personal Data Protection Act 2010 (Act 709), reprint as at 15 September 2026:
  https://pdp.gov.my/wp-content/uploads/2026/10/Akta-709-cetakan-semula-2026-BI.pdf
- Personal Data Protection (Amendment) Act 2024 (Act A1727):
  https://pdp.gov.my/wp-content/uploads/2024/10/Act-A1727.pdf
- JPDP, Personal Data Protection (Amendment) Act 2024 page:
  https://www.pdp.gov.my/en/akta/personal-data-protection-amendment-act-2024/
- JPDP, Guidelines on the Appointment of Data Protection Officer (2025):
  https://www.pdp.gov.my/wp-content/uploads/2025/08/GP_DPO_ENG.pdf
- JPDP, Guidelines on Data Breach Notification (2025):
  https://www.pdp.gov.my/wp-content/uploads/2025/08/GP_DBN_ENG.pdf
- JPDP, Guidelines on Cross Border Personal Data Transfer (2025):
  https://www.pdp.gov.my/wp-content/uploads/2025/08/GP_CBPDT_EN.pdf
- JPDP, registration of data controllers:
  https://www.pdp.gov.my/en/registration-of-data-controller/
- JPDP, FAQ:
  https://www.pdp.gov.my/en/faq/
- Cloudflare, global network map:
  https://www.cloudflare.com/network/
- Cloudflare D1:
  https://developers.cloudflare.com/d1/
