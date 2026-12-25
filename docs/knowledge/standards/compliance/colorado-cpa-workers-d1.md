# Colorado Privacy Act (CPA) — Cloudflare Workers D1

- **Date**: 2026-08-23
- **Author**: example.com
- **Status**: production

## Status correction

Corrected on 2026-12-25 against the Colorado Revised Statutes 2026, Title 6, Part 13 (Colo. Rev. Stat. §§ 6-1-1301 to 6-1-1314), 4 CCR 904-3 (current version effective December 1, 2025), the Colorado Attorney General's Colorado Privacy Act and opt-out pages, and the amending acts recorded in the 2026 Code (HB 24-1058, HB 24-1130, SB 24-041, SB 25-276).

Earlier revisions said the CPA applied only on the 100,000-consumer or 25,000-consumer-plus-revenue thresholds; cited sensitive data as § 6-1-1303(23) with a "citizen/immigration status" category; said the cure period expired on 1 January 2025 without exception; said fines reach USD 500,000 per related series; described data protection assessments as triggered by profiling with legal or substantial effects without the statutory risk test; said the appeal response deadline was only 45 days; and keyed UOM recognition to a logged-in `consumerId`. Corrected positions:

- **Scope and thresholds (§ 6-1-1304(1)(a))**: the CPA applies to a controller that conducts business in Colorado or produces or delivers commercial products or services intentionally targeted to Colorado residents and, during a calendar year, (a) controls or processes personal data of 100,000 consumers or more, or (b) derives revenue or receives a discount on the price of goods or services from the sale of personal data and processes or controls personal data of 25,000 consumers or more. Separately, § 6-1-1304(1)(a)(II) applies the CPA to a controller that controls or processes **any amount** of biometric identifiers or biometric data; if it meets only that biometric test, the obligations apply only to the biometric identifier or biometric data it collects and processes. The minors provisions in §§ 6-1-1305.5, 6-1-1308.5 and 6-1-1309.5 to 6-1-1313 apply to controllers doing business in Colorado or targeting Colorado residents regardless of the thresholds (§ 6-1-1304(1)(b)).
- **Sensitive data (§ 6-1-1303(24), not (23))**: personal data revealing racial or ethnic origin, religious beliefs, a mental or physical health condition or diagnosis, sex life or sexual orientation, or **citizenship or citizenship status** (the statute does not say "immigration status"); genetic or biometric data that may be processed for the purpose of uniquely identifying an individual; personal data from a known child (a child is under 13, § 6-1-1303(4)); **biological data** (added by HB 24-1058, effective 7 August 2024; § 6-1-1303(2.2) states biological data includes neural data); and **precise geolocation data** (added by SB 25-276, effective 23 May 2025; within a 1,850-foot radius, § 6-1-1303(17.4)). Section 6-1-1308(7) prohibits processing **or selling** a consumer's sensitive data without first obtaining consent (SB 25-276 amended it to add selling), and requires parent or guardian consent for a known child.
- **Biometric duties (§ 6-1-1314, added by HB 24-1130, effective 1 July 2025)**: a controller that controls or processes one or more biometric identifiers must adopt a public written policy with a retention schedule, incident response protocol and deletion schedule; the policy is not required to be public only in the employee/internal-policy cases in § 6-1-1314(2)(b). Biometric identifiers must be deleted by the earliest of the purpose being satisfied, 24 months after the consumer last interacted with the controller, or no more than 45 days after an annual necessity review (extendable by 45 days, § 6-1-1314(2)(a)(III)). A controller may not sell, lease or trade a biometric identifier, may not disclose it except as allowed by § 6-1-1314(4)(b), must inform the consumer before collection, and must obtain consent before collecting biometric data (§ 6-1-1314(4)(e)). The biometric duties are not limited to the numeric thresholds.
- **Rights and deadlines (§ 6-1-1306)**: consumers may opt out of targeted advertising, the sale of personal data, and profiling in furtherance of decisions that produce legal or similarly significant effects; access; correct; delete; and obtain portable data. A controller must respond within 45 days after receipt, extendable by 45 additional days if it informs the consumer of the extension within the initial 45 days; denial notice is due within 45 days with appeal instructions (§ 6-1-1306(2)). The appeal response is due within 45 days after receipt of the appeal, extendable by **60 additional days** with notice given within the initial 45 days (§ 6-1-1306(3)(b)) — the earlier card omitted that extension. Requests are free, except that a second or subsequent request within 12 months may be charged in the manner specified in § 24-72-205(5)(a) (§ 6-1-1306(2)(c)); portability may be exercised no more than twice per calendar year (§ 6-1-1306(1)(e)).
- **Universal opt-out mechanisms (§ 6-1-1306(1)(a)(IV); 4 CCR 904-3 Rules 5.07-5.09)**: effective 1 July 2024, a controller that processes personal data for targeted advertising or sale must allow consumers to opt out through a user-selected universal opt-out mechanism meeting the Attorney General's technical specifications. The AG maintains a public list (Rule 5.07) and currently treats the Global Privacy Control as the only valid UOM. Rule 5.08(A) requires the controller to treat the request as applying to the associated browser or device and, if known, the consumer; Rule 5.08(A)(3) gives controllers at least six months after a mechanism is added to the list; Rule 5.08(D) prohibits requiring a consumer to log in or authenticate as a condition of recognising the UOM (apart from authenticating residency as permitted by § 6-1-1313(2)(f)). Absence of a signal after a prior opt-out is not consent (Rule 5.09(B)); a controller may re-enable processing only through consent that meets § 6-1-1306(1)(a)(IV)(C) and Rule 5.09.
- **Data protection assessments (§ 6-1-1309; 4 CCR 904-3 Rules 8.05-8.06)**: a DPA is required for processing activities created or generated after 1 July 2023 that present a heightened risk of harm: targeted advertising; sale; profiling where the profiling presents a reasonably foreseeable risk of the listed harms (unfair or deceptive treatment or unlawful disparate impact, financial or physical injury, intrusion on solitude or private affairs offensive to a reasonable person, or other substantial injury); and processing sensitive data (§ 6-1-1309(2)). The DPA must weigh benefits against risks and consider de-identified data, reasonable expectations and context (§ 6-1-1309(3)). Under the rules, the DPA must be conducted and documented before initiating the activity (Rule 8.05(A)), profiling DPAs reviewed and updated at least annually with a fairness and disparate impact evaluation (Rule 8.05(C)), assessments retained for as long as processing continues and for at least three years after it concludes in electronic transferable form (Rule 8.05(E)), and made available to the Attorney General within 30 days of request (Rule 8.06(A)); DPAs are confidential and exempt from the Open Records Act (§ 6-1-1309(4)). The minors DPA in § 6-1-1309.5 applies to online services, products or features offered on or after 1 October 2025 to consumers the controller knows or wilfully disregards are minors where there is a heightened risk of harm to minors; documentation must be kept for the longer of three years after processing ceases or the controller ceasing to offer the service.
- **Enforcement and penalties (§ 6-1-1311; § 6-1-112(1)(a))**: the Attorney General and district attorneys have exclusive enforcement authority; a private right of action is barred (§ 6-1-1311(1)(b)). For enforcement purposes a violation is a deceptive trade practice (§ 6-1-1311(1)(c)). Civil penalties are up to USD 20,000 per violation under § 6-1-112(1)(a), and each consumer or transaction involved constitutes a separate violation. The former "USD 500,000 per related series" cap is not in the CPA (that cap appears in a different article, § 6-7.5-110) and is withdrawn. The general cure provision was repealed effective 1 January 2025, but § 6-1-1311(1)(d)(II) still requires the Attorney General or district attorney to issue a notice of violation and allow 60 days to cure before enforcing §§ 6-1-1305.5, 6-1-1308.5 or 6-1-1309.5; that subsection is repealed effective 31 December 2026.

