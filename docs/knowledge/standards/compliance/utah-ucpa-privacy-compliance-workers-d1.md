# Utah UCPA Privacy Compliance — Cloudflare Workers D1

Date: 2026-08-23
Author: example.com
Status: production

## Status correction

Corrected on 2026-12-25 against Utah Code Title 13, chapter 61, §§ 13-61-101 to 13-61-404 (2022 General Session, ch. 462, SB 227, effective 31 December 2023), 2024 General Session, ch. 381, 2025 General Session, ch. 468 (HB 418), 2026 General Session, ch. 95 (effective 5/6/2026), and 2026 General Session, ch. 193 (effective 1/1/2027).

Earlier revisions said the UCPA has no correction right and no correction workflow; cited sensitive data in § 13-61-102; included children's data as a generic sensitive category; described the 1,750-foot geolocation rule as "less than" 1,750 feet; omitted the free-request limit and the current application and enforcement details; and treated 2026 amendments as already effective. Corrected positions:

- **Citation, amendments and effective dates**: the Utah Consumer Privacy Act is Utah Code Title 13, chapter 61, §§ 13-61-101 to 13-61-404, enacted by 2022 General Session, ch. 462 (SB 227), effective 31 December 2023, and amended by 2024 General Session, ch. 381. 2025 General Session, ch. 468 (HB 418) added the right to correct in § 13-61-201(4), effective 1 July 2026, and it is in force on 25 December 2026. 2026 General Session, ch. 95 takes effect 5/6/2026 and supersedes the current sections on 1/1/2027. 2026 General Session, ch. 193 takes effect 1 January 2027, adds motor-vehicle-manufacturer applicability, and enacts Part 5, Motor Vehicle Data Privacy, §§ 13-61-501 et seq.; it is not in force on 25 December 2026.
- **Scope and exclusions (§ 13-61-102)**: applies to a controller that conducts business in Utah or produces a product or service targeted to Utah residents, has annual revenue of $25,000,000 or more, and during a calendar year either (i) controls or processes personal data of 100,000 or more consumers, or (ii) derives over 50% of gross revenue from the sale of personal data and controls or processes personal data of 25,000 or more consumers. Exclusions include governmental entities and contractors acting on their behalf, Indian tribes, institutions of higher education, nonprofit corporations, HIPAA covered entities and business associates, and listed data exemptions including protected health information, 42 C.F.R. Part 2 data and research data. COPPA-compliant verifiable parental consent satisfies the chapter's parental-consent requirements.
- **Consumer context and sale definition**: a "consumer" is a Utah resident acting in an individual or household context, not in an employment or commercial context. "Sale," "sell" or "sold" means the exchange of personal data for monetary consideration by a controller to a third party, subject to the § 13-61-101(31) exclusions for processors, affiliates, consistent consumer expectations, consumer-directed disclosures, public information and merger or bankruptcy asset transfers. "Other valuable consideration" is not part of the Utah definition.
- **Sensitive data (§ 13-61-101(32), not § 13-61-102)**: personal data revealing racial or ethnic origin, religious beliefs, sexual orientation, citizenship or immigration status, or medical history, mental or physical health condition, medical treatment or diagnosis by a health care professional; genetic or biometric data processed for the purpose of identifying a specific individual; and specific geolocation data. Excluded are racial or ethnic origin processed by a video communication service and medical information processed by a person licensed to provide health care under Title 26B, chapter 2, part 2, or Title 58. There is no generic "children's data" sensitive category; a known child's data is handled through COPPA in § 13-61-302(3). Specific geolocation directly identifies a specific location with accuracy within a radius of 1,750 feet or less and excludes communication content and utility metering data.
- **Consumer rights (§ 13-61-201, effective 1 July 2026)**: confirmation and access; deletion of personal data the consumer provided to the controller; a copy of data the consumer previously provided, portable to the extent technically feasible and readily usable to the extent practicable, with transmission to another controller without impediment where processing is automated; correction of inaccuracies taking into account the nature of the data and the purposes of processing; and opt-out of targeted advertising or sale of personal data. There is no profiling opt-out and no statutory appeal right. Section 13-61-202 allows a parent or guardian to act for a known child and a guardian or conservator for a protected consumer.
- **Deadlines, fees and authentication (§ 13-61-203)**: the controller must take action and inform the consumer within 45 days after receipt; it may extend once by 45 additional days where reasonably necessary because of complexity or volume, informing the consumer of the length and reasons before the initial period expires. The 45-day period does not apply if the controller reasonably suspects a fraudulent request and cannot authenticate it before the period ends. A refusal must be given within 45 days with reasons. The first request in a 12-month period is free; the controller may charge for a second or subsequent request unless an exception applies, and may charge a reasonable fee or refuse excessive, repetitive, technically infeasible, manifestly unfounded, wrong-primary-purpose, or harassing/disruptive requests, with the burden on the controller.
- **Sensitive-data notice and opt-out (§ 13-61-302(3))**: the UCPA does not require opt-in consent for sensitive data, but a controller may not process sensitive data without first presenting a clear notice and an opportunity to opt out; a known child's data is processed in accordance with COPPA. The controller must also provide a privacy notice listing the categories of personal data processed, the purposes, how to exercise rights, categories shared and categories of third parties, and must disclose the manner for opting out of sale and targeted advertising.
- **Controller duties, security and non-discrimination (§ 13-61-302)**: maintain reasonable administrative, technical and physical security practices designed to protect confidentiality and integrity and reduce reasonably foreseeable risks, appropriate to business size, scope and type and to the volume and nature of the data; do not discriminate against a consumer for exercising rights, subject to loyalty, rewards and reasonably necessary service exceptions; a waiver of rights is void. Deidentified and pseudonymous data may be processed under § 13-61-303 subject to the statutory limits. There is no data protection assessment requirement and no Global Privacy Control or universal opt-out mechanism mandate in the UCPA.
- **Enforcement (§§ 13-61-305, 13-61-401, 13-61-402)**: the Division of Consumer Protection receives complaints, investigates and refers matters to the Attorney General. The Attorney General has exclusive enforcement authority and there is no private right of action. At least 30 days before an action, the Attorney General must give written notice identifying each provision alleged to have been violated and an explanation. The Attorney General may not initiate an action if the controller cures within 30 days of receipt and provides an express written statement that it has cured the violation and will not commit further violations. If the controller fails to cure or continues after curing, the Attorney General may recover actual damages to the consumer and a civil penalty of up to $7,500 per violation; money goes to the Consumer Privacy Restricted Account, with comparative fault applied. The earlier omission of actual damages is corrected.
- **Code, schema and links**: rewrote the code and D1 schemas around scope, sensitive-data notice and opt-out, rights including correction, and cure records; removed the false "no correction right" workflow; converted Related entries to relative Markdown links and expanded official sources.

