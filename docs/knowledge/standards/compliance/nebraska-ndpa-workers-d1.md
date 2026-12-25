# Nebraska Data Privacy Act (NDPA) — Cloudflare Workers D1

- **Date**: 2026-08-23
- **Author**: example.com
- **Status**: production

## Status correction

Corrected on 2026-12-25 against the Nebraska Revised Statutes §§ 87-1101 to 87-1130 (Data Privacy Act, Laws 2024, LB 1074, approved 17 April 2024, operative 1 January 2025), as published by the Nebraska Legislature, and the 2024 LB 1074 slip law.

Earlier revisions cited Neb. Rev. Stat. §§ 87-301 to 87-320; described applicability thresholds of 100,000 consumers or 25,000 consumers plus 25% of gross revenue and built a revenue-threshold monitor; cited sensitive data as § 87-302(17); expired sensitive-data consent after 365 days; said there was no employee data exemption; described the cure as open-ended but unavailable for intentional or pattern violations; said data protection assessments were required only for four activities and before processing; and said the statute does not mention Global Privacy Control at all. Corrected positions:

- **Codification and commencement**: the Nebraska Data Privacy Act is Neb. Rev. Stat. §§ 87-1101 to 87-1130, enacted by Laws 2024, LB 1074, approved 17 April 2024, and operative 1 January 2025. The earlier §§ 87-301 to 87-320 citation is withdrawn.
- **Scope (§ 87-1103(1))**: the act applies only to a person that (a) conducts business in Nebraska or produces a product or service consumed by Nebraska residents, (b) processes personal data or engages in the sale of personal data, and (c) is not a small business as determined under the federal Small Business Act as of 1 January 2024. There is no consumer-count or revenue-percentage threshold. Section 87-1118 separately applies to small businesses: a small business may not sell a consumer's sensitive data without the consumer's prior consent, and the § 87-1124 penalties apply to that violation. The earlier 100,000 / 25,000 / 25% thresholds and revenue monitor are withdrawn.
- **Entity and data exclusions (§§ 87-1103(2), 87-1104)**: state agencies and political subdivisions; financial institutions, affiliates, and data subject to GLBA Title V; HIPAA covered entities and business associates and HITECH data; nonprofit organisations; institutions of higher education; electric suppliers; and natural gas public utilities, city or metropolitan utility districts. Data exemptions in § 87-1104 include protected health information and health records, 42 U.S.C. 290dd-2, human-subjects research, patient safety work product, public health, FCRA, DPPA, FERPA, Farm Credit, employee, applicant, agent and independent-contractor role data (§ 87-1104(15)), emergency contacts (§ 87-1104(16)), and benefits administration (§ 87-1104(17)). Personal and household data are excluded by § 87-1105, and COPPA compliance is deemed parental consent (§ 87-1106).
- **Definitions (§ 87-1102)**: a child is under 13; consent is a clear affirmative act signifying a freely given, specific, informed, and unambiguous agreement, and broad terms of use, hovering over, muting, pausing, closing a prompt, or dark patterns do not establish consent. "Sensitive data" (§ 87-1102(30)) means (a) personal data revealing racial or ethnic origin, religious beliefs, mental or physical health diagnosis, sexual orientation, or citizenship or immigration status; (b) genetic or biometric data processed for the purpose of uniquely identifying an individual; (c) personal data collected from a known child; or (d) precise geolocation data (within a 1,750-foot radius, § 87-1102(22)). "Sale" (§ 87-1102(29)) means the exchange of personal data for monetary or other valuable consideration, excluding transfers to processors, data necessary to provide a requested product or service, affiliates, publicly available mass-media information, and merger, acquisition, or bankruptcy asset transfers. The earlier § 87-302(17) citation is withdrawn.
- **Consumer rights (§ 87-1107)**: confirm whether a controller is processing personal data and access it; correct inaccuracies; delete personal data provided by or obtained about the consumer; obtain a portable copy when the data is available in digital format and processing is automated; opt out of targeted advertising, sale of personal data, and profiling in furtherance of a decision that produces legal or similarly significant effects; and exercise rights through a parent or guardian for a known child. There is no right to obtain a list of specific third parties.
- **Deadlines and fees (§ 87-1108)**: respond without undue delay and within 45 days after receipt; extend once by 45 additional days when reasonably necessary, with notice and the reason given within the initial 45 days; a denial must be given within 45 days with justification and instructions for appealing to the Attorney General. Information is free up to twice annually; manifestly unfounded, excessive, or repetitive requests may be charged or declined, with the controller bearing the burden. If the controller cannot authenticate a request with commercially reasonable efforts, it need not comply and may request additional information. For data obtained from another source, deletion may be satisfied by retaining a deletion record and minimum data or by opting the consumer out.
- **Appeals (§ 87-1109)**: the controller must establish a conspicuously available internal appeal process similar to the request process and respond in writing within 60 days after receipt of the appeal, explaining its decision; a denied appeal must provide an online mechanism to contact the Attorney General. Section 87-1109(4) refers to an online mechanism "described in section 87-1108", but § 87-1108 contains no such mechanism; § 87-1120 separately requires the Attorney General to post an online complaint mechanism.
- **Request methods and authorized agents (§ 87-1111)**: a controller must establish two or more secure and reliable methods for submitting requests; a controller that maintains a website must provide a website mechanism; a controller operating exclusively online with a direct relationship may satisfy the requirement with an email address. A controller may not require a new account but may require an existing account. A consumer may designate an authorized agent to opt out of targeted advertising or sale (not profiling) using a technology such as an internet link, browser setting or extension, or global device setting. The controller must comply if it can verify with commercially reasonable effort the consumer's identity, the agent's authority, and the consumer's Nebraska residency, and is not required to comply if the request is unclear, residency cannot be verified, the controller cannot process it, or the controller does not honor similar requests under other state laws. The technology must not unfairly disadvantage another controller, must not use a default setting and must require an affirmative, freely given, unambiguous choice, and must be consumer-friendly and easy to use.
- **Controller duties (§ 87-1112)**: limit collection to what is adequate, relevant, and reasonably necessary; maintain reasonable administrative, technical, and physical security; obtain consent before incompatible processing; do not violate anti-discrimination laws or discriminate against a consumer for exercising rights; and obtain consent before processing sensitive data (with COPPA-compliant consent for a known child, § 87-1112(2)(d)). The statute imposes no annual re-consent or fixed consent expiry, no 13-16 consent rule, no general revocation deadline, and no express retention limit; the earlier 365-day `expires_at` logic and annual re-consent claim are withdrawn.
- **Privacy notice (§§ 87-1113, 87-1114)**: the notice must include the categories of personal data processed (including sensitive data), the purposes, how consumers may exercise rights including appeal, the categories of personal data shared, the categories of third parties with whom data is shared, and a description of each request method required by § 87-1111. A controller that sells personal data or processes it for targeted advertising must disclose that processing and provide a clear and conspicuous method outside the privacy notice to opt out.
- **Processors (§ 87-1115)**: a binding contract must address processing instructions, the nature and purpose of processing, data type, duration, rights and obligations, confidentiality, deletion or return, compliance information, assessment cooperation, and written subcontractor terms; the role determination turns on who determines the purposes and means.
- **Data protection assessments (§ 87-1116)**: conduct and document an assessment for (a) targeted advertising; (b) sale of personal data; (c) profiling with a reasonably foreseeable risk of unfair or deceptive treatment or unlawful disparate impact, financial, physical, or reputational injury, intrusion on solitude, seclusion, or private affairs offensive to a reasonable person, or other substantial injury; (d) sensitive data; and (e) any processing of personal data presenting a heightened risk of harm. Weigh benefits against risks and factor deidentified data, reasonable expectations, context, and the relationship. The Attorney General may require production through a civil investigative demand under § 87-1121; assessments are confidential and exempt from public-records disclosure under §§ 84-712 to 84-712.09, privilege is preserved, one assessment may cover comparable sets, and an assessment under other law of reasonably comparable scope and effect satisfies the section. The earlier claim that assessments are required only for four activities or "before" processing is withdrawn.
- **Deidentified data, small businesses and enforcement (§§ 87-1117 to 87-1121)**: § 87-1117 governs deidentified data; § 87-1118 governs small businesses; § 87-1119 gives the Attorney General exclusive enforcement authority; § 87-1120 requires the Attorney General to post controller and processor responsibilities, consumer rights, and an online complaint mechanism; § 87-1121 provides civil investigative demand powers, including requesting assessments.
- **Notice, cure and penalties (§§ 87-1122, 87-1124, 87-1125)**: before bringing an action, the Attorney General must notify the controller or processor in writing not later than the thirtieth day before the action, identifying the specific provisions allegedly violated. The Attorney General may not bring the action if, within 30 days, the controller or processor cures the violation and provides (a) a written statement that it cured the violation with supportive documentation showing how, and (b) an express written statement that it will not commit such a violation after the cure. There is no stated sunset and no intentional-or-pattern exception in § 87-1122; the earlier claim that the Attorney General may decline a cure for intentional or pattern violations is withdrawn. A person that violates the act after the cure period or breaches the written statement is liable for a civil penalty up to $7,500 per violation; the Attorney General may recover the penalty, seek an injunction, or both, and may recover reasonable attorney fees and expenses. Penalties are remitted to the State Treasurer. There is no private right of action. Sections 87-1126 to 87-1130 contain construction, exemption, internal-operations, third-party, processing-restriction, and local-preemption provisions.

