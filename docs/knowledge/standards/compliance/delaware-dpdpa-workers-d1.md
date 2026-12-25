# Delaware Personal Data Privacy Act (DPDPA) — Cloudflare Workers D1

- **Date**: 2026-08-23
- **Author**: example.com
- **Status**: production

## Status correction

Corrected on 2026-12-25 against 6 Del. C. chapter 12D (the "Effective until Jan. 1, 2027" and "Effective Jan. 1, 2027" texts), 6 Del. C. chapter 25 subchapter II, 29 Del. C. chapter 25 subchapter II, 84 Del. Laws c. 197 (House Bill 154, 2023), 85 Del. Laws c. 463 (House Bill 380, effective 1 January 2027), and the Delaware Department of Justice privacy portal FAQ.

Earlier revisions said the DPDPA ran to 6 Del. C. § 12D-121; cited sensitive data as § 12D-101(20); claimed a "public-benefit" nonprofit exemption and built a `de_exempt_nonprofit` flag; described the under-18 rule as barring targeted advertising or profiling without opt-in; said the revenue trigger was 20% or more; said civil penalties reach USD 10,000 per violation without the wilful/court qualifier; and said the 1 January 2025 version of the chapter applied indefinitely. Corrected positions:

- **Scope and thresholds (§ 12D-103(a))**: through 31 December 2026 the DPDPA applies to a person that conducts business in Delaware or produces products or services targeted to Delaware residents and during the preceding calendar year (1) controlled or processed personal data of not less than 35,000 consumers, excluding personal data controlled or processed solely for completing a payment transaction, or (2) controlled or processed personal data of not less than 10,000 consumers and derived more than 20% of gross revenue from the sale of personal data. From 1 January 2027 (85 Del. Laws c. 463), the thresholds are (1) 10,000 consumers, (2) 5,000 consumers and more than 20% of gross revenue from the sale of personal data, or (3) third parties who acquire personal data from a controller. The chapter is 6 Del. C. §§ 12D-101 to 12D-111, not to § 12D-121.
- **Entity exemptions and nonprofit coverage (§ 12D-103(b))**: the current exemptions are state and local bodies (excluding institutions of higher education), a financial institution or affiliate subject to GLBA Title V, a nonprofit organization dedicated exclusively to preventing and addressing insurance crime, and a national securities association or registered futures association. There is no general nonprofit exemption and no "public-benefit" carve-out: most nonprofits are in scope when the thresholds are met, and institutions of higher education are not exempt. From 1 January 2027 the exemptions add insurers, health carriers and related insurance entities, banks and credit unions, and broker-dealers and investment advisers. Section 12D-103(c) lists 14 categories of exempt information and data (the 2027 text adds manufacturer, health care quality, derived de-identified and limited data set categories); COPPA-compliant verifiable parental consent satisfies parental-consent duties (§ 12D-103(d)).
- **Sensitive data (§ 12D-102(30), not § 12D-101(20); renumbered § 12D-102(33) from 1 January 2027)**: currently personal data that includes (a) data revealing racial or ethnic origin, religious beliefs, mental or physical health condition or diagnosis (including pregnancy), sex life, sexual orientation, status as transgender or nonbinary, citizenship status or immigration status; (b) genetic or biometric data; (c) personal data of a known child (a child is defined by COPPA, § 12D-102(5)); or (d) precise geolocation data (within a 1,750-foot radius, § 12D-102(22)). From 1 January 2027 the definition also includes inferences made from personal data, alone or in combination with other data, that are used to reveal or identify those categories; expands the first category to racial, national or ethnic origin and treatment or status; and adds neural data, a financial account number or log-in information or card number with any required access or security code, password or credential, and a government-issued identification number that applicable law does not require to be publicly displayed.
- **Sensitive-data consent and revocation (§ 12D-106(a)(4)-(6))**: through 2026 a controller may not process sensitive data without the consumer's consent, and for a known child must first obtain the parent's or lawful guardian's consent and comply with § 1204C of Title 6. From 1 January 2027 processing sensitive data also requires that it be reasonably necessary and proportionate to the disclosed purposes (§ 12D-106(a)(4)), and the child-consent rule moves to § 12D-106(a)(5), covering personal data of a child the controller knows or wilfully disregards is a child. A controller must provide an effective consent-revocation mechanism at least as easy as the one used to grant consent and must cease processing as soon as practicable and not later than 15 days after the request (§ 12D-106(a)(6); § 12D-106(a)(7) from 1 January 2027). The earlier implication that per-category consent is statutory wording is withdrawn; category-level consent records remain an implementation choice.
- **Minor protections (§ 12D-106(a)(7), renumbered (a)(8) from 1 January 2027)**: currently a controller may not process a consumer's personal data for targeted advertising, or sell the consumer's personal data, without the consumer's consent where the controller has actual knowledge or wilfully disregards that the consumer is at least 13 years of age but younger than 18 years of age. This is a consent rule for targeted advertising and sale, not a profiling ban and not "opt-in" terminology. From 1 January 2027 the consent requirement applies to any purpose listed in § 12D-104(a)(6) — targeted advertising, the sale of personal data, and profiling in furtherance of automated decisions that produce legal or similarly significant effects.
- **Consumer rights (§ 12D-104)**: currently consumers may confirm and access their personal data; correct inaccuracies; delete personal data provided by or obtained about them; obtain a portable copy; obtain a list of the categories of third parties to which the controller disclosed their personal data; and opt out of targeted advertising, the sale of personal data and profiling in furtherance of solely-automated decisions that produce legal or similarly significant effects. From 1 January 2027 access includes inferences about the consumer and information about profiling for decisions producing legal or similarly significant effects; the third-party list is a list of third parties (with exceptions for pseudonymous data, reasonable effort and trade secrets); the profiling opt-out covers automated decisions rather than solely-automated decisions; and § 12D-104(c)(6) bars disclosure of Social Security numbers, driver's licence/state/government identification numbers, financial account numbers, health insurance or medical identification numbers, account passwords, security questions or answers, and biometric data, requiring instead a statement that the controller processes such data.
- **Deadlines and appeals (§ 12D-104(c)-(d))**: a controller must respond without undue delay and not later than 45 days after receipt; it may extend by 45 additional days when reasonably necessary, with notice and the reason given within the initial 45-day period. A denial is due within 45 days of receipt with the justification and appeal instructions. Information is free once per consumer in any 12-month period; manifestly unfounded, excessive or repetitive requests may be charged or declined, with the controller bearing the burden of proof. The consumer appeals within a reasonable period after receiving the decision; the controller must respond to the appeal in writing within 60 days after receipt of the appeal. Opt-out requests need not be authenticated, but a controller may deny one on a good faith, reasonable and documented belief that it is fraudulent, with notice stating the belief, its reasons and non-compliance (§ 12D-104(c)(4)). A controller obtaining data from a source other than the consumer is deemed compliant with deletion if it retains a record of the request and the minimum data necessary to ensure deletion and uses it for no other purpose (§ 12D-104(c)(5)).
- **Opt-out preference signals (§ 12D-106(e)(1)a.2)**: from 1 January 2026 controllers must allow a consumer to opt out of targeted advertising and the sale of personal data through an opt-out preference signal sent, with the consumer's consent, by a platform, technology or mechanism that meets criteria A to E (no unfair disadvantage to another controller, no default setting, consumer-friendly and easy to use, consistent with similar mechanisms, and enabling the controller to reasonably determine Delaware residency and a legitimate request). The statute does not name Global Privacy Control or any specific mechanism. Section 12D-106(e)(1)b. requires compliance with the signal when it conflicts with a controller-specific privacy setting or a bona fide loyalty, rewards, premium features, discounts or club card programme, while allowing notice and a choice to confirm the controller-specific setting or participation. Section 12D-105 governs authorized agents and universal opt-out mechanisms, including browser settings, extensions and global device settings.
- **Data protection assessments (§ 12D-108)**: through 2026 the duty applies to a controller that controls or processes the data of not less than 100,000 consumers (excluding payment-transaction-only data); from 1 January 2027 the threshold drops to 50,000 consumers. The triggers are targeted advertising, sale, profiling where it presents a reasonably foreseeable risk of unfair or deceptive treatment or unlawful disparate impact, financial, physical or reputational injury, a physical or other intrusion on solitude or seclusion that would be offensive to a reasonable person, or other substantial injury, and processing sensitive data. From 1 January 2027 § 12D-108(a)(2) separately requires an impact assessment for profiling in furtherance of automated decisions that produce legal or similarly significant effects, with the contents listed there. Assessment requirements apply to processing activities created or generated on or after 1 July 2025 and are not retroactive (both versions). The Attorney General may require disclosure of an assessment relevant to an investigation; assessments are confidential and not public records under § 10002(o) of Title 29 and may be used in an enforcement action; a single assessment may cover a comparable set and a comparable assessment under another law satisfies the section (§ 12D-108(c)-(e)).
- **Enforcement and penalties (§ 12D-111; 6 Del. C. § 2513; 29 Del. C. §§ 2522, 2524, 2526)**: the Department of Justice has exclusive enforcement authority, may investigate and prosecute in accordance with 29 Del. C. chapter 25 subchapter II, and there is no private right of action. The mandatory 60-day notice-and-cure ran only from 1 January 2025 to 31 December 2025 (§ 12D-111(b)); from 1 January 2026 the Department of Justice may consider seven statutory factors in deciding whether to grant an opportunity to cure (§ 12D-111(c)). A violation is deemed an unlawful practice under 6 Del. C. § 2513 and a violation of subchapter II of chapter 25 of Title 6, enforced solely by the Department of Justice (§ 12D-111(e)). Civil penalties attach to wilful violations: up to USD 10,000 per violation in a court proceeding under 29 Del. C. § 2522(b), up to USD 5,000 per violation in an administrative proceeding under § 2524(b), and up to USD 25,000 per wilful violation of an order, injunction or material term of an agreement under § 2526(b). The unqualified "USD 10,000 per violation" statement is withdrawn.
- **Duties effective 1 January 2027 (§ 12D-106)**: the data-minimisation and purpose-limitation duties become "reasonably necessary and proportional" (§ 12D-106(a)(1)-(2)); controllers must enter binding contractual terms with third parties (§ 12D-106(a)(10)), conduct reasonable due diligence (§ 12D-106(a)(11)), satisfy sensitive-data sale conditions including strict necessity, prior notice, consent and a five-year consent record (§ 12D-106(a)(12)), follow the adverse-action report rules in § 12D-106(f), and provide a privacy notice reasonably particular to the product or service (§ 12D-106(c)).

