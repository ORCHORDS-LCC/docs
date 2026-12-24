# UAE PDPL Personal Data Protection — Cloudflare Workers

Date: 2026-12-24
Author: example.com
Status: production

---

## Symptom / Use-case

Your service processes personal data of individuals located in the United Arab Emirates, or you are an entity established in the UAE — including free-zone entities that have opted in. Federal Decree-Law No. 45 of 2021 on the Protection of Personal Data (UAE PDPL) applies, with oversight by the UAE Data Office ("the Bureau"). The Decree-Law sets the core obligations — consent or an Article 4 exception for processing, data subject rights (Articles 13–19), cross-border transfer controls (Articles 22–23), breach notification (Article 9), a personal data record (Article 7(4)), and a Data Protection Officer where Article 10 applies — and leaves the violation schedule and administrative penalties to a Council of Ministers decision (Article 26) and operational procedures and periods to Executive Regulations (Article 28) that, as of December 2026, were still pending. Do not import deadline numbers from other laws: the Decree-Law fixes neither a 72-hour breach-reporting clock nor a 30-day response period for data subject requests.

---

## Context

- **Legal basis (Article 4)**: processing is prohibited without the data subject's consent unless one of the enumerated exceptions applies: public interest; data made public by the data subject's own act; legal claims, judicial or security procedures; occupational or preventive medicine, medical diagnosis and health or social care; public health; archival, scientific, historical or statistical purposes; protection of the data subject's interests; employment, social-security or social-protection obligations; performance of a contract with the data subject; other specific legal obligations of the controller; or further cases set by the Executive Regulations. Consent terms are in Article 6 (provable, clear and unambiguous, easy to withdraw).
- **Sensitive Personal Data (Article 1)**: data revealing a person's family, ethnic origin, political or philosophical opinions, religious beliefs, criminal record, biometric data, or health, physical, psychological, mental, genetic or sexual condition, including health-service information. The definition does not list financial or credit data.
- **Data subject rights (Articles 13–19)**: information (13), data portability (14), correction and erasure (15), restriction (16), objection and stop of processing (17), safeguards for automated decisions including profiling (18), and clear channels to contact the controller (19).
- **Cross-border transfers (Articles 22–23)**: transfer outside the UAE is permitted under Article 22 where the destination state has personal data protection legislation or the UAE is party to a bilateral or multilateral agreement covering it; otherwise Article 23 lists the fallbacks — contractual protections, explicit consent, legal claims, contract performance, judicial cooperation, public interest.
- **Breach notification (Article 9)**: on becoming aware of any breach or violation that would prejudice the privacy, confidentiality or security of personal data, the controller must notify the Bureau with the particulars in Article 9(1)(a)–(f) (nature, DPO details, likely effects, corrective measures, supporting documents, and anything else the Bureau requires), and must notify affected data subjects; the processor must notify the controller promptly. The reporting period and measures are to be set by the Executive Regulations (Article 28).
- **Personal data record (Article 7(4))**: maintain a record of controller and DPO details, categories of personal data, authorised accessors, processing times and scope, erasure and modification mechanisms, processing purposes, cross-border movements, and security measures; provide it to the Bureau on request.
- **Data Protection Officer (Article 10)**: mandatory where processing poses a high risk to the confidentiality and privacy of personal data through new technologies or data volume; involves a systematic and comprehensive assessment of sensitive personal data, including profiling and automated processing; or involves a large volume of sensitive personal data. The DPO's contact details must be notified to the Bureau (Article 10(3)).
- **Penalties (Article 26)**: the Council of Ministers, on the Bureau's proposal, decides which acts are violations and the administrative penalties; the Bureau imposes them (Article 24(3), Article 9(4)). The Decree-Law itself does not publish fine amounts.
- **Executive Regulations (Article 28)**: required within six months of promulgation; as of December 2026, public commentary reports that they have not yet been issued. Confirm the status on the official legislation portal before coding operational deadlines.

---

## 1. Consent and Article 4 Lawful-Basis Logging

Record either consent (Article 6) or one of the Article 4 exceptions for every processing purpose; keep the evidence for whichever basis is claimed.