## Symptom / Use-case

Your service processes personal data of Nebraska residents. The Nebraska Data Privacy Act (Neb. Rev. Stat. §§ 87-1101 to 87-1130, LB 1074, operative 1 January 2025) applies to a non-small-business person that conducts business in Nebraska or produces a product or service consumed by Nebraska residents and processes personal data or engages in the sale of personal data. Unlike most state privacy laws, it has no consumer-count or revenue-percentage threshold; the dividing line is small-business status under the federal Small Business Act as of 1 January 2024. A privacy review finds that the Workers / D1 stack still implements the wrong thresholds, an expired-consent rule, a single request channel, or an incomplete assessment and cure workflow.

## Context

Key NDPA provisions:

- **Applicability (§ 87-1103)**: non-small-business persons that conduct business in Nebraska or produce products or services consumed by Nebraska residents and process personal data or engage in the sale of personal data. Small businesses are excluded except for the § 87-1118 prohibition on selling sensitive data without prior consent.
- **Exclusions (§ 87-1103(2), § 87-1104)**: government, financial institutions and GLBA data, HIPAA entities, nonprofits, higher education, electric and natural gas utilities, and the listed data categories including employee role data.
- **Sensitive data (§ 87-1102(30))**: race or ethnicity, religion, mental or physical health diagnosis, sexual orientation, citizenship or immigration status, genetic or biometric data for unique identification, data of a known child under 13, and precise geolocation within 1,750 feet. Consent is required before processing (§ 87-1112(2)(d)); no statutory expiry or annual re-consent.
- **Rights (§ 87-1107)**: confirm/access, correction, deletion, portability when the data is digital and processing automated, opt out of targeted advertising, sale, and qualifying profiling; parent or guardian for a known child; no list-of-third-parties right.
- **Deadlines and appeals (§§ 87-1108, 87-1109)**: 45 days plus one 45-day extension with notice within the initial period; free twice annually; denial within 45 days with appeal instructions; written appeal response within 60 days of receipt; online Attorney General complaint mechanism on denial.
- **Request methods and agents (§ 87-1111)**: two or more secure and reliable methods; website mechanism if the controller has a website; email route for certain online-only controllers with a direct relationship; authorized-agent technology for targeted advertising and sale opt-outs only, with identity, authority, and residency verification.
- **Assessments (§ 87-1116)**: targeted advertising, sale, qualifying-risk profiling, sensitive data, and other heightened-risk processing; confidential from public records; producible to the Attorney General by CID.
- **Enforcement (§§ 87-1122, 87-1124)**: 30-day pre-suit notice identifying specific provisions; cure requires a written cure statement with supportive documentation plus an express no-repeat statement; civil penalty up to $7,500 per violation; no private right.

