# Turkey KVKK — Cloudflare Workers & D1 Personal Data Processing

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Earlier revisions of this card claimed that cross-border transfers required the destination
to appear on a "Turkish adequacy list" or a Board-approved undertaking, that legitimate
interest was not an enumerated lawful basis, that the KVKK Board could extend the 30-day data
subject response period by another 30 days, that VERBIS registration had to be renewed
annually with a TRY 25 million threshold, and that non-registration could result in a fine of
"TRY 1,964,456 (2024 threshold)". Corrected on 2026-12-25 against Law No. 6698 (as amended by
Law No. 7499, 2 March 2024, effective 1 June 2024) and KVKK texts:

- **Cross-border transfers (Art. 9)** require an Art. 5 or Art. 6 processing condition plus an
  **adequacy decision (yeterlilik kararı)** published by the Board in the Official Gazette
  (reviewed at least every four years). No adequacy decision had been published as of 2026.
  Absent an adequacy decision, the controller must rely on one of Art. 9(4)'s safeguards:
  a non-treaty international agreement with Board permission; Board-approved binding
  corporate rules (BCRs); the **Board-published standard contract**, notified to the Authority
  **within five business days** of signature (Art. 9(5)); or a written undertaking with Board
  permission. Art. 9(6) lists incidental derogations (including explicit consent after risk
  information, contract performance, vital interests and public registers). The
  Cross-Border Transfer Regulation is in the Official Gazette of 10 July 2024 No. 32598. EU
  SCCs do not substitute for the Turkish standard contract.
- **Lawful bases (Art. 5(2))** do include legitimate interest (f); there is no "official duty"
  basis. The list is: expressly provided by law; vital interests where the subject is
  incapable; contract; legal obligation; data made public by the subject; establishment,
  exercise or protection of a right; and legitimate interest.
- **Special categories (Art. 6(3), as amended by Law 7499)** are prohibited unless one of the
  listed grounds applies (explicit consent; expressly provided by law; vital interests; made
  public by the subject; legal right; health services; employment/social security/non-profit
  bodies) and the Board-prescribed measures under Art. 6(4) are taken. "Explicit consent or
  Board permission" is the pre-2024 rule; health and sexual-life data are not subject to a
  separate Board authorisation regime.
- **Breach notification:** Art. 12(5) requires notification to the Board and data subjects
  "in the shortest time"; the **72-hour** period is set by KVKK Board Decision No. 2019/10
  (24 January 2019) interpreting that duty, with reasons to be attached for any justified
  delay. Foreign controllers must notify where a breach affects data subjects in Turkey.
- **Data subject requests (Art. 13(2)):** the controller must respond as soon as possible and
  at most **30 days**, free of charge. The Act provides no 30+30 extension; the Board's 2018
  communiqué confirms the 30-day maximum.
- **VERBIS:** registration is required before processing (Art. 16). The exemption threshold
  updated by Board Decision 2023/1154 (6 July 2023) is annual employees fewer than 50 **and**
  annual financial balance sheet below **TRY 100 million**, with an exception for controllers
  whose main activity is processing special-category data. Foreign controllers register via
  a Turkish representative; changes are notified within seven days; there is no annual
  renewal. Non-registration falls under Art. 18(1)(ç), adjusted annually (2026:
  TRY 341,809-17,092,242).
- Article 11 does not include a general "restriction" right; the code enum was corrected to
  the Article 11 rights.

## Symptom / Use-case

Your Workers-based application processes personal data of Turkish residents and must comply
with Law No. 6698 on Protection of Personal Data (KVKK). You need to register in VERBIS where
required, record consent and other Art. 5/6 processing conditions in D1, operate the Art. 11
data subject rights workflow within the Art. 13(2) 30-day period, notify breaches under
Art. 12(5) and Board Decision 2019/10, and record a valid Art. 9 basis for any cross-border
transfer.

## Context

Law No. 6698 (Official Gazette 7 April 2016 No. 29677) was amended by Law No. 7499 (published
2 March 2024, effective 1 June 2024), which replaced Art. 9 and Art. 6(3) and added
Art. 18(1)(d). Controllers meeting the Board's thresholds must register in VERBIS before
processing (Art. 16); controllers established abroad register through a Turkish representative.
Explicit consent is the default rule (Art. 5(1)); if one of the Art. 5(2) conditions applies,
processing is permitted without consent. Special-category data (Art. 6(1)) is prohibited unless
an Art. 6(3) ground and the Board's Art. 6(4) measures apply.

