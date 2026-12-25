# Iowa Consumer Data Protection Act (CDPA) — Cloudflare Workers & D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-25 against Iowa Code 2026 chapter 715D (Consumer Data Protections, 2023 Acts ch. 17, SF 262) and chapter 715C (Personal Information Security Breach Protection), the enrolled SF 262 and the Iowa Legislature bill history.

Earlier revisions said sensitive data was Sec. 715D.2 and required opt-in consent; said the 90-day cure had no cure available for repeat violations and applied per violation series so a systematic pattern forfeited it; said breach notification was due within 30 to 45 days depending on scope and that financial data or a Social Security number triggered Attorney General notice regardless of count; said honouring Global Privacy Control was a defensible safe harbour; cited sensitive data as Sec. 715D.1(11); checked only the 100,000-consumer threshold at the edge; and compared `request.cf.region` to the postal code `"IA"`. Corrected positions:

- **Scope and exemptions (§ 715D.2(1)-(2))**: the chapter applies to a person conducting business in Iowa or producing products or services targeted to Iowa residents that during a calendar year (a) controls or processes personal data of at least 100,000 consumers, or (b) controls or processes personal data of at least 25,000 consumers and derives over 50% of gross revenue from the sale of personal data. Exemptions cover the state and political subdivisions; financial institutions, affiliates of financial institutions and data subject to GLBA Title V; persons subject to and complying with HIPAA and HITECH regulations; nonprofit organizations; and institutions of higher education. Data exemptions are listed in § 715D.2(3)(a)-(r).
- **Sensitive data (§ 715D.1(26), not § 715D.2 or § 715D.1(11))**: (a) racial or ethnic origin, religious beliefs, mental or physical health diagnosis, sexual orientation, or citizenship or immigration status, except to the extent the data is used to avoid discrimination on the basis of a protected class that would violate a federal or state anti-discrimination law; (b) genetic or biometric data processed for the purpose of uniquely identifying a natural person; (c) personal data collected from a known child (a child is under 13, § 715D.1(5)); (d) precise geolocation data (within a radius of 1,750 feet, § 715D.1(19)).
- **Sensitive-data processing is notice and opt-out, not opt-in consent (§ 715D.4(2))**: a controller shall not process sensitive data collected from a consumer for a non-exempt purpose without the consumer having been presented with clear notice and an opportunity to opt out of such processing, or, for a known child, without processing the data in accordance with COPPA. The earlier opt-in consent requirement is withdrawn.
- **Consumer rights (§ 715D.3(1))**: consumers may confirm whether a controller is processing their personal data and access it; delete personal data provided by the consumer; obtain a copy of the consumer's personal data, except personal data defined as "personal information" under § 715C.1 that is subject to security-breach protection, that the consumer previously provided to the controller in a portable and readily usable format where processing is automated; and opt out of the sale of personal data. There is no right to correct and no general profiling opt-out. Section 715D.4(6) separately requires a controller that sells personal data or engages in targeted advertising to clearly and conspicuously disclose the activity and the manner in which a consumer may exercise the right to opt out.
- **Deadlines and appeals (§ 715D.3(2)-(3))**: a controller must respond without undue delay and within 90 days after receipt; the period may be extended once by 45 additional days when reasonably necessary, with notice and the reason given within the initial 90-day period. A denial requires the justification and appeal instructions, except that for a suspected fraudulent request the controller may state that it was unable to authenticate the request. Information is free up to twice annually per consumer; requests that are manifestly unfounded, excessive, repetitive, technically unfeasible or where the controller reasonably believes the primary purpose is not to exercise a consumer right may be charged or declined, with the controller bearing the burden of proof. The controller must respond in writing within 60 days after receipt of an appeal and, if the appeal is denied, provide an online mechanism to contact the Attorney General. A controller may not require a consumer to create a new account but may require use of an existing account (§ 715D.4(7)).
- **Controller duties (§ 715D.4)**: reasonable administrative, technical and physical security practices; the sensitive-data notice and opt-out rule; no violation of anti-discrimination laws and no discrimination for exercising rights; contract provisions waiving rights are void; privacy-notice contents; disclosure and opt-out manner for sale and targeted advertising; secure and reliable request means. Chapter 715D imposes no data minimisation, purpose limitation, data protection assessment requirement, or universal opt-out mechanism mandate.
- **Enforcement and penalties (§ 715D.8)**: the Attorney General has exclusive authority and may issue a civil investigative demand under Iowa Code § 685.6. Before initiating an action the Attorney General must give 90 days' written notice identifying the specific provisions allegedly violated. If the controller or processor cures the noticed violation within 90 days and provides an express written statement that the violations are cured and that no further such violations will occur, no action shall be initiated; if the violation continues or the written statement is breached, the Attorney General may seek an injunction and civil penalties up to USD 7,500 per violation. Moneys collected go to the consumer education and litigation fund under § 714.16C; there is no private right of action. The statute contains no repeat-violation exception and no per-series rule, so the earlier statements are withdrawn.
- **Breach notification (Iowa Code chapter 715C, not chapter 715D)**: § 715C.2(1) requires notice to affected consumers following discovery of the breach "in the most expeditious manner possible and without unreasonable delay", consistent with a law-enforcement delay request made in writing (§ 715C.2(3)) and the measures necessary to determine contact information and scope and restore integrity. A person maintaining or possessing data on behalf of another must notify the owner or licensor immediately after discovery (§ 715C.2(2)); notice may be written, electronic or substitute (§ 715C.2(4)) and must contain the items listed in § 715C.2(5). Notice is not required if the person determines after investigation or law-enforcement consultation that there is no reasonable likelihood of financial harm, documented in writing and kept for five years (§ 715C.2(6)). If more than 500 Iowa residents must be notified, the person must give written notice to the director of the consumer protection division within five business days after giving consumer notice (§ 715C.2(8)). A violation is an unlawful practice under § 714.16 and the Attorney General may seek damages on behalf of an injured person (§ 715C.2(9)). There is no statutory 30-to-45-day notice window and no rule that financial data or a Social Security number triggers Attorney General notice regardless of count; both earlier claims are withdrawn.
- **No GPC mandate or safe harbour**: chapter 715D does not require recognition of Global Privacy Control or any universal opt-out mechanism; honouring a GPC signal is optional and is not a statutory safe harbour. The earlier "defensible safe harbour" statement is withdrawn.
- **Applicability code**: the earlier check tested only the 100,000-consumer threshold and compared `request.cf.region` to `"IA"`. Cloudflare's `request.cf.region` is the region name (for example "Iowa") and `request.cf.regionCode` is the ISO code ("IA"); the corrected code checks both thresholds and uses `regionCode`.

