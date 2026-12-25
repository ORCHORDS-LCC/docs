# Uganda Data Protection and Privacy Act 2019 — Cloudflare Workers & D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-25 against the Data Protection and Privacy Act 2019 (Act 9 of 2019, Cap 97), the Data Protection and Privacy Regulations 2021 (SI 21 of 2021), and Cloudflare documentation.

Earlier revisions cited "Sec. 23, Reg. 4" for registration, s.13 for consent with a statutory withdrawal right, s.2 for sensitive personal data, said rights must be fulfilled within 21 days and included portability, imposed a 48-hour breach-notification deadline and an invented ">200 or sensitive" subject-notification rule (Reg. 18), described penalties of UGX 250,000–2,000,000 and UGX 5,000,000 or 3 years, said the PDPO investigates on its own motion from media reports, and hardcoded an adequacy-country list. Corrected positions:

- Uganda's DPPA was assented on 25 February 2019 and published and commenced on 3 May 2019; it is one of the first comprehensive data protection statutes in East Africa. The Regulations are SI 21 of 2021 (made 29 January 2021, gazetted 12 March 2021), not SI No. 2 of 2021.
- Registration: ss.29–30 (Data Protection Register; public inspection) and Regulations Part V regs 15–23 (every data collector, processor and controller must register; application Form 2 under reg 16; certificate Form 4 under reg 19; registration valid **12 months** under reg 20; renewal at least **3 months before expiry** under reg 23, Form 1; fee UGX 100,000 under Schedule 2). Not Sec. 23, Reg. 4.
- Consent: s.7(1) prohibits collecting or processing personal data without prior consent, subject to the s.7(2) exceptions (authorised or required by law; necessary for a public body's public duty, national security, or prevention/detection/investigation/prosecution/punishment of an offence or breach of law; contract or pre-contract; medical purposes; compliance with a legal obligation). Consent is defined in s.2 as a freely given, specific, informed and unambiguous indication by statement or clear affirmative action. The Act does not state a right of withdrawal; the withdrawal endpoint is a product control. Section 13 is the duty to give information before collection, not the consent rule.
- Special personal data: s.9 (not s.2) lists religious or philosophical beliefs, political opinion, sexual life, financial information, health status and medical records, which are prohibited unless a s.9(3) exception applies (including freely given consent under s.9(3)(b)). The Form 7 footnote also lists racial/ethnic origin, trade-union membership, genetic and biometric data as special categories.
- Cross-border transfers: s.19 requires a controller or processor based in Uganda that processes or stores personal data outside Uganda to ensure the destination country has adequate measures at least equivalent to the DPPA (s.19(a)) or that the data subject consented (s.19(b)); regulation 30 details how this is demonstrated. No statutory adequacy list has been published and the hardcoded `UG_ADEQUATE_COUNTRIES` set was invented.
- Rights: the DPPA has no data portability right. Deadlines differ by right: access promptly and in any event within 30 days of receipt (s.24(9), Form 8 under reg 35(1)); prevent processing within 14 days (s.25(2)); stop direct marketing within 14 days (s.26(2)); automated decisions within 21 days (s.27(3)); correction or deletion request decided in writing within 7 days (reg 29(2)). The Authority may order rectification, blocking, erasure or destruction on complaint (s.28). The single "21-day SLA" was wrong.
- Breach notification: s.23(1) requires immediate notification to the Authority in the prescribed manner (Form 7, reg 33) where there are reasonable grounds to believe personal data has been accessed or acquired by an unauthorised person; s.23(2) leaves the decision whether to notify data subjects to the Authority, which instructs the controller; reg 33(3)(a)–(f) sets the content; s.23(3) lists notification methods; s.23(6) allows the Authority to order compliance within 7 days. There is no 48-hour deadline and no self-assessed ">200 or sensitive" subject-notification rule.
- Penalties: Part VIII ss.35–38. A currency point is UGX 20,000. Section 35 (unlawful obtaining or disclosure): fine up to 240 currency points (UGX 4,800,000) or up to 10 years, or both; s.36 (unlawful destruction, deletion, concealment or alteration): fine not less than 240 currency points or up to 10 years, or both; s.37 (sale of personal data): fine up to 245 currency points (UGX 4,900,000) or up to 10 years, or both; s.38 makes corporations and their officers liable and allows a fine up to 2% of annual gross turnover. Section 33 provides compensation to data subjects.
- Cloudflare's Kampala (EBB), Nairobi (NBO) and Mombasa (MBA) PoPs serve Ugandan traffic, but D1 has no Africa region: `afr` location hints are unsupported, databases run in ENAM, WNAM, WEUR, EEUR, APAC or OC, and `jurisdiction` supports only `eu`, `fedramp` and `us`; hints are not guarantees.

## Symptom / Use-case

Your platform has users in Uganda and must comply with the **Data Protection and Privacy Act 2019 (DPPA)** and its **Data Protection and Privacy Regulations 2021**. The Act is administered by the **Personal Data Protection Office (PDPO)** under the National Information Technology Authority – Uganda (NITA-U). This article covers collector registration, consent flows, cross-border transfer controls, subject rights handling, and breach notification using Cloudflare Workers, D1, R2, and KV.

## Context

Uganda's DPPA is one of the first comprehensive data protection statutes in East Africa and draws on the EU GDPR framework:

- **Data collector/processor registration (ss.29–30; Regs 15–23)**: Every data collector, processor and controller must register with the PDPO before commencing operations; a certificate is valid for 12 months (Reg. 20) and renewal is due at least 3 months before expiry (Reg. 23).
- **Consent (s.7; definition in s.2)**: Prior consent is required unless a s.7(2) exception applies (law, public duty, national security, crime prevention/detection/investigation/prosecution, contract/pre-contract, medical purposes, legal obligation). Consent must be freely given, specific, informed and unambiguous.
- **Special personal data (s.9)**: Religious or philosophical beliefs, political opinion, sexual life, financial information, health status, medical records — protected unless a s.9(3) exception applies (including freely given consent).
- **Cross-border transfers (s.19; Reg. 30)**: Only where the destination country has adequate measures at least equivalent to the DPPA, or the data subject consents.
- **Data subject rights (ss.13, 16, 24–28)**: Access (30 days), prevent processing (14 days), stop direct marketing (14 days), automated decisions (21 days), correction/deletion (decision in 7 days under Reg. 29), plus Authority remedies under s.28.
- **Breach notification (s.23; Reg. 33)**: Notify the Authority immediately; the Authority decides whether data subjects must be notified.
- **Penalties (ss.35–38)**: Fines of 240–245 currency points (UGX 4.8–4.9 million at UGX 20,000 per currency point) or up to 10 years, or both; corporations and their officers liable with fines up to 2% of annual gross turnover; s.33 compensation.

---

## 1. Collector/Processor Registration Tracking

```typescript
// src/compliance/ug-registration.ts
import type { Env } from "../types";

interface UGPDPORegistration {
  registrationNumber: string;
  registrationType: "collector" | "processor" | "both";
  entityName: string;
  registeredAt: string;
  expiresAt: string; // 12 months from registration (Reg. 20)
  dpoContact: string;
}

export async function storeUGRegistration(
  reg: UGPDPORegistration,
  env: Env
): Promise<void> {
  // Reg. 23 requires renewal at least 3 months before expiry, so let the KV
  // entry expire 90 days before the certificate does.
  const renewalAlertAt = new Date(reg.expiresAt).getTime() - 90 * 24 * 60 * 60 * 1000;
  const expirationTtl = Math.max(60, Math.floor((renewalAlertAt - Date.now()) / 1000));
  await env.UG_COMPLIANCE_KV.put(
    "ug:pdpo-registration",
    JSON.stringify(reg),
    { expirationTtl }
  );

  await env.DB.prepare(
    `INSERT OR REPLACE INTO ug_registration_log
       (reg_number, reg_type, entity_name, registered_at, expires_at, dpo_contact)
     VALUES (?, ?, ?, ?, ?, ?)`
  )
    .bind(
      reg.registrationNumber,
      reg.registrationType,
      reg.entityName,
      reg.registeredAt,
      reg.expiresAt,
      reg.dpoContact
    )
    .run();
}

export async function assertUGRegistrationValid(env: Env): Promise<void> {
  const reg = await env.UG_COMPLIANCE_KV.get("ug:pdpo-registration");
  if (!reg) {
    throw new Error(
      "UG_DPPA: No active PDPO registration found. " +
        "Operations must cease until registration is renewed."
    );
  }
  const parsed: UGPDPORegistration = JSON.parse(reg);
  if (new Date(parsed.expiresAt) < new Date()) {
    throw new Error(`UG_DPPA: PDPO registration expired at ${parsed.expiresAt}.`);
  }
}
```

---

## 2. Consent Collection and Withdrawal

Section 7(1) prohibits collecting or processing personal data without prior consent, subject to the s.7(2) exceptions. Consent must be a freely given, specific, informed and unambiguous indication by statement or clear affirmative action (s.2). The DPPA does not state a statutory right of withdrawal; the endpoint below implements withdrawal as a product control.

```typescript
// src/routes/ug-consent.ts
import type { Env } from "../types";
import { assertUGRegistrationValid } from "../compliance/ug-registration";

const UG_COUNTRY = "UG";

interface UGConsentBody {
  userId: string;
  email: string;
  purposes: string[];
  sensitiveCategories?: string[];
  consentVersion: string;
}

export function isUgandanUser(request: Request): boolean {
  return (request.cf?.country as string) === UG_COUNTRY;
}

export async function collectUGConsent(
  request: Request,
  env: Env
): Promise<Response> {
  // Verify registration before any data collection
  await assertUGRegistrationValid(env);

  const body = await request.json<UGConsentBody>();

  // Special personal data (s.9) requires a separate explicit consent signal (s.9(3)(b))
  if (body.sensitiveCategories && body.sensitiveCategories.length > 0) {
    const explicitHeader = request.headers.get("X-UG-Explicit-Consent");
    if (explicitHeader !== "true") {
      return new Response(
        JSON.stringify({ error: "UG_SPECIAL_DATA_EXPLICIT_CONSENT_REQUIRED" }),
        { status: 422 }
      );
    }
  }

  const consentedAt = new Date().toISOString();
  await env.DB.prepare(
    `INSERT INTO ug_consent_log
       (user_id, email, purposes, sensitive_categories, consent_version, consented_at)
     VALUES (?, ?, ?, ?, ?, ?)
     ON CONFLICT(user_id) DO UPDATE SET
       purposes = excluded.purposes,
       sensitive_categories = excluded.sensitive_categories,
       consent_version = excluded.consent_version,
       consented_at = excluded.consented_at,
       withdrawn_at = NULL`
  )
    .bind(
      body.userId,
      body.email,
      JSON.stringify(body.purposes),
      JSON.stringify(body.sensitiveCategories ?? []),
      body.consentVersion,
      consentedAt
    )
    .run();

  return new Response(JSON.stringify({ ok: true, consentedAt }), { status: 201 });
}

export async function withdrawUGConsent(userId: string, env: Env): Promise<Response> {
  await env.DB.prepare(
    `UPDATE ug_consent_log SET withdrawn_at = ? WHERE user_id = ?`
  )
    .bind(new Date().toISOString(), userId)
    .run();
  await env.UG_COMPLIANCE_KV.put(`ug:consent-withdrawn:${userId}`, "1");
  return new Response(JSON.stringify({ ok: true }), { status: 200 });
}
```

---

## 3. Cross-Border Transfer Controls

Section 19 requires a controller or processor based in Uganda that processes or stores personal data outside Uganda to ensure the destination country has adequate measures at least equivalent to the DPPA (s.19(a)) or that the data subject consented (s.19(b)). Regulation 30 sets out how adequacy or consent is demonstrated to the PDPO, including the manner and form of consent (reg 30(3)). No statutory adequacy list has been published, so record the assessed basis for each destination instead of hardcoding a list.

```typescript
// src/middleware/ug-transborder.ts
import type { Env } from "../types";

// No statutory adequacy list is published under s.19(a); record each destination's
// documented adequacy assessment or the data subject's consent (s.19(b); Reg. 30).
type TransferBasis = "adequacy_assessment" | "consent";

export async function enforceUGTransborder(
  destinationCountry: string,
  userId: string,
  env: Env,
  adequacyAssessed: boolean = false
): Promise<void> {
  const basis: TransferBasis = adequacyAssessed ? "adequacy_assessment" : "consent";

  if (basis === "consent") {
    const consent = await env.DB.prepare(
      `SELECT purposes FROM ug_consent_log
       WHERE user_id = ? AND withdrawn_at IS NULL`
    )
      .bind(userId)
      .first<{ purposes: string }>();

    const purposes: string[] = consent ? JSON.parse(consent.purposes) : [];
    if (!purposes.includes("international_transfer")) {
      throw new Error(
        `UG_TRANSBORDER_BLOCKED: No consent or safeguard for transfer to ${destinationCountry}`
      );
    }
  }

  await env.DB.prepare(
    `INSERT INTO ug_transfer_log (user_id, destination_country, basis, transferred_at)
     VALUES (?, ?, ?, ?)`
  )
    .bind(userId, destinationCountry, basis, new Date().toISOString())
    .run();
}
```

---

## 4. Data Subject Rights — Statutory Deadlines

The DPPA gives rights to be informed before collection (s.13), access (s.24 — comply promptly and in any event within **30 days** of receipt, s.24(9), Form 8 under reg 35(1)), prevent processing (s.25 — respond within **14 days**, s.25(2)), stop direct marketing (s.26 — respond within **14 days**, s.26(2)), automated decisions (s.27 — reconsider and respond within **21 days**, s.27(3)), and correction or deletion (s.16; a request is decided in writing within **7 days** under reg 29(2)); on complaint the Authority may order rectification, blocking, erasure or destruction (s.28). There is no data portability right.

```typescript
// src/routes/ug-dsr.ts
import type { Env } from "../types";

type UGRightAction = "access" | "rectify" | "erase" | "object" | "automated_decision";

// s.24(9): 30 days | s.25(2)/s.26(2): 14 days | s.27(3): 21 days | Reg. 29(2): 7 days
const UG_RESPONSE_DAYS: Record<UGRightAction, number> = {
  access: 30,
  rectify: 7,
  erase: 7,
  object: 14,
  automated_decision: 21,
};

export async function handleUGSubjectRight(
  request: Request,
  env: Env
): Promise<Response> {
  const { userId, action, updates } = await request.json<{
    userId: string;
    action: UGRightAction;
    updates?: Record<string, unknown>;
  }>();

  const receivedAt = new Date();
  const respondBy = new Date(
    receivedAt.getTime() + UG_RESPONSE_DAYS[action] * 24 * 60 * 60 * 1000
  ).toISOString();
  const ticketId = crypto.randomUUID();

  await env.DB.prepare(
    `INSERT INTO ug_dsr_log (ticket_id, user_id, action, received_at, respond_by, status)
     VALUES (?, ?, ?, ?, ?, 'OPEN')`
  )
    .bind(ticketId, userId, action, receivedAt.toISOString(), respondBy)
    .run();

  switch (action) {
    case "access": {
      const [user, consent, transfers] = await Promise.all([
        env.DB.prepare(`SELECT * FROM users WHERE id = ?`).bind(userId).first(),
        env.DB.prepare(`SELECT * FROM ug_consent_log WHERE user_id = ?`).bind(userId).first(),
        env.DB.prepare(`SELECT * FROM ug_transfer_log WHERE user_id = ?`).bind(userId).all(),
      ]);
      await fulfillDSR(ticketId, env);
      return new Response(
        JSON.stringify({ ticketId, data: { user, consent, transfers: transfers.results } }),
        { status: 200 }
      );
    }
    case "erase": {
      await env.DB.prepare(`DELETE FROM users WHERE id = ?`).bind(userId).run();
      await env.DB.prepare(`DELETE FROM ug_consent_log WHERE user_id = ?`).bind(userId).run();
      const r2Objects = await env.USER_BUCKET.list({ prefix: `users/${userId}/` });
      await Promise.all(r2Objects.objects.map((o) => env.USER_BUCKET.delete(o.key)));
      await env.UG_COMPLIANCE_KV.delete(`ug:consent-withdrawn:${userId}`);
      await fulfillDSR(ticketId, env);
      return new Response(JSON.stringify({ ticketId, action: "erased" }), { status: 200 });
    }
    default:
      await env.BREACH_QUEUE.send({ type: "UG_DSR", ticketId, userId, action, updates });
      return new Response(
        JSON.stringify({ ticketId, respondBy, status: "QUEUED" }),
        { status: 202 }
      );
  }
}

async function fulfillDSR(ticketId: string, env: Env): Promise<void> {
  await env.DB.prepare(
    `UPDATE ug_dsr_log SET status = 'FULFILLED', fulfilled_at = ? WHERE ticket_id = ?`
  )
    .bind(new Date().toISOString(), ticketId)
    .run();
}
```

---

## 5. Immediate Breach Notification to the Authority (s.23; Reg. 33)

Section 23(1) requires a collector, processor or controller that believes personal data has been accessed or acquired by an unauthorised person to **immediately** notify the Authority in the prescribed manner (Form 7) of the unauthorised access or acquisition and the remedial action taken. Under s.23(2) the Authority determines whether the data subject must be notified and instructs the controller. Regulation 33(3)(a)–(f) sets the content: nature of the breach, personal data affected, categories and approximate number of data subjects, likely consequences, remedial measures taken or proposed, and contact details. Regulation 33(4)–(5) requires the Office to give immediate guidance, including on notifying data subjects. Notification methods under s.23(3) are registered mail, email, prominent website notice or mass media; s.23(5) allows the Authority to direct publicity; s.23(6) allows the Authority to order compliance within 7 days. There is no 48-hour deadline and no self-assessed subject-notification threshold.

```typescript
// src/breach/ug-breach.ts
import type { Env } from "../types";

export interface UGBreachEvent {
  incidentId: string;
  affectedCount: number;
  containsSpecialData: boolean; // s.9 special personal data
  dataCategories: string[];
  discoveredAt: string;
  remedialActions: string[];
}

export type UGAuthorityDirection = "notify_subjects" | "no_notification";

export async function recordUGBreach(
  event: UGBreachEvent,
  env: Env
): Promise<void> {
  await env.DB.prepare(
    `INSERT INTO ug_breach_log
       (incident_id, affected_count, contains_special, data_categories,
        discovered_at, remedial_actions, status, authority_direction,
        pdpo_reference, subject_notified_at)
     VALUES (?, ?, ?, ?, ?, ?, 'PENDING_SUBMISSION', 'awaiting_authority', NULL, NULL)`
  )
    .bind(
      event.incidentId,
      event.affectedCount,
      event.containsSpecialData ? 1 : 0,
      JSON.stringify(event.dataCategories),
      event.discoveredAt,
      JSON.stringify(event.remedialActions)
    )
    .run();

  // s.23(1) and Reg. 33: submit Form 7 to the Authority immediately; the Authority
  // then directs whether data subjects must be notified (s.23(2)).
  await env.BREACH_QUEUE.send({
    regulator: "PDPO_UG",
    incidentId: event.incidentId,
    form: "Form 7",
  });
}

export async function recordUGAuthorityDirection(
  incidentId: string,
  direction: UGAuthorityDirection,
  pdpoReference: string,
  env: Env
): Promise<void> {
  await env.DB.prepare(
    `UPDATE ug_breach_log
        SET authority_direction = ?, pdpo_reference = ?,
            status = CASE WHEN ? = 'no_notification'
                          THEN 'CLOSED' ELSE 'AWAITING_SUBJECT_NOTICE' END
      WHERE incident_id = ?`
  )
    .bind(direction, pdpoReference, direction, incidentId)
    .run();
}
```

---

## Anti-patterns

- **Starting data collection before PDPO registration is confirmed** — ss.29–30 and Regs 15–23 make registration with the Office a precondition; the Authority can enforce from the first collection.
- **Relying on "legitimate interests" for any processing** — the DPPA does not enumerate legitimate interests as a lawful basis; s.7(1) requires prior consent unless a s.7(2) exception applies (law, public duty, national security, crime, contract, medical purposes, legal obligation).
- **Setting the breach notification clock to 48 or 72 hours** — s.23(1) requires immediate notification to the Authority; the Authority, not the controller, decides whether data subjects must be notified (s.23(2)).
- **Accepting a single consent checkbox that covers both regular and special personal data** — s.9 special personal data requires a clearly separate, explicit opt-in (s.9(3)(b)).
- **Hardcoding an adequacy-country list** — no statutory adequacy list is published; assess s.19(a) adequacy or rely on s.19(b) consent and record the basis under Reg. 30.

## Gotchas

- The PDPO's functions under s.5(1) include monitoring, investigating and reporting on observance of the Act (s.5(1)(c)) and receiving and investigating complaints (s.5(1)(e)); s.32 requires the Authority to investigate every complaint, and s.5(3) makes the Office independent. No separate own-motion clause was relied on here.
- Deadlines differ by right and run from receipt: access 30 days (s.24(9)), prevent processing and direct marketing 14 days (s.25(2), s.26(2)), automated decisions 21 days (s.27(3)), correction/deletion decision 7 days (Reg. 29(2)). There is no data portability right in the DPPA.
- Registration is valid for 12 months and renewal is due at least 3 months before expiry (Reg. 23); the KV entry now expires 90 days before expiry as a soft alert, and a Cron Trigger should also verify the D1 expiry date and alert via queue 30 days out.
- Data processors (not just collectors) must independently register (Reg. 15); if you act as a processor for a Ugandan controller, you share registration obligations.
- Cloudflare's Kampala (EBB), Nairobi (NBO) and Mombasa (MBA) PoPs serve Ugandan traffic. D1 has no Africa region (`afr` hints unsupported; supported regions ENAM/WNAM/WEUR/EEUR/APAC/OC; `jurisdiction` only `eu`, `fedramp`, `us`), so D1 storage of Ugandan data is a transfer outside Uganda requiring an s.19(a) adequacy assessment or s.19(b) consent documented under Reg. 30.

## Verification

```sql
-- DSR tickets nearing deadline
SELECT ticket_id, user_id, action, respond_by
FROM ug_dsr_log
WHERE status = 'OPEN'
  AND respond_by < datetime('now', '+3 days');
-- Expected: 0 rows

-- Breach reports not yet submitted to the Authority (s.23(1) requires immediate notice)
SELECT incident_id, discovered_at
FROM ug_breach_log
WHERE status = 'PENDING_SUBMISSION';
-- Expected: 0 rows

-- Breaches awaiting the Authority's direction on data-subject notice (s.23(2))
SELECT incident_id, discovered_at
FROM ug_breach_log
WHERE authority_direction = 'awaiting_authority';
-- Expected: 0 rows after the Authority responds

-- Verify registration KV key exists
-- wrangler kv key get --namespace-id=<UG_COMPLIANCE_KV> "ug:pdpo-registration"

-- Users without consent records
SELECT u.id, u.email
FROM users u
LEFT JOIN ug_consent_log c ON c.user_id = u.id
WHERE u.country = 'UG' AND c.user_id IS NULL;
-- Expected: 0 rows
```

## Related

- [Kenya Data Protection Act Workers D1](kenya-data-protection-act-workers-d1.md)
- [Nigeria NDPR Workers D1](nigeria-ndpr-workers-d1.md)
- [Ghana Data Protection Act Workers D1 Compliance](ghana-data-protection-act-workers-d1-compliance.md)
- [South Africa POPIA Workers D1](south-africa-popia-workers-d1.md)
- [Audit Log Mandatory](audit-log-mandatory.md)
- [Cross-Border Data Transfer Cloudflare Workers](cross-border-data-transfer-cloudflare-workers.md)

## Sources

- Data Protection and Privacy Act 2019 (Act 9 of 2019, Cap 97), ULII: https://ulii.org/en/akn/ug/act/2019/9/eng@2019-05-03
- Data Protection and Privacy Act 2019, Cap 97 (NITA-U PDF): https://www.nita.go.ug/sites/default/files/2026-09/Data%20Protection%20and%20Privacy%20Act%20cap%2097.pdf
- Data Protection and Privacy Regulations 2021 (SI 21 of 2021): https://ulii.org/akn/ug/act/si/2021/21/eng@2021-03-12
- Personal Data Protection Office: https://pdpo.go.ug/
- Form 7 — Notification of Data Breach: https://pdpo.go.ug/media/2022/02/Form_7_-_Notification_of_Data_Breach.pdf
- NITA-Uganda: https://www.nita.go.ug/
- Cloudflare — D1 data location: https://developers.cloudflare.com/d1/configuration/data-location/
- Cloudflare — network locations: https://www.cloudflare.com/network/