---

## Symptom / Use-case

Your service processes personal data of Delaware residents and meets a threshold under the Delaware Personal Data Privacy Act (DPDPA, House Bill 154, 84 Del. Laws c. 197, 6 Del. C. §§ 12D-101 to 12D-111, effective 1 January 2025; amended by House Bill 380, 85 Del. Laws c. 463, effective 1 January 2027). Through 31 December 2026 the thresholds are (a) controlling or processing personal data of not less than 35,000 Delaware consumers in the preceding calendar year (excluding payment-transaction-only data), or (b) not less than 10,000 consumers while deriving more than 20% of gross revenue from the sale of personal data. From 1 January 2027 the thresholds are 10,000 consumers, or 5,000 consumers with more than 20% of gross revenue from sale, and third parties that acquire personal data from a controller are directly covered. The DPDPA covers most nonprofits, requires consent for sensitive data and for targeted advertising or sale involving known 13–17 year olds, sets 45-day-plus-45-day rights timelines with a 60-day appeal response, requires opt-out preference-signal handling from 1 January 2026, and requires data protection assessments for high-risk processing.

---

## Context

The DPDPA is enforced exclusively by the Delaware Department of Justice; there is no private right of action. Penalties are routed through 29 Del. C. chapter 25 subchapter II and attach to wilful violations. Key characteristics:

- **Nonprofit inclusion**: unlike most state laws, the DPDPA has no general nonprofit exemption. Only a nonprofit dedicated exclusively to preventing and addressing insurance crime is exempt (§ 12D-103(b)(3)); institutions of higher education are excluded from the state/local exemption and are therefore covered when thresholds are met.
- **Thresholds through 2026 and from 2027**: 35,000 consumers, or 10,000 consumers plus more than 20% of gross revenue from sale, through 31 December 2026; 10,000 consumers, 5,000 consumers plus more than 20% revenue, or third-party acquirers from 1 January 2027.
- **Sensitive data (§ 12D-102(30); § 12D-102(33) from 2027)**: racial or ethnic origin, religious beliefs, mental or physical health condition or diagnosis (including pregnancy), sex life, sexual orientation, transgender or nonbinary status, citizenship status, immigration status, genetic or biometric data, known-child data, and precise geolocation — with inferences, neural data, financial account credentials and government identification numbers added in 2027. Requires consent (§ 12D-106(a)(4)); the 2027 text adds necessity and proportionality.
- **Consumer rights (§ 12D-104)**: access, correct, delete, port, list of categories of third parties (third-party list from 2027, with exceptions), opt out of sale, targeted advertising and profiling for solely-automated decisions producing legal or similarly significant effects (automated decisions from 2027).
- **Response deadline (§ 12D-104(c)-(d))**: 45 days from receipt, extendable once by 45 days with notice within the initial 45 days; denial within 45 days with appeal instructions; appeal response within 60 days after receipt of the appeal.
- **Children and minors (§ 12D-106(a)(7)-(8))**: known 13–17 year olds require consent before targeted advertising and sale through 2026; from 2027 consent is required for all § 12D-104(a)(6) purposes.
- **Opt-out preference signals (§ 12D-106(e)(1)a.2)**: required from 1 January 2026 for targeted advertising and sale; the statute names no specific mechanism.
- **Data protection assessments (§ 12D-108)**: 100,000-consumer threshold through 2026, 50,000 from 2027; heightened-risk processing created or generated on or after 1 July 2025; impact assessments added from 2027.
- **Enforcement (§ 12D-111)**: mandatory 60-day cure only through 31 December 2025; from 1 January 2026 Department of Justice cure discretion under seven factors; no private right of action.

