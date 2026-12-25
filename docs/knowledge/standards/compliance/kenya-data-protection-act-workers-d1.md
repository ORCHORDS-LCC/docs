# Kenya Data Protection Act — Cloudflare Workers and D1 Implementation

Date: 2026-08-23
Author: example.com
Status: production

## Status correction

Corrected on 2026-12-25 against the Kenya Data Protection Act 2019 (Cap 411C), the Data Protection (General) Regulations 2021 (LN 263 of 2021), the Data Protection (Registration of Data Controllers and Data Processors) Regulations 2021 (LN 265 of 2021), ODPC guidance, and Cloudflare documentation.

Earlier revisions claimed a 21-day (best practice 30-day) rights response window, a 100,000-data-subject registration threshold, a 1,000-data-subject threshold in gotchas, fines of "KES 5 million or 1% of annual global turnover, whichever is higher", individual liability for directors and officers, an ODPC adequacy list, "Reg. 30" breach rules, and a fake ODPC JSON endpoint called with `ODPC_API_KEY`. Corrected positions:

- General Regulations regs 7–12 and 18 set per-right windows: access within 7 days (reg 9(4),(6)), rectification within 14 days (reg 10(4)), erasure within 14 days (reg 12(3)), restriction within 14 days (reg 7(3)), objection within 14 days (reg 8(3)), portability within 30 days (reg 11(3), extension only under s.38(7)), direct-marketing restriction within 7 days (reg 18(3)). There is no general 21-day or 30-day clock.
- Registration under s.18 and Registration Regulations reg 4(1) is subject to the reg 13 exemption: annual turnover/revenue below KES 5,000,000 and fewer than 10 employees, which does not apply to Third Schedule purposes (reg 13(4)). A registration certificate is valid for 24 months (reg 9), renewable under reg 11.
- Sanctions: s.63 caps a penalty notice at KES 5,000,000 or, for an undertaking, up to 1% of the preceding financial year's annual turnover, whichever is **lower** — not global turnover and not the higher figure. Section 58(3) makes non-compliance with an enforcement notice an offence (up to KES 5,000,000 or 2 years, or both); s.73 sets the general penalty (up to KES 3,000,000 or 10 years, or both). The Act has no separate directors' or officers' offence clause; ss.72–73 apply to "a person".
- Breach notification: s.43(1)(a) requires a controller to notify the Data Commissioner without delay and within 72 hours of becoming aware of a real risk of harm; s.43(1)(b) requires written communication to affected data subjects within a reasonably practical period; s.43(2) requires reasons for late notification; s.43(3) requires a processor to notify the controller without delay and, where reasonably practicable, within 48 hours; s.43(4) permits delayed or restricted subject communication for criminal investigations; s.43(5)(a)–(e) sets the content; s.43(6) removes subject notice where appropriate safeguards such as encryption apply; s.43(8) requires a record. General Regulations regs 37–38 define notifiable breaches and notification content (not reg 30). ODPC has no public breach-notification JSON API: reports go through the web form at https://odpc.go.ke/report-a-data-breach/.
- Cross-border transfers: s.48 requires proof to the Data Commissioner of appropriate safeguards (s.48(a)–(b)) or a s.48(c) necessity ground; s.49 requires consent plus confirmed appropriate safeguards for sensitive data. The Act has no adequacy-decision procedure and ODPC has published no adequacy list; General Regulations regs 45–48 cover necessity, consent, subsequent transfers and written agreements.
- Cloudflare has Mombasa and Nairobi PoPs, but D1 has no Africa region: `afr` location hints are unsupported, databases run in ENAM, WNAM, WEUR, EEUR, APAC or OC, and `jurisdiction` supports only `eu`, `fedramp` and `us`; hints are not guarantees.

## Symptom / Use-case

Example serves Kenyan users under the Kenya Data Protection Act 2019 (DPA), enforced by the Office of the Data Protection Commissioner (ODPC). The ODPC can issue penalty notices of up to KES 5 million or, for an undertaking, up to 1% of the preceding financial year's annual turnover, whichever is lower (s.63). An anonymous social platform must implement D1-backed data subject rights with right-specific deadlines, consent capture with an audit trail, and a 72-hour controller breach notification pipeline — all without de-anonymising users who have not opted into identifiable processing.