---

## 1. Applicability and Small-Business Check

Do not track consumer counts or sale revenue to decide applicability. Determine whether the entity is a small business under the federal Small Business Act as of 1 January 2024, and whether the statutory exclusions apply.

```typescript
// src/nebraska/scope.ts
export interface NebraskaScopeInput {
  conductsBusinessInStateOrProducesConsumedProduct: boolean;
  processesOrSellsPersonalData: boolean;
  isSmallBusinessUnderSBAAsOf2024: boolean;
}

export function isNebraskaNDPAScope(input: NebraskaScopeInput): boolean {
  if (
    !input.conductsBusinessInStateOrProducesConsumedProduct ||
    !input.processesOrSellsPersonalData
  ) {
    return false;
  }
  return !input.isSmallBusinessUnderSBAAsOf2024;
}

export function maySmallBusinessSellNebraskaSensitive(input: {
  isSmallBusiness: boolean;
  sensitive: boolean;
  priorConsent: boolean;
}): boolean {
  // § 87-1118: small businesses still may not sell sensitive data without prior consent.
  if (!input.isSmallBusiness || !input.sensitive) return true;
  return input.priorConsent;
}
```

Exclude government entities, financial institutions and GLBA data, HIPAA covered entities and business associates, nonprofit organisations, institutions of higher education, and the listed utilities. Employee, applicant, agent, and independent-contractor role data are exempt under § 87-1104(15); do not describe Nebraska as having no employee data exemption.