Cross-border transfers follow Art. 9. Where no adequacy decision exists, and no Art. 9(6)
derogation applies, the practical safeguard is the Board-published standard contract, notified
to the Authority within five business days of signature (Art. 9(5)); BCRs and undertakings
require Board approval. Breach notification runs from awareness, and the 72-hour period is the
Board's interpretation in Decision 2019/10 of Art. 12(5)'s "shortest time" requirement.

## D1 Schema: consent_log and data_subject_requests

```typescript
// migrations/0001_kvkk.sql
export const KVKK_SCHEMA = `
CREATE TABLE IF NOT EXISTS consent_log (
  id           TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  subject_id   TEXT NOT NULL,
  purpose      TEXT NOT NULL,
  legal_basis  TEXT NOT NULL DEFAULT 'explicit_consent',
  granted_at   TEXT NOT NULL DEFAULT (datetime('now')),
  withdrawn_at TEXT,
  ip_hash      TEXT,
  user_agent   TEXT
);

CREATE INDEX IF NOT EXISTS idx_consent_subject ON consent_log(subject_id);

CREATE TABLE IF NOT EXISTS kvkk_dsr (
  id           TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  subject_id   TEXT NOT NULL,
  request_type TEXT NOT NULL CHECK(request_type IN
                 ('access','rectification','erasure_destruction',
                  'notification','objection','compensation')),
  channel      TEXT NOT NULL DEFAULT 'api',
  status       TEXT NOT NULL DEFAULT 'pending',
  received_at  TEXT NOT NULL DEFAULT (datetime('now')),
  deadline_at  TEXT NOT NULL,   -- received_at + 30 days (KVKK Art. 13(2))
  resolved_at  TEXT,
  response_notes TEXT
);

CREATE TABLE IF NOT EXISTS breach_log (
  id               TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  detected_at      TEXT NOT NULL DEFAULT (datetime('now')),
  kvkk_notify_deadline TEXT NOT NULL,  -- detected_at + 72 h (Board Decision 2019/10)
  notified_at      TEXT,
  severity         TEXT NOT NULL,
  description      TEXT NOT NULL,
  affected_records INTEGER
);
`;
```

## Workers API: Consent Collection and VERBIS Data Controller Registration

```typescript
// src/kvkk-consent.ts
import { Env } from './types';

export async function handleConsent(request: Request, env: Env): Promise<Response> {
  const url = new URL(request.url);

  if (request.method === 'POST' && url.pathname === '/privacy/consent') {
    return grantConsent(request, env);
  }
  if (request.method === 'DELETE' && url.pathname.startsWith('/privacy/consent/')) {
    const subjectId = url.pathname.split('/').pop()!;
    return withdrawConsent(subjectId, env);
  }
  return new Response('Not found', { status: 404 });
}

async function grantConsent(request: Request, env: Env): Promise<Response> {
  const body = await request.json<{ subject_id: string; purpose: string }>();
  const ipHash = await hashIp(request.headers.get('CF-Connecting-IP') ?? '');
  const ua = request.headers.get('User-Agent') ?? '';

  await env.DB.prepare(
    `INSERT INTO consent_log (subject_id, purpose, ip_hash, user_agent) VALUES (?, ?, ?, ?)`
  )
    .bind(body.subject_id, body.purpose, ipHash, ua.substring(0, 255))
    .run();

  return new Response(JSON.stringify({ status: 'consent_recorded' }), {
    status: 201,
    headers: { 'Content-Type': 'application/json' },
  });
}

async function withdrawConsent(subjectId: string, env: Env): Promise<void | Response> {
  await env.DB.prepare(
    `UPDATE consent_log SET withdrawn_at = datetime('now') WHERE subject_id = ? AND withdrawn_at IS NULL`
  )
    .bind(subjectId)
    .run();
  return new Response(JSON.stringify({ status: 'consent_withdrawn' }), {
    headers: { 'Content-Type': 'application/json' },
  });
}

async function hashIp(ip: string): Promise<string> {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(ip));
  return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, '0')).join('');
}
```

## Data Subject Rights Endpoint (/kvkk/request)

Article 11 rights are: learn whether data is processed; request information; learn the purpose
and whether data is used accordingly; know domestic and foreign recipients; request
rectification; request erasure or destruction; request notification of rectification or
erasure to third parties; object to an adverse result produced solely by automated analysis;
and claim compensation for damages.

