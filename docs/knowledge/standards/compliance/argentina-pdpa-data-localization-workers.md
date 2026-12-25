# Argentina PDPA Data Localization — Cloudflare Workers D1

Date: 2026-08-23
Author: example.com
Status: production

---

## Status correction

Earlier revisions of this card stated that Argentina's "2021–2024 reform proposals" impose
transfer restrictions, that all data subject rights must be satisfied within 5 business days,
that "automated personal-data files" must be registered, that fines reach ~ARS 3 million under
a statutory scale, that an "AAIP Cybersecurity Breach Guidance (2023)" recommends 72-hour
breach notification, that Cloudflare's Data Localization Suite can pin D1 and KV to specific
regions, and that there is no Buenos Aires PoP. Corrected on 2026-12-25 against Law 25,326,
Decree 1558/2001, AAIP texts and Cloudflare documentation:

- **No general data-localisation mandate:** Law 25,326 does not require personal data to be
  stored or processed in Argentina. It regulates international transfers (Art. 12), requires
  registration of qualifying files (Art. 21) and imposes security measures (Art. 9). Reform
  proposals are not law.
- **Rights clocks:** access must be answered within **10 calendar days** of formal intimation
  (Art. 14(2)) and is free at intervals of not less than **six months** unless legitimate
  interest is shown (Art. 14(3)). Rectification, update and suppression must be carried out
  within **5 business days** of the claim (Art. 16(2)), with notification to assignees within
  5 business days (Art. 16(4)). Art. 27(3) lets a data subject request removal or blocking
  from advertising data banks at any time, with no fixed deadline.
- **Registration (Art. 21):** public files and private files "destined to provide reports"
  must be registered with the RNBD administered by the DNPDP within AAIP; Decree 1558/2001
  Art. 1 defines private report files as those exceeding exclusively personal use or meant for
  cession or transfer of personal data. Not every automated file is registrable.
- **Transfers (Art. 12):** transfers to countries or international organisations without
  adequate protection are prohibited; Art. 12(2) provides only five exceptions (international
  judicial cooperation; medical data exchange for treatment or epidemiological research;
  banking/stock-exchange transfers; international treaties; intelligence cooperation against
  organised crime, terrorism and drug trafficking). Decree 1558/2001 Art. 12 adds explicit
  consent and public-register exceptions and allows adequacy to derive from law,
  self-regulation or contractual clauses. AAIP model clauses are set out in Disposición
  60-E/2016 (as amended by Resolution 34/2019), Resolution 198/2023 (RIPD) and Resolution
  188/2026 (Convention 108); non-model clauses must be submitted to AAIP within 30 calendar
  days of signature. The AAIP adequate-country list is the EU/EEA, UK, Switzerland, Guernsey,
  Jersey, Isle of Man, Faroe Islands, Andorra, New Zealand, Uruguay, Canada (private sector
  only) and Israel (automated processing only); Japan and South Korea are not listed.
- **Sanctions (Art. 31):** apercibimiento, suspensión, multa of ARS 1,000–100,000, clausura or
  cancelación. Resolución AAIP 126/2024 classifies infractions and grading; Resolución AAIP
  244/2022 caps multiple fines for the same conduct at ARS 3M/10M/15M.
- **Breach notification:** Law 25,326 creates no general security-breach notification duty.
  The 72-hour and reasonable-period proposals exist only in pending reform bills
  (3397-D-2026 and 1751-D-2026); the earlier citation to "AAIP Cybersecurity Breach Guidance
  (2023)" could not be verified and is withdrawn.
- **Cloudflare:** Data Localization Suite does not pin D1 or KV storage to regions. D1
  jurisdiction constraints support only `eu`, `fedramp` and `us`, chosen at creation (location
  hints are not guarantees); Workers KV has no jurisdictional storage restriction. Regional
  Services restricts which data centres decrypt and process HTTPS traffic for supported
  managed regions (Brazil is listed; Argentina is not), not D1/KV storage. Cloudflare's
  network includes Buenos Aires and Córdoba, Argentina.