## 2. Sensitive-Data Consent Gate Without Expiry

The NDPA requires consent before processing sensitive data but provides no fixed consent lifetime and no annual re-consent. Do not add a 365-day expiry column.

```typescript
// src/nebraska/sensitive.ts
export const NEBRASKA_SENSITIVE_CATEGORIES = new Set([
  'racial_or_ethnic_origin',
  'religious_beliefs',
  'mental_or_physical_health_diagnosis',
  'sexual_orientation',
  'citizenship_or_immigration_status',
  'genetic_data',
  'biometric_data',
  'known_child_under_13',
  'precise_geolocation_1750ft',
]);

export async function hasNebraskaSensitiveConsent(
  env: Env,
  consumerId: string,
  category: string
): Promise<boolean> {
  if (!NEBRASKA_SENSITIVE_CATEGORIES.has(category)) return true;
  const row = await env.DB.prepare(
    `SELECT 1 FROM ndpa_sensitive_consents
     WHERE consumer_id = ? AND category = ? AND revoked_at IS NULL
     LIMIT 1`
  ).bind(consumerId, category).first();
  return row !== null;
}

export async function grantNebraskaSensitiveConsent(
  env: Env,
  consumerId: string,
  category: string,
  disclosureHash: string
): Promise<void> {
  await env.DB.prepare(
    `INSERT INTO ndpa_sensitive_consents
       (id, consumer_id, category, disclosure_hash, granted_at, revoked_at)
     VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP, NULL)`
  ).bind(crypto.randomUUID(), consumerId, category, disclosureHash).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS ndpa_sensitive_consents (
  id             TEXT PRIMARY KEY,
  consumer_id    TEXT NOT NULL,
  category       TEXT NOT NULL,
  disclosure_hash TEXT NOT NULL,
  granted_at     TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  revoked_at     TEXT,
  UNIQUE (consumer_id, category)
);
```

For a known child's sensitive data, obtain parental consent in accordance with COPPA; § 87-1106 treats COPPA compliance as satisfying the parental-consent requirement.

## 3. Consumer Rights, Two Request Methods and Appeals