---

## 1. Threshold Evaluation at Runtime

Because the thresholds change on 1 January 2027 and count the preceding calendar year, a Worker computes the Delaware consumer count and revenue percentage for the preceding year and selects the regime from the current date. The computation excludes personal data controlled or processed solely to complete a payment transaction.

```typescript
// workers/dpdpa-threshold-check.ts
import { Env } from './types';

interface ThresholdResult {
  subject: boolean;
  regime: 'until_2027' | 'from_2027';
  consumerCount: number;
  revenuePercent: number | null;
  basis: 'consumer_count' | 'revenue_and_count' | 'third_party_acquirer' | 'not_subject';
}

export async function checkDpdpaThreshold(
  env: Env,
  opts: { now?: Date; acquiredFromController?: boolean } = {},
): Promise<ThresholdResult> {
  const now = opts.now ?? new Date();
  const from2027 = now >= new Date('2027-01-01T00:00:00Z');
  const regime = from2027 ? 'from_2027' : 'until_2027';
  const refYear = now.getUTCFullYear() - 1;
  const yearStart = new Date(Date.UTC(refYear, 0, 1)).toISOString();
  const yearEnd = new Date(Date.UTC(refYear + 1, 0, 1)).toISOString();

  if (from2027 && opts.acquiredFromController) {
    return {
      subject: true, regime, consumerCount: 0, revenuePercent: null,
      basis: 'third_party_acquirer', // § 12D-103(a)(3)
    };
  }

  const countRow = await env.DB.prepare(
    `SELECT COUNT(DISTINCT consumer_id) AS cnt
     FROM consumer_events
     WHERE state_code = 'DE'
       AND payment_transaction_only = 0
       AND occurred_at >= ? AND occurred_at < ?`,
  )
    .bind(yearStart, yearEnd)
    .first<{ cnt: number }>();

  const consumerCount = countRow?.cnt ?? 0;
  const consumerThreshold = from2027 ? 10_000 : 35_000;
  const revenueThreshold = from2027 ? 5_000 : 10_000;

  if (consumerCount >= consumerThreshold) {
    return { subject: true, regime, consumerCount, revenuePercent: null, basis: 'consumer_count' };
  }

  if (consumerCount >= revenueThreshold) {
    const revRow = await env.DB.prepare(
      `SELECT sale_revenue_pct FROM annual_revenue_snapshots
       WHERE year = ? ORDER BY recorded_at DESC LIMIT 1`,
    )
      .bind(refYear)
      .first<{ sale_revenue_pct: number }>();

    const pct = revRow?.sale_revenue_pct ?? 0;
    if (pct > 20) {
      return { subject: true, regime, consumerCount, revenuePercent: pct, basis: 'revenue_and_count' };
    }
  }

  return { subject: false, regime, consumerCount, revenuePercent: null, basis: 'not_subject' };
}
```

Section 12D-103(a)(2) says "more than 20%", so the comparison is `> 20`, not `>= 20`. Add the third-party acquirer test only from 1 January 2027, as § 12D-103(a)(3) did not exist before the amendment.

---

## 2. Sensitive Data Consent