## Symptom / Use-case

Your platform serves consumers in Iowa and processes personal data subject to the **Iowa Consumer Data Protection Act (chapter 715D, enacted by SF 262, 2023 Acts ch. 17, effective 1 January 2025)**. Iowa's CDPA is enforced exclusively by the **Iowa Attorney General** with no private right of action. It is one of the more controller-light US state privacy laws: no data minimisation, no purpose limitation, no data protection assessments, no correction right, no general profiling opt-out, and a notice-and-opt-out model for sensitive data, sale and targeted advertising. It offers a 90-day rights response period (extendable once by 45 days), a 90-day cure notice before Attorney General action, and civil penalties up to USD 7,500 per violation; breach notification is governed separately by Iowa Code chapter 715C. This article covers controller obligations, opt-out processing, sensitive-data notice and opt-out, data subject rights, and breach handling using Cloudflare Workers, D1, and KV.

## Context

Key Iowa CDPA provisions:

- **Applicability (§ 715D.2(1))**: a person conducting business in Iowa or producing products or services targeted to Iowa residents that during a calendar year either (a) controls or processes personal data of at least 100,000 consumers, or (b) controls or processes personal data of at least 25,000 consumers and derives over 50% of gross revenue from the sale of personal data.
- **Entity and data exemptions (§ 715D.2(2)-(3))**: state and political subdivisions; financial institutions, affiliates and GLBA data; persons subject to and complying with HIPAA/HITECH; nonprofit organisations; institutions of higher education; and the listed data categories in § 715D.2(3)(a)-(r).
- **No data minimisation, purpose limitation or data protection assessments** — unlike Colorado, Connecticut and Indiana.
- **Sensitive data (§ 715D.1(26))**: racial or ethnic origin, religious beliefs, mental or physical health diagnosis, sexual orientation, citizenship or immigration status (with the anti-discrimination-law exception), genetic or biometric data processed to uniquely identify a natural person, personal data collected from a known child (under 13), and precise geolocation data. Processing requires **clear notice and an opportunity to opt out** (§ 715D.4(2)), or COPPA compliance for a known child — not opt-in consent.
- **Opt-out rights (§ 715D.3(1)(d); § 715D.4(6))**: the enumerated right is to opt out of the sale of personal data; a controller that sells personal data or engages in targeted advertising must disclose the activity and the manner to opt out of it. There is no opt-out for profiling.
- **No right to correct or rectify** — Iowa omits a correction right.
- **DSR response time (§ 715D.3(2)-(3))**: **90 days** from receipt (extendable once by 45 days with notice within the initial 90 days); free up to twice annually; appeal response within 60 days of receipt of the appeal.
- **Breach notification (§ 715C.2)**: notice to affected consumers "in the most expeditious manner possible and without unreasonable delay"; notice to the Attorney General's consumer protection division within five business days after consumer notice only if more than 500 Iowa residents are notified; no statutory 30-to-45-day window.
- **Cure and penalties (§ 715D.8)**: 90 days' written notice identifying the specific provisions; if cured with an express written statement, no action is initiated; if the violation continues or the statement is breached, the Attorney General may seek an injunction and civil penalties up to USD 7,500 per violation. No private right of action.

