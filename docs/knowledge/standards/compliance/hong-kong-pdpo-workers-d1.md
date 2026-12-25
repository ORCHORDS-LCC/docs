# Hong Kong PDPO Compliance with Workers and D1

Date: 2026-08-24 / Author: example.com / Status: production

---

## Status correction

Earlier revisions of this card said the 2021 amendments require breach notification, that the 2023 PCPD guidance recommends notification within **2 business days**, that the 40-day DAR period is "s.20(2)" with an `'extended'` status, that the PCPD can order data users to cease processing and impose fines without going to court under the 2021 amendments, that penalties are "up to HKD 1 million + imprisonment for repeat offenders", that Cloudflare D1 encryption "satisfies the baseline DPP 4 infrastructure requirement", that re-use for new purposes requires "fresh consent", and cited stale PCPD pages. Corrected on 2026-12-25 against the Personal Data (Privacy) Ordinance (Cap. 486), the Personal Data (Privacy) (Amendment) Ordinance 2021 (Ord. No. 32 of 2021), and PCPD guidance:

- The 2021 Amendment Ordinance took effect on 8 October 2021 and is anti-doxxing legislation: it created offences in s.64(3A)/(3B) (first tier: fine of HKD 100,000 and 2 years' imprisonment) and s.64(3C)/(3D) (second tier: fine of HKD 1,000,000 and 5 years' imprisonment; "specified harm" is defined in s.64(6)), allowed the PCPD to prosecute specified offences (s.64C), and introduced cessation notices (ss.66J–66P; s.66K extra-territorial; s.66N provides for appeal to the Administrative Appeals Board within 14 days; s.66O creates offences for non-compliance; s.66Q allows injunction relief). It did not create a statutory breach notification duty.
- As at 25 December 2026 there is no statutory mandatory breach notification. The PCPD's *Guidance on Data Breach Handling and Data Breach Notifications* (June 2023, third revision) recommends notifying the PCPD and affected persons **as soon as practicable** after awareness; it sets no fixed number of days and there is no "2 business days" rule. On 30 November 2026 the Government announced 18 measures, and a CMAB/PCPD paper to the LegCo Panel on Constitutional Affairs (CB(2)1837/2026(01), 21 December 2026) proposes six directions including mandatory notification within 48 hours; a bill is expected in 2027 and is not law.
- Data access requests are governed by s.19: a data user must comply **within 40 days after receiving the request** by written notice that the data is held plus a copy, or written notice that the data is not held (s.19(1)). If unable to comply within 40 days, s.19(2) requires a written notice before expiry giving reasons and compliance to the extent able, then compliance as soon as practicable afterwards; there is no extension provision. Refusals require a written notice within 40 days under s.21(1). The copy must be supplied as far as practicable in a form intelligible to the requester, with codes explained, and in the requested language (Chinese or English) and form (s.19(3)(c)). The `'extended'` status was removed.
- Under DPP 3, using personal data for a new purpose requires prescribed consent — express consent given voluntarily and not withdrawn in writing (s.2(3)).
- Enforcement of an enforcement notice under s.50(1) (which may direct the data user to cease an act or practice) is by prosecution for non-compliance, not by administrative fines imposed by the PCPD: on first conviction a fine of HKD 50,000 and 2 years' imprisonment plus HKD 1,000 for each day the offence continues; on subsequent conviction HKD 100,000 and 2 years plus HKD 2,000 per day. The PCPD has no power to impose administrative fines itself as at 25 December 2026.
- Cloudflare encrypts D1 data at rest (AES-256/GCM) and in transit (TLS), which supports but does not by itself satisfy DPP 4, because DPP 4 requires all reasonably practicable steps in the circumstances.

## Symptom / Use-case

Your service collects or holds personal data of Hong Kong residents. You need to comply with the Personal Data (Privacy) Ordinance (PDPO, Cap. 486) enforced by the Privacy Commissioner for Personal Data (PCPD), including: handling Data Access Requests (DARs) within the 40-day period in s.19, maintaining data accuracy (DPP 2), applying security controls (DPP 4), and handling data breaches under the PCPD's recommended practice (no statutory mandatory notification as at 25 December 2026).