## Context

The Kenya DPA 2019 closely tracks GDPR in structure and is supplemented by the Data Protection (General) Regulations 2021 (LN 263 of 2021) and the Data Protection (Registration of Data Controllers and Data Processors) Regulations 2021 (LN 265 of 2021). Registration is required for every controller and processor except those covered by the reg 13 exemption (annual turnover/revenue below KES 5,000,000 and fewer than 10 employees, unless processing for a Third Schedule purpose); certificates last 24 months. Cloudflare's Mombasa and Nairobi PoPs reduce latency for Kenyan traffic, but D1 has no Africa region, so D1 data is stored in a supported region outside Africa and needs a s.48 transfer basis. D1 stores the authoritative record of Kenyan user data, consent and rights deadlines, while KV provides a fast read layer for per-request consent checks.

## Kenya DPA Regulation Overview — D1 Schema

The DPA and its General Regulations require that data be adequate, relevant, not excessive, accurate, and retained only as long as necessary (ss.25, 39). The D1 schema enforces data minimisation at the column level, records the right-specific response deadline (`due_at`), and tracks registration status and breach submission state.

```typescript
// D1 schema — run via wrangler d1 execute
const KE_SCHEMA = `
CREATE TABLE IF NOT EXISTS ke_user_data (
  user_id       TEXT PRIMARY KEY,
  pseudonym     TEXT NOT NULL,
  email         TEXT,
  phone         TEXT,
  country_code  TEXT NOT NULL DEFAULT 'KE',
  created_at    INTEGER NOT NULL,
  active        INTEGER NOT NULL DEFAULT 1,
  deleted_at    INTEGER,
  retention_ttl INTEGER  -- epoch ms after which data must be purged
);

CREATE TABLE IF NOT EXISTS ke_consent (
  user_id    TEXT NOT NULL,
  purpose    TEXT NOT NULL,
  granted    INTEGER NOT NULL DEFAULT 0,
  granted_at INTEGER,
  revoked_at INTEGER,
  method     TEXT,     -- 'checkbox' | 'signed_form' | 'verbal_recorded'
  PRIMARY KEY (user_id, purpose)
);

CREATE TABLE IF NOT EXISTS ke_rights_requests (
  request_id  TEXT PRIMARY KEY,
  user_id     TEXT NOT NULL,
  right_type  TEXT NOT NULL,
  received_at INTEGER NOT NULL,
  due_at      INTEGER NOT NULL,  -- General Regulations regs 7-12 window
  resolved_at INTEGER,
  resolution  TEXT
);

CREATE TABLE IF NOT EXISTS ke_breach_log (
  breach_id    TEXT PRIMARY KEY,
  detected_at  INTEGER NOT NULL,
  odpc_due_at  INTEGER NOT NULL,  -- detected_at + 72 h (s.43(1)(a))
  notified_at  INTEGER,
  subject_notified_at INTEGER,
  late_reason  TEXT,              -- s.43(2)
  odpc_ref     TEXT,
  status       TEXT NOT NULL DEFAULT 'detected', -- detected | pending_submission | submitted | subjects_notified
  categories   TEXT,
  subject_count INTEGER
);
`;
```

## Data Subject Rights Implementation

DPA ss.26–40 grant Kenyan data subjects rights to be informed, access, object, correction and deletion (s.26), restriction (s.34), portability (s.38), and not to be subject to automated individual decision-making (s.35). The General Regulations set right-specific response windows: access 7 days (reg 9(4),(6)), rectification 14 days (reg 10(4)), erasure 14 days (reg 12(3)), restriction 14 days (reg 7(3)), objection 14 days (reg 8(3)), portability 30 days with s.38(7) extension only (reg 11(3)). The Worker below stores the computed `due_at` for each request and routes all rights types through a unified endpoint backed by D1 and a Queue.

