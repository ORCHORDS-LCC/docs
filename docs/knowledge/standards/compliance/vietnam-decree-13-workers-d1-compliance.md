# Vietnam Law 91/2025/QH15 and Decree 356/2025/ND-CP — Cloudflare Workers and D1

Date: 2026-08-23
Author: example.com
Status: production

## Status correction

Earlier revisions of this card applied Decree 13/2023/ND-CP, described enforcement by "A05",
cited a 72-hour deletion SLA, 30-day deadlines for other rights, a VND 100 million fine, a
"written express consent" tier for sensitive data, prior MPS approval for cross-border
transfers and data localisation, a PDPD officer registration before July 2024, and an
`https://cibernet.gov.vn/api/pdpd/breach` notification API with `A05_API_KEY`. Corrected on
2026-12-25 against Law No. 91/2025/QH15 and Decree No. 356/2025/ND-CP:

- **Governing instruments:** Law No. 91/2025/QH15 on Personal Data Protection was passed on
  26 June 2025 and takes effect on 1 January 2026 (Law Art 38(1)). Decree No. 356/2025/ND-CP
  was issued on 31 December 2025 and takes effect on 1 January 2026 (Decree Art 42(1)).
  Decree 13/2023/ND-CP ceased to be effective on 1 January 2026 (Decree Art 42(2)). Consents
  and agreements made under Decree 13 continue without renewal (Law Art 39(1)); dossiers
  received under Decree 13 remain valid and are updated under the new law (Law Art 39(2)).
  The card title is updated accordingly; the file path is unchanged.