## Symptom / Use-case

Your Worker processes personal data of Utah residents and you need to verify the UCPA's $25,000,000 revenue floor and calendar-year data-volume test, run the 45-day rights process including the right to correct in force since 1 July 2026, and present clear notice and an opt-out opportunity before processing sensitive data. A review finds the old card still says Utah has no correction right, puts sensitive data in the wrong section, or includes a children's-data category the statute does not contain.

## Context

Key UCPA provisions:

- **Scope (§ 13-61-102)**: conducts business in Utah or targets residents; annual revenue of $25,000,000 or more; and either 100,000 consumers or 25,000 consumers while deriving over 50% of gross revenue from selling personal data.
- **Consumer and sale definitions**: individual or household context only; sale means exchange for monetary consideration to a third party, subject to listed exclusions.
- **Sensitive data (§ 13-61-101(32))**: racial or ethnic origin, religious beliefs, sexual orientation, citizenship or immigration status, medical history/condition/treatment/diagnosis by a health care professional, genetic or biometric data for identifying a specific individual, and specific geolocation within 1,750 feet or less.
- **Rights (§ 13-61-201)**: confirm/access, delete, portable copy, correct inaccuracies, and opt out of targeted advertising or sale; no profiling opt-out and no appeal right.
- **Deadlines (§ 13-61-203)**: 45 days after receipt plus one 45-day extension with notice before the initial period ends; first request free in each 12-month period.
- **Sensitive processing (§ 13-61-302(3))**: clear notice and opportunity to opt out before processing; no opt-in requirement; known child handled under COPPA.
- **Enforcement (§ 13-61-402)**: Division complaint and Attorney General exclusive enforcement; 30-day notice and cure with express written statement; actual damages plus up to $7,500 per violation; no private right.

---

## 1. Applicability and Exclusions