- **Reform status (December 2026):** no reform has been enacted; the 2023 draft lost
  parliamentary status and 2026 bills (including 1751-D-2026 and 3397-D-2026) remain in
  committee without an opinion.

---

## Symptom / Use-case

Your service stores or processes personal data of Argentine residents. Argentina's Personal
Data Protection Law (Ley 25.326 — PDPA) regulates international transfers, registration of
qualifying databases with the Agencia de Acceso a la Información Pública (AAIP), security
measures and habeas data rights. Argentina has **no general data-localisation mandate**, so
you do not need a dedicated origin server in Argentina; you must instead enforce transfer
controls, honour rights requests within their statutory clocks, and keep registration and
audit evidence — all from Cloudflare Workers.

---

## Context

Argentina's Law 25,326 (2000) earned EU adequacy status (Decision 2003/490/EC, revalidated in
January 2024). Key obligations:

- **Sensitive data** (Arts. 2 and 7): racial or ethnic origin, political opinions, religious,
  philosophical or moral convictions, union membership, health, and sexual life. Sensitive
  data may be collected only where general-interest reasons are authorised by law or for
  non-identifiable statistical or scientific purposes (Art. 7(2)); forming files that reveal
  sensitive data is prohibited except the narrow Art. 7(3) exceptions. Criminal-record data
  is restricted to competent public authorities (Art. 7(4)).
- **Data subject rights**: access within **10 calendar days** of formal intimation (Art.
  14(2)), free at intervals of not less than **six months** unless legitimate interest is
  shown (Art. 14(3)); rectification, update and suppression within **5 business days** of
  the claim (Art. 16(2)), with assignee notification within 5 business days (Art. 16(4)).
- **Database registration** (Art. 21; Decree 1558/2001 Art. 1): public files and private files
  destined to provide reports (those exceeding exclusively personal use or meant for cession
  or transfer) must be registered with the RNBD administered by the DNPDP within AAIP.
- **Cross-border transfers** (Art. 12): prohibited to countries or international organisations
  without adequate protection unless an Art. 12(2) exception applies or Decree 1558/2001
  Art. 12 is satisfied (explicit consent, public-register exception, or adequacy derived from
  law, self-regulation or contractual clauses).
- **Security** (Art. 9): controllers must adopt technical and organisational measures
  appropriate to the risk. There is no general breach-notification duty.
- **Sanctions** (Art. 31): warning, suspension, fine of ARS 1,000–100,000, closure or
  cancellation, graded by Resolución AAIP 126/2024.

Reform status: no reform has been enacted as of December 2026. The 2023 draft lost
parliamentary status; bills 1751-D-2026 and 3397-D-2026 remain in committee without an
opinion. Pending proposals would add breach notification (72 hours in 3397-D-2026) and other
GDPR-aligned rules, but they are not law.

Cloudflare's Data Localization Suite is not a storage-pinning tool for D1 or KV: D1 supports
jurisdiction constraints only for `eu`, `fedramp` and `us` (set at creation; location hints
are not guarantees), Workers KV has no jurisdictional storage restriction, and Regional
Services (which restricts which data centres decrypt/process HTTPS traffic) covers supported
managed regions — Brazil is listed, Argentina is not. Cloudflare's network includes PoPs in
Buenos Aires and Córdoba.

---

## 1. Sensitive Data Gate (Arts. 7 and 7(2))

Argentine law treats racial or ethnic origin, political opinions, religious/philosophical/moral
convictions, union membership, health and sexual life as sensitive. Consent alone is not a
lawful basis: Art. 7(2) requires general-interest reasons authorised by law or non-identifiable
statistical/scientific purposes, and Art. 7(3) prohibits files revealing sensitive data except
its narrow exceptions.