- **Regulator and notification channel:** the specialised agency for personal data protection
  is a unit under the Ministry of Public Security (Law Art 33(1)(a); Decree Art 39(1)); no
  "A05" API is established by the Law or Decree. Notifications are submitted to that agency or
  through the National Portal on Personal Data Protection (https://baovedlcn.gov.vn/) using
  Form No. 08 (Decree Art 28(2)). The `cibernet.gov.vn` endpoint and `A05_API_KEY` are
  withdrawn; the card now prepares a Form 08 outbox record and records the operator's filing.
- **Rights (Law Art 4(1), points (a)–(e) including (dd)):** informed; consent, refusal or withdrawal; access/view,
  modification or request for modification; request provision, deletion or restriction, and
  objection; complaints, denunciations, lawsuits and compensation; and request for protection
  measures. There is no standalone "portability" right; the right is to request provision of
  personal data (Art 4(1)(d)). Decree Art 5 periods: respond within **2 working days**; then
  implement withdrawal, restriction or objection within **15 days** (20 days if a processor or
  third party is involved), access, correction or provision within **10 days** (15 days),
  deletion within **20 days** (30 days), and protection measures within **15 days**. Only
  **one extension** is allowed: up to 15 days for withdrawal/restriction/objection/protection
  measures, up to 10 days for access/correction/provision, and up to 20 days for deletion,
  with notice of reasons and a duty to show necessity and reasonableness. The 72-hour deletion
  SLA and 30-day other-right deadline are withdrawn.
- **Consent:** Law Art 9 requires consent to be voluntary, based on full awareness of the type
  of data, purpose, controller identity and the subject's rights/obligations, clear and
  specific, in a printable or copyable written form (including electronic or verifiable form),
  per specific purpose, not conditioned on other purposes; silence or non-response is not
  consent. Decree Art 6 permits written, recorded phone call, SMS consent syntax, email or
  website/platform/app with a verifiable mechanism, and other printable/copyable/verifiable
  methods; the controller stores consent records and bears the burden of proof; default
  consent and confusing UI are prohibited; for sensitive data the subject must be informed
  that the data are sensitive (Art 6(4)). The "two-tier written express consent" rule is
  withdrawn.
- **Data classification:** basic personal data are listed in Decree Art 3 (11 items).
  Sensitive personal data are listed in Decree Art 4(1)(a)–(m): racial/ethnic origin,
  political views, religious or belief-related views, private life/personal/family secrets,
  health status, biometric and genetic characteristics, sexual life or orientation, offences
  or law violations held by law enforcement, position data via positioning services,
  e-identity account credentials and identity-document images, bank account/card/transaction
  data and financial/credit information and histories, online behaviour/activity tracking,
  and other confidential or strict-security data. Decree Art 4(2) requires access delegation
  limits, procedures and confidentiality measures.
- **DPIA (Law Art 21; Decree Art 19):** the controller and controller-processor prepare and
  retain a dossier and submit one original to the specialised agency within **60 days from
  the first date of processing**, for all processing (not only sensitive data), not "before
  processing"; the processor prepares and retains the dossier as agreed (Art 21(3)); competent
  state agencies are exempt (Art 21(6)); the assessment is done once for the duration and
  updated under Art 22 (periodic every 6 months on change and immediately on reorganisation,
  termination, dissolution, bankruptcy, change of protection service provider, or change of
  business lines). Decree Art 19 requires Form No. 10 and accompanying documents.
- **Cross-border transfer (Law Art 20; Decree Arts 17–18):** the impact assessment dossier is
  submitted within **60 days from the first day of cross-border transfer** (not 60 days
  before), with Form No. 09 and Form 01a/01b; there is no prior approval requirement. It is
  conducted once for the duration and updated under Art 22. Exemptions are in Law Art 20(6)
  (state agencies; employee data stored on cloud computing services; data subjects personally
  transferring their own data; other Government cases) and Decree Art 17(3) (journalism;
  publicly disclosed data; emergencies; cross-border HR management; contracts or procedures
  for cross-border transport, logistics, remittance, payment, hotel, visa and scholarship
  services). The agency may inspect at most once a year or extraordinarily and may request
  suspension only where the data are used for activities harming national defence or national
  security (Law Art 20(4)–(5)). There is no general data-localisation mandate; cloud computing
  requires encryption at rest and in transit and access delegation (Decree Art 12(4)).
- **Breach and violation notification (Law Art 23; Decree Arts 28–29):** a controller,
  controller-processor or third party detecting a violation that may harm national defence,
  national security, public order or safety, or the life, health, honour, dignity or property
  of the data subject must notify the specialised agency within **72 hours from detection**;
  a processor must promptly notify the controller (Law Art 23(1)); the controller confirms in
  writing and cooperates (Art 23(2)). Decree Art 28 prescribes Form No. 08. Finance, banking
  and credit entities notify the agency and data subjects within 72 hours of detecting
  leakage or loss of sensitive data (Decree Art 8(3)); position or biometric incidents require
  notice to affected data subjects within 72 hours from detection plus an Art 28 report, with
  the violation dossier retained at least 5 years after full remediation and public notice
  where not all subjects can be reached (Decree Art 29).
- **Sanctions (Law Art 8(3)–(6)):** purchase or sale of personal data — fine up to 10 times
  the illicit gain; cross-border transfer violations — up to 5% of the organisation's
  preceding-year revenue; other violations — up to VND 3,000,000,000; individuals are subject
  to half the organisational fine. The "VND 100 million per violation" figure is withdrawn.
- **Personnel and registration:** agencies and organisations must appoint a department or
  personnel meeting qualifications, or hire personal data protection services (Law Art 33(2));
  Decree Arts 13–14 set the conditions (official written decision; college degree or higher;
  at least 2 years' experience in legal, IT, cybersecurity, data security, risk, compliance or
  HR; training) and duties. The claim that controllers must "register processing activities
  with A05 before July 2024" is withdrawn.
- **Exemptions for small entities:** small and start-up enterprises may choose not to comply
  with Law Arts 21, 22 and Art 33(2) for 5 years from 1 January 2026 unless they provide
  personal data processing services, directly process sensitive personal data, or process
  data of 100,000 or more data subjects (Law Art 38(2); Decree Art 41(1)). Household
  businesses and micro-enterprises are exempt with the same exceptions (Law Art 38(3);
  Decree Art 41(2)).
- **Cloudflare:** D1 replication and Cloudflare's network do not displace Decree Art 12
  encryption and access requirements; Vietnam has no general localisation rule.

---

## Symptom / Use-case

example project serves Vietnamese users who are subject to Law No. 91/2025/QH15 on Personal
Data Protection and Decree No. 356/2025/ND-CP, both effective 1 January 2026. The Law and
Decree are enforced by the specialised agency for personal data protection under the Ministry
of Public Security. Non-compliant platforms face administrative fines under Law Art 8 (up to
VND 3 billion for other violations, 5% of prior-year revenue for cross-border violations, and
10 times illicit gain for purchase or sale), plus data subject claims. An anonymous social
platform must record valid consent, honour data subject requests within Decree Art 5
periods, submit a DPIA dossier within 60 days of processing, and notify qualifying violations
within 72 hours using Form No. 08.

## Context

- **Law and Decree:** Law 91/2025/QH15 (passed 26 June 2025, effective 1 January 2026) and
  Decree 356/2025/ND-CP (31 December 2025, effective 1 January 2026). Decree 13/2023/ND-CP
  ceased to be effective on 1 January 2026. Transitional consents and dossiers continue under
  Law Art 39.
- **Data classification:** basic data (Decree Art 3) and sensitive data (Decree Art 4(1));
  sensitive processing requires access limits, procedures and confidentiality measures
  (Art 4(2)).
- **Rights and periods (Decree Art 5):** 2 working days to respond; then 10/15/20 days
  depending on the right (with 15/20/30 days where a processor or third party is involved);
  one extension only, with notice and justification.
- **Consent (Law Art 9; Decree Art 6):** per-purpose, verifiable, stored by the controller;
  silence is not consent; sensitive data requires informing the subject that the data are
  sensitive.
- **DPIA (Law Art 21; Decree Art 19):** submit within 60 days from the first date of
  processing; retain; update under Art 22.
- **Cross-border (Law Art 20; Decree Arts 17–18):** submit within 60 days from the first day
  of transfer; no prior approval; exemptions in Law Art 20(6) and Decree Art 17(3).
- **Violation notification (Law Art 23; Decree Arts 28–29):** 72 hours from detection to the
  specialised agency (Form No. 08), with additional subject-notice rules for position/biometric
  and finance/credit data.
- **Sanctions (Law Art 8):** specific administrative fine maxima; individuals pay half the
  organisational fine.

## Law 91/2025/QH15 — Data Classification and D1 Schema

Decree 356 distinguishes basic and sensitive personal data (Decree Arts 3–4). The D1 schema
enforces this at the column level to simplify audit queries; sensitive columns must be
encrypted at rest and in transit (Decree Art 12(4)).

```typescript
// D1 schema — run via wrangler d1 execute
const VN_SCHEMA = `
CREATE TABLE IF NOT EXISTS vn_user_data (
  user_id        TEXT PRIMARY KEY,
  pseudonym      TEXT NOT NULL,
  -- Basic personal data (Decree 356 Art 3)
  email          TEXT,
  phone          TEXT,
  ip_last        TEXT,
  -- Sensitive personal data (Decree 356 Art 4(1)) — encrypted at rest and in transit
  health_data    TEXT,
  biometric_data TEXT,
  location_data  TEXT,
  created_at     INTEGER NOT NULL,
  country_code   TEXT NOT NULL DEFAULT 'VN',
  active         INTEGER NOT NULL DEFAULT 1,
  deleted_at     INTEGER
);

CREATE TABLE IF NOT EXISTS vn_consent (
  user_id       TEXT NOT NULL,
  data_type     TEXT NOT NULL CHECK(data_type IN ('basic','sensitive')),
  purpose       TEXT NOT NULL,
  method        TEXT NOT NULL CHECK(method IN
                  ('written','recorded_call','sms_syntax','email_or_web','other_printable')),
  consented_at  INTEGER NOT NULL,
  revoked_at    INTEGER,
  evidence_ref  TEXT NOT NULL,
  sensitive_acknowledged INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (user_id, data_type, purpose)
);

CREATE TABLE IF NOT EXISTS vn_rights_log (
  request_id     TEXT PRIMARY KEY,
  user_id        TEXT NOT NULL,
  right_type     TEXT NOT NULL,
  received_at    INTEGER NOT NULL,
  response_due_at INTEGER NOT NULL,  -- 2 working days (Decree Art 5)
  due_at         INTEGER NOT NULL,   -- implementation period (Decree Art 5)
  extension_until INTEGER,
  resolved_at    INTEGER,
  status         TEXT
);
`;
```

## Data Subject Rights Implementation

Law Art 4(1) grants the rights; Decree Art 5 sets the periods. The platform must respond
within 2 working days and implement the request within the applicable period (10, 15 or 20
days, extended to 15, 20 or 30 days where a processor or third party is involved), with one
extension of up to 10, 15 or 20 days on notice and justification.

```typescript
// workers/vn-rights.ts
export interface Env {
  DB: D1Database;
  VN_RIGHTS_QUEUE: Queue;
  VN_AUDIT_KV: KVNamespace;
}

type VNRight =
  | "access" | "correct" | "delete" | "restrict" | "object"
  | "withdraw" | "provide" | "protection_measures";

const RIGHT_WINDOWS: Record<VNRight, {
  implementDays: number;
  thirdPartyDays: number;
  extensionDays: number;
}> = {
  withdraw:            { implementDays: 15, thirdPartyDays: 20, extensionDays: 15 },
  restrict:            { implementDays: 15, thirdPartyDays: 20, extensionDays: 15 },
  object:              { implementDays: 15, thirdPartyDays: 20, extensionDays: 15 },
  access:              { implementDays: 10, thirdPartyDays: 15, extensionDays: 10 },
  correct:             { implementDays: 10, thirdPartyDays: 15, extensionDays: 10 },
  provide:             { implementDays: 10, thirdPartyDays: 15, extensionDays: 10 },
  delete:              { implementDays: 20, thirdPartyDays: 30, extensionDays: 20 },
  protection_measures: { implementDays: 15, thirdPartyDays: 15, extensionDays: 15 },
};

function addWorkingDays(start: number, days: number): number {
  const d = new Date(start);
  let remaining = days;
  while (remaining > 0) {
    d.setUTCDate(d.getUTCDate() + 1);
    const dow = d.getUTCDay();
    if (dow !== 0 && dow !== 6) remaining--;
  }
  return d.getTime();
}

function addDays(start: number, days: number): number {
  return start + days * 24 * 60 * 60 * 1000;
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    if (request.method !== "POST") return new Response("Method Not Allowed", { status: 405 });

    const { user_id, right, third_party_involved, payload } = await request.json<{
      user_id: string;
      right: VNRight;
      third_party_involved?: boolean;
      payload?: Record<string, unknown>;
    }>();

    const requestId = crypto.randomUUID();
    const now = Date.now();
    const win = RIGHT_WINDOWS[right];
    const implementDays = third_party_involved ? win.thirdPartyDays : win.implementDays;
    const responseDueAt = addWorkingDays(now, 2);
    const dueAt = addDays(now, implementDays);

    await env.DB.prepare(
      `INSERT INTO vn_rights_log
         (request_id, user_id, right_type, received_at, response_due_at, due_at, status)
       VALUES (?, ?, ?, ?, ?, ?, 'received')`
    ).bind(requestId, user_id, right, now, responseDueAt, dueAt).run();

    await env.VN_RIGHTS_QUEUE.send({
      requestId, user_id, right, payload, receivedAt: now,
      responseDueAt, dueAt, extensionDays: win.extensionDays,
    });

    return new Response(
      JSON.stringify({
        request_id: requestId,
        response_due_at: new Date(responseDueAt).toISOString(),
        due_at: new Date(dueAt).toISOString(),
        extension_days: win.extensionDays,
        law: "Law 91/2025/QH15 Art 4; Decree 356/2025/ND-CP Art 5",
      }),
      { status: 202, headers: { "Content-Type": "application/json" } }
    );
  },
};

// Queue consumer
export async function consumeVNRights(
  batch: MessageBatch<{
    requestId: string;
    user_id: string;
    right: VNRight;
    payload?: Record<string, unknown>;
  }>,
  env: Env
): Promise<void> {
  for (const msg of batch.messages) {
    const { requestId, user_id, right, payload } = msg.body;
    try {
      let status = "fulfilled";

      if (right === "delete") {
        await env.DB.prepare(
          `UPDATE vn_user_data SET
             email = NULL, phone = NULL, ip_last = NULL,
             health_data = NULL, biometric_data = NULL, location_data = NULL,
             active = 0, deleted_at = ?
           WHERE user_id = ? AND country_code = 'VN'`
        ).bind(Date.now(), user_id).run();
        await env.DB.prepare(
          `UPDATE vn_consent SET revoked_at = ? WHERE user_id = ? AND revoked_at IS NULL`
        ).bind(Date.now(), user_id).run();
      } else if (right === "withdraw") {
        await env.DB.prepare(
          `UPDATE vn_consent SET revoked_at = ? WHERE user_id = ? AND revoked_at IS NULL`
        ).bind(Date.now(), user_id).run();
      } else if (right === "correct" && payload) {
        const allowed = ["email", "phone"] as const;
        for (const field of allowed) {
          if (field in payload) {
            await env.DB.prepare(
              `UPDATE vn_user_data SET ${field} = ? WHERE user_id = ? AND country_code = 'VN'`
            ).bind(payload[field], user_id).run();
          }
        }
      } else if (right === "provide") {
        const rows = await env.DB.prepare(
          `SELECT user_id, pseudonym, email, phone, created_at
           FROM vn_user_data WHERE user_id = ? AND country_code = 'VN'`
        ).bind(user_id).all();
        status = `provision_export_ready:${JSON.stringify(rows.results)}`;
      }

      await env.DB.prepare(
        `UPDATE vn_rights_log SET resolved_at = ?, status = ?
         WHERE request_id = ?`
      ).bind(Date.now(), status, requestId).run();

      msg.ack();
    } catch {
      msg.retry();
    }
  }
}
```

## Consent Management — Law Art 9 and Decree Art 6

Consent must be voluntary, informed, specific, verifiable and per-purpose; silence is not
consent. For sensitive data the subject must be informed that the data are sensitive (Decree
Art 6(4)), and the controller bears the burden of proof (Art 6(2)). There is no separate
"written-only" tier.

```typescript
// workers/vn-consent.ts
export type VNConsentMethod =
  | "written" | "recorded_call" | "sms_syntax"
  | "email_or_web" | "other_printable";

export interface VNConsentPayload {
  user_id: string;
  data_type: "basic" | "sensitive";
  purpose: string;
  method: VNConsentMethod;
  evidence_ref: string;
  sensitive_acknowledged?: boolean;
}

export async function recordVNConsent(
  consent: VNConsentPayload,
  db: D1Database
): Promise<void> {
  if (consent.data_type === "sensitive" && consent.sensitive_acknowledged !== true) {
    throw new Error(
      "Decree 356 Art 6(4): the data subject must be informed that the data are sensitive " +
      "before consent is obtained."
    );
  }
  if (!consent.evidence_ref) {
    throw new Error("Decree 356 Art 6(1)-(2): verifiable evidence of consent is required.");
  }

  await db.prepare(
    `INSERT INTO vn_consent
       (user_id, data_type, purpose, method, consented_at, evidence_ref, sensitive_acknowledged)
     VALUES (?, ?, ?, ?, ?, ?, ?)
     ON CONFLICT(user_id, data_type, purpose) DO UPDATE SET
       method = excluded.method,
       consented_at = excluded.consented_at,
       evidence_ref = excluded.evidence_ref,
       sensitive_acknowledged = excluded.sensitive_acknowledged,
       revoked_at = NULL`
  ).bind(
    consent.user_id,
    consent.data_type,
    consent.purpose,
    consent.method,
    Date.now(),
    consent.evidence_ref,
    consent.sensitive_acknowledged ? 1 : 0
  ).run();
}

export async function hasVNConsent(
  userId: string,
  dataType: "basic" | "sensitive",
  purpose: string,
  db: D1Database
): Promise<boolean> {
  const row = await db.prepare(
    `SELECT 1 FROM vn_consent
     WHERE user_id = ? AND data_type = ? AND purpose = ?
       AND revoked_at IS NULL`
  ).bind(userId, dataType, purpose).first();
  return row !== null;
}
```

## Breach Notification — Law Art 23 and Decree Art 28

Law Art 23 requires notification to the specialised agency within 72 hours from detection of a
violation that may harm national defence, national security, public order or safety, or the
life, health, honour, dignity or property of the data subject. Decree Art 28 requires Form
No. 08, submitted to the specialised agency or through the National Portal on Personal Data
Protection. There is no public API; the Worker prepares an idempotent outbox record and the
operator records the filing after submitting through the portal or agency.

```typescript
// workers/vn-breach-notify.ts
export interface Env {
  BREACH_KV: KVNamespace;
  DB: D1Database;
}

export interface BreachNotificationDetails {
  nature: {
    time: string;
    location: string;
    acts: string;
    organisations: string;
    data_types: string[];
    volume: number;
  };
  contact: string;
  consequences: string;
  measures: string;
}

export async function prepareBreachNotification(
  breachId: string,
  details: BreachNotificationDetails,
  env: Env
): Promise<{ outboxId: string; dueAt: string; status: string }> {
  const key = `vn_breach:${breachId}`;
  const existingId = await env.BREACH_KV.get(key);
  if (existingId) {
    const existing = await env.DB.prepare(
      `SELECT id, due_at, status FROM vn_breach_outbox WHERE id = ?`
    ).bind(existingId).first<{ id: string; due_at: string; status: string }>();
    if (existing) {
      return { outboxId: existing.id, dueAt: existing.due_at, status: existing.status };
    }
  }

  const now = new Date();
  const dueAt = new Date(now.getTime() + 72 * 60 * 60 * 1000).toISOString();
  const outboxId = crypto.randomUUID();

  await env.DB.prepare(
    `INSERT INTO vn_breach_outbox
       (id, breach_id, form_code, channel, payload_json, detected_at, due_at, status)
     VALUES (?, ?, 'Form No. 08',
             'specialised_agency_or_national_portal', ?, ?, ?, 'pending_filing')`
  ).bind(
    outboxId, breachId, JSON.stringify(details),
    now.toISOString(), dueAt
  ).run();

  await env.BREACH_KV.put(key, outboxId, { expirationTtl: 30 * 86400 });
  return { outboxId, dueAt, status: "pending_filing" };
}

// After filing Form No. 08 via https://baovedlcn.gov.vn/ or the specialised agency,
// record the filing here.
export async function recordManualFiling(
  outboxId: string,
  filedAt: string,
  agencyReference: string,
  env: Env
): Promise<void> {
  await env.DB.prepare(
    `UPDATE vn_breach_outbox
     SET status = 'filed', filed_at = ?, agency_reference = ?
     WHERE id = ?`
  ).bind(filedAt, agencyReference, outboxId).run();
}
```

## Anti-patterns

- **Treating basic and sensitive personal data identically** — Decree Art 4(2) requires
  access delegation limits, procedures and confidentiality measures for sensitive data, and
  Decree Art 12(4) requires encryption at rest and in transit for cloud data.
- **Storing Vietnamese user data outside Vietnam without an impact assessment dossier** — Law
  Art 20 requires the dossier within 60 days from the first day of cross-border transfer;
  there is no general localisation mandate and no prior approval.
- **Claiming an A05 API or calling an invented endpoint** — no public API is established;
  file Form No. 08 through the National Portal on Personal Data Protection or the specialised
  agency.
- **Using a 72-hour deletion SLA** — Decree Art 5 gives 20 days for deletion (30 days where a
  processor or third party is involved) plus one extension of up to 20 days, after a response
  within 2 working days.
- **Requiring "written express consent" for sensitive data only** — Law Art 9 and Decree
  Art 6 apply one consent standard, with an additional duty to inform the subject that the
  data are sensitive (Decree Art 6(4)).
- **Ignoring the DPIA obligation** — Law Art 21 requires a dossier for every processing
  activity within 60 days of first processing, not only sensitive processing.
- **Assuming withdrawal takes effect instantly** — Decree Art 5(2) allows 2 working days to
  respond and 15 days (20 with a processor or third party) to implement.

## Gotchas

- **Working days vs days:** only the 2-working-day response period is expressed in working
  days; the implementation periods in Decree Art 5 are counted in days.
- **One extension only:** Decree Art 5 allows one extension per request, with notice of the
  reasons and proof that the extension is necessary and reasonable.
- **Taxonomy:** basic data (Decree Art 3) includes name, birth/death/missing dates, gender,
  addresses, citizenship, image, phone and ID/passport/licence/plate numbers, marital status,
  family relations, digital account and other identifying information. Sensitive data are the
  Art 4(1) list.
- **Exemptions:** Law Art 20(6) and Decree Art 17(3) exempt certain cross-border transfers;
  Law Art 21(6) exempts competent state agencies from the DPIA. Small/start-up enterprises and
  household/micro-enterprises have limited exemptions under Law Art 38 and Decree Art 41.
- **Cloudflare D1:** D1 replication may route data through non-VN Cloudflare nodes; the Law
  has no general localisation mandate, but Decree Art 12(4) requires encryption at rest and in
  transit and access delegation for cloud processing.
- **No public API:** Decree Art 28(2) provides for submission via the National Portal or the
  agency using Form No. 08; do not assume an HTTP endpoint.

## Verification

1. POST `right: "delete"` for a VN user; confirm `vn_rights_log.due_at` is 20 days after
   receipt (30 with `third_party_involved: true`) and `response_due_at` is 2 working days
   after receipt. Confirm the consumer sets `vn_user_data.active = 0`, `deleted_at` and
   revokes consent.
2. Call `recordVNConsent` with `data_type: "sensitive"` and no
   `sensitive_acknowledged: true`; confirm it throws.
3. Call `hasVNConsent` after revocation; confirm it returns `false`.
4. Call `prepareBreachNotification` twice with the same `breachId`; confirm a single
   `vn_breach_outbox` row with `form_code = 'Form No. 08'` and a 72-hour `due_at`. Then call
   `recordManualFiling` and confirm `status = 'filed'` and `agency_reference` are stored.
5. Run `SELECT * FROM vn_rights_log` and verify `resolved_at` is populated after Queue
   processing.

## Related

- [Vietnam PDPD Workers Queues](vietnam-pdpd-workers-queues.md)
- [GDPR Breach Notification 72h](gdpr-breach-notification-72h.md)
- [Data Retention Automated Deletion Workers](data-retention-automated-deletion-workers.md)
- [Cross-Border Data Transfer Cloudflare Workers](cross-border-data-transfer-cloudflare-workers.md)
- [Singapore PDPA Workers D1](singapore-pdpa-workers-d1.md)

## Sources

- Law No. 91/2025/QH15 on Personal Data Protection (official page):
  https://chinhphu.vn/?pageid=27160&docid=214590&classid=1&typegroupid=3
- Decree No. 356/2025/ND-CP (official page):
  https://vanban.chinhphu.vn/?pageid=27160&docid=216387
- Decree No. 356/2025/ND-CP (Official Gazette):
  https://congbao.chinhphu.vn/van-ban/nghi-dinh-so-356-2025-nd-cp-468371.htm
- National Portal on Personal Data Protection:
  https://baovedlcn.gov.vn/
- Ministry of Public Security:
  https://bocongan.gov.vn/
- Cloudflare D1 data location:
  https://developers.cloudflare.com/d1/configuration/data-location/
- Cloudflare Queues:
  https://developers.cloudflare.com/queues/