```typescript
// src/utah/scope.ts
export interface Env {
  DB: D1Database;
}

export interface UcpaScopeInput {
  conductsBusinessInUtahOrTargetsResidents: boolean;
  annualRevenueUsd: number;
  consumersControlledOrProcessed: number;
  grossRevenueShareFromSale: number;
}

export function isUcpaScope(input: UcpaScopeInput): boolean {
  if (!input.conductsBusinessInUtahOrTargetsResidents) return false;
  if (input.annualRevenueUsd < 25_000_000) return false;
  if (input.consumersControlledOrProcessed >= 100_000) return true;
  return (
    input.grossRevenueShareFromSale > 0.5 &&
    input.consumersControlledOrProcessed >= 25_000
  );
}

export async function recordUcpaApplicability(
  env: Env,
  input: {
    assessmentId: string;
    annualRevenueUsd: number;
    consumersControlledOrProcessed: number;
    grossRevenueShareFromSale: number;
    meetsRevenueThreshold: boolean;
    meetsDataVolumeTest: boolean;
    applicable: boolean;
    assessedBy: string;
  }
): Promise<void> {
  await env.DB.prepare(
    `INSERT OR REPLACE INTO ucpa_applicability
       (assessment_id, annual_revenue_usd, consumers_controlled_or_processed,
        gross_revenue_share_from_sale, meets_revenue_threshold,
        meets_data_volume_test, applicable, assessed_by, assessed_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))`
  ).bind(
    input.assessmentId,
    input.annualRevenueUsd,
    input.consumersControlledOrProcessed,
    input.grossRevenueShareFromSale,
    input.meetsRevenueThreshold ? 1 : 0,
    input.meetsDataVolumeTest ? 1 : 0,
    input.applicable ? 1 : 0,
    input.assessedBy,
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS ucpa_applicability (
  assessment_id TEXT PRIMARY KEY,
  annual_revenue_usd INTEGER NOT NULL,
  consumers_controlled_or_processed INTEGER NOT NULL,
  gross_revenue_share_from_sale REAL NOT NULL,
  meets_revenue_threshold INTEGER NOT NULL CHECK (
    meets_revenue_threshold IN (0, 1)
  ),
  meets_data_volume_test INTEGER NOT NULL CHECK (
    meets_data_volume_test IN (0, 1)
  ),
  applicable INTEGER NOT NULL CHECK (applicable IN (0, 1)),
  assessed_by TEXT NOT NULL,
  assessed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

Both the $25,000,000 revenue floor and one of the data-volume alternatives must be met. Check the § 13-61-102 entity and data exclusions, including nonprofit corporations, institutions of higher education, tribes and HIPAA covered entities and business associates, before treating the UCPA as applicable. A "consumer" acts in an individual or household context; employment and commercial data are outside that definition.

## 2. Sensitive-Data Notice and Opt-Out

```typescript
// src/utah/sensitive.ts
export const UCPA_SENSITIVE_CATEGORIES = [
  'racial_or_ethnic_origin',
  'religious_beliefs',
  'sexual_orientation',
  'citizenship_or_immigration_status',
  'medical_history_condition_treatment_or_diagnosis',
  'genetic_data_for_specific_individual_identification',
  'biometric_data_for_specific_individual_identification',
  'specific_geolocation_1750ft_or_less',
] as const;

export type UcpaSensitiveCategory =
  (typeof UCPA_SENSITIVE_CATEGORIES)[number];

export async function recordUcpaSensitiveNotice(
  env: Env,
  input: {
    noticeId: string;
    consumerId: string;
    categories: UcpaSensitiveCategory[];
    noticeVersion: string;
    noticeText: string;
  }
): Promise<void> {
  await env.DB.prepare(
    `INSERT INTO ucpa_sensitive_notice
       (notice_id, consumer_id, categories_json, notice_version,
        notice_text, presented_at)
     VALUES (?, ?, ?, ?, ?, datetime('now'))`
  ).bind(
    input.noticeId,
    input.consumerId,
    JSON.stringify(input.categories),
    input.noticeVersion,
    input.noticeText,
  ).run();
}

export async function recordUcpaSensitiveOptOut(
  env: Env,
  consumerId: string,
  categories: UcpaSensitiveCategory[],
): Promise<void> {
  await env.DB.prepare(
    `INSERT OR REPLACE INTO ucpa_sensitive_opt_out
       (consumer_id, categories_json, opted_out_at)
     VALUES (?, ?, datetime('now'))`
  ).bind(consumerId, JSON.stringify(categories)).run();
}