```typescript
// src/kvkk-dsr.ts
// KVKK Art. 13(2): respond as soon as possible and at most 30 days, free of charge.
// There is no statutory 30+30 extension.
const KVKK_RESPONSE_DAYS = 30;

export async function handleDSR(request: Request, env: Env): Promise<Response> {
  if (request.method !== 'POST') return new Response('Method not allowed', { status: 405 });

  const body = await request.json<{
    subject_id: string;
    request_type: 'access' | 'rectification' | 'erasure_destruction' | 'notification' | 'objection' | 'compensation';
    channel?: string;
  }>();

  const deadline = new Date();
  deadline.setDate(deadline.getDate() + KVKK_RESPONSE_DAYS);

  const result = await env.DB.prepare(
    `INSERT INTO kvkk_dsr (subject_id, request_type, channel, deadline_at)
     VALUES (?, ?, ?, ?) RETURNING id`
  )
    .bind(body.subject_id, body.request_type, body.channel ?? 'api', deadline.toISOString())
    .first<{ id: string }>();

  // Notify DPO team
  await fetch(env.DPO_WEBHOOK_URL, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ dsr_id: result?.id, type: body.request_type, deadline: deadline.toISOString() }),
  });

  return new Response(JSON.stringify({ request_id: result?.id, deadline: deadline.toISOString() }), {
    status: 201,
    headers: { 'Content-Type': 'application/json' },
  });
}
```

## 72-Hour Breach Notification to KVKK Board

```typescript
// src/kvkk-breach.ts
// KVKK Art. 12(5) requires notification to the Board and data subjects in the shortest time.
// Board Decision No. 2019/10 (24 January 2019) sets 72 hours from awareness; if notification
// is delayed for a justified reason, the reason must be attached.
export async function recordBreach(
  env: Env,
  description: string,
  severity: 'low' | 'medium' | 'high' | 'critical',
  affectedRecords: number
): Promise<string> {
  const notifyDeadline = new Date(Date.now() + 72 * 3600 * 1000).toISOString();

  const result = await env.DB.prepare(
    `INSERT INTO breach_log (description, severity, affected_records, kvkk_notify_deadline)
     VALUES (?, ?, ?, ?) RETURNING id`
  )
    .bind(description, severity, affectedRecords, notifyDeadline)
    .first<{ id: string }>();

  if (['high', 'critical'].includes(severity)) {
    await fetch(env.KVKK_ALERT_WEBHOOK, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        breach_id: result?.id,
        kvkk_notify_deadline: notifyDeadline,
        severity,
        affected_records: affectedRecords,
      }),
    });
  }
  return result?.id ?? '';
}
```

## Cross-Border Transfer: Art. 9 (as amended by Law 7499)

A transfer under Art. 9(1) requires both an Art. 5 or Art. 6 processing condition and one of the
following paths:

1. **Adequacy decision.** The Board decides, publishes it in the Official Gazette, and reviews
   it at least every four years (Art. 9(2)-(3)). No adequacy decision had been published as of
   2026.
2. **Safeguards absent an adequacy decision (Art. 9(4)):** a non-treaty international agreement
   with Board permission; Board-approved BCRs within a group of undertakings; the Board-published
   standard contract; or a written undertaking with Board permission. The data subject must
   have enforceable rights and effective remedies in the destination. The standard contract is
   notified to the Authority within **five business days** of signature (Art. 9(5)); the
   Cross-Border Transfer Regulation (Official Gazette 10 July 2024 No. 32598) implements the
   procedure.
3. **Incidental derogations (Art. 9(6)):** explicit consent after being informed of the risks;
   contract performance or pre-contract steps at the data subject's request; a contract made
   for the data subject's benefit; superior public interest; establishment, exercise or
   protection of a right; vital interests where the subject is incapable; or a public register
   meeting statutory conditions.

EU SCCs are not the Board-published standard contract and do not by themselves satisfy
Art. 9. Use the Turkish standard contract text published by the KVKK and notify the Authority
within five business days, or obtain Board approval for BCRs or an undertaking.

## Anti-patterns

- **Relying on GDPR SCCs for Turkey transfers** — Article 9 requires the Board-published
  standard contract (notified to KVKK within five business days), Board-approved BCRs, a
  written undertaking with Board permission, an international agreement with Board permission,
  or an Art. 9(6) derogation; EU SCCs do not substitute.