## Context

The PDPO (1995, substantially amended 2012 and 2021) enshrines six Data Protection Principles (DPPs):

| DPP | Topic |
|-----|-------|
| 1   | Purpose and manner of collection |
| 2   | Accuracy and retention |
| 3   | Use of personal data |
| 4   | Security of personal data |
| 5   | Information to be generally available |
| 6   | Access to and correction of personal data |

The Personal Data (Privacy) (Amendment) Ordinance 2021 (Ord. No. 32 of 2021), effective 8 October 2021, expanded criminal liability for doxxing (s.64(3A)–(3D)), gave the PCPD power to prosecute specified offences (s.64C), and introduced cessation notices (ss.66J–66P). Data breach notification remains voluntary in law: the PCPD's June 2023 Guidance recommends notifying the PCPD and affected persons as soon as practicable. Penalties created in 2021 are tiered (HKD 100,000 and 2 years for first-tier doxxing; HKD 1,000,000 and 5 years for second-tier doxxing where specified harm is intended or likely), and non-compliance with an enforcement notice under s.50(1) is an offence prosecutable in court. The PCPD cannot impose fines itself.

## D1 Schema

```sql
CREATE TABLE IF NOT EXISTS dar_requests (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id      TEXT NOT NULL,
  requested_at TEXT NOT NULL DEFAULT (datetime('now')),
  deadline_at  TEXT NOT NULL,   -- 40 days after receiving the request (PDPO s.19(1))
  fulfilled_at TEXT,
  notified_at  TEXT,            -- written s.19(2) or s.21(1) notice sent
  outcome_note TEXT,            -- reasons (s.19(2)) or refusal ground (s.21(1))
  status       TEXT NOT NULL DEFAULT 'pending'
                 CHECK(status IN ('pending','fulfilled','not_held','notified_unable','refused'))
);

CREATE INDEX IF NOT EXISTS idx_dar_deadline ON dar_requests(deadline_at, status);

CREATE TABLE IF NOT EXISTS pcpd_breach_notifications (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  description  TEXT NOT NULL,
  affected_count INTEGER NOT NULL DEFAULT 0,
  data_categories TEXT NOT NULL,  -- JSON array
  discovered_at TEXT NOT NULL,
  notified_pcpd_at TEXT,
  reference    TEXT               -- PCPD case reference number
);

CREATE TABLE IF NOT EXISTS data_corrections (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id       TEXT NOT NULL,
  field_name    TEXT NOT NULL,
  old_value_enc TEXT,             -- encrypted previous value
  new_value_enc TEXT,             -- encrypted new value
  corrected_at  TEXT NOT NULL DEFAULT (datetime('now'))
);
```

## DPP 6 — Data Access Request Handler (40-Day Period, s.19)