export async function assertUcpaSensitiveProcessingAllowed(
  env: Env,
  consumerId: string,
  category: UcpaSensitiveCategory,
): Promise<void> {
  const notice = await env.DB.prepare(
    `SELECT 1
     FROM ucpa_sensitive_notice, json_each(ucpa_sensitive_notice.categories_json)
     WHERE ucpa_sensitive_notice.consumer_id = ?
       AND json_each.value = ?
     LIMIT 1`
  ).bind(consumerId, category).first();
  if (!notice) {
    throw new Error('Clear sensitive-data notice must be presented before processing.');
  }

  const optedOut = await env.DB.prepare(
    `SELECT 1
     FROM ucpa_sensitive_opt_out, json_each(ucpa_sensitive_opt_out.categories_json)
     WHERE ucpa_sensitive_opt_out.consumer_id = ?
       AND json_each.value = ?
     LIMIT 1`
  ).bind(consumerId, category).first();
  if (optedOut) {
    throw new Error('Consumer opted out of this sensitive-data processing.');
  }
}
```

```sql
CREATE TABLE IF NOT EXISTS ucpa_sensitive_notice (
  notice_id TEXT PRIMARY KEY,
  consumer_id TEXT NOT NULL,
  categories_json TEXT NOT NULL,
  notice_version TEXT NOT NULL,
  notice_text TEXT NOT NULL,
  presented_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS ucpa_sensitive_opt_out (
  consumer_id TEXT PRIMARY KEY,
  categories_json TEXT NOT NULL,
  opted_out_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

The UCPA uses a notice-and-opt-out model, not opt-in consent. Genetic and biometric data are sensitive only when processed to identify a specific individual; a controller must not process sensitive data before presenting the clear notice and opportunity to opt out. There is no generic children's-data sensitive category: a known child's data is handled under COPPA. Specific geolocation includes only data directly identifying a specific location with accuracy within a radius of 1,750 feet or less, excluding communication content and utility metering data.

## 3. Consumer Rights Including the Right to Correct

```typescript
// src/utah/rights.ts
export type UcpaRight =
  | 'confirm'
  | 'access'
  | 'delete'
  | 'portability'
  | 'correct'
  | 'opt_out_sale'
  | 'opt_out_targeted_advertising';

export async function openUcpaRequest(
  env: Env,
  consumerId: string,
  right: UcpaRight,
): Promise<string> {
  const requestId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO ucpa_rights_request
       (request_id, consumer_id, right_type, status, received_at, respond_by)
     VALUES (?, ?, ?, 'open', datetime('now'), datetime('now', '+45 days'))`
  ).bind(requestId, consumerId, right).run();
  return requestId;
}

export async function extendUcpaRequest(
  env: Env,
  requestId: string,
): Promise<void> {
  const result = await env.DB.prepare(
    `UPDATE ucpa_rights_request
     SET status = 'extended',
         extended_respond_by = datetime(received_at, '+90 days'),
         extension_notice_sent_at = datetime('now')
     WHERE request_id = ?
       AND status = 'open'
       AND datetime('now') <= respond_by`
  ).bind(requestId).run();
  if ((result.meta?.changes ?? 0) !== 1) {
    throw new Error('Extension notice must be given before the initial 45-day period expires.');
  }
}

