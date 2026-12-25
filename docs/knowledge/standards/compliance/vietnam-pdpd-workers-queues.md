# Vietnam Personal Data Protection (PDPD) — Cloudflare Workers & Queues

- **Date:** 2026-08-23
- **Author:** example.com
- **Status:** production

## Status correction

Earlier revisions of this card applied Decree 13/2023/ND-CP, described A05 as the enforcement
body with a public notification endpoint, stated that fines reach VND 100 million per
violation, limited sensitive-personal-data consent to signed/written forms, treated the PDPIA
as required only before sensitive data processing and cross-border transfer, and said
cross-border transfers need MPS approval. Corrected on 2026-12-25 against Law No.
91/2025/QH15 and Decree No. 356/2025/ND-CP:

- **Governing instruments:** Law No. 91/2025/QH15 (passed 26 June 2025) and Decree No.
  356/2025/ND-CP (31 December 2025) both take effect on 1 January 2026 (Law Art 38(1);
  Decree Art 42(1)). Decree 13/2023/ND-CP ceased to be effective on 1 January 2026 (Decree
  Art 42(2)). Existing consents continue (Law Art 39(1)); dossiers received under Decree 13
  remain valid and are updated under the new law (Law Art 39(2)).
- **Regulator:** the specialised agency for personal data protection is a unit under the
  Ministry of Public Security (Law Art 33(1)(a); Decree Art 39(1)). The card no longer names
  "A05" or assumes a public API. Decree Art 28(2) provides for notification to the specialised
  agency or through the National Portal on Personal Data Protection
  (https://baovedlcn.gov.vn/) on Form No. 08.
- **Fines (Law Art 8(3)–(6)):** purchase or sale of personal data — up to 10 times the illicit
  gain; cross-border transfer violations — up to 5% of the organisation's preceding-year
  revenue; other violations — up to VND 3,000,000,000; individuals pay half the organisational
  fine. The VND 100 million figure is withdrawn.
- **Data tiers (Decree Arts 3–4):** basic data are the 11 categories in Decree Art 3.
  Sensitive data are Decree Art 4(1)(a)–(m): racial/ethnic origin; political views; religious
  or belief-related views; private life/personal/family secrets; health status; biometric and
  genetic characteristics; sexual life or orientation; offences/law violations held by law
  enforcement; position data; e-identity account credentials and identity-document images;
  bank account/card/transaction data and financial/credit information; online behaviour
  tracking; and other confidential or strict-security data. Decree Art 4(2) requires access
  delegation limits, procedures and confidentiality measures.
- **Consent (Law Art 9; Decree Art 6):** consent must be voluntary, informed, clear, specific,
  per-purpose, printable or copyable (including electronic/verifiable form), and not
  conditioned on other purposes; silence is not consent; default consent and confusing UI are
  prohibited; the subject must be informed that data are sensitive before sensitive-data
  consent (Decree Art 6(4)); the controller stores consent and bears the burden of proof (Art
  6(2)). The signed-document-only tier is withdrawn.
- **DPIA and cross-border dossiers (Law Arts 20–22; Decree Arts 17–20):** the DPIA dossier is
  required for every processing activity, not only sensitive data, and is submitted within
  **60 days from the first date of processing** (Law Art 21; Decree Art 19, Form No. 10 with
  Form 02a/02b). The cross-border transfer impact assessment is a separate dossier submitted
  within **60 days from the first day of the transfer** (Law Art 20; Decree Art 18, Form No.
  09 with Form 01a/01b). There is no prior approval and no general localisation mandate.
  Schedules and exemptions are in Law Art 20(6), Art 21(6) and Decree Art 17(3).
- **Breach notification (Law Art 23; Decree Arts 28–29):** notify the specialised agency
  within **72 hours from detection** of a qualifying violation (Form No. 08); a processor
  notifies the controller promptly. Position/biometric incidents require notice to affected
  data subjects within 72 hours from detection, plus an Art 28 report and 5-year retention of
  the violation dossier (Decree Art 29). Finance, banking and credit entities notify the
  agency and data subjects within 72 hours of detecting sensitive-data leakage or loss (Decree
  Art 8(3)). The `MPS_NOTIFY_URL`/`MPS_API_KEY` HTTP consumer is withdrawn; the Queue persists a
  Form 08 outbox record and the operator records the filing.
- **Personnel:** agencies and organisations must appoint qualified personal data protection
  personnel or departments, or hire services (Law Art 33(2)); Decree Arts 13–14 set
  conditions and duties. No registration with an authority is required for the appointment.
- **Exemptions:** small/start-up enterprises may opt out of Law Arts 21, 22 and Art 33(2) for
  5 years from 1 January 2026 unless they provide personal data processing services, directly
  process sensitive data, or process 100,000 or more data subjects (Law Art 38(2); Decree Art
  41); household businesses and micro-enterprises are exempt with the same exceptions.

---

## Symptom / Use-case

Your platform processes personal data of Vietnamese residents and must satisfy Law No.
91/2025/QH15 on Personal Data Protection and Decree No. 356/2025/ND-CP, both effective
1 January 2026. You need to implement dual-tier data classification, DPIA and cross-border
impact assessment tracking, consent audit trails, and violation notification using Cloudflare
Workers, D1, and Queues.

## Context

- **Law and Decree:** Law 91/2025/QH15 and Decree 356/2025/ND-CP, effective 1 January 2026;
  Decree 13/2023/ND-CP ceased on that date. Transitional consents and dossiers continue under
  Law Art 39.
- **Data tiers:** basic data (Decree Art 3) and sensitive data (Decree Art 4(1)); sensitive
  processing requires the Art 4(2) measures.
- **Consent:** Law Art 9 standard applies to basic and sensitive data; Decree Art 6 lists
  verifiable methods and requires the sensitive-data notice.
- **DPIA:** required for every processing activity (Law Art 21; Decree Art 19), submitted
  within 60 days of first processing, retained and updated under Law Art 22.
- **Cross-border:** separate impact assessment dossier submitted within 60 days of the first
  transfer (Law Art 20; Decree Art 18); exemptions in Law Art 20(6) and Decree Art 17(3).
- **Violation notification:** Law Art 23 72-hour clock from detection; Decree Art 28 Form No.
  08; special subject-notice rules in Decree Arts 8(3) and 29.
- **Sanctions:** Law Art 8 administrative fine maxima; individuals pay half of organisational
  fines.

## Data Tier Classification Middleware

Route requests through a classifier that stamps a `X-VN-Data-Tier` header so downstream
Workers enforce the correct handling path. The field names track Decree Art 4(1)(a)–(m).

```typescript
// workers/pdpd-classifier.ts
const SENSITIVE_FIELDS = new Set([
  "racial_ethnic_origin", "political_views", "religious_belief",
  "private_life_secret", "health", "biometric", "genetic",
  "sexual_life", "criminal_record", "position",
  "eid_credentials", "id_document_image",
  "bank_account", "bank_card", "bank_transaction", "financial_credit",
  "online_behaviour",
]);

interface ClassifiedPayload {
  fields: string[];
}

export default {
  async fetch(request: Request): Promise<Response> {
    if (request.method !== "POST") return new Response("Method Not Allowed", { status: 405 });

    const body = await request.json<ClassifiedPayload>();
    const tier = body.fields.some(f => SENSITIVE_FIELDS.has(f)) ? "sensitive" : "basic";

    const upstream = new Request(request.url, {
      method: request.method,
      headers: new Headers({
        ...Object.fromEntries(request.headers),
        "X-VN-Data-Tier": tier,
        "X-VN-Classified-At": new Date().toISOString(),
      }),
      body: JSON.stringify(body),
    });

    return fetch(upstream);
  },
};
```

## Consent Registration with Audit Record

Law Art 9 and Decree Art 6 require verifiable, per-purpose consent; the controller stores the
consent record and bears the burden of proof (Decree Art 6(2)). There is no authority filing
requirement; records must be produced on inspection (Law Art 35; Decree Art 31).

```typescript
// workers/pdpd-consent.ts
import { D1Database, Queue } from "@cloudflare/workers-types";

interface Env {
  DB: D1Database;
  AUDIT_QUEUE: Queue;
}

interface ConsentRequest {
  subjectId: string;
  dataTier: "basic" | "sensitive";
  purposes: string[];
  consentMethod:
    | "written" | "recorded_call" | "sms_syntax"
    | "email_or_web" | "other_printable";
  evidenceRef: string;
  sensitiveAcknowledged?: boolean;
  defaultConsent?: boolean;
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    if (request.method !== "POST") return new Response("Method Not Allowed", { status: 405 });

    const body = await request.json<ConsentRequest>();

    if (body.defaultConsent) {
      return new Response(
        JSON.stringify({ error: "Decree 356 Art 6(3): default consent is prohibited" }),
        { status: 400, headers: { "Content-Type": "application/json" } }
      );
    }
    if (!body.purposes || body.purposes.length === 0) {
      return new Response(
        JSON.stringify({ error: "Law 91 Art 9(4)(a): consent must be per specific purpose" }),
        { status: 400, headers: { "Content-Type": "application/json" } }
      );
    }
    if (!body.evidenceRef) {
      return new Response(
        JSON.stringify({ error: "Decree 356 Art 6(1)-(2): verifiable consent evidence required" }),
        { status: 400, headers: { "Content-Type": "application/json" } }
      );
    }
    if (body.dataTier === "sensitive" && body.sensitiveAcknowledged !== true) {
      return new Response(
        JSON.stringify({ error: "Decree 356 Art 6(4): inform the subject that the data are sensitive" }),
        { status: 400, headers: { "Content-Type": "application/json" } }
      );
    }

    const consentId = crypto.randomUUID();
    const now = new Date().toISOString();

    await env.DB.prepare(
      `INSERT INTO pdpd_consent
         (id, subject_id, data_tier, purposes, consent_method, evidence_ref,
          sensitive_acknowledged, granted_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?)`
    ).bind(
      consentId, body.subjectId, body.dataTier,
      JSON.stringify(body.purposes), body.consentMethod, body.evidenceRef,
      body.sensitiveAcknowledged ? 1 : 0, now
    ).run();

    await env.AUDIT_QUEUE.send({
      event: "consent_recorded",
      consentId,
      subjectId: body.subjectId,
      timestamp: now,
    });

    return new Response(JSON.stringify({ consentId, grantedAt: now }), {
      status: 201,
      headers: { "Content-Type": "application/json" },
    });
  },
};
```

## Personal Data Protection Impact Assessment (DPIA) Tracker

Law Art 21 requires a DPIA dossier for every processing activity and Law Art 20 a separate
cross-border transfer impact assessment dossier. Both are submitted within 60 days of the
first processing activity or first cross-border transfer, not before it, and are updated
under Law Art 22 / Decree Art 20.

```typescript
// workers/pdpia-tracker.ts
import { D1Database } from "@cloudflare/workers-types";

interface Env { DB: D1Database; }

interface PdpiaEntry {
  kind: "processing" | "cross_border";
  processingActivityId: string;
  dataTier: "basic" | "sensitive";
  crossBorderDestinations?: string[];
  riskLevel: "low" | "medium" | "high";
  mitigations: string[];
  startDate: string; // first processing day, or first day of cross-border transfer
  exempt?: boolean;
}

const FORM_BY_KIND = {
  processing: "Form No. 10",
  cross_border: "Form No. 09",
} as const;

const ATTACHMENTS_BY_KIND = {
  processing: "Form No. 02a/02b",
  cross_border: "Form No. 01a/01b",
} as const;

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    if (request.method !== "POST") return new Response("Method Not Allowed", { status: 405 });

    const body = await request.json<PdpiaEntry>();
    const exempt = body.exempt === true;
    const filingDeadline = exempt
      ? null
      : new Date(
          new Date(body.startDate).getTime() + 60 * 24 * 60 * 60 * 1000
        ).toISOString(); // 60 days from first processing/transfer

    const id = crypto.randomUUID();

    await env.DB.prepare(
      `INSERT INTO pdpia_register
         (id, kind, activity_id, data_tier, cross_border_dest, risk_level,
          mitigations, start_date, form_code, attachments, exempt,
          filing_deadline, filed_at, updated_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, NULL)`
    ).bind(
      id, body.kind, body.processingActivityId, body.dataTier,
      body.crossBorderDestinations ? JSON.stringify(body.crossBorderDestinations) : null,
      body.riskLevel, JSON.stringify(body.mitigations), body.startDate,
      FORM_BY_KIND[body.kind], ATTACHMENTS_BY_KIND[body.kind],
      exempt ? 1 : 0, filingDeadline
    ).run();

    return new Response(JSON.stringify({
      pdpiaId: id,
      kind: body.kind,
      form: FORM_BY_KIND[body.kind],
      attachments: ATTACHMENTS_BY_KIND[body.kind],
      filingDeadline,
      note: exempt
        ? "Exempt: record the basis (Law Art 20(6) or 21(6); Decree Art 17(3))"
        : "Submit one original to the specialised agency via the National Portal or agency",
    }), {
      status: 201,
      headers: { "Content-Type": "application/json" },
    });
  },
};
```

## Breach Notification Queue Consumer

Law Art 23 requires notification to the specialised agency within 72 hours from detection of a
qualifying violation. Decree Art 28 requires Form No. 08. A Queue consumer writes an
idempotent outbox record and retries only on database failure; the operator files the form
through the National Portal on Personal Data Protection or the specialised agency.

```typescript
// workers/breach-queue-consumer.ts
import { D1Database, MessageBatch } from "@cloudflare/workers-types";

interface Env {
  DB: D1Database;
}

interface BreachMessage {
  incidentId: string;
  affectedCount: number;
  dataCategories: string[];
  detectedAt: string;
  description: string;
}

export default {
  async queue(batch: MessageBatch<BreachMessage>, env: Env): Promise<void> {
    for (const msg of batch.messages) {
      const ev = msg.body;
      const detected = new Date(ev.detectedAt);
      const dueAt = new Date(detected.getTime() + 72 * 60 * 60 * 1000).toISOString();
      const hoursElapsed = (Date.now() - detected.getTime()) / 3_600_000;

      const form08 = {
        form: "Form No. 08 (Decree 356/2025/ND-CP Art 28)",
        law_ref: "Law 91/2025/QH15 Art 23",
        incident_id: ev.incidentId,
        detected_at: ev.detectedAt,
        due_at: dueAt,
        affected_count: ev.affectedCount,
        data_categories: ev.dataCategories,
        nature: ev.description,
        hours_elapsed_at_preparation: Math.round(hoursElapsed),
      };

      try {
        await env.DB.prepare(
          `INSERT INTO breach_notifications
             (incident_id, form_code, channel, payload_json, detected_at, due_at,
              hours_elapsed, status)
           VALUES (?, 'Form No. 08', 'specialised_agency_or_national_portal',
                   ?, ?, ?, ?, 'pending_filing')`
        ).bind(
          ev.incidentId, JSON.stringify(form08), ev.detectedAt, dueAt,
          Math.round(hoursElapsed)
        ).run();
        msg.ack();
      } catch {
        msg.retry({ delaySeconds: 300 }); // retry after 5 min
      }
    }
  },
};
```

## Anti-patterns

- Treating all personal data as "basic" tier to avoid the DPIA dossier — Law Art 21 requires a
  dossier for every processing activity, not only sensitive processing.
- Filing the DPIA or cross-border dossier after the 60-day window has elapsed from first
  processing or first transfer; track `start_date` at activity creation, not discovery. The
  deadline is 60 days after the start, not a pre-approval.
- Treating silence, pre-ticked boxes or default settings as consent — Law Art 9(4)(d) and
  Decree Art 6(3) prohibit it.
- Requiring a signed paper document for sensitive data — Law Art 9 and Decree Art 6 allow
  verifiable electronic and other methods, with the Art 6(4) sensitive-data notice.
- Cross-border transfers without a Form No. 09 dossier or an applicable exemption — Law Art 20
  requires the dossier within 60 days of the first transfer; Law Art 20(6) and Decree Art
  17(3) list exemptions.
- Calling `msg.ack()` before the outbox row is durably written — retry on database failure so
  the 72-hour filing window is not missed; do not treat an HTTP 200 as proof of filing because
  no public API is established.
- Claiming a public MPS/A05 notification endpoint — Decree Art 28(2) provides for submission
  via the National Portal or the agency using Form No. 08.

## Gotchas

- Law 91 applies to personal data in digital or other forms (Law Art 2(1)); Worker-only
  enforcement misses offline or CRM systems that must also comply.
- The DPIA obligation covers collecting and processing, not just storing, personal data —
  edge collection Workers need classification too.
- The DPIA applies to all processing, not only sensitive data (Law Art 21); the cross-border
  dossier is separate (Law Art 20).
- No public API is established for breach notification; file Form No. 08 via the National
  Portal on Personal Data Protection (https://baovedlcn.gov.vn/) or the specialised agency,
  and record the filing.
- Position/biometric incidents require notice to affected data subjects within 72 hours from
  detection (Decree Art 29); finance, banking and credit entities notify the agency and data
  subjects within 72 hours of detecting sensitive-data leakage or loss (Decree Art 8(3)).
- Small/start-up enterprises and household/micro-enterprises have limited exemptions from Law
  Arts 21, 22 and Art 33(2) (Law Art 38; Decree Art 41); they do not apply when the entity
  provides personal data processing services, directly processes sensitive data, or processes
  100,000 or more data subjects.
- Decree Art 3(11) covers other information that identifies or helps identify a person; assess
  whether stored IP or device identifiers identify a person before treating them as
  non-personal.
- Decree Art 12(4) requires personal data in cloud environments to be encrypted at rest and in
  transit with strict access delegation.

## Verification

1. POST to classifier with `fields: ["health"]` — confirm `X-VN-Data-Tier: sensitive` response
   header.
2. POST a consent record with `dataTier: "sensitive"` and no `sensitiveAcknowledged` — expect
   HTTP 400.
3. POST a consent record with `defaultConsent: true` — expect HTTP 400.
4. Create a `processing` DPIA with a `startDate` 61 days ago; query `pdpia_register` and
   confirm `filing_deadline < NOW()` — alert should fire. Repeat with `kind: "cross_border"`
   and confirm `form_code = 'Form No. 09'`.
5. Enqueue a breach message with `detectedAt` 70 hours ago; confirm the Queue consumer writes
   a `pending_filing` outbox row with `hours_elapsed ≈ 70` and `due_at` in the past, and
   retries only on DB errors.
6. Withdraw consent for a subject, let the rights consumer run, and confirm downstream data
   access returns 403 and `revoked_at` is set.

## Related

- [Vietnam Law 91/2025/QH15 Workers D1](vietnam-decree-13-workers-d1-compliance.md)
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
- Cloudflare Queues:
  https://developers.cloudflare.com/queues/
- Cloudflare D1:
  https://developers.cloudflare.com/d1/