---

## Symptom / Use-case

Your service processes personal data of Colorado residents and meets a threshold under the Colorado Privacy Act (CPA, SB 21-190, Colo. Rev. Stat. §§ 6-1-1301 to 6-1-1314, effective 1 July 2023): (a) control or process personal data of 100,000 or more Colorado consumers during a calendar year, or (b) control or process personal data of 25,000 or more Colorado consumers while deriving revenue or receiving a discount on the price of goods or services from the sale of personal data. A controller processing any amount of biometric identifiers or biometric data is also covered for its biometric processing under § 6-1-1304(1)(a)(II). The CPA imposes prior consent for processing or selling sensitive data, requires recognition of universal opt-out mechanisms (UOMs) meeting the Attorney General's specifications (the Global Privacy Control is currently the only recognised UOM) from 1 July 2024, requires data protection assessments for high-risk processing, and sets a 45-day response clock (45-day extension) with a 45-day appeal clock (up to 60 additional days).

---

## Context

The CPA is enforced exclusively by the Colorado Attorney General and district attorneys; there is no private right of action. Civil penalties reach USD 20,000 per violation under § 6-1-112(1)(a), with each consumer or transaction treated as a separate violation. The general cure period was repealed on 1 January 2025, so most violations may be actioned without prior notice; a 60-day notice-and-cure still applies to violations of the minors provisions (§§ 6-1-1305.5, 6-1-1308.5 and 6-1-1309.5) until § 6-1-1311(1)(d)(II) is repealed on 31 December 2026. Key features:

- **Universal opt-out mechanisms (§ 6-1-1306(1)(a)(IV); 4 CCR 904-3 Rules 5.07-5.09)**: controllers must honour a UOM that meets the AG's technical specifications as an opt-out of sale and targeted advertising from 1 July 2024. The AG publishes the recognised list; the Global Privacy Control is currently the only recognised UOM. Controllers must implement a newly listed mechanism within six months (Rule 5.08(A)(3)).
- **Sensitive data (§ 6-1-1303(24))**: racial or ethnic origin, religious beliefs, mental or physical health condition or diagnosis, sex life or sexual orientation, citizenship or citizenship status, genetic or biometric data that may be processed to uniquely identify an individual, personal data from a known child (under 13), biological data (including neural data) and precise geolocation data — requires **prior consent** before processing or sale (§ 6-1-1308(7)).
- **Biometrics (§ 6-1-1314)**: separate written-policy, notice, consent, retention/deletion and no-sale duties for biometric identifiers and biometric data; the CPA reaches controllers processing any amount of biometric identifiers or biometric data for their biometric processing (§ 6-1-1304(1)(a)(II)).
- **Data protection assessments (§ 6-1-1309; 4 CCR 904-3 Rules 8.05-8.06)**: required before targeted advertising, sale, profiling that presents a reasonably foreseeable risk of listed harms, sensitive data processing, or other processing presenting a heightened risk of harm; activities created or generated after 1 July 2023; retain for the life of the processing plus at least three years (Rule 8.05(E)); provide to the AG within 30 days of request (Rule 8.06(A)).
- **Minors (§§ 6-1-1308.5, 6-1-1309.5, effective 1 October 2025)**: controllers offering online services, products or features to consumers they know or wilfully disregard are minors must use reasonable care to avoid heightened risk of harm, obtain consent before certain processing (targeted advertising, sale, profiling decisions, new purposes, extended retention, design features extending use, and precise geolocation collection), and conduct a minors DPA for online services with heightened risk of harm on or after 1 October 2025.
- **Response deadlines (§ 6-1-1306(2)-(3))**: 45 days from receipt, extendable once by 45 days with notice within the initial 45 days; denial within 45 days with appeal instructions; appeal response within 45 days after receipt of the appeal, extendable by 60 additional days with notice within the initial 45 days; portability at most twice per calendar year; second/subsequent request in 12 months may incur the § 24-72-205(5)(a) charge.
- **Data minimisation and purpose limitation (§ 6-1-1308(1)-(4))**: affirmative obligations, not merely best practices.

---

## 1. Universal Opt-Out Mechanism (UOM) / GPC Recognition

Colorado requires controllers to honour a universal opt-out mechanism recognised by the Attorney General (currently the Global Privacy Control) as an opt-out of sale and targeted advertising from 1 July 2024 (§ 6-1-1306(1)(a)(IV)(B); 4 CCR 904-3 Rules 5.07-5.08). The signal is scoped to the browser or device and, if known, the consumer; the controller may not require login as a condition of recognition (Rule 5.08(A), (D)). The Worker records the signal against a device key without requiring a signed-in consumer.