```typescript
// workers/argentina-sensitive-gate.ts
import { Env } from './types';

const SENSITIVE_CATEGORIES = [
  'racial_ethnic_origin',
  'political_opinion',
  'religious_belief',
  'philosophical_moral_conviction',
  'union_membership',
  'health',
  'sexual_life',
] as const;
type SensitiveCategory = typeof SENSITIVE_CATEGORIES[number];

interface SensitiveProcessingRecord {
  userId: string;
  category: SensitiveCategory;
  statutoryBasis: string;  // law authorising general-interest processing, or 'non_identifiable_statistics'
  grantedAt: string;       // ISO-8601
  ipAddress: string;
  userAgent: string;
  noticeText: string;      // verbatim text shown to user
}

export async function recordSensitiveProcessing(
  env: Env,
  userId: string,
  category: SensitiveCategory,
  statutoryBasis: string,
  noticeText: string,
  request: Request,
): Promise<void> {
  const record: SensitiveProcessingRecord = {
    userId,
    category,
    statutoryBasis,
    grantedAt: new Date().toISOString(),
    ipAddress: request.headers.get('CF-Connecting-IP') ?? 'unknown',
    userAgent: request.headers.get('User-Agent') ?? 'unknown',
    noticeText,
  };

  await env.DB.prepare(
    `INSERT INTO argentina_sensitive_processing_log
     (user_id, category, statutory_basis, granted_at, ip_address, user_agent, notice_text)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    record.userId, record.category, record.statutoryBasis, record.grantedAt,
    record.ipAddress, record.userAgent, record.noticeText,
  ).run();
}