```typescript
// workers/ke-rights.ts
export interface Env {
  DB: D1Database;
  KE_RIGHTS_QUEUE: Queue;
}

type KERight = "access" | "correction" | "erasure" | "restriction" | "objection" | "portability";

// General Regulations regs 7-12
const KE_RESPONSE_DAYS: Record<KERight, number> = {
  access: 7,
  correction: 14,
  erasure: 14,
  restriction: 14,
  objection: 14,
  portability: 30,
};

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    if (request.method !== "POST") return new Response("Method Not Allowed", { status: 405 });

    const { user_id, right, payload } = await request.json<{
      user_id: string;
      right: KERight;
      payload?: Record<string, unknown>;
    }>();

    const requestId = crypto.randomUUID();
    const now = Date.now();
    const dueDays = KE_RESPONSE_DAYS[right];
    const dueAt = now + dueDays * 24 * 60 * 60 * 1000;

    await env.DB.prepare(
      `INSERT INTO ke_rights_requests (request_id, user_id, right_type, received_at, due_at)
       VALUES (?, ?, ?, ?, ?)`
    ).bind(requestId, user_id, right, now, dueAt).run();

    await env.KE_RIGHTS_QUEUE.send({ requestId, user_id, right, payload });

    return new Response(
      JSON.stringify({
        request_id: requestId,
        due_at: new Date(dueAt).toISOString(),
        message: `Request received. Response within ${dueDays} days under the Kenya DPA and General Regulations.`,
      }),
      { status: 202, headers: { "Content-Type": "application/json" } }
    );
  },
};

export async function consumeKERights(
  batch: MessageBatch<{ requestId: string; user_id: string; right: KERight; payload?: Record<string, unknown> }>,
  env: Env
): Promise<void> {
  for (const msg of batch.messages) {
    const { requestId, user_id, right, payload } = msg.body;
    try {
      let resolution = "";

      switch (right) {
        case "erasure": {
          await env.DB.prepare(
            `UPDATE ke_user_data SET
               email = NULL, phone = NULL,
               active = 0, deleted_at = ?
             WHERE user_id = ? AND country_code = 'KE'`
          ).bind(Date.now(), user_id).run();
          await env.DB.prepare(
            `UPDATE ke_consent SET granted = 0, revoked_at = ? WHERE user_id = ?`
          ).bind(Date.now(), user_id).run();
          resolution = "erased";
          break;
        }
        case "correction": {
          if (payload) {
            const allowed = ["email", "phone"] as const;
            for (const field of allowed) {
              if (field in payload) {
                await env.DB.prepare(
                  `UPDATE ke_user_data SET ${field} = ? WHERE user_id = ? AND country_code = 'KE'`
                ).bind(payload[field], user_id).run();
              }
            }
          }
          resolution = "corrected";
          break;
        }
        case "access": {
          // In production: deliver data via secure, verified channel
          resolution = "data_disclosed_via_secure_channel";
          break;
        }
        case "portability": {
          resolution = "export_queued";
          break;
        }
        default:
          resolution = `acknowledged:${right}`;
      }

      await env.DB.prepare(
        `UPDATE ke_rights_requests SET resolved_at = ?, resolution = ?
         WHERE request_id = ?`
      ).bind(Date.now(), resolution, requestId).run();

      msg.ack();
    } catch {
      msg.retry();
    }
  }
}
```

## Consent Management

DPA s.2 defines consent as an express, unequivocal, free, specific and informed indication by statement or clear affirmative action, and s.32 sets the conditions for consent. For an anonymous platform, pseudonymous analytics may rely on the legitimate interests basis in s.30(1)(b)(vii) (documented and subject to the balancing test, per reg 5); consent is required for identifiable email or phone collection. The consent method (checkbox, signed form, etc.) must be recorded.