```typescript
// workers/uae-pdpl-consent.ts
import { Env } from './types';

type UaePdplBasis =
  | 'consent'
  | 'public_interest'
  | 'publicly_available'
  | 'legal_claims'
  | 'medical'
  | 'public_health'
  | 'archival_research'
  | 'data_subject_interests'
  | 'employment_social_security'
  | 'contract'
  | 'legal_obligation';

interface UaePdplConsentRecord {
  id: string;
  dataSubjectId: string;
  purpose: string;
  basis: UaePdplBasis;
  consentText: string | null;  // required when basis === 'consent' (Article 6)
  grantedAt: string;
  revokedAt: string | null;
  ipAddress: string;
  language: string;
}

export async function recordUaePdplLegalBasis(
  env: Env,
  dataSubjectId: string,
  purpose: string,
  basis: UaePdplBasis,
  consentText: string | null,
  request: Request,
): Promise<string> {
  if (basis === 'consent' && !consentText) {
    throw new Error('UAE PDPL: consent text is required when basis is consent');
  }

  const id = crypto.randomUUID();
  const lang = request.headers.get('Accept-Language')?.split(',')[0] ?? 'en';

  await env.DB.prepare(
    "INSERT INTO uae_pdpl_legal_basis " +
    "(id, data_subject_id, purpose, basis, consent_text, " +
    "granted_at, revoked_at, ip_address, language) " +
    "VALUES (?, ?, ?, ?, ?, datetime('now'), NULL, ?, ?)",
  ).bind(
    id, dataSubjectId, purpose, basis, consentText,
    request.headers.get('CF-Connecting-IP') ?? 'unknown', lang,
  ).run();

  return id;
}

export async function revokeUaePdplConsent(
  env: Env,
  dataSubjectId: string,
  purpose: string,
): Promise<void> {
  await env.DB.prepare(
    "UPDATE uae_pdpl_legal_basis " +
    "SET revoked_at = datetime('now') " +
    "WHERE data_subject_id = ? AND purpose = ? " +
    "AND basis = 'consent' AND revoked_at IS NULL",
  ).bind(dataSubjectId, purpose).run();
}

export async function hasValidUaePdplBasis(
  env: Env,
  dataSubjectId: string,
  purpose: string,
): Promise<boolean> {
  const row = await env.DB.prepare(
    "SELECT basis FROM uae_pdpl_legal_basis " +
    "WHERE data_subject_id = ? AND purpose = ? AND revoked_at IS NULL " +
    "LIMIT 1",
  ).bind(dataSubjectId, purpose).first<{ basis: UaePdplBasis }>();

  return row !== null;
}
```

---

## 2. Cross-Border Transfer Controls (Articles 22–23)

Article 22 permits transfer where the destination state has personal data protection legislation or the UAE has a bilateral or multilateral agreement with it. Where neither applies, Article 23 allows transfer under contractual protections, explicit consent, legal claims, contract performance, judicial cooperation, or the public interest. Record the mechanism and the supporting evidence for each destination; do not substitute the EU adequacy list.

```typescript
// workers/uae-pdpl-cross-border.ts
import { Env } from './types';

type UaeTransferMechanism =
  | 'adequate_legislation'
  | 'bilateral_agreement'
  | 'contractual_safeguards'
  | 'explicit_consent'
  | 'legal_claims'
  | 'contract_performance'
  | 'judicial_cooperation'
  | 'public_interest';

interface UaeCrossBorderRecord {
  id: string;
  dataSubjectId: string;
  destinationCountry: string;
  destinationEntity: string;
  mechanism: UaeTransferMechanism;
  contractReference: string | null;
  consentRecordId: string | null;
  transferredAt: string;
  dataCategories: string[];
}

export async function recordUaeCrossBorderTransfer(
  env: Env,
  record: Omit<UaeCrossBorderRecord, 'id'>,
): Promise<string> {
  if ((record.mechanism === 'contractual_safeguards' || record.mechanism === 'contract_performance') &&
      !record.contractReference) {
    throw new Error('UAE PDPL: contract reference is required for this transfer mechanism');
  }
  if (record.mechanism === 'explicit_consent' && !record.consentRecordId) {
    throw new Error('UAE PDPL: consent record is required for explicit-consent transfers');
  }

  const id = crypto.randomUUID();

  await env.DB.prepare(
    "INSERT INTO uae_pdpl_cross_border_transfers " +
    "(id, data_subject_id, destination_country, destination_entity, " +
    "mechanism, contract_reference, consent_record_id, " +
    "transferred_at, data_categories) " +
    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
  ).bind(
    id, record.dataSubjectId, record.destinationCountry,
    record.destinationEntity, record.mechanism,
    record.contractReference, record.consentRecordId,
    record.transferredAt, JSON.stringify(record.dataCategories),
  ).run();

  return id;
}

// Edge guard: block transfers without a recorded Article 22 or Article 23 mechanism
export async function checkUaeTransferAllowed(
  env: Env,
  dataSubjectId: string,
  destinationCountry: string,
): Promise<boolean> {
  const row = await env.DB.prepare(
    "SELECT 1 FROM uae_pdpl_cross_border_transfers " +
    "WHERE data_subject_id = ? AND destination_country = ? LIMIT 1",
  ).bind(dataSubjectId, destinationCountry).first();

  return row !== null;
}
```

