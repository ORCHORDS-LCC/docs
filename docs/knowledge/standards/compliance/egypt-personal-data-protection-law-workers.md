# Egypt Personal Data Protection Law on Cloudflare Workers

Date: 2026-08-23
Author: example.com
Status: production

## Status correction

Corrected on 2026-12-25 against Law No. 151 of 2020 (issued 13 July 2020, Official Gazette Issue 28 bis(E), 15 July 2020, in force 15 October 2020), the Executive Regulations issued by MCIT Decree No. 816 of 2025 (Al-Waqa'i' al-Misriyya Issue 244, Supplement A, 1 November 2025, in force 2 November 2025), and PDPC guidance.

Earlier revisions cited "Executive Regulations Ministerial Decree 190 of 2022", said the law applies to any entity processing data of Egyptian residents regardless of where it sits, listed six GDPR-style lawful bases from Art. 4, cited Art. 28 for transfers, claimed large-scale controllers must "register" with the PDPC, cited Arts. 20–26 for rights with a 30-day deadline, Art. 24 for a 72-hour breach duty with vague subject notice, Art. 4(a) for consent wording, Art. 7 for sensitive-data consent, Art. 11 for DPO disclosure, Art. 71 for automated decisions, quoted fines of EGP 1–5 million, said the adequacy list was unpublished and that all outbound transfers need contractual safeguards or individual authorisation, claimed the Executive Regulations permit mandatory data localisation, called the 30-day deadline calendar days, said Art. 32 allows on-site audits with 48-hour notice, and posted breach notices to an invented `pdpc.mcit.gov.eg` JSON API with `PDPC_API_KEY`. Corrected positions:

- **Executive Regulations**: MCIT Decree No. 816 of 2025, published 1 November 2025 and in force 2 November 2025; the one-year compliance grace period under Art. 6 of the promulgating law ended on 31 October 2026 (some sources cite 1 November 2026). The PDPC's portal is at https://pdpc.gov.eg/.
- **Scope** (Law Art. 1; promulgating law Art. 1): personal data processed electronically in whole or in part by any holder, controller or processor. Criminal jurisdiction (promulgating law Art. 2) covers Egyptian nationals in Egypt or abroad, foreigners residing in Egypt, and foreigners abroad where the act is punishable in the place of commission and the data belongs to Egyptians or foreigners residing in Egypt.
- **Rights (Art. 2)**: to know, review, access and obtain personal data; withdraw prior consent; correct, edit, delete, add or update; restrict processing to a specified scope; be notified of any breach; and object to processing or its results that conflict with fundamental rights and freedoms. There is no explicit portability right in Art. 2, so the `portability` claim is removed. **Art. 10** requires written access requests to be decided within **6 working days**, with a reasoned refusal and silence treated as refusal; **Art. 32** gives **6 working days** from submission for rights requests; **Art. 33** complaints are decided by the Center within 30 working days and must be complied with within 7 working days.
- **Consent (Art. 2)**: personal data may not be collected, processed, disclosed or revealed except with the data subject's explicit consent or where permitted by law; **Art. 6** lists when electronic processing is lawful. Sensitive personal data (Art. 1: psychological, mental or physical health, genetic, biometric or financial data, religious beliefs, political views, criminal records, and all children's data) requires a **licence from the Center and explicit written consent** (Art. 12; ER Art. 14), or the guardian's consent for children. The "Art. 4(a)" and "Art. 7 requires express opt-in" citations are removed.
- **DPO (Art. 8)**: the legal representative of every legal-person controller or processor must appoint a qualified employee within the entity, register them in the Center's DPO register and publicly announce the appointment; a natural-person controller or processor is personally responsible. Art. 9 lists the DPO's duties. The "large-scale processors only" qualifier is wrong. Art. 11 concerns the probative value of digital evidence, not DPO disclosure; that disclosure claim is withdrawn.
- **Breach (Art. 7)**: notify the Center within **72 hours** of becoming aware (immediately if national-security considerations apply) and provide the Art. 7 details within 72 hours; the Center immediately notifies the National Security Authorities; the controller or processor must notify the data subject within **3 working days** of notifying the Center (ER Art. 5), through the communication method agreed when consent was obtained. ER Art. 5 requires notification through the Center's designated electronic portal or hotline and a secure electronic register. No public JSON API was verified, so `notifyPDPC`, `PDPC_API_KEY` and the invented endpoint are replaced by recording the incident and the submission reference.
- **Cross-border transfers (Arts. 14–16)**: transferring, storing, sharing or processing personal data abroad requires a protection level not lower than the Law and a licence or permit from the Center (Art. 14); Art. 15 lists the exceptions where the data subject's direct consent is obtained (medical care, legal claims, contract, judicial cooperation, public interest, money transfers abroad, treaties); Art. 16 governs access by a controller or processor outside Egypt under a Center licence. The invented Art. 28 citation, the "contractual safeguards" route and the blanket "no adequacy list" gotcha are removed; the Center may determine adequate countries.
- **Licensing and records (Arts. 4, 26–27)**: controllers and processors must obtain a licence or permit from the Center to handle personal data and keep records of processing (Art. 4(9)–(10)); a controller outside Egypt must appoint a representative in Egypt (Art. 4(11); ER). The claim of a "large-scale registration" duty is removed.
- **Penalties (Arts. 36–45)**: unauthorised collection, processing, disclosure or access EGP 100,000–1,000,000 (Art. 36); failure to allow Art. 2 rights EGP 100,000–1,000,000 (Art. 37); collecting without the Art. 3 conditions EGP 200,000–2,000,000 (Art. 37); breach of controller or processor obligations EGP 300,000–3,000,000 (Art. 38); a legal representative's failure to register a DPO EGP 200,000–2,000,000 (Art. 39); a DPO's failure EGP 200,000–2,000,000, or EGP 50,000–500,000 if negligent (Art. 40); sensitive data without consent or legal basis imprisonment of at least 3 months and/or EGP 500,000–5,000,000 (Art. 41); cross-border violation imprisonment of at least 3 months and/or EGP 500,000–5,000,000 (Art. 42); licensing violations EGP 500,000–5,000,000 (Art. 45). The "EGP 1–5 million" summary is replaced.
- Withdrawn as unverified: that the PDPC has issued fines for late notifications; that Art. 32 allows on-site audits with 48-hour notice; and that the Executive Regulations allow mandatory data localisation.