```typescript
// workers/cpa-uom-middleware.ts
import { Env } from './types';

type CpaOptOutScope = 'sale' | 'targeted_advertising';

export interface CpaUomResult {
  optedOut: boolean;
  scopes: CpaOptOutScope[];
  deviceId: string | null;
}

function readDeviceId(request: Request): string | null {
  const cookie = request.headers.get('Cookie') ?? '';
  const match = /(?:^|;\s*)cpa_device_id=([A-Za-z0-9._-]+)/.exec(cookie);
  return match?.[1] ?? null;
}

export async function cpaUomMiddleware(
  env: Env,
  request: Request,
  consumerId: string | null = null,
): Promise<CpaUomResult> {
  // Rule 5.08(D): a controller may not require a consumer to log in or authenticate
  // as a condition of recognising a UOM (residency authentication is optional under Rule 5.08(F)).
  const isGpc = request.headers.get('Sec-GPC') === '1';
  if (!isGpc) return { optedOut: false, scopes: [], deviceId: null };

  const deviceId = readDeviceId(request) ?? crypto.randomUUID();
  const subjectKey = `device:${deviceId}`;
  const scopes: CpaOptOutScope[] = ['sale', 'targeted_advertising'];

  for (const scope of scopes) {
    await env.DB.prepare(
      `INSERT OR REPLACE INTO cpa_opt_out
       (subject_key, consumer_id, scope, signal, recorded_at, ip_address)
       VALUES (?, ?, ?, 'gpc', datetime('now'), ?)`,
    )
      .bind(
        subjectKey,
        consumerId,
        scope,
        request.headers.get('CF-Connecting-IP') ?? 'unknown',
      )
      .run();
  }

  // Caller should set the cpa_device_id cookie when a new deviceId was generated.
  return { optedOut: true, scopes, deviceId };
}

export async function isCpaOptedOut(
  env: Env,
  subjectKey: string,
  scope: CpaOptOutScope,
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT 1 FROM cpa_opt_out
     WHERE subject_key = ? AND scope = ?
     LIMIT 1`,
  )
    .bind(subjectKey, scope)
    .first();
  return row !== null;
}

export async function grantCpaConsentAfterUom(
  env: Env,
  subjectKey: string,
  consentText: string,
): Promise<void> {
  // Only after the consumer affirmatively consents through a web page or similar method that
  // gives the § 6-1-1306(1)(a)(IV)(C) / Rule 5.09 notice and an equally easy withdrawal route.
  // The absence of a UOM signal is not consent (Rule 5.09(B)).
  await env.DB.prepare(
    `INSERT INTO cpa_uom_consent (subject_key, consent_text, granted_at)
     VALUES (?, ?, datetime('now'))`,
  )
    .bind(subjectKey, consentText)
    .run();

  await env.DB.prepare(
    `DELETE FROM cpa_opt_out WHERE subject_key = ?`,
  )
    .bind(subjectKey)
    .run();
}
```

---

## 2. Sensitive Data Consent Gate

Section 6-1-1303(24) defines sensitive data as personal data revealing racial or ethnic origin, religious beliefs, a mental or physical health condition or diagnosis, sex life or sexual orientation, or citizenship or citizenship status; genetic or biometric data that may be processed to uniquely identify an individual; personal data from a known child (under 13); biological data (including neural data); or precise geolocation data. Section 6-1-1308(7) requires prior consent before processing **or selling** a consumer's sensitive data, and parent or guardian consent for a known child.

```typescript
// workers/cpa-sensitive-consent.ts
// § 6-1-1303(24) categories. "citizenship_status" stands for the statutory
// "citizenship or citizenship status" category; "known_child_data" is data from a child under 13.
const CPA_SENSITIVE_CATEGORIES = [
  'racial_ethnic_origin', 'religious_beliefs', 'mental_physical_health',
  'sex_life_sexual_orientation', 'citizenship_status',
  'genetic_data', 'biometric_data', 'known_child_data',
  'biological_data', 'precise_geolocation',
] as const;
type CpaSensitiveCategory = typeof CPA_SENSITIVE_CATEGORIES[number];