---

## 3. Data Subject Rights Workflow (Articles 13–19)

Track requests against Articles 13–19: information, portability, correction and erasure, restriction, objection, and automated-decision review. The Decree-Law sets no single response period for these requests — Article 15 requires correction "without undue delay" and Article 28 leaves procedures to the Executive Regulations — so run an internal SLA (30 calendar days below) and record the ground for any refusal (for Article 13 requests, see Article 13(3)).

```typescript
// workers/uae-pdpl-dsr.ts
type UaePdplRight =
  | 'information' | 'portability' | 'correction_or_erasure' | 'restriction'
  | 'objection' | 'automated_decision_review';

interface UaePdplDsrTicket {
  id: string;
  dataSubjectId: string;
  right: UaePdplRight;
  receivedAt: string;
  deadlineAt: string;  // internal service target (30 calendar days), not a statutory period
  status: 'open' | 'completed' | 'denied' | 'extended';
  denialReason: string | null;
  extendedDeadlineAt: string | null;
}

export async function openUaePdplRequest(
  env: Env,
  dataSubjectId: string,
  right: UaePdplRight,
): Promise<UaePdplDsrTicket> {
  const id = crypto.randomUUID();
  const now = new Date();
  // Internal SLA; revisit when the Executive Regulations fix a statutory period.
  const deadline = new Date(now.getTime() + 30 * 86_400_000);

  await env.DB.prepare(
    "INSERT INTO uae_pdpl_dsr " +
    "(id, data_subject_id, right, received_at, deadline_at, status) " +
    "VALUES (?, ?, ?, ?, ?, 'open')",
  ).bind(id, dataSubjectId, right, now.toISOString(), deadline.toISOString()).run();

  return { id, dataSubjectId, right, receivedAt: now.toISOString(),
    deadlineAt: deadline.toISOString(), status: 'open',
    denialReason: null, extendedDeadlineAt: null };
}

export async function alertUaePdplDeadlines(env: Env): Promise<void> {
  const horizon = new Date(Date.now() + 3 * 86_400_000).toISOString();
  const { results } = await env.DB.prepare(
    "SELECT id, data_subject_id, right, " +
    "COALESCE(extended_deadline_at, deadline_at) AS due " +
    "FROM uae_pdpl_dsr " +
    "WHERE status IN ('open','extended') AND due <= ?",
  ).bind(horizon).all<{ id: string; data_subject_id: string; right: string; due: string }>();

  for (const r of results) {
    await env.ALERTS_QUEUE.send({ type: 'uae_pdpl_deadline_warning', ...r });
  }
}
```

---

## 4. Breach Notification (Article 9)

Article 9 runs from the moment the controller becomes aware of a breach or violation that would prejudice the privacy, confidentiality or security of personal data. Notify the Bureau with the Article 9(1) particulars and notify affected data subjects (Article 9(2)); the processor must notify the controller promptly (Article 9(3)). Because the reporting period is still to be set by the Executive Regulations (Article 28), the code below uses an internal 24-hour target for the Bureau notification and keeps the Article 9(1) fields alongside the record.