```typescript
// workers/pdpo-dar.ts
import { Env } from './types';

const DAR_DEADLINE_DAYS = 40;        // PDPO s.19(1): comply within 40 days after receiving the request
const CORRECTION_DEADLINE_DAYS = 40; // PDPO s.23(1): 40 days after receiving a correction request

function addDays(from: Date, days: number): string {
  const d = new Date(from.getTime());
  d.setUTCDate(d.getUTCDate() + days);
  return d.toISOString();
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);

    if (request.method === 'POST' && url.pathname === '/dar/submit') {
      return handleDARSubmit(request, env);
    }
    if (request.method === 'POST' && url.pathname === '/dar/notify-unable') {
      return handleNotifyUnable(request, env);
    }
    if (request.method === 'GET' && url.pathname === '/dar/data') {
      return handleDARData(request, env);
    }
    if (request.method === 'POST' && url.pathname === '/dar/correct') {
      return handleCorrection(request, env);
    }
    if (request.method === 'POST' && url.pathname === '/breach/notify') {
      return handleBreachNotify(request, env);
    }

    return new Response('Not Found', { status: 404 });
  },
};

async function handleDARSubmit(request: Request, env: Env): Promise<Response> {
  const { userId, receivedAt } = await request.json<{ userId: string; receivedAt?: string }>();
  if (!userId) {
    return new Response(JSON.stringify({ error: 'userId required' }), {
      status: 400, headers: { 'Content-Type': 'application/json' },
    });
  }

  // The 40-day period runs from receipt of the request (s.19(1)). The PDPO contains no power
  // to extend it: if unable to comply within the period, s.19(2) requires a written notice
  // before expiry giving reasons and compliance to the extent able, then compliance as soon
  // as practicable afterwards.
  const received = receivedAt ? new Date(receivedAt) : new Date();
  const deadlineAt = addDays(received, DAR_DEADLINE_DAYS);

  const ins = await env.DB.prepare(
    `INSERT INTO dar_requests (user_id, requested_at, deadline_at) VALUES (?, ?, ?)`
  ).bind(userId, received.toISOString(), deadlineAt).run();

  return new Response(JSON.stringify({
    requestId: ins.meta.last_row_id,
    deadline_at: deadlineAt,
    law: 'PDPO Cap. 486 s.19(1) — 40 days after receiving the request (no extension provision)',
  }), { status: 201, headers: { 'Content-Type': 'application/json' } });
}

async function handleNotifyUnable(request: Request, env: Env): Promise<Response> {
  const { requestId, reason } = await request.json<{ requestId: number; reason: string }>();
  // s.19(2): written notice before expiry of the 40-day period, stating inability and reasons;
  // the data user must still comply to the extent possible and as soon as practicable afterwards.
  await env.DB.prepare(
    `UPDATE dar_requests
     SET status = 'notified_unable', notified_at = datetime('now'), outcome_note = ?
     WHERE id = ? AND status = 'pending'`
  ).bind(reason, requestId).run();
  return Response.json({ requestId, status: 'notified_unable', noted: true });
}

async function handleDARData(request: Request, env: Env): Promise<Response> {
  const userId = new URL(request.url).searchParams.get('userId');
  if (!userId) return new Response('userId required', { status: 400 });

  // Retrieve all personal data held — DPP 6(1)(a)
  const [profile, corrections, consents, activityLogs] = await Promise.all([
    env.DB.prepare('SELECT * FROM users WHERE id = ?').bind(userId).first(),
    env.DB.prepare(
      'SELECT field_name, corrected_at FROM data_corrections WHERE user_id = ? ORDER BY corrected_at DESC'
    ).bind(userId).all(),
    env.DB.prepare(
      'SELECT purpose, collected_at, withdrawn_at FROM consent_records WHERE user_id = ?'
    ).bind(userId).all(),
    env.DB.prepare(
      'SELECT action, occurred_at FROM audit_log WHERE user_id = ? ORDER BY occurred_at DESC LIMIT 500'
    ).bind(userId).all(),
  ]);

  if (!profile) {
    return new Response(JSON.stringify({ error: 'Data subject not found' }), {
      status: 404, headers: { 'Content-Type': 'application/json' },
    });
  }

  // Mark DAR fulfilled
  await env.DB.prepare(
    `UPDATE dar_requests SET status = 'fulfilled', fulfilled_at = datetime('now')
     WHERE user_id = ? AND status = 'pending'`
  ).bind(userId).run();

  return new Response(JSON.stringify({
    held_by: 'Example Ltd',
    pdpo_reference: 'DPP 6 Cap. 486 s.19',
    form_note: 'Copy supplied as far as practicable in an intelligible form, with codes explained, and in the language (Chinese or English) and form requested (s.19(3)(c)).',
    personal_data: {
      profile,
      correction_history: corrections.results,
      consents: consents.results,
      activity: activityLogs.results,
    },
  }), { status: 200, headers: { 'Content-Type': 'application/json' } });
}

// DPP 2 accuracy + DPP 6 correction: a data correction request must be complied with within
// 40 days after receiving the request, or a written notice of refusal with reasons given
// (PDPO s.23(1)).
async function handleCorrection(request: Request, env: Env): Promise<Response> {
  const { userId, fieldName, newValueEnc, oldValueEnc } = await request.json<{
    userId: string;
    fieldName: string;
    newValueEnc: string;
    oldValueEnc?: string;
  }>();

  // Validate the field before writing anything (column name is interpolated below).
  const allowed = ['email_enc', 'name_enc'];
  if (!allowed.includes(fieldName)) {
    return new Response(JSON.stringify({ error: 'Field not updatable' }), {
      status: 400, headers: { 'Content-Type': 'application/json' },
    });
  }

  // Record correction for audit trail (DPP 2)
  await env.DB.prepare(
    `INSERT INTO data_corrections (user_id, field_name, old_value_enc, new_value_enc)
     VALUES (?, ?, ?, ?)`
  ).bind(userId, fieldName, oldValueEnc ?? null, newValueEnc).run();

  await env.DB.prepare(
    `UPDATE users SET ${fieldName} = ? WHERE id = ?`
  ).bind(newValueEnc, userId).run();

  return new Response(JSON.stringify({
    corrected: true,
    field: fieldName,
    correction_deadline_days: CORRECTION_DEADLINE_DAYS,
  }), { status: 200, headers: { 'Content-Type': 'application/json' } });
}

// PCPD breach notification — recommended practice under the June 2023 PCPD Guidance, not a
// statutory requirement as at 25 December 2026. Notify the PCPD and affected persons
// "as soon as practicable" after becoming aware; the guidance sets no fixed number of days.
async function handleBreachNotify(request: Request, env: Env): Promise<Response> {
  const body = await request.json<{
    description: string;
    affectedCount: number;
    dataCategories: string[];
    discoveredAt: string;
  }>();

  const ins = await env.DB.prepare(
    `INSERT INTO pcpd_breach_notifications
       (description, affected_count, data_categories, discovered_at)
     VALUES (?, ?, ?, ?)`
  ).bind(
    body.description,
    body.affectedCount,
    JSON.stringify(body.dataCategories),
    body.discoveredAt
  ).run();

  const notificationId = ins.meta.last_row_id;

  // Submit via the PCPD Data Breach Notification online form:
  // https://www.pcpd.org.hk/english/enforcement/data_breach_notification/dbn.html
  if (env.SLACK_WEBHOOK_URL) {
    await fetch(env.SLACK_WEBHOOK_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        text: `PDPO breach #${notificationId}: ${body.description}. Assess and notify PCPD/affected persons as soon as practicable per June 2023 PCPD Guidance.`,
      }),
    });
  }

  return new Response(JSON.stringify({
    notificationId,
    next_step: 'Assess and, if appropriate, notify the PCPD and affected persons as soon as practicable (June 2023 PCPD Guidance); submit via the PCPD Data Breach Notification online form.',
  }), { status: 201, headers: { 'Content-Type': 'application/json' } });
}
```

## DPP 4 — Security: Encryption at Rest Notes for D1

DPP 4 requires all reasonably practicable steps to protect personal data from unauthorised or accidental access, processing, erasure, loss, or use. For D1:

- Cloudflare encrypts D1 data at rest with AES-256/GCM and in transit with TLS, with keys managed by Cloudflare; this supports, but does not by itself satisfy, DPP 4, which requires all reasonably practicable steps in the circumstances.
- Add application-layer encryption (AES-GCM via Web Crypto) for sensitive fields — see `australia-privacy-act-workers-d1.md` `encryptField` helper.
- Enable Cloudflare Access or mTLS on Worker routes serving DAR data.
- Log all access to personal data in `audit_log` (action, user_id, occurred_at).
- Apply least privilege and retention limits; DPP 2 also requires that personal data not be kept longer than is necessary for the purpose.

## Anti-patterns

- Responding to DARs after the 40-day period without the s.19(2) written notice of inability with reasons — the PDPO gives no power to extend the period.
- Storing the PCPD breach notification reference externally but not linking it in D1 — creates audit gap.
- Accepting correction requests without an allowlist check on `fieldName` — opens SQL injection via column name interpolation.
- Assuming breach notification is mandatory by statute as at 25 December 2026 — it is PCPD recommended practice; the 2026 proposal for a 48-hour duty is not law, while the DPP 4 security duty and DPP 6 handling duties still apply.

## Gotchas

- As at 25 December 2026 the PDPO has no statutory mandatory breach notification; the June 2023 PCPD Guidance recommends notifying the PCPD and affected persons **as soon as practicable** after awareness — there is no fixed 2-business-day or 72-hour rule. On 30 November 2026 the Government announced 18 measures, and a CMAB/PCPD LegCo paper of 21 December 2026 (CB(2)1837/2026(01)) proposes six directions including mandatory breach notification within 48 hours (RROSH-style threshold), direct processor regulation, administrative fines up to HKD 8 million or 10% of local turnover where local turnover exceeds HKD 80 million, retention policies, automated decision-making rules, and clarifying "personal data"; a bill is expected in 2027 and none of this is law yet.
- Data users must provide the copy **as far as practicable** in a form intelligible to the requester, with codes explained, and in the language (Chinese or English) and form requested (s.19(3)(c)) — do not return raw encrypted blobs in DAR responses.
- DPP 3 restricts use of personal data to the purpose notified at collection; re-use for a new purpose requires prescribed consent — express consent given voluntarily and not withdrawn in writing (s.2(3)).
- Enforcement: the PCPD may serve an enforcement notice under s.50(1) directing steps including ceasing any act or practice; non-compliance is an offence (first conviction: fine of HKD 50,000 and 2 years' imprisonment, plus HKD 1,000 for each day the offence continues; subsequent conviction: HKD 100,000 and 2 years, plus HKD 2,000 per day). The PCPD may prosecute specified offences (s.64C) and issue cessation notices (ss.66J–66P), but it has no power to impose administrative fines itself.

## Verification

```bash
# Check pending DARs approaching the 40-day deadline
wrangler d1 execute example-db --command \
  "SELECT id, user_id, deadline_at FROM dar_requests \
   WHERE status = 'pending' AND deadline_at <= datetime('now', '+5 days');"