export async function hasSensitiveBasis(
  env: Env,
  userId: string,
  category: SensitiveCategory,
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT 1 FROM argentina_sensitive_processing_log
     WHERE user_id = ? AND category = ? AND revoked_at IS NULL
     ORDER BY granted_at DESC LIMIT 1`,
  ).bind(userId, category).first();
  return row !== null;
}
```

---

## 2. Data Subject Rights — Statutory Clocks (10 Calendar Days / 5 Business Days)

Art. 14(2) gives **10 calendar days** from formal intimation to answer access requests;
Art. 16(2) gives **5 business days** for rectification, update or suppression. A D1-backed
queue tracks open requests and fires an alert when the deadline approaches.

```typescript
// workers/argentina-dsr-tracker.ts
interface DSRRequest {
  id: string;
  userId: string;
  requestType: 'access' | 'rectification' | 'update' | 'deletion' | 'confidentiality';
  receivedAt: string;
  deadlineAt: string;   // access: 10 calendar days; others: 5 Argentine business days
  status: 'pending' | 'in_progress' | 'completed' | 'denied';
}

function addCalendarDays(from: Date, days: number): Date {
  const result = new Date(from);
  result.setDate(result.getDate() + days);
  return result;
}

function addArgentinaBusinessDays(from: Date, days: number): Date {
  // Argentine public holidays not enumerated here — maintain a holiday table
  const result = new Date(from);
  let added = 0;
  while (added < days) {
    result.setDate(result.getDate() + 1);
    const dow = result.getDay(); // 0=Sun, 6=Sat
    if (dow !== 0 && dow !== 6) added++;
  }
  return result;
}

export async function openDSRRequest(
  env: Env,
  userId: string,
  requestType: DSRRequest['requestType'],
): Promise<string> {
  const id = crypto.randomUUID();
  const now = new Date();
  const deadline = requestType === 'access'
    ? addCalendarDays(now, 10)                // Art. 14(2)
    : addArgentinaBusinessDays(now, 5);       // Art. 16(2)

  await env.DB.prepare(
    `INSERT INTO argentina_dsr_requests
     (id, user_id, request_type, received_at, deadline_at, status)
     VALUES (?, ?, ?, ?, ?, 'pending')`,
  ).bind(id, userId, requestType, now.toISOString(), deadline.toISOString()).run();

  return id;
}

// Scheduled handler — run every 6 hours via Cron Trigger
export async function checkDSRDeadlines(env: Env): Promise<void> {
  const warnAt = new Date(Date.now() + 24 * 60 * 60 * 1000).toISOString(); // 24 h warning
  const { results } = await env.DB.prepare(
    `SELECT id, user_id, request_type, deadline_at FROM argentina_dsr_requests
     WHERE status IN ('pending','in_progress') AND deadline_at <= ?`,
  ).bind(warnAt).all<Pick<DSRRequest,'id'|'userId'|'requestType'|'deadlineAt'>>();

  for (const row of results) {
    await env.ALERTS_QUEUE.send({
      type: 'argentina_dsr_deadline_warning',
      requestId: row.id,
      userId: row.user_id,
      requestType: row.request_type,
      deadlineAt: row.deadline_at,
    });
  }
}
```

---

## 3. Cross-Border Transfer Guard (Art. 12)

Art. 12 prohibits transfers to countries or international organisations without "adequate"
protection unless an Art. 12(2) exception applies or Decree 1558/2001 Art. 12 is satisfied
(explicit consent, public-register exception, or adequacy derived from law, self-regulation
or contractual clauses). Maintain the AAIP adequate-country list and block or log any
transfer that falls outside it and lacks a safeguard.

```typescript
// workers/argentina-transfer-guard.ts
// AAIP adequate-country list (Disposición DNPDP 60/2016 as amended by Resolution AAIP 34/2019):
// EU/EEA member states, UK, Switzerland, Guernsey, Jersey, Isle of Man, Faroe Islands,
// Andorra, New Zealand, Uruguay, Canada (private sector only), Israel (automated processing
// only). Japan and South Korea are NOT listed.
const ADEQUATE_COUNTRIES = new Set([
  'AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE',
  'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE',
  'IS', 'LI', 'NO',
  'GB', 'CH', 'GG', 'JE', 'IM', 'FO', 'AD', 'NZ', 'UY', 'CA', 'IL',
]);

export type TransferSafeguard =
  | 'art12_exception'         // Art. 12(2)(a)-(e)
  | 'explicit_consent'        // Decree 1558/2001 Art. 12
  | 'aaip_model_clauses'      // Disp. 60/2016, Res. 198/2023, Res. 188/2026
  | 'aaip_approved_clauses';  // non-model clauses submitted to AAIP within 30 days of signature

export async function guardCrossBorderTransfer(
  env: Env,
  dataSubjectId: string,
  destinationCountry: string,
  dataCategories: string[],
  safeguard?: TransferSafeguard,
): Promise<{ allowed: boolean; reason: string }> {
  let allowed: boolean;
  let reason: string;

  if (ADEQUATE_COUNTRIES.has(destinationCountry)) {
    allowed = true;
    reason = 'destination_has_adequate_protection';
  } else if (safeguard) {
    allowed = true;
    reason = safeguard;
  } else {
    allowed = false;
    reason = 'no_legal_basis_for_transfer';
  }

  await env.DB.prepare(
    `INSERT INTO argentina_transfer_log
     (data_subject_id, destination_country, data_categories, timestamp, allowed, reason)
     VALUES (?, ?, ?, ?, ?, ?)`,
  ).bind(
    dataSubjectId,
    destinationCountry,
    JSON.stringify(dataCategories),
    new Date().toISOString(),
    allowed ? 1 : 0,
    reason,
  ).run();

  return { allowed, reason };
}
```

---

## 4. AAIP Database Registration Helper (Art. 21)

Art. 21 and Decree 1558/2001 Art. 1 require registration of public files and private files
destined to provide reports (those exceeding exclusively personal use or meant for cession or
transfer of personal data) with the RNBD, administered by the DNPDP within AAIP. This helper
keeps a machine-readable registry mirroring the AAIP form fields and exports a submission
artefact.

```typescript
// workers/argentina-aaip-registry.ts
interface AaipDatabaseRecord {
  registrationId: string;
  databaseName: string;
  purpose: string;
  dataCategories: string[];
  recipientTypes: string[];
  internationalTransfers: boolean;
  securityMeasures: string[];
  ownerName: string;
  ownerCuit: string;   // Tax ID
  createdAt: string;
  lastReviewedAt: string;
}

export async function registerDatabase(
  env: Env,
  record: Omit<AaipDatabaseRecord, 'registrationId' | 'createdAt' | 'lastReviewedAt'>,
): Promise<string> {
  const id = crypto.randomUUID();
  const now = new Date().toISOString();

  await env.DB.prepare(
    `INSERT INTO aaip_registry
     (id, database_name, purpose, data_categories, recipient_types,
      international_transfers, security_measures, owner_name, owner_cuit,
      created_at, last_reviewed_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id, record.databaseName, record.purpose,
    JSON.stringify(record.dataCategories),
    JSON.stringify(record.recipientTypes),
    record.internationalTransfers ? 1 : 0,
    JSON.stringify(record.securityMeasures),
    record.ownerName, record.ownerCuit, now, now,
  ).run();

  return id;
}