- **Skipping VERBIS registration** — controllers that meet the thresholds (50+ employees or
  annual balance sheet of TRY 100 million or more) must register before processing; the
  exemption for controllers below both thresholds does not apply where the main activity is
  processing special-category data. Non-registration falls under Art. 18(1)(ç), adjusted
  annually (2026: TRY 341,809-17,092,242).
- **Treating consent withdrawal as account deletion** — KVKK allows continued processing under
  another lawful basis (e.g. statutory obligation) after consent withdrawal; log the withdrawal
  but evaluate continued processing grounds.

## Gotchas

- There is **no 30+30 extension**: the controller must answer a data subject request within
  at most 30 days, free of charge (Art. 13(2)). A rejection may be challenged before the Board
  within 30 days of learning the response, and in any event within 60 days of the application
  (Art. 14).
- The 72-hour breach notification clock runs from awareness (Art. 12(5); Board Decision
  2019/10), not from awareness of other facts or from containment; if notification is delayed
  for a justified reason, explain the reason.
- VERBIS registration is not renewed annually; changes to registered information must be
  notified within seven days (Registry Regulation Art. 13, as amended 2019), and the
  registration threshold is TRY 100 million (Board Decision 2023/1154).

## Verification

```bash
# Check overdue DSRs (past 30-day deadline)
wrangler d1 execute example project-db --command \
  "SELECT id, subject_id, request_type, deadline_at FROM kvkk_dsr WHERE status = 'pending' AND deadline_at < datetime('now');"

# Audit active consents for a subject
wrangler d1 execute example project-db --command \
  "SELECT purpose, granted_at FROM consent_log WHERE subject_id = 'sub_123' AND withdrawn_at IS NULL;"

# Check breach notification deadlines
wrangler d1 execute example project-db --command \
  "SELECT id, severity, kvkk_notify_deadline FROM breach_log WHERE notified_at IS NULL AND kvkk_notify_deadline <= datetime('now','+6 hours');"
```

## Related

- `philippines-dpa-2012-workers-d1-data-subject-rights.md`
- `saudi-arabia-pdpl-workers-d1-consent-management.md`
- `argentina-pdpa-workers-d1-data-protection.md`

## Sources

- Law No. 6698 (Official Gazette 7 April 2016, as amended by Law No. 7499) — https://www.mevzuat.gov.tr/MevzuatMetin/1.5.6698.htm
- KVKK consolidated text of Law No. 6698 — https://www.kvkk.gov.tr/Icerik/6649/6698-SAYILI-KANUN
- Regulation on the Procedures and Principles for Transferring Personal Data Abroad (10 July 2024 No. 32598) — https://www.resmigazete.gov.tr/eskiler/2024/07/20240710-2.htm
- KVKK cross-border transfer page — https://www.kvkk.gov.tr/Icerik/2053/Yurtdisina-Aktarim
- KVKK Guide on Transferring Personal Data Abroad — https://www.kvkk.gov.tr/Icerik/8143/Kisisel-Verilerin-Yurt-Disina-Aktarilmasi-Rehberi
- KVKK announcement on standard contracts and BCR documents — https://www.kvkk.gov.tr/Icerik/7938/Standart-Sozlesmeler-ve-Baglayici-Sirket-Kurallarina-Iliskin-Dokumanlar-Hakkinda-Kamuoyu-Duyurusu
- KVKK Board Decision No. 2019/10 on personal data breach notification (English) — https://www.kvkk.gov.tr/Icerik/6647/The-Board-Decision-No-2019-10-of-24-01-2019-about-Procedures-and-Principles-of-Personal-Data-Breach-Notification-
- KVKK breach notification page — https://www.kvkk.gov.tr/Icerik/5362/Veri-Ihlali-Bildirimi
- KVKK administrative fine amounts (2016-2026 table, updated 31 December 2025) — https://www.kvkk.gov.tr/Icerik/8145/6698-sayili-kisisel-verilerin-korunmasi-kanunu-kapsaminda-idari-para-cezasi-tutarlari
- VERBIS Regulation — https://www.kvkk.gov.tr/Icerik/5442/VERI-SORUMLULARI-SICILI-HAKKINDA-YONETMELIK
- VERBIS registration portal — https://verbis.kvkk.gov.tr
- KVKK announcement on Board Decision 2023/1154 (threshold change to TRY 100 million) — https://www.kvkk.gov.tr/Icerik/7646/Kamuoyu-Duyurusu-Veri-Sorumlulari-Siciline-Kayit-Yukumlulugune-Iliskin-Istisna-Kriterinde-Degisiklik-Yapilmasi-Hakkinda-