---

## 1. Applicability Check at the Edge

```typescript
// src/middleware/ia-gate.ts
import type { Env } from "../types";

const IA_COUNTRY = "US";
const IA_REGION_CODE = "IA";

export function isIowaConsumer(request: Request): boolean {
  // Cloudflare request.cf.regionCode is the ISO region code ("IA");
  // request.cf.region is the region name ("Iowa").
  return (
    request.cf?.country === IA_COUNTRY &&
    request.cf?.regionCode === IA_REGION_CODE
  );
}

export async function incrementIAConsumerCount(
  userId: string,
  env: Env
): Promise<void> {
  // Track unique Iowa consumers per calendar year for applicability thresholds
  const year = new Date().getUTCFullYear().toString();
  const key = `ia:consumers:${year}`;
  const existing = (await env.IA_PRIVACY_KV.get(key, "json")) as Set<string> | null;
  const set: Set<string> = existing ? new Set(existing as unknown as string[]) : new Set();
  set.add(userId);
  await env.IA_PRIVACY_KV.put(key, JSON.stringify([...set]), {
    expirationTtl: 60 * 60 * 24 * 400, // keep 13 months for cross-year audit
  });
}

export async function checkIACDPAApplicability(
  env: Env,
  saleRevenuePct: number
): Promise<{
  applicable: boolean;
  uniqueConsumers: number;
  basis: "consumer_count" | "revenue_and_count" | "not_applicable";
}> {
  const year = new Date().getUTCFullYear().toString();
  const data = await env.IA_PRIVACY_KV.get(
    `ia:consumers:${year}`,
    "json"
  ) as string[] | null;
  const uniqueConsumers = data ? data.length : 0;

  // § 715D.2(1): either 100,000 consumers, or 25,000 consumers with more
  // than 50% of gross revenue derived from the sale of personal data.
  if (uniqueConsumers >= 100_000) {
    return { applicable: true, uniqueConsumers, basis: "consumer_count" };
  }
  if (uniqueConsumers >= 25_000 && saleRevenuePct > 50) {
    return { applicable: true, uniqueConsumers, basis: "revenue_and_count" };
  }
  return { applicable: false, uniqueConsumers, basis: "not_applicable" };
}
```

---

## 2. Sensitive Data Notice and Opt-Out

Section 715D.4(2) requires clear notice and an opportunity to opt out before processing sensitive data collected from a consumer for a non-exempt purpose. It does not require opt-in consent. For a known child (under 13), the controller must process the data in accordance with COPPA.