## Symptom / Use-case

Example serves Egyptian users on an anonymous social platform, activating obligations under Egypt's Personal Data Protection Law (PDPL) No. 151 of 2020 and its Executive Regulations (MCIT Decree No. 816 of 2025, in force 2 November 2025; compliance grace period ended 31 October 2026). The law is enforced by the Personal Data Protection Center (PDPC), a public economic authority affiliated with the competent minister (Art. 19). Penalties range from fines up to EGP 5 million to imprisonment of at least 3 months for sensitive-data and cross-border violations. The platform must implement consent, rights handling (6 working days), breach notification (72 hours) and DPO/reporting duties without compromising user pseudonymity.

## Context

- **Scope**: Law Art. 1 applies to personal data processed electronically in whole or in part; criminal jurisdiction is defined in Art. 2 of the promulgating law. `CF-IPCountry: EG` is a practical routing signal, not a safe harbour: data of Egyptian residents remains covered when processed abroad.
- **Rights (Art. 2)**: know, review and access; withdraw consent; correct, edit, delete, add or update; restrict processing; be notified of a breach; object to processing or results conflicting with fundamental rights. **Art. 32**: 6 working days to respond; **Art. 33**: complaints to the Center (30 working days for the decision, 7 working days to comply).
- **Consent (Art. 2) and conditions (Art. 6)**: processing requires explicit consent or another legal permission; purposes must be lawful, specified and declared, and data accurate, adequate, relevant and secure (Art. 3).
- **Sensitive data (Art. 1, Art. 12)**: includes all children's data; requires a Center licence and explicit written consent (or guardian consent).
- **DPO (Arts. 8–9)**: every legal-person controller or processor appoints, registers and publicly announces a DPO; ER Arts. 8–12 set registration conditions, exams, a unique code and replacement rules.
- **Breach notification (Art. 7; ER Art. 5)**: notify the Center within **72 hours** (immediately for national security), then data subjects within **3 working days** of notifying the Center.
- **Cross-border transfers (Arts. 14–16)**: destination protection not lower than the Law and a Center licence or permit, or an Art. 15 exception, or an Art. 16 licence for foreign access.
- **Licensing and records (Arts. 4, 26–27)**: licence or permit from the Center; keep records of processing; foreign controllers appoint an Egyptian representative.