export async function grantCpaSensitiveConsent(
  env: Env,
  consumerId: string,
  categories: CpaSensitiveCategory[],
  purpose: string,
  consentText: string,
  request: Request,
  parentGuardianConsentForChild = false,
): Promise<string> {
  // For a known child, first obtain consent from the child's parent or lawful guardian (§ 6-1-1308(7)).
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO cpa_sensitive_consent
     (id, consumer_id, categories, purpose, consent_text,
      granted_at, revoked_at, ip_address, user_agent, parent_guardian_consent)
     VALUES (?, ?, ?, ?, ?, datetime('now'), NULL, ?, ?, ?)`,
  ).bind(
    id, consumerId, JSON.stringify(categories), purpose, consentText,
    request.headers.get('CF-Connecting-IP') ?? 'unknown',
    request.headers.get('User-Agent') ?? 'unknown',
    parentGuardianConsentForChild ? 1 : 0,
  ).run();
  return id;
}

export async function revokeCpaSensitiveConsent(
  env: Env,
  consumerId: string,
  category: CpaSensitiveCategory,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE cpa_sensitive_consent SET revoked_at = datetime('now')
     WHERE consumer_id = ? AND revoked_at IS NULL
       AND categories LIKE '%' || ? || '%'`,
  ).bind(consumerId, category).run();
}

export async function hasCpaSensitiveConsent(
  env: Env,
  consumerId: string,
  category: CpaSensitiveCategory,
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT 1 FROM cpa_sensitive_consent
     WHERE consumer_id = ? AND revoked_at IS NULL
       AND categories LIKE '%' || ? || '%'
     LIMIT 1`,
  ).bind(consumerId, category).first();
  return row !== null;
}
```

---

## 3. Consumer Rights — 45-Day Clock with Appeal

Section 6-1-1306 gives consumers the rights to opt out of targeted advertising, sale, and profiling in furtherance of decisions that produce legal or similarly significant effects; access; correction; deletion; and portability (no more than twice per calendar year). The controller must respond within 45 days after receipt, may extend once by 45 days with notice within the initial 45 days, must give denial reasons and appeal instructions within 45 days, and must decide an appeal within 45 days after receipt of the appeal, extendable by 60 additional days with notice within the initial 45 days (§ 6-1-1306(2)-(3)).

```typescript
// workers/cpa-dsr.ts
type CpaRight =
  | 'access' | 'correction' | 'deletion'
  | 'portability' | 'opt_out_sale'
  | 'opt_out_targeted_advertising' | 'opt_out_profiling';

interface CpaDsrTicket {
  id: string;
  consumerId: string;
  right: CpaRight;
  receivedAt: string;
  deadlineAt: string;                   // 45 days from receipt
  extendedDeadlineAt: string | null;    // initial deadline + 45 days, notice within initial 45 days
  deniedAt: string | null;
  appealReceivedAt: string | null;
  appealResponseDueAt: string | null;   // 45 days from appeal receipt; up to 60 additional days
  status: 'open' | 'extended' | 'denied' | 'appeal_pending' | 'completed';
  denialReason: string | null;
}

const DAY_MS = 86_400_000;

export async function openCpaRequest(
  env: Env,
  consumerId: string,
  right: CpaRight,
): Promise<CpaDsrTicket> {
  const id = crypto.randomUUID();
  const now = new Date();
  const deadline = new Date(now.getTime() + 45 * DAY_MS);

  await env.DB.prepare(
    `INSERT INTO cpa_dsr
     (id, consumer_id, right, received_at, deadline_at, status)
     VALUES (?, ?, ?, ?, ?, 'open')`,
  ).bind(id, consumerId, right, now.toISOString(), deadline.toISOString()).run();

  return {
    id, consumerId, right,
    receivedAt: now.toISOString(),
    deadlineAt: deadline.toISOString(),
    extendedDeadlineAt: null,
    deniedAt: null,
    appealReceivedAt: null,
    appealResponseDueAt: null,
    status: 'open',
    denialReason: null,
  };
}

export async function extendCpaRequest(
  env: Env,
  ticketId: string,
  noticeText: string,
): Promise<void> {
  // Extension is 45 additional days from the original deadline, with notice inside the initial 45 days.
  await env.DB.prepare(
    `UPDATE cpa_dsr
     SET status = 'extended',
         extended_deadline_at = datetime(deadline_at, '+45 days'),
         extension_notice = ?
     WHERE id = ? AND status = 'open'`,
  ).bind(noticeText, ticketId).run();
}

export async function denyCpaRequest(
  env: Env,
  ticketId: string,
  reason: string,
): Promise<void> {
  // Denial must be sent within 45 days with appeal instructions. The consumer may appeal within a
  // reasonable period after receipt; the controller then has 45 days from receipt of the appeal
  // (extendable by 60 additional days with notice within the initial 45 days) to respond.
  await env.DB.prepare(
    `UPDATE cpa_dsr
     SET status = 'denied', denial_reason = ?, denied_at = datetime('now')
     WHERE id = ?`,
  ).bind(reason, ticketId).run();
}

export async function fileCpaAppeal(
  env: Env,
  ticketId: string,
): Promise<string> {
  const due = new Date(Date.now() + 45 * DAY_MS).toISOString();
  await env.DB.prepare(
    `UPDATE cpa_dsr
     SET status = 'appeal_pending', appeal_received_at = datetime('now'), appeal_response_due_at = ?
     WHERE id = ? AND status = 'denied'`,
  ).bind(due, ticketId).run();
  return due;
}

export async function fulfillCpaDeletion(
  env: Env,
  ticketId: string,
  consumerId: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE users SET email = 'ERASED-' || id, name = 'ERASED',
      phone = NULL, erased_at = datetime('now')
     WHERE id = ?`,
  ).bind(consumerId).run();

  await env.DB.prepare(
    `UPDATE cpa_dsr SET status = 'completed', completed_at = datetime('now')
     WHERE id = ?`,
  ).bind(ticketId).run();
}