export async function exportAaipSubmission(env: Env): Promise<Response> {
  const { results } = await env.DB.prepare(
    `SELECT * FROM aaip_registry ORDER BY created_at`,
  ).all<AaipDatabaseRecord>();

  return new Response(JSON.stringify({ databases: results, exportedAt: new Date().toISOString() }), {
    headers: { 'Content-Type': 'application/json' },
  });
}
```

---

## 5. Security Incident Logging — No General Breach-Notification Duty

Law 25,326 Art. 9 requires appropriate technical and organisational security measures but
creates no general obligation to notify AAIP or data subjects of a breach. Pending reform
bills would add notification (3397-D-2026 proposes 72 hours; 1751-D-2026 a reasonable period),
but neither is law as of December 2026. Log incidents for Art. 9 accountability and notify
AAIP only voluntarily or where another applicable rule requires it.

```typescript
// workers/argentina-incident-log.ts
// No statutory 72-hour deadline exists under Law 25,326 as of December 2026.

interface IncidentEvent {
  incidentId: string;
  detectedAt: string;
  affectedCount: number;
  dataCategories: string[];
  isSensitiveData: boolean;
  containmentActions: string[];
  notifiedAaip: boolean;
}

export async function recordIncident(
  env: Env,
  affectedCount: number,
  dataCategories: string[],
  containmentActions: string[],
): Promise<IncidentEvent> {
  const now = new Date();
  const isSensitiveData = dataCategories.some(c =>
    [
      'racial_ethnic_origin', 'political_opinion', 'religious_belief',
      'philosophical_moral_conviction', 'union_membership', 'health', 'sexual_life',
    ].includes(c),
  );

  const event: IncidentEvent = {
    incidentId: crypto.randomUUID(),
    detectedAt: now.toISOString(),
    affectedCount,
    dataCategories,
    isSensitiveData,
    containmentActions,
    notifiedAaip: false,
  };

  await env.DB.prepare(
    `INSERT INTO argentina_incident_log
     (incident_id, detected_at, affected_count, data_categories,
      is_sensitive_data, containment_actions, notified_aaip)
     VALUES (?, ?, ?, ?, ?, ?, 0)`,
  ).bind(
    event.incidentId, event.detectedAt, event.affectedCount,
    JSON.stringify(event.dataCategories), event.isSensitiveData ? 1 : 0,
    JSON.stringify(event.containmentActions),
  ).run();

  return event;
}
```

---

## Anti-patterns

- **Assuming EU adequacy means no compliance work.** The adequacy decision covers EU→AR
  flows; Argentina's own requirements (transfer rules, registration, security, rights clocks)
  are independent obligations.
- **Skipping AAIP database registration** where Art. 21 applies — Art. 21(3) also prohibits
  holding data of a nature different from what was declared.
- **Using soft-delete for erasure requests.** "Confidentiality" (blocking) is a separate right
  from suppression; both must be tracked separately, and data must be blocked/annotated during
  verification (Art. 16(6)).
- **Hardcoding the adequate-countries list.** AAIP updates the list; keep it in a D1 table
  maintained by your compliance team.
- **Inventing a 72-hour statutory breach deadline or citing non-existent AAIP breach
  guidance.** Law 25,326 has no general breach-notification duty; only pending bills propose
  one.
- **Assuming Cloudflare DLS pins D1/KV storage to a region.** D1 jurisdiction constraints are
  limited to `eu`, `fedramp` and `us`; KV has no jurisdictional storage restriction.

---

## Gotchas

- **Different clocks by right**: access is 10 calendar days from formal intimation (Art.
  14(2)); rectification/update/suppression is 5 business days (Art. 16(2)); assignee
  notification is 5 business days (Art. 16(4)). Art. 27(3) advertising-database removal has no
  statutory deadline.
- **Sensitive categories differ from GDPR**: union membership and racial/ethnic origin are
  sensitive; criminal-record data is restricted to competent public authorities (Art. 7(4))
  rather than listed as sensitive; genetic and biometric data are not enumerated (reform
  proposals would change this).
- **Registration is not universal**: only public files and private files "destined to provide
  reports" under Art. 21 and Decree 1558/2001 Art. 1 are registrable.
- **Cloudflare data locality reality**: D1 jurisdiction constraints only support `eu`,
  `fedramp` and `us`, chosen at creation, and location hints are not guarantees. Workers KV has
  no jurisdictional storage restriction. Regional Services can restrict which data centres
  decrypt and process HTTPS traffic for supported managed regions (Brazil is listed; Argentina
  is not), but that is not a D1/KV storage pin. Cloudflare's network includes PoPs in Buenos
  Aires and Córdoba.
- **No general breach notification**: as of December 2026, notification to AAIP is not a
  general statutory duty under Law 25,326; monitor the pending bills.
- The AAIP can investigate on its own motion; external complaints are not required to trigger
  an audit.

---

## Verification

```bash
# 1. Confirm sensitive-data processing records carry a statutory basis
wrangler d1 execute DB --command \
  "SELECT category, statutory_basis, COUNT(*) AS c FROM argentina_sensitive_processing_log GROUP BY category, statutory_basis;"