Section 12D-102(30) defines sensitive data to include mental or physical health condition or diagnosis (including pregnancy), sex life, sexual orientation, status as transgender or nonbinary, citizenship status, immigration status, genetic and biometric data, known-child data and precise geolocation data. Section 12D-106(a)(4) requires consent before processing sensitive data, and for a known child requires parent or lawful guardian consent plus compliance with § 1204C of Title 6. From 1 January 2027 § 12D-106(a)(4) adds a necessity and proportionality condition and § 12D-102(33) adds inferences, neural data, financial account credentials and government identification numbers.

```typescript
// workers/dpdpa-sensitive-consent.ts
import { Env } from './types';

type DpdpaSensitiveCategory =
  | 'racial_ethnic_origin'
  | 'religious_beliefs'
  | 'mental_physical_health'
  | 'pregnancy'
  | 'sex_life'
  | 'sexual_orientation'
  | 'transgender_nonbinary_status'
  | 'citizenship_status'
  | 'immigration_status'
  | 'genetic_data'
  | 'biometric_data'
  | 'known_child_data'
  | 'precise_geolocation'
  | 'neural_data'
  | 'financial_account_credentials'
  | 'government_id_number';

export async function hasDpdpaSensitiveConsent(
  env: Env,
  consumerId: string,
  category: DpdpaSensitiveCategory,
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT 1 FROM dpdpa_sensitive_consents
     WHERE consumer_id = ?
       AND category = ?
       AND revoked_at IS NULL
     LIMIT 1`,
  )
    .bind(consumerId, category)
    .first<{ 1: number }>();
  return row !== null;
}

export async function grantDpdpaSensitiveConsent(
  env: Env,
  consumerId: string,
  category: DpdpaSensitiveCategory,
  consentText: string,
): Promise<void> {
  // § 12D-106(a)(4): consent before processing sensitive data. For a known
  // child, also obtain parent or lawful guardian consent and comply with
  // § 1204C of Title 6. The DPDPA sets no statutory consent expiry; any
  // periodic re-consent interval is an internal policy choice.
  const textHash = await sha256(consentText);
  await env.DB.prepare(
    `INSERT INTO dpdpa_sensitive_consents
     (id, consumer_id, category, consent_text_hash, granted_at)
     VALUES (?, ?, ?, ?, datetime('now'))`,
  )
    .bind(crypto.randomUUID(), consumerId, category, textHash)
    .run();
}

export async function revokeDpdpaSensitiveConsent(
  env: Env,
  consumerId: string,
  category: DpdpaSensitiveCategory,
): Promise<void> {
  // § 12D-106(a)(6) (a)(7) from 2027: revocation must be at least as easy as granting consent,
  // and processing must cease as soon as practicable and within 15 days.
  await env.DB.prepare(
    `UPDATE dpdpa_sensitive_consents
     SET revoked_at = datetime('now')
     WHERE consumer_id = ? AND category = ? AND revoked_at IS NULL`,
  )
    .bind(consumerId, category)
    .run();
}

async function sha256(text: string): Promise<string> {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
}
```

---

## 3. Minor Consumer Protections (Ages 13 to 17)

Through 2026 § 12D-106(a)(7) prohibits processing a consumer's personal data for targeted advertising, or selling the consumer's personal data, without consent where the controller has actual knowledge or wilfully disregards that the consumer is at least 13 but younger than 18. It is a consent rule for those two purposes, not a general profiling ban. From 1 January 2027 § 12D-106(a)(8) extends the consent requirement to every purpose listed in § 12D-104(a)(6), including profiling in furtherance of automated decisions producing legal or similarly significant effects.

```typescript
// workers/dpdpa-minor-guard.ts
import { Env } from './types';

type DpdpaMinorPurpose =
  | 'targeted_advertising'
  | 'sale'
  | 'profiling_legal_or_significant_effect'; // added 1 January 2027

function ageOn(birthDate: string, asOf: Date): number {
  const birth = new Date(birthDate);
  let age = asOf.getUTCFullYear() - birth.getUTCFullYear();
  const monthDiff = asOf.getUTCMonth() - birth.getUTCMonth();
  if (monthDiff < 0 || (monthDiff === 0 && asOf.getUTCDate() < birth.getUTCDate())) age -= 1;
  return age;
}