# Test DAR submission
curl -X POST https://privacy.example.com/dar/submit \
  -H 'Content-Type: application/json' \
  -d '{"userId":"u_001"}'

# Retrieve all data for a user (simulate DAR fulfillment)
curl 'https://privacy.example.com/dar/data?userId=u_001'

# Confirm correction audit trail
wrangler d1 execute example-db --command \
  "SELECT * FROM data_corrections ORDER BY corrected_at DESC LIMIT 5;"
```

## Related

- [Australia Privacy Act workers D1](australia-privacy-act-workers-d1.md)
- [Canada PIPEDA workers D1](canada-pipeda-workers-d1-breach.md)
- [South Korea PIPA workers D1 consent](south-korea-pipa-workers-d1-consent.md)
- [Indonesia PDP Law workers D1](indonesia-pdp-law-workers-d1.md)

## Sources

- Personal Data (Privacy) Ordinance (Cap. 486): https://www.elegislation.gov.hk/hk/cap486
- Personal Data (Privacy) (Amendment) Ordinance 2021: https://www.pcpd.org.hk/english/data_privacy_law/amendments_2021/amendment_2021.html
- PCPD — Ordinance at a Glance: https://www.pcpd.org.hk/english/data_privacy_law/ordinance_at_a_Glance/ordinance.html
- PCPD — Guidance on Data Breach Handling and Data Breach Notifications (June 2023): https://www.pcpd.org.hk/english/resources_centre/publications/files/guidance_note_dbn_e.pdf
- PCPD — Data Breach Notification: https://www.pcpd.org.hk/english/enforcement/data_breach_notification/dbn.html
- HKSAR Government — press release, 30 November 2026: https://www.info.gov.hk/gia/general/202611/30/P2026113000386.htm
- LegCo Panel on Constitutional Affairs — paper CB(2)1837/2026(01), 21 December 2026: https://www.legco.gov.hk/yr2026/chinese/panels/ca/papers/ca20261221cb2-1837-1-c.pdf
- Cloudflare D1 — Data security: https://developers.cloudflare.com/d1/reference/data-security/