```typescript
// src/routes/ia-sensitive.ts
import type { Env } from "../types";

// Iowa Code § 715D.1(26) sensitive data categories
type IASensitiveCategory =
  | "racial_or_ethnic_origin"
  | "religious_beliefs"
  | "mental_or_physical_health_diagnosis"
  | "sexual_orientation"
  | "citizenship_or_immigration_status"
  | "genetic_unique_id"
  | "biometric_unique_id"
  | "known_child"
  | "precise_geolocation";

interface IASensitiveNoticeBody {
  userId: string;
  sensitiveCategories: IASensitiveCategory[];
  noticeVersion: string;
}

export async function recordIASensitiveNotice(
  request: Request,
  env: Env
): Promise<Response> {
  if (!isIowaConsumer(request)) {
    return new Response(JSON.stringify({ skipped: "not_iowa_consumer" }), { status: 200 });
  }

  const body = await request.json<IASensitiveNoticeBody>();
  const shownAt = new Date().toISOString();

  await env.DB.prepare(
    `INSERT INTO ia_sensitive_notice
       (user_id, sensitive_categories, notice_version, notice_shown_at)
     VALUES (?, ?, ?, ?)
     ON CONFLICT(user_id) DO UPDATE SET
       sensitive_categories = excluded.sensitive_categories,
       notice_version = excluded.notice_version,
       notice_shown_at = excluded.notice_shown_at`
  )
    .bind(body.userId, JSON.stringify(body.sensitiveCategories), body.noticeVersion, shownAt)
    .run();

  return new Response(JSON.stringify({ ok: true, noticeShownAt: shownAt }), { status: 201 });
}

export async function recordIASensitiveOptOut(
  env: Env,
  userId: string,
  categories: IASensitiveCategory[]
): Promise<void> {
  const optedOutAt = new Date().toISOString();
  await env.DB.prepare(
    `INSERT INTO ia_sensitive_optout (user_id, sensitive_categories, opted_out_at)
     VALUES (?, ?, ?)
     ON CONFLICT(user_id) DO UPDATE SET
       sensitive_categories = excluded.sensitive_categories,
       opted_out_at = excluded.opted_out_at`
  )
    .bind(userId, JSON.stringify(categories), optedOutAt)
    .run();
}

export async function isIASensitiveOptedOut(
  env: Env,
  userId: string,
  category: IASensitiveCategory
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT sensitive_categories FROM ia_sensitive_optout WHERE user_id = ?`
  )
    .bind(userId)
    .first<{ sensitive_categories: string }>();
  if (!row) return false;
  return (JSON.parse(row.sensitive_categories) as string[]).includes(category);
}

function isIowaConsumer(request: Request): boolean {
  return (
    request.cf?.country === "US" &&
    request.cf?.regionCode === "IA"
  );
}
```

---

## 3. Sale and Targeted Advertising Opt-Out

```typescript
// src/routes/ia-optout.ts
import type { Env } from "../types";

// § 715D.3(1)(d): right to opt out of the sale of personal data.
// § 715D.4(6): controllers that sell personal data or engage in targeted
// advertising must disclose the activity and the manner to opt out.
type IAOptOutType = "data_sale" | "targeted_advertising";

export async function handleIAOptOut(
  request: Request,
  env: Env
): Promise<Response> {
  const { userId, optOutTypes } = await request.json<{
    userId: string;
    optOutTypes: IAOptOutType[];
  }>();

  const optOutAt = new Date().toISOString();

  for (const type of optOutTypes) {
    // Store in KV for fast edge-level enforcement
    await env.IA_PRIVACY_KV.put(
      `ia:optout:${type}:${userId}`,
      JSON.stringify({ optOutAt, userId, type })
    );
  }

  // Durable record in D1
  await env.DB.prepare(
    `INSERT INTO ia_optout_log (user_id, opt_out_types, opted_out_at)
     VALUES (?, ?, ?)
     ON CONFLICT(user_id) DO UPDATE SET
       opt_out_types = excluded.opt_out_types,
       opted_out_at = excluded.opted_out_at`
  )
    .bind(userId, JSON.stringify(optOutTypes), optOutAt)
    .run();

  return new Response(JSON.stringify({ ok: true, optOutAt }), { status: 200 });
}

// Fast edge check — call before every ad/sale operation
export async function isIAOptedOut(
  userId: string,
  type: IAOptOutType,
  env: Env
): Promise<boolean> {
  const val = await env.IA_PRIVACY_KV.get(`ia:optout:${type}:${userId}`);
  return val !== null;
}
```

---

## 4. Data Subject Rights Handler (90-Day Period)

```typescript
// src/routes/ia-dsr.ts
import type { Env } from "../types";