export async function denyUcpaRequest(
  env: Env,
  requestId: string,
  reason: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE ucpa_rights_request
     SET status = 'denied', denial_reason = ?
     WHERE request_id = ?
       AND datetime('now') <= respond_by`
  ).bind(reason, requestId).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS ucpa_rights_request (
  request_id TEXT PRIMARY KEY,
  consumer_id TEXT NOT NULL,
  right_type TEXT NOT NULL CHECK (
    right_type IN (
      'confirm', 'access', 'delete', 'portability', 'correct',
      'opt_out_sale', 'opt_out_targeted_advertising'
    )
  ),
  status TEXT NOT NULL DEFAULT 'open' CHECK (
    status IN ('open', 'extended', 'denied', 'completed')
  ),
  received_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  respond_by TEXT NOT NULL,
  extended_respond_by TEXT,
  extension_notice_sent_at TEXT,
  denial_reason TEXT,
  authenticated_at TEXT
);
```

The right to correct inaccuracies is in force from 1 July 2026; do not omit it from the request intake. A controller may extend once by 45 additional days where reasonably necessary because of complexity or volume, and must tell the consumer the length and reasons before the initial 45-day period expires. The first request in a 12-month period is free; the controller may charge for a second or subsequent request unless an exception applies, and may charge a reasonable fee or refuse excessive, repetitive, technically infeasible, manifestly unfounded, wrong-primary-purpose or harassing requests with the burden on the controller. If the controller reasonably suspects fraud and cannot authenticate the request before the period ends, the 45-day period does not apply. The UCPA provides no appeal right and no profiling opt-out.

## 4. Opt-Out of Sale and Targeted Advertising

```typescript
// src/utah/opt-out.ts
export type UcpaOptOutScope = 'sale' | 'targeted_advertising';

export async function recordUcpaOptOut(
  env: Env,
  consumerId: string,
  scope: UcpaOptOutScope,
  source: 'website' | 'email' | 'api' | 'preference_center',
): Promise<void> {
  await env.DB.prepare(
    `INSERT OR REPLACE INTO ucpa_opt_out
       (consumer_id, scope, source, recorded_at)
     VALUES (?, ?, ?, datetime('now'))`
  ).bind(consumerId, scope, source).run();
}

export function ucpaPrivacyNotice(optOutUrl: string): string {
  return [
    'Categories of personal data processed and purposes of processing.',
    'How to exercise rights, including how to opt out of sale and targeted advertising.',
    `Opt-out means: ${optOutUrl}`,
    'Categories of personal data shared with third parties and categories of third parties.',
  ].join('\n');
}
```

```sql
CREATE TABLE IF NOT EXISTS ucpa_opt_out (
  consumer_id TEXT NOT NULL,
  scope TEXT NOT NULL CHECK (
    scope IN ('sale', 'targeted_advertising')
  ),
  source TEXT NOT NULL CHECK (
    source IN ('website', 'email', 'api', 'preference_center')
  ),
  recorded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (consumer_id, scope)
);
```

Section 13-61-302 requires a clear and meaningful privacy notice listing the categories of personal data processed, the purposes, how to exercise rights, the categories of personal data shared with third parties and the categories of third parties, and must disclose sale and targeted advertising and the opt-out manner. The statute does not name Global Privacy Control and does not impose a universal opt-out mechanism obligation.

## 5. Enforcement and Cure Records

```sql
CREATE TABLE IF NOT EXISTS ucpa_cure_notice (
  notice_id TEXT PRIMARY KEY,
  received_at TEXT NOT NULL,
  cure_due_by TEXT NOT NULL,
  provisions TEXT NOT NULL,
  cured_at TEXT,
  express_written_statement_at TEXT,
  penalty_exposure_usd INTEGER NOT NULL DEFAULT 0
);
```

The Division of Consumer Protection receives complaints, investigates and refers enforcement to the Attorney General. The Attorney General has exclusive enforcement authority and there is no private right of action. At least 30 days before an action, the Attorney General must give written notice identifying each provision alleged to have been violated and an explanation. The Attorney General may not initiate an action if the controller cures within 30 days of receipt and provides an express written statement that the violation is cured and no further violation will occur. If the controller fails to cure or later continues the violation, the Attorney General may recover actual damages to the consumer and a civil penalty of up to $7,500 per violation, with money going to the Consumer Privacy Restricted Account.

## Anti-patterns

- **Saying Utah has no correction right** — § 13-61-201(4) added the right to request correction of inaccuracies, effective 1 July 2026, and it is in force on 25 December 2026.
- **Citing § 13-61-102 for sensitive data** — the sensitive-data definition is § 13-61-101(32).
- **Adding "children's data" as a UCPA sensitive category** — the statute has no generic children's-data category; known child data is handled through COPPA under § 13-61-302(3).
- **Requiring opt-in consent for sensitive data** — Utah requires a clear notice and opportunity to opt out before processing, not opt-in consent.
- **Adding a profiling opt-out or statutory appeal** — the UCPA rights are confirmation/access, deletion, portability, correction and opt-out of sale and targeted advertising only.
- **Using "other valuable consideration" in the sale definition** — § 13-61-101(31) limits sale to monetary consideration by a controller to a third party, subject to the listed exclusions.
- **Treating the 2027 motor-vehicle amendments as current law** — 2026 General Session, ch. 193 takes effect 1 January 2027 and Part 5 does not apply on 25 December 2026.
- **Assuming a GPC mandate or a data protection assessment requirement** — the UCPA has neither.

## Gotchas

- **Revenue floor and data-volume test are cumulative** — a data-heavy entity below $25,000,000 annual revenue is outside UCPA scope, subject to the statutory exemptions.
- **Sale is monetary only** — barter-for-data arrangements are not "sale" under § 13-61-101(31) unless the statutory exclusions are met.
- **Specific geolocation is 1,750 feet or less** — accuracy within a radius of 1,750 feet or less triggers the sensitive-data rule; communication content and utility metering data are excluded.
- **No data protection assessments** — unlike VCDPA and CTDPA, the UCPA has no DPA requirement.
- **No private right but actual damages possible** — enforcement is Attorney General only, and the Attorney General may recover actual damages plus up to $7,500 per violation.
- **Cure requires an express written statement** — a 30-day cure without the written no-further-violation statement does not bar an action.
- **2026 chapter 95 transition** — current sections effective 5/6/2026 are superseded on 1/1/2027; re-check the text before that date.
- **`CF-IPCountry` identifies country, not Utah residency** — verify Utah residency through a defensible method.

## Verification

```sql
-- Open rights requests past the 45-day or extended deadline
SELECT request_id, consumer_id, right_type,
       COALESCE(extended_respond_by, respond_by) AS effective_due
FROM ucpa_rights_request
WHERE status IN ('open', 'extended')
  AND COALESCE(extended_respond_by, respond_by) < datetime('now');

-- Correction requests opened since 1 July 2026
SELECT request_id, consumer_id, received_at, status
FROM ucpa_rights_request
WHERE right_type = 'correct'
  AND received_at >= '2026-07-01'
ORDER BY received_at DESC;

-- Sensitive-data opt-outs
SELECT consumer_id, categories_json, opted_out_at
FROM ucpa_sensitive_opt_out
ORDER BY opted_out_at DESC
LIMIT 20;

-- Active sale and targeted-advertising opt-outs by scope
SELECT scope, COUNT(*) AS total
FROM ucpa_opt_out
GROUP BY scope;

-- Latest applicability determination
SELECT annual_revenue_usd, consumers_controlled_or_processed,
       gross_revenue_share_from_sale, applicable, assessed_at
FROM ucpa_applicability
ORDER BY assessed_at DESC
LIMIT 1;

-- Cure notices past the 30-day cure period without a written statement
SELECT notice_id, provisions, cure_due_by
FROM ucpa_cure_notice
WHERE express_written_statement_at IS NULL
  AND cure_due_by < datetime('now');
```

## Related

- [Virginia Consumer Data Protection Act — Cloudflare Workers](vcdpa-virginia-consumer-data-protection-workers.md)
- [Connecticut CTDPA Data Rights — Cloudflare Workers](connecticut-ctdpa-data-rights-workers.md)
- [US State Privacy Laws 2026 — Multi-State Compliance for Developers](us-state-privacy-laws-2026-multi-state-compliance.md)
- [CCPA/CPRA Consumer Rights Operations](ccpa-cpra-consumer-rights-operations.md)
- [Cookie Consent Management Platform](cookie-consent-management-platform.md)

## Sources

- Utah Code chapter 61 — Utah Consumer Privacy Act: https://le.utah.gov/xcode/Title13/Chapter61/13-61.html
- Utah Code § 13-61-101 (definitions): https://le.utah.gov/xcode/Title13/Chapter61/13-61-S101.html
- Utah Code § 13-61-102 (application): https://le.utah.gov/xcode/Title13/Chapter61/13-61-S102.html
- Utah Code § 13-61-201 (consumer rights): https://le.utah.gov/xcode/Title13/Chapter61/13-61-S201.html
- Utah Code § 13-61-202 (exercising rights): https://le.utah.gov/xcode/Title13/Chapter61/13-61-S202.html
- Utah Code § 13-61-203 (processing requests): https://le.utah.gov/xcode/Title13/Chapter61/13-61-S203.html
- Utah Code § 13-61-302 (controller responsibilities): https://le.utah.gov/xcode/Title13/Chapter61/13-61-S302.html
- Utah Code § 13-61-303 (deidentified and pseudonymous data): https://le.utah.gov/xcode/Title13/Chapter61/13-61-S303.html
- Utah Code § 13-61-305 (no private cause of action): https://le.utah.gov/xcode/Title13/Chapter61/13-61-S305.html
- Utah Code § 13-61-401 (Division of Consumer Protection): https://le.utah.gov/xcode/Title13/Chapter61/13-61-S401.html
- Utah Code § 13-61-402 (Attorney General enforcement): https://le.utah.gov/xcode/Title13/Chapter61/13-61-S402.html
- Utah SB 227 (2022) — Utah Consumer Privacy Act: https://le.utah.gov/~2022/bills/static/SB0227.html
- Utah HB 418 (2025) — Data Sharing Amendments: https://le.utah.gov/~2025/bills/static/HB0418.html
- Utah Attorney General — Privacy: https://attorneygeneral.utah.gov/privacy/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