```typescript
// workers/ke-consent.ts
type ConsentMethod = "checkbox" | "signed_form" | "verbal_recorded";

export async function recordKEConsent(
  userId: string,
  purpose: string,
  method: ConsentMethod,
  db: D1Database,
  kv: KVNamespace
): Promise<void> {
  await db.prepare(
    `INSERT INTO ke_consent (user_id, purpose, granted, granted_at, method)
     VALUES (?, ?, 1, ?, ?)
     ON CONFLICT(user_id, purpose) DO UPDATE SET
       granted    = 1,
       granted_at = excluded.granted_at,
       method     = excluded.method,
       revoked_at = NULL`
  ).bind(userId, purpose, Date.now(), method).run();

  // Fast-path cache for per-request consent checks
  await kv.put(`ke_consent:${userId}:${purpose}`, "1", { expirationTtl: 3600 });
}

export async function revokeKEConsent(
  userId: string,
  purpose: string,
  db: D1Database,
  kv: KVNamespace
): Promise<void> {
  await db.prepare(
    `UPDATE ke_consent SET granted = 0, revoked_at = ?
     WHERE user_id = ? AND purpose = ?`
  ).bind(Date.now(), userId, purpose).run();

  await kv.delete(`ke_consent:${userId}:${purpose}`);
}

export async function hasKEConsent(
  userId: string,
  purpose: string,
  kv: KVNamespace,
  db: D1Database
): Promise<boolean> {
  const cached = await kv.get(`ke_consent:${userId}:${purpose}`);
  if (cached !== null) return cached === "1";

  // Fallback to D1 on cache miss
  const row = await db.prepare(
    `SELECT 1 FROM ke_consent
     WHERE user_id = ? AND purpose = ? AND granted = 1 AND revoked_at IS NULL`
  ).bind(userId, purpose).first();
  return row !== null;
}
```

## Breach Notification

DPA s.43 and General Regulations regs 37–38 govern breach notification. A controller that becomes aware of a breach presenting a real risk of harm must notify the Data Commissioner without delay and within 72 hours (s.43(1)(a)), and communicate to affected data subjects in writing within a reasonably practical period (s.43(1)(b), s.43(5)(a)–(e)). A late notification must state the reasons (s.43(2)). A processor must notify the controller without delay and, where reasonably practicable, within 48 hours (s.43(3)). The controller may delay or restrict subject communication to prevent, detect or investigate an offence (s.43(4)), and need not communicate to subjects where appropriate security safeguards such as encryption apply (s.43(6)). A record of the breach must be kept (s.43(8)). ODPC receives reports through its web form at https://odpc.go.ke/report-a-data-breach/ — there is no public JSON API, so the code records the breach and stores the reference after a human submits the form.

```typescript
// workers/ke-breach-notify.ts
export interface Env {
  DB: D1Database;
  BREACH_KV: KVNamespace;
}

// ODPC accepts breach reports only through https://odpc.go.ke/report-a-data-breach/.
export async function recordODPCReport(
  breachId: string,
  details: {
    nature: string;
    categories: string[];
    subject_count: number;
    measures: string;
    discovery_time: string;
  },
  env: Env
): Promise<string> {
  const key = `ke_breach:${breachId}`;
  const existing = await env.BREACH_KV.get(key);
  if (existing !== null) return existing;

  await env.BREACH_KV.put(key, "pending_submission", { expirationTtl: 30 * 86400 });

  const detectedAt = new Date(details.discovery_time).getTime();

  await env.DB.prepare(
    `INSERT OR IGNORE INTO ke_breach_log
       (breach_id, detected_at, odpc_due_at, status, categories, subject_count)
     VALUES (?, ?, ?, 'pending_submission', ?, ?)`
  ).bind(
    breachId,
    detectedAt,
    detectedAt + 72 * 60 * 60 * 1000,
    JSON.stringify(details.categories),
    details.subject_count
  ).run();

  return "pending_submission";
}

// Call after an operator submits the ODPC web form and supplies its reference.
export async function recordODPCReference(
  breachId: string,
  reference: string,
  env: Env
): Promise<void> {
  const key = `ke_breach:${breachId}`;
  await env.DB.prepare(
    `UPDATE ke_breach_log
        SET odpc_ref = ?, notified_at = ?, status = 'submitted'
      WHERE breach_id = ?`
  ).bind(reference, Date.now(), breachId).run();

  await env.BREACH_KV.put(key, reference, { expirationTtl: 30 * 86400 });
}
```

## Anti-patterns

- Using KV alone for consent records without a D1 backup — KV items can expire and are eventually consistent; the ODPC may request consent evidence years after collection.
- Failing to record the consent `method` — the DPA and ODPC guidance distinguish different consent capture methods; this field is required to demonstrate compliance in an audit.
- Applying a single erasure handler to all fields regardless of legal retention requirements — tax records, fraud logs, and breach audit trails may have legal hold obligations that override erasure.
- Believing the ODPC exposes a JSON breach-notification API — reports are submitted through the ODPC web form; record the submission reference in `ke_breach_log` instead of calling a fake endpoint.
- Omitting Kenyan D1 data from retention TTL scheduling — DPA ss.25 and 39 require data not be kept longer than necessary; set `retention_ttl` and run a nightly cleanup Cron Trigger.