## Egypt PDPL Compliance Middleware

```typescript
// workers/eg-compliance-middleware.ts
export interface Env {
  DB: D1Database;
  EG_CONSENT_KV: KVNamespace;
  EG_AUDIT_QUEUE: Queue;
}

export async function egyptMiddleware(
  request: Request,
  env: Env,
  ctx: ExecutionContext,
  next: () => Promise<Response>
): Promise<Response> {
  const country = request.headers.get("CF-IPCountry") ?? "";
  if (country !== "EG") return next();

  const userId = request.headers.get("X-User-Id") ?? "";
  const path = new URL(request.url).pathname;

  // Check consent for non-essential processing on Egyptian traffic
  if (path.startsWith("/api/analytics") || path.startsWith("/api/recommendations")) {
    const consent = await env.EG_CONSENT_KV.get(`eg_consent:${userId}:analytics`);
    if (!consent) {
      return new Response(
        JSON.stringify({ error: "Egyptian PDPL: consent required for analytics processing" }),
        { status: 403, headers: { "Content-Type": "application/json" } }
      );
    }
  }

  ctx.waitUntil(
    env.EG_AUDIT_QUEUE.send({
      event: "eg_request",
      user_id: userId,
      path,
      ts: Date.now(),
    })
  );

  return next();
}
```

## Data Subject Rights Implementation (Art. 2; Art. 32 — 6 Working Days)

PDPL Art. 2 grants Egyptian residents the right to know, review, access and obtain their data, withdraw consent, correct, edit, delete, add or update, restrict processing, be notified of a breach, and object to processing or results that conflict with fundamental rights and freedoms. There is **no portability right** in Art. 2. Requests must be answered within **6 working days** of submission (Art. 32); access requests are written and decided within 6 working days with a reasoned refusal, and silence is treated as refusal (Art. 10).

```typescript
// workers/eg-rights.ts
export interface Env {
  DB: D1Database;
  EG_AUDIT_QUEUE: Queue;
}

type EGRight = "access" | "rectify" | "erase" | "restrict" | "object";

const EG_RESPONSE_WORKING_DAYS = 6; // PDPL Art. 32 (access: Art. 10)

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    if (request.method !== "POST") return new Response("Method Not Allowed", { status: 405 });

    const { user_id, right, payload } = await request.json<{
      user_id: string;
      right: EGRight;
      payload?: Record<string, unknown>;
    }>();

    if (!["access", "rectify", "erase", "restrict", "object"].includes(right)) {
      return new Response(JSON.stringify({ error: "Unsupported right" }), { status: 400 });
    }

    const requestId = crypto.randomUUID();
    const now = Date.now();
    // Calendar-day approximation of 6 working days; use an Egyptian working-day calendar in production.
    const dueAt = now + EG_RESPONSE_WORKING_DAYS * 86_400_000;

    await env.DB.prepare(
      `INSERT INTO eg_rights_requests (request_id, user_id, right_type, received_at, due_at)
       VALUES (?, ?, ?, ?, ?)`
    ).bind(requestId, user_id, right, now, dueAt).run();

    let result: Record<string, unknown> = {};

    switch (right) {
      case "access": {
        const row = await env.DB.prepare(
          `SELECT user_id, pseudonym, email, phone, created_at
           FROM eg_user_data WHERE user_id = ? AND country_code = 'EG'`
        ).bind(user_id).first();
        result = { data: row ?? null };
        break;
      }
      case "erase": {
        await env.DB.prepare(
          `UPDATE eg_user_data SET
             email = NULL, phone = NULL, bio = NULL,
             active = 0, deleted_at = ?
           WHERE user_id = ? AND country_code = 'EG'`
        ).bind(Date.now(), user_id).run();
        result = { erased: true };
        break;
      }
      case "rectify": {
        if (payload) {
          const allowed = ["email", "phone", "bio"] as const;
          for (const field of allowed) {
            if (field in payload) {
              await env.DB.prepare(
                `UPDATE eg_user_data SET ${field} = ? WHERE user_id = ? AND country_code = 'EG'`
              ).bind(payload[field], user_id).run();
            }
          }
        }
        result = { rectified: true };
        break;
      }
      case "restrict": {
        await env.DB.prepare(
          `UPDATE eg_user_data SET processing_restricted = 1 WHERE user_id = ? AND country_code = 'EG'`
        ).bind(user_id).run();
        result = { restricted: true };
        break;
      }
      default:
        result = { acknowledged: true, right };
    }

    await env.DB.prepare(
      `UPDATE eg_rights_requests SET resolved_at = ? WHERE request_id = ?`
    ).bind(Date.now(), requestId).run();

    await env.EG_AUDIT_QUEUE.send({ event: "eg_right_fulfilled", requestId, right, ts: Date.now() });

    return new Response(JSON.stringify({ request_id: requestId, due_at: dueAt, ...result }), {
      status: 200,
      headers: { "Content-Type": "application/json" },
    });
  },
};
```