```typescript
// src/nebraska/rights.ts
export type NebraskaRight =
  | 'access'
  | 'correct'
  | 'delete'
  | 'portability'
  | 'opt_out_targeted_advertising'
  | 'opt_out_sale'
  | 'opt_out_profiling';

export const NEBRASKA_RESPONSE_DAYS = 45;
export const NEBRASKA_EXTENSION_DAYS = 45;
export const NEBRASKA_APPEAL_RESPONSE_DAYS = 60;

export interface NebraskaIntakeChannels {
  hasWebsite: boolean;
  operatesExclusivelyOnlineWithDirectRelationship: boolean;
}

export function requiredNebraskaIntakeChannels(
  input: NebraskaIntakeChannels
): { minimumMethods: number; websiteMethodRequired: boolean; emailRouteAllowed: boolean } {
  return {
    minimumMethods: 2,
    websiteMethodRequired: input.hasWebsite,
    emailRouteAllowed:
      input.operatesExclusivelyOnlineWithDirectRelationship,
  };
}

export async function fileNebraskaAppeal(
  env: Env,
  requestId: string
): Promise<{ appealId: string; respondBy: string }> {
  const appealId = crypto.randomUUID();
  const respondBy = new Date(
    Date.now() + NEBRASKA_APPEAL_RESPONSE_DAYS * 86_400_000
  ).toISOString();

  await env.DB.prepare(
    `INSERT INTO ndpa_appeals (appeal_id, request_id, filed_at, respond_by)
     VALUES (?, ?, CURRENT_TIMESTAMP, ?)`
  ).bind(appealId, requestId, respondBy).run();

  return { appealId, respondBy };
}
```

```sql
CREATE TABLE IF NOT EXISTS ndpa_rights_requests (
  request_id      TEXT PRIMARY KEY,
  consumer_id     TEXT NOT NULL,
  right_type      TEXT NOT NULL,
  status          TEXT NOT NULL DEFAULT 'open',
  submitted_at    TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  respond_by      TEXT NOT NULL,
  extended_respond_by TEXT,
  denial_reason   TEXT
);

CREATE TABLE IF NOT EXISTS ndpa_appeals (
  appeal_id   TEXT PRIMARY KEY,
  request_id  TEXT NOT NULL,
  filed_at    TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  respond_by  TEXT NOT NULL,
  outcome     TEXT,
  responded_at TEXT
);
```

A denial within 45 days must give the justification and explain how to appeal to the Attorney General. The consumer may appeal through a conspicuously available internal process similar to the request process; the controller's written response is due within 60 days after receipt of the appeal, with reasons and, if denied, information on contacting the Attorney General online. Note the drafting cross-reference in § 87-1109(4) to a mechanism "described in section 87-1108"; § 87-1120 separately requires the Attorney General to post the online complaint mechanism.

## 4. Opt-Out Signals and Authorized Agents

Section 87-1111(5)-(6) lets a consumer designate an authorized agent to opt out of targeted advertising or sale through a technology such as a website link, browser setting or extension, or global device setting. The statute does not name Global Privacy Control and does not make signal recognition an unconditional direct mandate. The route does not cover profiling. The controller must verify the consumer's identity, the agent's authority, and Nebraska residency with commercially reasonable effort, and is not required to comply if the request is unclear, residency cannot be verified, the controller cannot process it, or the controller does not honor similar requests under other state laws.

```typescript
// src/nebraska/opt-out.ts
export type NebraskaSignalOptOutScope = 'sale' | 'targeted_advertising';

export interface NebraskaSignalCheck {
  isAuthenticatedOptOutTechnology: boolean;
  consumerIdentityVerified: boolean;
  agentAuthorityVerified: boolean;
  nebraskaResidencyVerified: boolean;
  requestClearAndProcessable: boolean;
  honorsSimilarOtherStateRequests: boolean;
}

export function shouldHonorNebraskaAgentSignal(
  input: NebraskaSignalCheck,
  scope: NebraskaSignalOptOutScope
): boolean {
  if (scope === 'sale' || scope === 'targeted_advertising') {
    return (
      input.isAuthenticatedOptOutTechnology &&
      input.consumerIdentityVerified &&
      input.agentAuthorityVerified &&
      input.nebraskaResidencyVerified &&
      input.requestClearAndProcessable &&
      input.honorsSimilarOtherStateRequests
    );
  }
  return false;
}
```