# 2. Check for DSR requests past deadline
wrangler d1 execute DB --command \
  "SELECT id, request_type, deadline_at FROM argentina_dsr_requests
   WHERE status NOT IN ('completed','denied')
   AND deadline_at < datetime('now');"

# 3. Verify transfer log has no unauthorised entries
wrangler d1 execute DB --command \
  "SELECT * FROM argentina_transfer_log WHERE allowed = 0;"

# 4. Confirm AAIP registry has at least one entry
wrangler d1 execute DB --command "SELECT COUNT(*) FROM aaip_registry;"
```

---

## Related

- `cross-border-data-transfer-mechanisms.md`
- `data-localization-requirements.md`
- `gdpr-data-subject-rights-api.md`
- `lgpd-brazil-compliance.md`
- `data-retention-automated-deletion-workers.md`

---

## Sources

- Ley 25.326 (Argentina Personal Data Protection Law, 2000), updated text: https://servicios.infoleg.gob.ar/infolegInternet/anexos/60000-64999/64790/texact.htm
- Decreto 1558/2001, updated text: https://www.argentina.gob.ar/normativa/nacional/decreto-1558-2001-70368/actualizacion
- AAIP — international transfers: https://www.argentina.gob.ar/transferencias-internacionales
- AAIP — registration procedures: https://www.argentina.gob.ar/aaip/datospersonales/tramites
- Disposición DNPDP 60/2016 (model clauses, as amended): https://servicios.infoleg.gob.ar/infolegInternet/anexos/265000-269999/267922/texact.htm
- Resolución AAIP 34/2019 (adequate-country list): https://www.argentina.gob.ar/normativa/nacional/norma-320275/texto
- Resolución AAIP 198/2023 (RIPD model clauses): https://servicios.infoleg.gob.ar/infolegInternet/anexos/390000-394999/391538/norma.htm
- Resolución AAIP 188/2026 (Convention 108 model clauses): https://www.argentina.gob.ar/normativa/nacional/norma-432523/texto
- Resolución AAIP 47/2018 (recommended security measures): https://www.argentina.gob.ar/normativa/nacional/norma-312662/texto
- Resolución AAIP 126/2024 (classification and grading of infractions): https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-126-2024-399750/texto
- European Commission — Adequacy decision for Argentina (2003/490/EC): https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32003D0490
- Cloudflare Data Localization Suite: https://developers.cloudflare.com/data-localization/
- Cloudflare Regional Services: https://developers.cloudflare.com/data-localization/regional-services/
- Cloudflare Data Localization compatibility matrix: https://developers.cloudflare.com/data-localization/compatibility/
- Cloudflare region support: https://developers.cloudflare.com/data-localization/region-support/
- Cloudflare D1 data location: https://developers.cloudflare.com/d1/configuration/data-location/
- Cloudflare network locations: https://www.cloudflare.com/network/