// § 715D.3(1): access, deletion of personal data provided by the consumer,
// portability of data previously provided; NO correction right and NO
// general profiling opt-out.
type IARightAction = "access" | "delete" | "portability";

export async function handleIASubjectRight(
  request: Request,
  env: Env
): Promise<Response> {
  // § 715D.3(1): comply with an authenticated consumer request; authenticate
  // the consumer before acting on the request.
  const { userId, action } = await request.json<{
    userId: string;
    action: IARightAction;
  }>();

  const receivedAt = new Date();
  // § 715D.3(2)(a): 90 days after receipt, extendable once by 45 additional
  // days with notice within the initial 90-day period.
  const respondBy = new Date(
    receivedAt.getTime() + 90 * 24 * 60 * 60 * 1000
  ).toISOString();
  const ticketId = crypto.randomUUID();

  await env.DB.prepare(
    `INSERT INTO ia_dsr_log (ticket_id, user_id, action, received_at, respond_by, status)
     VALUES (?, ?, ?, ?, ?, 'OPEN')`
  )
    .bind(ticketId, userId, action, receivedAt.toISOString(), respondBy)
    .run();

  switch (action) {
    case "access": {
      const userData = await env.DB.prepare(`SELECT * FROM users WHERE id = ?`)
        .bind(userId)
        .first();
      const optOut = await env.DB.prepare(
        `SELECT opt_out_types FROM ia_optout_log WHERE user_id = ?`
      )
        .bind(userId)
        .first<{ opt_out_types: string }>();
      const sensitiveNotice = await env.DB.prepare(
        `SELECT sensitive_categories, notice_version, notice_shown_at
         FROM ia_sensitive_notice WHERE user_id = ?`
      )
        .bind(userId)
        .first();
      await closeIADSR(ticketId, env);
      return new Response(
        JSON.stringify({
          ticketId,
          data: {
            user: userData,
            optOutTypes: optOut ? JSON.parse(optOut.opt_out_types) : [],
            sensitiveNotice: sensitiveNotice ?? null,
          },
        }),
        { status: 200 }
      );
    }
    case "delete": {
      // § 715D.3(1)(b): statutory right covers personal data provided by the
      // consumer; deleting the remaining account records is a policy choice.
      await env.DB.prepare(`DELETE FROM users WHERE id = ?`).bind(userId).run();
      await env.DB.prepare(`DELETE FROM ia_sensitive_notice WHERE user_id = ?`)
        .bind(userId)
        .run();
      await env.DB.prepare(`DELETE FROM ia_sensitive_optout WHERE user_id = ?`)
        .bind(userId)
        .run();
      await env.DB.prepare(`DELETE FROM ia_optout_log WHERE user_id = ?`)
        .bind(userId)
        .run();
      // Clear KV opt-out flags
      await Promise.all([
        env.IA_PRIVACY_KV.delete(`ia:optout:data_sale:${userId}`),
        env.IA_PRIVACY_KV.delete(`ia:optout:targeted_advertising:${userId}`),
      ]);
      await closeIADSR(ticketId, env);
      return new Response(JSON.stringify({ ticketId, action: "deleted" }), { status: 200 });
    }
    case "portability": {
      // § 715D.3(1)(c): copy of personal data the consumer previously provided,
      // except personal data defined as "personal information" in § 715C.1
      // that is subject to security-breach protection.
      const rows = await env.DB.prepare(`SELECT * FROM users WHERE id = ?`)
        .bind(userId)
        .all();
      const key = `exports/ia/${userId}/${ticketId}.json`;
      await env.USER_BUCKET.put(key, JSON.stringify(rows.results), {
        httpMetadata: { contentType: "application/json" },
      });
      await closeIADSR(ticketId, env);
      return new Response(JSON.stringify({ ticketId, exportPath: key }), { status: 200 });
    }
    default:
      return new Response(JSON.stringify({ error: "unsupported_action" }), { status: 400 });
  }
}

async function closeIADSR(ticketId: string, env: Env): Promise<void> {
  await env.DB.prepare(
    `UPDATE ia_dsr_log SET status = 'FULFILLED', fulfilled_at = ? WHERE ticket_id = ?`
  )
    .bind(new Date().toISOString(), ticketId)
    .run();
}
```

Denial requires a written justification and appeal instructions; the controller must respond to an appeal in writing within 60 days after receipt and, if the appeal is denied, provide an online mechanism to contact the Attorney General (§ 715D.3(2)(b), (3)). A suspected fraudulent request may be answered by stating that the controller was unable to authenticate it.

---

## 5. Iowa Breach Notification (Iowa Code Ch. 715C)

```typescript
// src/breach/ia-breach.ts
import type { Env } from "../types";