```typescript
// workers/uae-pdpl-breach.ts
type UaeBreachSeverity = 'low' | 'medium' | 'high' | 'critical';

interface UaePdplBreachRecord {
  id: string;
  discoveredAt: string;
  bureauNotifyTargetAt: string;   // internal 24-hour target; statutory period pending the Executive Regulations
  nature: string;
  dpoDetails: string;
  potentialEffects: string;
  correctiveMeasures: string;
  supportingDocuments: string[];
  dataCategories: string[];
  approximateSubjectCount: number;
  severity: UaeBreachSeverity;
  bureauNotifiedAt: string | null;
  subjectsNotifiedAt: string | null;
  status: 'open' | 'bureau_notified' | 'subjects_notified' | 'closed';
}

export async function openUaePdplBreach(
  env: Env,
  breach: Omit<UaePdplBreachRecord, 'id' | 'bureauNotifyTargetAt'>,
): Promise<string> {
  const id = crypto.randomUUID();
  const target = new Date(new Date(breach.discoveredAt).getTime() + 24 * 3_600_000).toISOString();

  await env.DB.prepare(
    "INSERT INTO uae_pdpl_breaches " +
    "(id, discovered_at, bureau_notify_target_at, nature, dpo_details, " +
    "potential_effects, corrective_measures, supporting_documents, " +
    "data_categories, approximate_subject_count, severity, " +
    "bureau_notified_at, subjects_notified_at, status) " +
    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, NULL, 'open')",
  ).bind(
    id, breach.discoveredAt, target, breach.nature, breach.dpoDetails,
    breach.potentialEffects, breach.correctiveMeasures,
    JSON.stringify(breach.supportingDocuments),
    JSON.stringify(breach.dataCategories),
    breach.approximateSubjectCount, breach.severity,
  ).run();

  await env.ALERTS_QUEUE.send({
    type: 'uae_pdpl_breach_notify_due',
    breachId: id,
    bureauNotifyTarget: target,
    severity: breach.severity,
  });

  return id;
}

export async function markUaeBureauNotified(
  env: Env,
  breachId: string,
): Promise<void> {
  await env.DB.prepare(
    "UPDATE uae_pdpl_breaches SET bureau_notified_at = datetime('now'), " +
    "status = 'bureau_notified' WHERE id = ?",
  ).bind(breachId).run();
}

export async function markUaeSubjectsNotified(
  env: Env,
  breachId: string,
): Promise<void> {
  await env.DB.prepare(
    "UPDATE uae_pdpl_breaches SET subjects_notified_at = datetime('now'), " +
    "status = 'subjects_notified' WHERE id = ?",
  ).bind(breachId).run();
}
```

---

## 5. Personal Data Record (Article 7(4))

Controllers must maintain the personal data record required by Article 7(4) — controller and DPO details, data categories, authorised accessors, processing times and scope, erasure and modification mechanisms, purposes, cross-border movements, and security measures — and provide it to the Bureau on request.

```typescript
// workers/uae-pdpl-record.ts
interface UaePdplRecordEntry {
  id: string;
  processingActivity: string;
  purpose: string;
  legalBasis: string;
  dataCategories: string[];
  dataSubjectCategories: string[];
  recipientCategories: string[];
  retentionPeriod: string;       // ISO-8601 duration
  crossBorderTransfers: string[];
  securityMeasures: string;
  createdAt: string;
  updatedAt: string;
}

export async function upsertUaePdplRecord(
  env: Env,
  entry: Omit<UaePdplRecordEntry, 'id' | 'createdAt' | 'updatedAt'>,
): Promise<string> {
  const existing = await env.DB.prepare(
    "SELECT id FROM uae_pdpl_record WHERE processing_activity = ? LIMIT 1",
  ).bind(entry.processingActivity).first<{ id: string }>();

  if (existing) {
    await env.DB.prepare(
      "UPDATE uae_pdpl_record " +
      "SET purpose = ?, legal_basis = ?, data_categories = ?, " +
      "recipient_categories = ?, retention_period = ?, " +
      "cross_border_transfers = ?, security_measures = ?, " +
      "updated_at = datetime('now') WHERE id = ?",
    ).bind(
      entry.purpose, entry.legalBasis,
      JSON.stringify(entry.dataCategories),
      JSON.stringify(entry.recipientCategories),
      entry.retentionPeriod,
      JSON.stringify(entry.crossBorderTransfers),
      entry.securityMeasures, existing.id,
    ).run();
    return existing.id;
  }

  const id = crypto.randomUUID();
  await env.DB.prepare(
    "INSERT INTO uae_pdpl_record " +
    "(id, processing_activity, purpose, legal_basis, data_categories, " +
    "data_subject_categories, recipient_categories, retention_period, " +
    "cross_border_transfers, security_measures, created_at, updated_at) " +
    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'), datetime('now'))",
  ).bind(
    id, entry.processingActivity, entry.purpose, entry.legalBasis,
    JSON.stringify(entry.dataCategories),
    JSON.stringify(entry.dataSubjectCategories),
    JSON.stringify(entry.recipientCategories),
    entry.retentionPeriod,
    JSON.stringify(entry.crossBorderTransfers),
    entry.securityMeasures,
  ).run();

  return id;
}
```