// Cron: alert on tickets approaching deadline
export async function alertCpaDeadlines(env: Env): Promise<void> {
  const horizon = new Date(Date.now() + 5 * DAY_MS).toISOString();
  const { results } = await env.DB.prepare(
    `SELECT id, consumer_id, right,
            COALESCE(extended_deadline_at, deadline_at) AS effective_deadline
     FROM cpa_dsr
     WHERE status IN ('open', 'extended')
       AND COALESCE(extended_deadline_at, deadline_at) <= ?`,
  ).bind(horizon).all<{ id: string; consumer_id: string; right: string; effective_deadline: string }>();

  for (const r of results) {
    await env.ALERTS_QUEUE.send({ type: 'cpa_deadline_warning', ...r });
  }
}
```

---

## 4. Data Protection Assessment Registry

Section 6-1-1309 requires a data protection assessment for processing activities created or generated after 1 July 2023 that present a heightened risk of harm to a consumer. The triggers are targeted advertising, sale, profiling that presents a reasonably foreseeable risk of the listed harms, and processing sensitive data (§ 6-1-1309(2)). The assessment must be completed before the activity begins (4 CCR 904-3 Rule 8.05(A)), kept for the duration of the processing plus at least three years (Rule 8.05(E)), and made available to the Attorney General within 30 days of request (Rule 8.06(A)). Profiling DPAs must be reviewed and updated at least annually with a fairness and disparate impact evaluation (Rule 8.05(C)). The minors DPA in § 6-1-1309.5 applies to online services, products or features offered to known minors where there is a heightened risk of harm.

```typescript
// workers/cpa-dpa-registry.ts
type CpaDpaActivity =
  | 'targeted_advertising' | 'sale_of_personal_data'
  | 'profiling_heightened_risk' | 'sensitive_data_processing'
  | 'other_heightened_risk' | 'minors_online_service';