Record opt-outs per exact scope:

```sql
CREATE TABLE IF NOT EXISTS ndpa_opt_outs (
  consumer_id TEXT NOT NULL,
  scope       TEXT NOT NULL CHECK (
    scope IN ('sale', 'targeted_advertising', 'profiling')
  ),
  method      TEXT NOT NULL,
  recorded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (consumer_id, scope)
);
```

Never let a sale or targeted-advertising signal satisfy a profiling opt-out. Profiling opt-out is a separate right and should be offered through the privacy notice and request channels.

## 5. Data Protection Assessments

Section 87-1116 has five triggers, including any other processing that presents a heightened risk of harm. Assessments are confidential and exempt from public-records disclosure under §§ 84-712 to 84-712.09, but must be produced to the Attorney General in a civil investigative demand.

```typescript
// src/nebraska/assessments.ts
export type NebraskaAssessmentTrigger =
  | 'targeted_advertising'
  | 'sale_of_personal_data'
  | 'profiling_risk'
  | 'sensitive_data'
  | 'heightened_risk';

export async function registerNebraskaAssessment(
  env: Env,
  input: {
    assessmentId: string;
    activity: NebraskaAssessmentTrigger;
    description: string;
    benefitsVsRisks: string;
    approvedBy: string;
  }
): Promise<void> {
  await env.DB.prepare(
    `INSERT OR REPLACE INTO ndpa_assessments
       (assessment_id, activity, description, benefits_vs_risks, approved_by, assessed_at)
     VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP)`
  ).bind(
    input.assessmentId,
    input.activity,
    input.description,
    input.benefitsVsRisks,
    input.approvedBy
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS ndpa_assessments (
  assessment_id    TEXT PRIMARY KEY,
  activity         TEXT NOT NULL,
  description      TEXT NOT NULL,
  benefits_vs_risks TEXT NOT NULL,
  approved_by      TEXT NOT NULL,
  assessed_at      TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

The assessment must weigh benefits against risks and account for deidentified data, reasonable expectations, context, and the relationship. Keep the comparability record if one assessment covers a comparable set of processing operations.

## 6. Cure Notice and Enforcement

Section 87-1122 requires the Attorney General to give at least 30 days' written notice identifying the specific provisions allegedly violated before bringing an action. The cure is effective only if the controller or processor both fixes the violation and gives the Attorney General the required written statements and documentation.

```sql
CREATE TABLE IF NOT EXISTS ndpa_cure_notice (
  notice_id       TEXT PRIMARY KEY,
  received_at     TEXT NOT NULL,
  action_after    TEXT NOT NULL, -- received_at + 30 days
  provisions      TEXT NOT NULL,
  cure_statement  TEXT,
  cure_evidence   TEXT,
  no_repeat_statement TEXT,
  cured_at        TEXT
);
```

There is no sunset date and no intentional-or-pattern exception in § 87-1122. Do not code a rule that lets the Attorney General skip the cure because a violation was intentional or part of a pattern. A violation after the cure period or a breach of the no-repeat statement exposes the person to a civil penalty up to $7,500 per violation, an injunction, and the Attorney General's reasonable attorney fees and expenses.

## Anti-patterns

- **Using 100,000 consumers or 25,000 consumers plus 25% revenue as thresholds** — Nebraska has no consumer-count or revenue-percentage threshold; scope turns on non-small-business status and the statutory exclusions.
- **Expiring sensitive-data consent after 365 days or re-collecting consent annually** — the NDPA sets no fixed consent lifetime.
- **Claiming Nebraska has no employee data exemption** — § 87-1104(15) exempts employee, applicant, agent, and independent-contractor role data.
- **Offering only one request method** — § 87-1111 requires two or more secure and reliable methods and a website mechanism if the controller has a website.
- **Treating GPC recognition as a direct statutory mandate or a safe harbour** — § 87-1111(5)-(6) is an authorized-agent technology route with verification conditions and a specific exception for controllers that do not honor similar requests under other state laws.
- **Using an agent signal to opt out of profiling** — the § 87-1111 technology route covers targeted advertising and sale only.
- **Applying the cure denial exception for intentional or pattern violations** — § 87-1122 contains no such exception and no sunset.
- **Saying assessments are required "before" processing or only for four activities** — § 87-1116 lists five triggers including heightened-risk processing and sets no express "before" deadline.

## Gotchas

- The NDPA is **§§ 87-1101 to 87-1130**, not §§ 87-301 to 87-320.
- The **small-business dividing line is fixed to the federal Small Business Act as of 1 January 2024**; a company that grew or shrank later should check the statutory reference date.
- **No third-party list right**: § 87-1107 omits the right to obtain the categories or names of third parties that appears in several peer laws.
- **Two methods are mandatory**: an online-only controller with a direct relationship may use an email address under the § 87-1111 exception, but a controller with a website must still provide a website mechanism.
- **Appeal response is due 60 days after receipt of the appeal**, not 60 days after the original denial.
- **Cure requires documentation and a no-repeat statement**, not just a fix; preserve both in `ndpa_cure_notice`.
- **Assessments are exempt from public records but producible to the Attorney General** by CID; do not publish them on a public status page.
- **No private right of action**: § 87-1125 leaves enforcement to the Attorney General.

## Verification

```sql
-- Open rights requests at or past the 45-day initial deadline
SELECT request_id, right_type, respond_by
FROM ndpa_rights_requests
WHERE status = 'open'
  AND respond_by < datetime('now');