## Consent Management

PDPL Art. 2 prohibits collection, processing, disclosure or revelation except with the data subject's explicit consent or where permitted by law; Art. 3 requires lawful, specified and declared purposes and sound, secure data. For an anonymous platform, only a pseudonymous device token is collected by default; consent is required for any enrichment (email, phone OTP). Consent records must be stored in a way that can be produced to the PDPC on request (ER requires a secure electronic register of consent, date and form). Sensitive data requires explicit **written** consent and a licence from the Center (Art. 12).

```typescript
// workers/eg-consent.ts
interface EGConsentRecord {
  user_id: string;
  purpose: string;
  granted: boolean;
  written_consent?: boolean;
  is_sensitive?: boolean;
  granted_at?: number;
  revoked_at?: number;
  ip_hash: string;
}

export async function recordEGConsent(
  record: EGConsentRecord,
  db: D1Database,
  kv: KVNamespace
): Promise<void> {
  if (record.is_sensitive && !record.written_consent) {
    throw new Error(
      "PDPL Art. 12: sensitive personal data requires explicit written consent and a licence from the Center."
    );
  }

  await db.prepare(
    `INSERT INTO eg_consent
       (user_id, purpose, country, granted, written_consent, granted_at, ip_hash)
     VALUES (?, ?, 'EG', ?, ?, ?, ?)
     ON CONFLICT(user_id, purpose) DO UPDATE SET
       granted = excluded.granted,
       written_consent = excluded.written_consent,
       granted_at = excluded.granted_at,
       revoked_at = CASE WHEN excluded.granted = 0 THEN ? ELSE NULL END,
       ip_hash = excluded.ip_hash`
  ).bind(
    record.user_id,
    record.purpose,
    record.granted ? 1 : 0,
    record.written_consent ? 1 : 0,
    record.granted_at ?? Date.now(),
    record.ip_hash,
    Date.now()
  ).run();

  // Cache in KV for low-latency middleware checks
  await kv.put(
    `eg_consent:${record.user_id}:${record.purpose}`,
    record.granted ? "1" : "0",
    { expirationTtl: 86400 }
  );
}
```

## Breach Notification (Art. 7; ER Art. 5)

PDPL Art. 7 requires controllers and processors to notify the Center within **72 hours** of becoming aware of a breach (immediately where national-security considerations apply), provide the listed details within the same 72 hours, and notify the data subject within **3 working days** of notifying the Center. ER Art. 5 requires notification through the Center's designated electronic portal or hotline and a secure electronic register recording awareness and reporting times, nature and cause, potential consequences, measures taken and the DPO's details. No public JSON API was verified; record the incident and store the reference from the Center's portal.