export interface IABreachEvent {
  incidentId: string;
  affectedIowaResidents: number;
  dataCategories: string[];
  discoveredAt: string;
}

function addBusinessDays(iso: string, days: number): string {
  const date = new Date(iso);
  let added = 0;
  while (added < days) {
    date.setUTCDate(date.getUTCDate() + 1);
    const weekday = date.getUTCDay();
    if (weekday !== 0 && weekday !== 6) added += 1;
  }
  return date.toISOString();
}

export async function recordIABreach(
  event: IABreachEvent,
  env: Env,
  consumerNoticeAt: string
): Promise<void> {
  // Iowa Code § 715C.2(1): notice to affected consumers following discovery
  // "in the most expeditious manner possible and without unreasonable delay",
  // consistent with a written law-enforcement delay request (§ 715C.2(3)) and
  // the measures needed to determine contact information/scope and restore
  // integrity. A person maintaining data for another must notify the owner
  // or licensor immediately after discovery (§ 715C.2(2)).
  // § 715C.2(6): no notice is required where the person determines there is
  // no reasonable likelihood of financial harm, documented in writing and kept
  // for five years.
  //
  // § 715C.2(8): if more than 500 Iowa residents must be notified, give
  // written notice to the director of the consumer protection division
  // within five business days after giving consumer notice. The statute sets
  // no 30/45-day notice window and no financial-data/SSN trigger.
  const requiresAgNotice = event.affectedIowaResidents > 500;
  const agNoticeDueAt = requiresAgNotice
    ? addBusinessDays(consumerNoticeAt, 5)
    : null;

  await env.DB.prepare(
    `INSERT INTO ia_breach_log
       (incident_id, affected_iowa_residents, data_categories,
        discovered_at, consumer_notice_at, ag_notice_due_at, status)
     VALUES (?, ?, ?, ?, ?, ?, 'PENDING')`
  )
    .bind(
      event.incidentId,
      event.affectedIowaResidents,
      JSON.stringify(event.dataCategories),
      event.discoveredAt,
      consumerNoticeAt,
      agNoticeDueAt
    )
    .run();

  if (requiresAgNotice) {
    await env.BREACH_QUEUE.send({
      regulator: "IOWA_AG",
      incidentId: event.incidentId,
      noticeDueAt: agNoticeDueAt,
    });
  }
}
```

---

## Anti-patterns

- **Implementing a correction/rectification endpoint and labelling it Iowa CDPA compliance** — Iowa's CDPA deliberately omits the right to correct; building it as an Iowa right creates false consumer expectations and audit confusion. Separate it as a voluntary feature.
- **Treating sensitive-data processing as opt-in consent** — § 715D.4(2) requires clear notice and an opportunity to opt out before processing sensitive data for a non-exempt purpose; do not make processing contingent on an opt-in model and call it Iowa CDPA compliance.
- **Applying Iowa CDPA opt-outs to all US consumers** — Iowa's opt-out rights apply to Iowa-resident consumers; a blanket national opt-out system should be implemented separately and flagged by state.
- **Assuming no data minimisation means no retention limits** — chapter 715D imposes no data minimisation or purpose limitation and no statutory retention ceiling; the earlier common-law negligence rationale is withdrawn. Set retention from other applicable law outside the CDPA and from the § 715D.3(1)(b) deletion right.
- **Conflating Iowa CDPA with Iowa 715C breach law** — chapter 715D governs consumer rights and controller duties; chapter 715C governs breach notification; they have different triggers, timescales, and notification recipients.

## Gotchas

- **90 days, not 45, is the base response period.** The period is 90 days after receipt, extendable once by 45 days with notice inside the initial 90 days; appeals are answered in writing within 60 days of receipt of the appeal (§ 715D.3(2)-(3)). Acknowledge requests promptly as a service matter, but do not describe the statutory deadline as 45 days.
- **Precise geolocation is sensitive data with a notice-and-opt-out rule.** Section 715D.1(26)(d) makes precise geolocation (within 1,750 feet) sensitive data; § 715D.4(2) requires clear notice and an opportunity to opt out, not opt-in consent.
- **Known-child data.** A child is under 13 (§ 715D.1(5)); § 715D.4(2) requires processing in accordance with COPPA, and chapter 715C and COPPA obligations apply concurrently.
- **Cure has no repeat-violation or per-series exception in the text.** Under § 715D.8, the Attorney General must give 90 days' written notice identifying the specific provisions; if the controller cures and provides an express written statement that the violations are cured and no further violations will occur, no action shall be initiated. If the violation continues or the statement is breached, the Attorney General may seek an injunction and civil penalties up to USD 7,500 per violation. The earlier "per violation series" and "no cure for repeat violations" statements are withdrawn.
- **Global Privacy Control is not mandated and is not a safe harbour.** Chapter 715D does not require recognition of UOMs or GPC, and honouring a GPC signal voluntarily does not constitute statutory compliance with a safe harbour.
- **Breach notice has no 30-to-45-day window.** Section 715C.2 uses "in the most expeditious manner possible and without unreasonable delay"; the Attorney General's consumer protection director receives written notice within five business days after consumer notice only when more than 500 Iowa residents are notified. A financial-data or Social Security number element does not trigger that notice regardless of count.
- **Response geography and thresholds.** Cloudflare exposes `request.cf.regionCode` (`"IA"`) and `request.cf.region` (`"Iowa"`); use `regionCode`. Applicability requires checking both § 715D.2(1) thresholds.
- **No correction right, no profiling opt-out and no DPAs.** Do not present a correction endpoint, a general profiling opt-out, or a data protection assessment as an Iowa CDPA requirement; Iowa has none of those.

## Verification

```sql
-- Open DSR tickets past the 90-day deadline
SELECT ticket_id, user_id, action, respond_by
FROM ia_dsr_log
WHERE status = 'OPEN'
  AND respond_by < datetime('now');