export async function isDpdpaMinor(
  env: Env,
  consumerId: string,
  asOf: Date = new Date(),
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT birth_date FROM consumer_profiles WHERE consumer_id = ? LIMIT 1`,
  )
    .bind(consumerId)
    .first<{ birth_date: string }>();

  if (!row) return false; // actual knowledge or wilful disregard is the statutory test
  const age = ageOn(row.birth_date, asOf);
  return age >= 13 && age < 18;
}

export async function hasDpdpaMinorConsent(
  env: Env,
  consumerId: string,
  purpose: DpdpaMinorPurpose,
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT 1 FROM dpdpa_minor_consents
     WHERE consumer_id = ? AND purpose = ? AND revoked_at IS NULL
     LIMIT 1`,
  )
    .bind(consumerId, purpose)
    .first<{ 1: number }>();
  return row !== null;
}

export async function dpdpaMinorGuard(
  env: Env,
  consumerId: string,
  purpose: DpdpaMinorPurpose,
  now: Date = new Date(),
): Promise<{ allowed: boolean; reason: string }> {
  const from2027 = now >= new Date('2027-01-01T00:00:00Z');
  if (purpose === 'profiling_legal_or_significant_effect' && !from2027) {
    return { allowed: true, reason: 'profiling_not_covered_until_2027' };
  }
  if (await isDpdpaMinor(env, consumerId, now)) {
    if (!(await hasDpdpaMinorConsent(env, consumerId, purpose))) {
      return { allowed: false, reason: 'dpdpa_minor_consent_required' };
    }
  }
  return { allowed: true, reason: 'ok' };
}
```

---

## 4. Consumer Rights Fulfilment Pipeline

```typescript
// workers/dpdpa-rights-pipeline.ts
import { Env } from './types';

type DpdpaRight =
  | 'access'
  | 'correct'
  | 'delete'
  | 'port'
  | 'list_third_parties'
  | 'opt_out_sale'
  | 'opt_out_targeted_ads'
  | 'opt_out_profiling';

export async function submitDpdpaRightsRequest(
  env: Env,
  consumerId: string,
  right: DpdpaRight,
  payload: Record<string, unknown>,
): Promise<{ requestId: string; deadline: string }> {
  const requestId = crypto.randomUUID();
  // § 12D-104(c)(1): 45 days after receipt, extendable once by 45 additional
  // days with notice given within the initial 45-day period.
  const deadline = new Date(Date.now() + 45 * 24 * 60 * 60 * 1000).toISOString();

  await env.DB.prepare(
    `INSERT INTO dpdpa_rights_requests
     (id, consumer_id, right_type, payload_json, status, submitted_at, deadline_at)
     VALUES (?, ?, ?, ?, 'open', datetime('now'), ?)`,
  )
    .bind(requestId, consumerId, right, JSON.stringify(payload), deadline)
    .run();

  await env.RIGHTS_QUEUE.send({ source: 'dpdpa', requestId, consumerId, right });
  return { requestId, deadline };
}

export async function extendDpdpaRightsRequest(
  env: Env,
  requestId: string,
): Promise<void> {
  const extended = new Date(Date.now() + 45 * 24 * 60 * 60 * 1000).toISOString();
  await env.DB.prepare(
    `UPDATE dpdpa_rights_requests
     SET status = 'extended', extended_deadline_at = ?
     WHERE id = ? AND status = 'open'`,
  )
    .bind(extended, requestId)
    .run();
}

export async function denyDpdpaRightsRequest(
  env: Env,
  requestId: string,
  reason: string,
): Promise<void> {
  // § 12D-104(c)(2) and (d): denial within 45 days of receipt with
  // justification and appeal instructions; appeal response is due within
  // 60 days after receipt of the appeal.
  await env.DB.prepare(
    `UPDATE dpdpa_rights_requests
     SET status = 'denied', outcome_note = ?
     WHERE id = ?`,
  )
    .bind(reason, requestId)
    .run();
}

export async function openDpdpaAppeal(
  env: Env,
  requestId: string,
): Promise<void> {
  const appealDue = new Date(Date.now() + 60 * 24 * 60 * 60 * 1000).toISOString();
  await env.DB.prepare(
    `UPDATE dpdpa_rights_requests
     SET status = 'appeal_pending', appeal_due_at = ?
     WHERE id = ? AND status = 'denied'`,
  )
    .bind(appealDue, requestId)
    .run();
}