```typescript
// workers/eg-breach-notify.ts
export interface Env {
  DB: D1Database;
  BREACH_KV: KVNamespace;
}

const HOUR_MS = 3_600_000;
const DAY_MS = 86_400_000;

export async function recordBreach(
  env: Env,
  breachId: string,
  details: {
    nature: string;
    categories: string[];
    estimated_records: number;
    likely_consequences: string;
    measures_taken: string;
  }
): Promise<void> {
  const key = `eg_breach:${breachId}`;
  if (await env.BREACH_KV.get(key)) return; // idempotency guard

  const now = Date.now();
  await env.DB.prepare(
    `INSERT OR IGNORE INTO eg_breach_log
       (breach_id, detected_at, center_deadline, subject_deadline, nature,
        categories, estimated_records, likely_consequences, measures_taken, status)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'pending_submission')`
  ).bind(
    breachId,
    now,
    now + 72 * HOUR_MS,
    now + 3 * DAY_MS,
    details.nature,
    JSON.stringify(details.categories),
    details.estimated_records,
    details.likely_consequences,
    details.measures_taken
  ).run();

  await env.BREACH_KV.put(key, "pending_submission", { expirationTtl: 30 * DAY_MS });
}

export async function recordCenterSubmission(
  env: Env,
  breachId: string,
  reference: string
): Promise<void> {
  await env.DB.prepare(
    `UPDATE eg_breach_log
        SET center_ref = ?, submitted_at = ?, status = 'submitted'
      WHERE breach_id = ?`
  ).bind(reference, Date.now(), breachId).run();

  await env.BREACH_KV.put(`eg_breach:${breachId}`, reference, { expirationTtl: 30 * DAY_MS });
}

export async function recordSubjectNotification(
  env: Env,
  breachId: string
): Promise<void> {
  await env.DB.prepare(
    `UPDATE eg_breach_log SET subject_notified_at = ? WHERE breach_id = ?`
  ).bind(Date.now(), breachId).run();
}
```

## Cross-Border Transfer Gate (Arts. 14–16)

PDPL Art. 14 permits transferring, storing, sharing or processing personal data abroad only where the destination provides a level of protection not lower than the Law and the Center has issued a licence or permit. Art. 15 allows transfers to countries without that level where the data subject (or representative) gives direct consent, in the listed cases (medical care, legal claims, contract, judicial cooperation, public interest, money transfers, treaties). Art. 16 governs access by controllers or processors outside Egypt under a Center licence. The ER sets out no SCC framework, and the Center may determine adequate countries; do not hardcode an adequacy list.

```typescript
// workers/eg-transfer-gate.ts
export type EGTransferBasis = "center_license" | "art15_exception";

export function assertEGTransferLawful(
  destinationIso: string,
  basis: EGTransferBasis | null,
  evidence: string | null
): void {
  if (!basis || !evidence?.trim()) {
    throw new Error(
      `PDPL Art. 14: transfer to ${destinationIso} requires a Centre licence or permit and ` +
      `a destination protection level not lower than the Law, or an Art. 15 exception ` +
      `(including the data subject's direct consent).`
    );
  }
}