-- Expected: 0 rows

-- Iowa users with sensitive data processed but no notice record
SELECT u.id, u.email
FROM users u
LEFT JOIN ia_sensitive_notice n ON n.user_id = u.id
WHERE u.state = 'IA'
  AND u.has_sensitive_data = 1
  AND n.user_id IS NULL;
-- Expected: 0 rows

-- Breach notifications past the five-business-day AG notice deadline
SELECT incident_id, ag_notice_due_at
FROM ia_breach_log
WHERE status = 'PENDING'
  AND ag_notice_due_at IS NOT NULL
  AND ag_notice_due_at < datetime('now');
-- Expected: 0 rows

-- Check annual Iowa consumer count vs. threshold
-- wrangler kv key get --namespace-id=example-namespace-id "ia:consumers:2026"
```

## Related

- [VCDPA Virginia Consumer Data Protection Act — Cloudflare Workers](vcdpa-virginia-consumer-data-protection-workers.md)
- [Utah UCPA Privacy Compliance — Cloudflare Workers D1](utah-ucpa-privacy-compliance-workers-d1.md)
- [Tennessee IPA Consumer Rights — Cloudflare Workers D1](tennessee-ipa-workers-d1.md)
- [Montana MCDPA Consumer Rights — Cloudflare Workers](montana-mcdpa-consumer-rights-workers.md)
- [US State Privacy Laws 2026 — Multi-State Compliance for Developers](us-state-privacy-laws-2026-multi-state-compliance.md)
- [CCPA Opt-Out — Cloudflare Workers](ccpa-opt-out.md)

## Sources

- Iowa Code chapter 715D — Consumer Data Protections (2026): https://www.legis.iowa.gov/docs/code/2026/715D.html
- Iowa Code chapter 715C — Personal Information Security Breach Protection (2026): https://www.legis.iowa.gov/docs/code/2026/715C.html
- Iowa SF 262 — Consumer Data Protection Act, enrolled PDF (90th General Assembly): https://www.legis.iowa.gov/docs/publications/LGE/90/SF262.pdf
- Iowa Legislature — SF 262 bill history: https://www.legis.iowa.gov/legislation/BillBook?ba=SF+262&ga=90
- Iowa Attorney General — Consumer Protection: https://www.iowaattorneygeneral.gov/