## Gotchas

- Registration under s.18 and Registration Regulations reg 4(1) is subject to the reg 13 exemption: annual turnover/revenue below KES 5,000,000 and fewer than 10 employees. The exemption does not apply to Third Schedule processing (health, financial services, telecoms, direct marketing, gambling, education, property, transport including ride-hailing, political canvassing, crime prevention/CCTV, genetic data). A certificate is valid for 24 months (reg 9) and renewable under reg 11.
- The Act has no separate offence for directors or officers; ss.72–73 apply to "a person", with the s.73 general penalty of up to KES 3,000,000 or 10 years, or both. A breach of an enforcement notice is an offence under s.58(3).
- Cross-border transfers need documented proof of appropriate safeguards (s.48(a)–(b)) or a s.48(c) necessity ground; the Act has no adequacy-decision procedure and ODPC has published no adequacy list. Do not hardcode one. Sensitive data additionally requires consent and confirmed safeguards (s.49).
- The "right to object" (s.36) applies to processing based on legitimate interests and direct marketing — ensure objection flags are checked before every marketing dispatch. Right-specific response deadlines apply (access 7 days, portability 30 days, others 14 days).
- D1 has no Africa region (`afr` location hints are unsupported; supported regions ENAM/WNAM/WEUR/EEUR/APAC/OC; `jurisdiction` supports only `eu`, `fedramp` and `us`). Kenyan D1 data is stored outside Africa and needs a s.48 basis.

## Verification

1. POST `right: "erasure"` for a KE user; confirm `ke_user_data.active = 0`, `deleted_at` set, consent revoked, and `ke_rights_requests.due_at` is 14 days after `received_at`.
2. Call `hasKEConsent` after `revokeKEConsent`; confirm `false` returned from both KV and D1 paths.
3. Call `recordODPCReport` twice with the same `breachId`; confirm the second call returns the existing KV value and only one `ke_breach_log` row exists with `status = 'pending_submission'`.
4. Submit the report through https://odpc.go.ke/report-a-data-breach/, call `recordODPCReference`, and query `ke_breach_log`; verify `odpc_ref` and `notified_at` are populated and `status = 'submitted'`.
5. Simulate a KV cache miss by deleting the KV key and calling `hasKEConsent`; confirm D1 fallback path returns the correct result.

## Related

- [Kenya Data Protection Act Workers](kenya-data-protection-act-workers.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Breach Notification 72h](gdpr-breach-notification-72h.md)
- [South Africa POPIA Workers D1](south-africa-popia-workers-d1.md)
- [Data Retention Automated Deletion Workers](data-retention-automated-deletion-workers.md)

## Sources

- Kenya Data Protection Act 2019 (Cap 411C): https://new.kenyalaw.org/akn/ke/act/2019/24
- Kenya Data Protection Act 2019, ODPC PDF: https://www.odpc.go.ke/wp-content/uploads/2024/02/TheDataProtectionAct__No24of2019.pdf
- Data Protection (General) Regulations 2021 (LN 263 of 2021): https://new.kenyalaw.org/akn/ke/act/ln/2021/263
- Data Protection (Registration of Data Controllers and Data Processors) Regulations 2021 (LN 265 of 2021): https://new.kenyalaw.org/akn/ke/act/ln/2021/265
- ODPC — Report a data breach: https://odpc.go.ke/report-a-data-breach/
- ODPC — FAQs: https://odpc.go.ke/faqs/
- ODPC — Guidance Note on Registration of Data Controllers and Data Processors: https://www.odpc.go.ke/wp-content/uploads/2024/02/ODPC-Guidance-Note-on-Registration-of-Data-Controllers-and-Data-Processors.pdf
- Cloudflare — D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare — D1 data location: https://developers.cloudflare.com/d1/configuration/data-location/
- Cloudflare — KV documentation: https://developers.cloudflare.com/kv/
- Cloudflare — Queues documentation: https://developers.cloudflare.com/queues/
- Cloudflare — network locations: https://www.cloudflare.com/network/