-- Appeals approaching the 60-day response deadline
SELECT appeal_id, request_id, respond_by
FROM ndpa_appeals
WHERE responded_at IS NULL
  AND respond_by < datetime('now', '+7 days');

-- Active sensitive consents (no expiry filter)
SELECT consumer_id, category, granted_at
FROM ndpa_sensitive_consents
WHERE revoked_at IS NULL
ORDER BY granted_at DESC
LIMIT 20;

-- Assessments registered for every trigger
SELECT activity, COUNT(*) AS total
FROM ndpa_assessments
GROUP BY activity;

-- Cure notices whose 30-day period has ended without cure evidence
SELECT notice_id, action_after, provisions
FROM ndpa_cure_notice
WHERE cured_at IS NULL
  AND action_after < datetime('now');
```

## Related

- [Indiana Consumer Data Protection Act — Cloudflare Workers D1](indiana-idcpa-workers-d1.md)
- [Delaware Personal Data Privacy Act — Cloudflare Workers D1](delaware-dpdpa-workers-d1.md)
- [VCDPA Virginia Consumer Data Protection — Cloudflare Workers](vcdpa-virginia-consumer-data-protection-workers.md)
- [US State Privacy Laws 2026 — Multi-State Compliance for Developers](us-state-privacy-laws-2026-multi-state-compliance.md)
- [Data Retention and Automated Deletion on Cloudflare Workers](data-retention-automated-deletion-workers.md)
- [Colorado Privacy Act (CPA) — Cloudflare Workers D1](colorado-cpa-workers-d1.md)

## Sources

- Neb. Rev. Stat. §§ 87-1101 to 87-1130 — Data Privacy Act (official display): https://nebraskalegislature.gov/laws/display_html.php?begin_section=87-1101&end_section=87-1130
- Neb. Rev. Stat. §§ 87-1101 to 87-1130 — archived copy of the official display: https://web.archive.org/web/2026/https://nebraskalegislature.gov/laws/display_html.php?begin_section=87-1101&end_section=87-1130
- Nebraska LB 1074 (2024) slip law: https://www.leg.ne.gov/FloorDocs/108/PDF/Slip/LB1074.pdf
- Nebraska Attorney General: https://ago.nebraska.gov/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