export async function logEGTransfer(
  db: D1Database,
  userId: string,
  destination: string,
  basis: EGTransferBasis,
  evidence: string
): Promise<void> {
  assertEGTransferLawful(destination, basis, evidence);
  await db.prepare(
    `INSERT INTO eg_transfer_log (user_id, destination_country, basis, evidence, transferred_at)
     VALUES (?, ?, ?, ?, ?)`
  ).bind(userId, destination, basis, evidence, new Date().toISOString()).run();
}
```

## Anti-patterns

- **Applying PDPL logic only when `CF-IPCountry: EG`** — the header is a routing signal, not a safe harbour; data of Egyptian residents remains in scope when processed abroad (Law Art. 1; promulgating law Art. 2).
- **Treating Egypt's 72-hour breach clock as soft** — Art. 38 imposes EGP 300,000–3,000,000 for breach of controller or processor obligations, and Art. 7 requires the Center notice and data-subject notice; automate the pipeline.
- **Skipping DPO registration** — Art. 8 requires every legal-person controller or processor to appoint, register and publicly announce a DPO; failure carries EGP 200,000–2,000,000 (Art. 39), and DPO failure carries the same range (Art. 40). Art. 11 is about digital evidence, not DPO disclosure.
- **Storing consent records only in KV** — KV is eventually consistent and items expire; D1 must be the authoritative record (and the ER requires a secure electronic register).
- **Processing special categories without explicit written consent and a licence** — Art. 12 requires both (plus guardian consent for children); Art. 41 carries imprisonment of at least 3 months and/or EGP 500,000–5,000,000.
- **Claiming a portability right under Art. 2** — Art. 2 lists six rights and does not include portability; treat export as a product feature.

## Gotchas

- The Executive Regulations (Decree 816 of 2025) took effect on 2 November 2025; the grace period under Art. 6 of the promulgating law ended on 31 October 2026 (some sources cite 1 November 2026). The PDPC launched its online portal; foreign controllers and processors file through an Egyptian representative (Art. 4(11); ER).
- Cross-border transfers need a Center licence or permit and a destination protection level not lower than the Law (Art. 14); Art. 15 exceptions require the data subject's direct consent; Art. 16 covers access from outside Egypt under a Center licence. The Center may determine adequate countries.
- Rights requests are answered within **6 working days** (Arts. 10 and 32), not 30 calendar days. Complaints to the Center are decided within 30 working days and complied with within 7 working days (Art. 33).
- Sensitive data includes children's data in all cases (Art. 1); processing needs a Center licence and express written consent (or guardian consent) (Art. 12; ER Art. 14).
- DPO registration conditions, examinations, unique code and replacement rules are in ER Arts. 8–12; a replacement requires at least 15 days' prior notice to the Center.
- Breach notification is made through the Center's designated electronic portal or hotline and logged in a secure electronic register (ER Art. 5).

## Verification

1. POST `right: "erase"` for an Egyptian user and confirm `eg_user_data.active = 0` and `deleted_at` set.
2. POST `right: "access"` and verify the response payload contains the D1 row data and `due_at` reflects 6 working days.
3. Call `recordEGConsent` with `granted: false` and confirm KV stores `"0"` and D1 sets `revoked_at`; call it with `is_sensitive: true` and `written_consent: false` and confirm it throws.
4. Call `recordBreach` twice with the same `breachId` and confirm one `eg_breach_log` row exists with `status = 'pending_submission'`; submit through the Center's portal, call `recordCenterSubmission`, and verify `center_ref` and `submitted_at` are populated.
5. Hit `/api/analytics` from a simulated Egyptian request without a consent KV key; confirm `403` response.

## Related

- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Breach Notification 72h](gdpr-breach-notification-72h.md)
- [Saudi Arabia PDPL Workers D1](saudi-arabia-pdpl-workers-d1.md)
- [Turkey KVKK Workers D1](turkey-kvkk-workers-d1.md)
- [Cross-Border Data Transfer Cloudflare Workers](cross-border-data-transfer-cloudflare-workers.md)

## Sources

- Egypt Personal Data Protection Law No. 151 of 2020 (English translation, ILO NATLEX): https://natlex.ilo.org/dyn/natlex2/natlex2/files/download/111246/EGY111246%20Eng.pdf
- Egypt Personal Data Protection Law No. 151 of 2020 (English translation, Privacy Laws): https://www.privacylaws.com/media/3263/egypt-data-protection-law-151-of-2020.pdf
- Executive Regulations of the PDPL (MCIT Decree No. 816 of 2025, English translation): https://www.thesedonaconference.org/sites/default/files/meeting_paper/7.4%20Egypt%20Personal%20Data%20Protection%20Law%20-%20Executive%20Regulations.pdf
- EIPR — Executive Regulations of the Personal Data Protection Law: https://eipr.org/sites/default/files/reports/pdf/executive_regulations_of_the_personal_data_protection_law.pdf
- Baker McKenzie — Egypt: Personal Data Protection Law Update: https://connectontech.bakermckenzie.com/egypt-personal-data-protection-law-update/
- Personal Data Protection Center (PDPC): https://pdpc.gov.eg/
- Cloudflare Workers CF-IPCountry: https://developers.cloudflare.com/workers/runtime-apis/request/#incomingrequestcfproperties
- Cloudflare D1: https://developers.cloudflare.com/d1/
- Cloudflare KV: https://developers.cloudflare.com/kv/