---

## Anti-patterns

- **Importing GDPR deadlines.** Neither a 72-hour breach clock nor a 30-day DSR window appears in Decree-Law No. 45 of 2021; breach reporting (Article 9) and request procedures are left to the Executive Regulations (Article 28). Set internal SLAs and revisit them when the Executive Regulations are issued.
- **Using GDPR lawful bases wholesale.** Article 4 has its own list of exceptions; legitimate interests in the GDPR sense is not one of them.
- **Applying the EU adequacy list as a proxy.** Article 22 asks whether the destination state has data protection legislation or an agreement with the UAE; Article 23 lists the fallbacks.
- **Treating the DPO as optional where Article 10 applies.** A DPO is mandatory for high-risk processing, systematic assessment of sensitive data (including profiling and automated processing), and large-volume sensitive data.
- **Skipping notification of affected data subjects.** Article 9(2) requires it in addition to the Bureau notification.
- **Assuming free-zone entities are always exempt.** DIFC and ADGM have their own data protection laws (DIFC DPL 2020, ADGM DPP 2021) that operate in parallel; entities processing data of persons outside the free zone may face dual obligations.

---

## Gotchas

- DIFC (Dubai International Financial Centre) and ADGM (Abu Dhabi Global Market) operate their own regulatory frameworks; the Federal UAE PDPL does not apply within those zones to their registered entities, but may apply to cross-border processing.
- The Article 1 definition of Sensitive Personal Data covers family and ethnic origin, political or philosophical opinions, religious beliefs, criminal record, biometric data, and health, psychological, genetic or sexual condition. It does not list financial or credit data — do not assume that is sensitive without checking the Executive Regulations.
- The Article 7(4) record must be produced to the Bureau on request.
- Article 10(3) requires notifying the Bureau of the DPO's contact details.
- Violations and administrative penalties are set by a Council of Ministers decision under Article 26; check the official portal for the current decision rather than quoting fixed amounts.
- The Executive Regulations (Article 28) were still pending as of December 2026; monitor the official legislation portal.

---

## Verification

```bash
# 1. Processing activities without valid legal basis records
wrangler d1 execute DB --command \
  "SELECT purpose, COUNT(*) AS total FROM uae_pdpl_legal_basis
   WHERE revoked_at IS NULL GROUP BY purpose ORDER BY total DESC;"

# 2. Cross-border transfers by mechanism
wrangler d1 execute DB --command \
  "SELECT destination_country, mechanism, COUNT(*) AS total
   FROM uae_pdpl_cross_border_transfers
   GROUP BY destination_country, mechanism;"

# 3. Open DSR tickets near the internal SLA deadline
wrangler d1 execute DB --command \
  "SELECT id, right, deadline_at FROM uae_pdpl_dsr
   WHERE status IN ('open','extended')
   AND deadline_at <= datetime('now', '+3 days');"

# 4. Breach notification compliance check
wrangler d1 execute DB --command \
  "SELECT id, discovered_at, bureau_notify_target_at, bureau_notified_at,
          subjects_notified_at, severity
   FROM uae_pdpl_breaches
   WHERE bureau_notified_at IS NULL ORDER BY discovered_at DESC;"

# 5. Personal data record count and last update
wrangler d1 execute DB --command \
  "SELECT processing_activity, updated_at FROM uae_pdpl_record
   ORDER BY updated_at DESC LIMIT 20;"
```

---

## Related

- `cross-border-data-transfer-mechanisms.md`
- `gdpr-international-transfers-schrems2.md`
- `gdpr-breach-notification-72h.md`
- `gdpr-article-30-ropa-automation.md`
- `saudi-arabia-pdpl-workers-implementation.md`

---

## Sources

- Federal Decree-Law No. 45 of 2021 on the Protection of Personal Data (official legislation portal): https://uaelegislation.gov.ae/en/legislations/1972
- UAE Government — Data protection laws: https://u.ae/about-the-uae/digital-uae/data/data-protection-laws
- UAE Cabinet — approval of the Personal Data Protection Law: https://uaecabinet.ae/en/details/news/uae-cabinet-approves-federal-decree-law-on-personal-data-protection
- Cloudflare Workers D1 docs: https://developers.cloudflare.com/d1/