export async function closeDpdpaRightsRequest(
  env: Env,
  requestId: string,
  outcome: 'fulfilled' | 'denied' | 'extended',
  note: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE dpdpa_rights_requests
     SET status = ?, outcome_note = ?, closed_at = datetime('now')
     WHERE id = ?`,
  )
    .bind(outcome, note, requestId)
    .run();
}
```

---

## 5. Entity Exemption Check (Including Nonprofits)

The DPDPA's nonprofit inclusion is unusual, and the exemptions differ before and after 1 January 2027. The Worker checks the entity type stored at configuration time. Most nonprofits are covered; only a nonprofit dedicated exclusively to preventing and addressing insurance crime is exempt under current § 12D-103(b)(3).

```typescript
// workers/dpdpa-entity-check.ts
import { Env } from './types';

type DpdpaEntityType =
  | 'for_profit'
  | 'nonprofit'
  | 'government'
  | 'higher_education'
  | 'financial_institution'
  | 'insurance_crime_nonprofit'
  | 'securities_association'
  | 'insurer_or_health_carrier'
  | 'bank_or_credit_union'
  | 'broker_dealer_or_investment_adviser';

export async function isDpdpaEntityExempt(
  env: Env,
  now: Date = new Date(),
): Promise<boolean> {
  const cfg = await env.DB.prepare(
    `SELECT entity_type FROM entity_config LIMIT 1`,
  ).first<{ entity_type: DpdpaEntityType }>();

  if (!cfg) throw new Error('entity_config not initialised');

  const from2027 = now >= new Date('2027-01-01T00:00:00Z');

  switch (cfg.entity_type) {
    case 'government':
      // § 12D-103(b)(1): state and local bodies, excluding higher education.
      return true;
    case 'higher_education':
      return false; // excluded from the state/local exemption
    case 'financial_institution':
      // § 12D-103(b)(2): GLBA financial institution or affiliate, to the
      // extent subject to GLBA Title V.
      return true;
    case 'insurance_crime_nonprofit':
      // § 12D-103(b)(3): nonprofit dedicated exclusively to preventing and
      // addressing insurance crime.
      return true;
    case 'securities_association':
      // § 12D-103(b)(4): national securities association or registered
      // futures association.
      return true;
    case 'insurer_or_health_carrier':
    case 'bank_or_credit_union':
    case 'broker_dealer_or_investment_adviser':
      // Added by 85 Del. Laws c. 463, effective 1 January 2027
      // (§ 12D-103(b)(2), (5), (6) in the 2027 text).
      return from2027;
    default:
      // for_profit, nonprofit and any other entity are covered if thresholds met
      return false;
  }
}
```

Entity exemption is separate from the § 12D-103(a) threshold test: a for-profit or most nonprofits still need to evaluate the consumer count and revenue percentage.

---

## Anti-patterns

- **Assuming nonprofits are exempt.** There is no general nonprofit exemption; only a nonprofit dedicated exclusively to preventing and addressing insurance crime is exempt under § 12D-103(b)(3), and institutions of higher education are not exempt.
- **Applying a 100,000-consumer threshold.** Through 31 December 2026 the thresholds are 35,000 consumers or 10,000 consumers plus more than 20% of gross revenue from sale; from 1 January 2027 they drop to 10,000 or 5,000 plus more than 20%, with third-party acquirers covered.
- **Treating transgender or nonbinary status as non-sensitive.** Delaware's list also includes sex life, pregnancy, citizenship status and immigration status in the same sensitive-data category.
- **Calling the under-18 rule a profiling ban or "opt-in".** Through 2026 § 12D-106(a)(7) requires consent before targeted advertising or sale for known 13–17 year olds; from 2027 § 12D-106(a)(8) extends consent to all § 12D-104(a)(6) purposes.
- **Using `>= 20` for the revenue trigger.** The statute says "more than 20%" of gross revenue.
- **Treating the 2025 cure as automatic.** The mandatory 60-day notice-and-cure ended 31 December 2025; from 1 January 2026 the Department of Justice may consider seven factors in deciding whether to allow a cure (§ 12D-111(c)).

---

## Gotchas

- **Cure sunset with continuing discretion.** The mandatory 60-day cure ran from 1 January 2025 to 31 December 2025 (§ 12D-111(b)); from 1 January 2026 the Department of Justice has discretion under seven factors (§ 12D-111(c)). Violations are unlawful practices under 6 Del. C. § 2513 and subchapter II of chapter 25 of Title 6, enforced solely by the Department of Justice; no private right of action exists.
- **Penalty figures are wilful-violation figures.** A court may impose up to USD 10,000 per wilful violation under 29 Del. C. § 2522(b); an administrative proceeding may impose up to USD 5,000 per wilful violation under § 2524(b); violation of an order, injunction or material agreement term carries up to USD 25,000 per wilful violation under § 2526(b).
- **Unknown age.** The minor rule applies where the controller has actual knowledge or wilfully disregards the consumer's age; if a platform does not collect age, it should collect it or adopt a conservative posture for Delaware residents exposed to targeted advertising or sale to avoid wilful disregard.
- **Revenue percentage threshold.** The `> 20%` trigger is lower than most peer laws, and the consumer count for that trigger drops from 10,000 to 5,000 on 1 January 2027.
- **1 January 2027 amendments.** Sensitive data adds inferences, neural data, financial account credentials and government identification numbers; the minors rule extends to all opt-out purposes; the assessment threshold drops from 100,000 to 50,000 consumers and impact assessments are added; controller duties add third-party contract terms, due diligence, adverse-action report rules and sensitive-data sale conditions with a five-year consent record.
- **Opt-out signals.** Section 12D-106(e)(1)a.2 requires opt-out preference signal handling from 1 January 2026 for targeted advertising and sale; the statute names no specific mechanism, and § 12D-105 covers authorized agents including browser settings, browser extensions and global device settings. A conflicting signal must be honoured while the controller may notify the consumer and offer a choice to confirm a controller-specific setting or loyalty participation.
- **Anonymous posts.** Posts that cannot reasonably be linked to an identified or identifiable individual fall outside scope, but any telemetry, device fingerprints or IP addresses collected alongside a post remain personal data subject to the DPDPA.

---

## Verification

```sql
-- Check Delaware consumer count for the preceding calendar year against the applicable threshold
SELECT COUNT(DISTINCT consumer_id) AS de_count
FROM consumer_events
WHERE state_code = 'DE'
  AND payment_transaction_only = 0
  AND occurred_at >= datetime('now', 'start of year', '-1 year')
  AND occurred_at < datetime('now', 'start of year');

-- Confirm open requests are within 45 days
SELECT id, right_type, deadline_at
FROM dpdpa_rights_requests
WHERE status = 'open'
  AND deadline_at < datetime('now');

-- Confirm appeal responses are within 60 days of receipt of appeal
SELECT id, right_type, appeal_due_at
FROM dpdpa_rights_requests
WHERE status = 'appeal_pending'
  AND appeal_due_at <= datetime('now', '+5 days');

-- Audit sensitive consent for transgender/nonbinary status
SELECT consumer_id, granted_at
FROM dpdpa_sensitive_consents
WHERE category = 'transgender_nonbinary_status'
  AND revoked_at IS NULL;
```

---

## Related

- [Indiana Consumer Data Protection Act (IDCPA) — Cloudflare Workers D1](indiana-idcpa-workers-d1.md)
- [Connecticut CTDPA Data Rights — Cloudflare Workers](connecticut-ctdpa-data-rights-workers.md)
- [Children's Privacy 2026 — COPPA 2.0, State Age-Appropriate Design, and Developer Duties](childrens-privacy-2026-coppa-2-state-laws.md)
- [US State Privacy Laws 2026 — Multi-State Compliance for Developers](us-state-privacy-laws-2026-multi-state-compliance.md)
- [Data Minimisation — PII Detection in Workers, D1 Redaction on Write, Tail Worker Log Scrubbing](data-minimization-workers-d1-pii-redaction.md)

---

## Sources

- 6 Del. C. chapter 12D (Delaware Personal Data Privacy Act): https://delcode.delaware.gov/title6/c012d/index.html
- Delaware House Bill 154 (84 Del. Laws c. 197, 2023)
- Delaware House Bill 380 (85 Del. Laws c. 463, effective 1 January 2027): https://legis.delaware.gov/BillDetail?LegislationId=143105
- 29 Del. C. chapter 25 subchapter II (Consumer Protection): https://delcode.delaware.gov/title29/c025/sc02/index.html
- Delaware Department of Justice — Privacy Portal FAQ: https://attorneygeneral.delaware.gov/fraud/personal-data-privacy-portal/frequently-asked-questions/
- Delaware Department of Justice — Consumer Protection: https://attorneygeneral.delaware.gov/fraud/cpu/
- National Conference of State Legislatures — Consumer Data Privacy Laws: https://www.ncsl.org/technology-and-communication/consumer-data-protection-legislation