export async function registerCpaDpa(
  env: Env,
  activity: CpaDpaActivity,
  purpose: string,
  benefitsAssessed: string,
  risksIdentified: string,
  mitigationsApplied: string,
  netBenefitPositive: boolean,
  approvedBy: string,
  nextReviewDate: string,
  processingConcludedAt: string | null = null,
): Promise<string> {
  const id = crypto.randomUUID();
  // Rule 8.05(E): retain while processing continues and at least 3 years after conclusion.
  await env.DB.prepare(
    `INSERT INTO cpa_dpa_registry
     (id, activity, purpose, benefits_assessed, risks_identified,
      mitigations_applied, net_benefit_positive, approved_by,
      completed_at, next_review_at, processing_concluded_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, datetime('now'), ?, ?)`,
  ).bind(
    id, activity, purpose, benefitsAssessed, risksIdentified,
    mitigationsApplied, netBenefitPositive ? 1 : 0, approvedBy, nextReviewDate,
    processingConcludedAt,
  ).run();
  return id;
}

// Cron: alert on DPAs due for review; for profiling activities Rule 8.05(C)
// requires review and update at least annually, including a fairness/disparate impact evaluation.
export async function alertCpaDpaReviews(env: Env): Promise<void> {
  const horizon = new Date(Date.now() + 30 * 86_400_000).toISOString();
  const { results } = await env.DB.prepare(
    `SELECT id, activity, next_review_at FROM cpa_dpa_registry
     WHERE next_review_at <= ? ORDER BY next_review_at`,
  ).bind(horizon).all<{ id: string; activity: string; next_review_at: string }>();

  for (const r of results) {
    await env.ALERTS_QUEUE.send({ type: 'cpa_dpa_review_due', ...r });
  }
}
```

---

## Anti-patterns

- **Assuming the cure period covers every violation after 1 January 2025.** The general cure provision was repealed on 1 January 2025, but § 6-1-1311(1)(d)(II) still requires 60 days' notice and a cure opportunity for violations of §§ 6-1-1305.5, 6-1-1308.5 or 6-1-1309.5 until its repeal on 31 December 2026.
- **Honouring GPC only for sale but not targeted advertising.** Colorado's UOM mandate covers both — scoping the opt-out only to "sale" is a violation of § 6-1-1306(1)(a)(IV)(B).
- **Conflating Colorado's "citizenship or citizenship status" category with "immigration status".** Colorado's sensitive-data list uses "citizenship or citizenship status" and also includes biological data and precise geolocation; the earlier "citizen/immigration status" wording is withdrawn.
- **Not retaining DPAs for the required period.** DPAs must be kept for the life of the processing plus at least three years (4 CCR 904-3 Rule 8.05(E)); deleting them during routine data-minimisation sweeps is incorrect.
- **Scoping the UOM opt-out to logged-in consumers only.** Rule 5.08(A) applies the opt-out to the browser or device and, if known, the consumer; Rule 5.08(D) bars requiring login or authentication as a condition of recognition (except optional residency authentication under Rule 5.08(F)).
- **Assuming biometric processing is below the CPA thresholds.** Section 6-1-1304(1)(a)(II) applies the CPA to any amount of biometric identifiers or biometric data, and § 6-1-1314 adds separate policy, consent, retention and no-sale duties.

---

## Gotchas

- The Colorado AG publishes the recognised UOM list under Rule 5.07; a controller has at least six months after a new mechanism is added before it must recognise it (Rule 5.08(A)(3)). Monitor Rule 5.07 and the AG opt-out page at https://coag.gov/opt-out/.
- The appeal response deadline under the CPA is **45 days** after receipt of the appeal, extendable by **60 additional days** where reasonably necessary, with notice of the extension given within the initial 45 days (§ 6-1-1306(3)(b)).
- "Decisions that produce legal or similarly significant effects" are explicitly defined in § 6-1-1303(10): financial or lending services, housing, insurance, education enrollment or opportunity, criminal justice, employment opportunities, health-care services, or access to essential goods or services. "Profiling" is automated processing to evaluate, analyse or predict personal aspects (§ 6-1-1303(20)).
- Cloudflare Workers expose `request.cf.regionCode` as the ISO 3166-2 code (e.g., `"CO"`) and `request.cf.region` as the region name (e.g., `"Colorado"`). Check `request.cf?.country === 'US' && request.cf?.regionCode === 'CO'` before routing a request through the CPA middleware.
- Revenue or a discount from the sale of personal data is required for the secondary threshold: 25,000 consumers **plus** revenue or a discount from sale of personal data, not volume alone (§ 6-1-1304(1)(a)(I)(B)).
- A "known child" is a child under 13 (§ 6-1-1303(4)); parental or guardian consent is required before processing sensitive data from a known child (§ 6-1-1308(7)).
- A second or later request within 12 months may incur the fee permitted by § 24-72-205(5)(a), and portability may be requested at most twice per calendar year (§ 6-1-1306(1)(e), (2)(c)).
- The minors provisions (SB 24-041) took effect 1 October 2025; they apply independently of the numeric thresholds (§ 6-1-1304(1)(b)).

---

## Verification

```bash
# 1. GPC opt-out records in last 7 days
wrangler d1 execute example-db --command \
  "SELECT subject_key, consumer_id, scope, signal, recorded_at FROM cpa_opt_out
   WHERE recorded_at >= datetime('now', '-7 days') ORDER BY recorded_at DESC LIMIT 20;"

# 2. Open DSR tickets near deadline
wrangler d1 execute example-db --command \
  "SELECT id, right, COALESCE(extended_deadline_at, deadline_at) AS due
   FROM cpa_dsr WHERE status IN ('open','extended')
   AND COALESCE(extended_deadline_at, deadline_at) <= datetime('now', '+5 days');"

# 3. Appeals awaiting response (45-day deadline from appeal receipt)
wrangler d1 execute example-db --command \
  "SELECT id, consumer_id, right, appeal_response_due_at FROM cpa_dsr
   WHERE status = 'appeal_pending' AND appeal_response_due_at <= datetime('now', '+5 days');"

# 4. DPAs due for review in next 30 days
wrangler d1 execute example-db --command \
  "SELECT activity, next_review_at FROM cpa_dpa_registry
   WHERE next_review_at <= datetime('now', '+30 days');"

# 5. Biometric consent records missing for active biometric processing
wrangler d1 execute example-db --command \
  "SELECT consumer_id, granted_at FROM cpa_sensitive_consent
   WHERE revoked_at IS NULL AND categories LIKE '%biometric_data%';"
```

---

## Related

- [Connecticut CTDPA Data Rights — Cloudflare Workers](connecticut-ctdpa-data-rights-workers.md)
- [VCDPA Virginia Consumer Data Protection Act — Cloudflare Workers](vcdpa-virginia-consumer-data-protection-workers.md)
- [US State Privacy Laws 2026 — Multi-State Compliance for Developers](us-state-privacy-laws-2026-multi-state-compliance.md)
- [ePrivacy Directive Compliance on Cloudflare Workers](eprivacy-directive-workers.md)
- [Cookie Consent and CMP Implementation](cookie-consent-management-platform.md)

---

## Sources

- Colorado Revised Statutes 2026, Title 6, Part 13 (Colorado Privacy Act, §§ 6-1-1301 to 6-1-1314), official OLLS PDF: https://olls.info/crs/crs2026-title-06.pdf
- Colorado Privacy Act, SB 21-190 (2021), signed copy: https://leg.colorado.gov/sites/default/files/2021a_190_signed.pdf
- 4 CCR 904-3 (Colorado Privacy Act Rules), current version effective 1 December 2025, Colorado Secretary of State: https://www.sos.state.co.us/CCR/GenerateRulePdf.do?ruleVersionId=12259&fileName=4%20CCR%20904-3
- Colorado Attorney General — Colorado Privacy Act rulemaking: https://coag.gov/colorado-privacy-act-rulemaking/
- Colorado Attorney General — Opt out of the sale of personal data and targeted advertising (universal opt-out mechanisms): https://coag.gov/opt-out/
- Colorado Attorney General — Colorado Privacy Act: https://coag.gov/resources/colorado-privacy-act/
- Cloudflare Workers Request `cf` properties (`region`, `regionCode`): https://developers.cloudflare.com/workers/runtime-apis/request/
- Cloudflare Workers D1 documentation: https://developers.cloudflare.com/d1/
