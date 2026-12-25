# ccpa-cpra-consumer-rights-operations

**Issue:** A business subject to the CCPA (as amended by the CPRA) must operate a working pipeline for the full bundle of consumer rights — know/access, delete, correct, opt-out of sale or sharing, and limit use of sensitive personal information — with statutory clocks attached: confirm receipt within 10 business days, substantively respond within 45 days, extendable once by 45 more with notice. Most CCPA material covers the opt-out signal handling (covered separately in this knowledge base) or the privacy-policy text; this runbook covers the operational core that actually fails audits and enforcement: request intake channels, proportionate identity verification, cross-system deletion orchestration with its exception list, authorized agents, appeals, and the recordkeeping duties — plus the CPPA's 2025 finalized regulations on ADMT, risk assessments, and cybersecurity audits that phase in from 2027.

**Date:** 2026-08-15
**Repo:** example-org/example-repo
**Author:** ORCHORDS
**Status:** published

## Status correction

Corrected on 2026-12-25 against the California Consumer Privacy Act (Civ. Code §§ 1798.100–1798.199.100) as effective 1 January 2026, the CCPA regulations (Cal. Code Regs. tit. 11, §§ 7000–7304) as effective 29 October 2026, the 2025 substantive regulations effective 1 January 2026, and CalPrivacy's monetary-threshold and penalty tables (including the increases effective 1 January 2027).

Earlier revisions said requests could be filed through any monitored channel including social media; described a universal two-data-point matching rule; required authorized agents to be registered with the Secretary of State; asserted a general appeal right for denials; limited third-party deletion notices to recipients from the trailing 90 days; described backup deletion as a restore exclusion list; gave an incomplete sensitive-personal-information list; said risk assessments begin in 2027; described cybersecurity audits only as 2028–2030 governance documentation; dated ADMT compliance at January 2027 without noting the 1 January 2026 regulation effective date; cited $2,500 and $10,000 penalties; said each non-compliant request counts separately; and omitted dual CPPA/Attorney General enforcement, the CPI-adjusted amounts, and the 2027 intake and deletion amendments. Corrected positions:

- **Scope and thresholds (§ 1798.140(d)(1))**: a for-profit entity that does business in California, collects personal information or determines the purposes and means of processing, and meets one test: (A) annual gross revenue above $26,625,000 for 2025–2026 ($28,488,750 from 1 January 2027); (B) buys, sells or shares personal information of 100,000 or more consumers or households annually; or (C) derives 50% or more of annual revenue from selling or sharing personal information.
- **Intake methods (§ 1798.130(a)(1); § 7020)**: generally two or more designated methods, including at least a toll-free telephone number, plus an internet website method if the business maintains a website. A business that operates exclusively online with a direct relationship is currently required to provide an email address; SB 923 (Stats. 2026 ch. 482), effective 1 January 2027, also requires an online method such as a web form or online portal. A request sent outside a designated method or deficient for a non-verification reason must either be treated as valid or answered with directions to cure; only business-monitored channels do not automatically qualify. Both non-designated handling rules come from § 7020(f).
- **Response clock (§ 7021)**: confirm receipt no later than 10 business days after receiving a delete, correct, know or access-ADMT request and describe the general verification process and expected response time; substantively respond no later than 45 calendar days after receipt, starting on the receipt day regardless of verification time; one extension of up to 45 additional calendar days (maximum 90) is allowed with notice and an explanation of the reason. If identity cannot be verified within 45 days, the business may deny.
- **Verification (§§ 7060–7062)**: password-protected accounts may use existing authentication and must re-authenticate before deleting, correcting or disclosing; non-account requests to know categories require a reasonable degree of certainty, which may include matching at least two reliable data points; requests to know specific pieces or access ADMT require a reasonably high degree of certainty, which may include matching at least three pieces plus a signed declaration under penalty of perjury that must be retained; deletion and correction require reasonable or reasonably high certainty depending on sensitivity and risk of harm. The business must establish, document and comply with a reasonable method; verification information may be used only for verification and may not be retained longer than necessary (§ 1798.130(a)(7)).
- **Authorized agents (§ 7001(d); § 7063)**: a natural person or business entity authorized by the consumer; the current definition no longer requires Secretary of State registration. The business may require signed permission and may require the consumer to verify identity directly or confirm the permission, but may not require the consumer to resubmit the request individually; no power of attorney may be required (a Probate Code §§ 4121–4130 power of attorney triggers an exception). The agent owes reasonable security and may use the information only to fulfil requests, verification or fraud prevention.
- **Appeals withdrawn**: there is no general CCPA appeal right for denials of requests to know, delete or correct. An appeal to a qualifying human reviewer exists only for automated decisionmaking technology (ADMT) significant decisions where the business relies on the § 7221(b)(1) human-appeal exception; timelines follow § 7021.
- **Deletion (§ 7022)**: delete from existing systems except archived or backup systems, deidentify, or aggregate; notify service providers and contractors to delete, or delete directly where enabled; notify **all** third parties to whom the business sold or shared the information, not only recipients from the trailing 90 days, unless notification is impossible or involves disproportionate effort, in which case the consumer receives a detailed factual explanation. Archived or backup systems may delay compliance until restored to an active system or next accessed or used for sale, disclosure or a commercial purpose (§ 7022(d)). A denial requires a detailed written explanation, deletion of non-exempt information, instructions to providers not to use retained information except for an exception, and, if the business sells or shares, asking whether the consumer wants to opt out and providing the § 7013 notice content or link.
- **Correction (§ 7023)**: apply the totality of the circumstances and deny only if the contested information is more likely than not accurate; if the business is not the source and has no accuracy documentation, the consumer's assertion may suffice. Correct existing systems and ensure the data remains corrected, instruct service providers and contractors to correct and keep it corrected, delay archived/backup updates under § 7023(c), disclose the source if the business is not the source or notify the source, and allow the consumer to confirm the corrected specific pieces on request.
- **Sensitive personal information and limiting (§ 1798.140(ae); § 7001(bbb); § 7027)**: SPI includes government identifiers (Social Security, driver's licence, state identification card, passport); account log-in, financial account, debit or credit card number together with required security or access code, password or credentials allowing account access; precise geolocation; racial or ethnic origin, citizenship or immigration status, religious or philosophical beliefs, union membership; contents of mail, email and text messages unless the business is the intended recipient; genetic data; neural data; biometric information for unique identification; health information; sex life or sexual orientation; and, under § 7001(bbb), personal information of consumers the business has actual knowledge are under 16 (wilful disregard is deemed actual knowledge). Publicly available information is excluded. The right is to limit use and disclosure to the purposes necessary to provide goods or services plus the narrow § 7027(m) purposes; it is not a general opt-in, and SPI collected or processed without inferring characteristics is not subject to a limit request. Under-16 sale or sharing is separately opt-in under § 1798.120(c): affirmative authorization by a consumer aged 13–16 or a parent or guardian for a consumer under 13.
- **Recordkeeping and metrics (§§ 7101–7102)**: keep request and response records for at least 24 months with date, nature and manner of request, response date and nature, and denial basis; do not use them for other purposes or share them except to comply with a legal obligation. A business that knows or should know it buys, receives, sells, shares or makes available personal information of 10,000,000 or more consumers in a calendar year must compile prior-year request metrics and median or mean response days and disclose them by July 1 in its privacy policy or a linked website page.
- **Risk assessments, ADMT and cybersecurity audits (Articles 9–11, effective 1 January 2026)**: risk assessments are triggered by six processing activities before initiation (§ 7150(b)), with pre-2026 continuing processing assessed by 31 December 2027, reviews at least every three years, updates within 45 calendar days of a material change, retention for the longer of ongoing processing or five years after completion, and first submission of 2026–2027 assessment information by 1 April 2028, then annually by April 1; reports are produced within 30 calendar days of a CPPA or Attorney General request. ADMT regulations took effect 1 January 2026; pre-2027 uses must comply by 1 January 2027 and later uses whenever used. Cybersecurity audits apply under § 7120(b), have first report dates of 1 April 2028, 2029 or 2030 by revenue tier, assess the applicable components among the 18 listed in § 7123(c), require an independent objective auditor with no finding relying primarily on management assertions, retain documents at least five years after completion, and require a written executive certification to CPPA by April 1 rather than automatic submission of the report.
- **Penalties and enforcement (§§ 1798.150, 1798.155, 1798.199.90)**: for 2025–2026, administrative fines and Attorney General civil penalties are up to $2,663 per violation or $7,988 for an intentional violation or a violation involving personal information the violator has actual knowledge is of a consumer under 16; from 1 January 2027 the amounts are $2,849 and $8,547. Breach statutory damages are $107–$799 per consumer per incident for 2025–2026 ($114–$855 from 2027), or actual damages if greater. CPPA and the Attorney General both enforce; there is no mandatory 30-day cure, and the only private right of action is the § 1798.150 data breach action with its pre-suit notice and cure opportunity. The earlier "each non-compliant request counts separately" statement is withdrawn as unsupported.
- **Code, schema and links**: rebuilt the TypeScript and D1 schemas for scope tests, deadlines, verification, authorized-agent records, deletion tasks, SPI use, opt-out and ADMT, and audit certifications; converted Related entries to relative Markdown links and replaced stale citations with current official sources.

## Symptom / Use-case

Your business is subject to the CCPA and receives know, delete, correct, opt-out or limit requests from California consumers. The intake page, verification step, deletion fan-out, authorized-agent flow, recordkeeping and regulatory clocks need to reflect the 2026 statute and regulations, including the 29 October 2026 regulation text and the changes effective 1 January 2027. A review finds requests accepted from unmonitored social channels, two-data-point matching used for specific-piece disclosure, a Secretary of State registration check for agents, a trailing-90-day third-party notice job, or an appeal path that the statute does not require.

## Context

Key 2026 rules in force on 25 December 2026:

- **Thresholds**: $26,625,000 gross revenue (2025–2026), 100,000 consumers or households in annual buy/sell/share volume, or 50% of revenue from selling or sharing; 2027 revenue threshold is $28,488,750.
- **Rights**: know categories and specific pieces, delete, correct, opt out of sale/sharing, limit use and disclosure of SPI, non-retaliation, and access/opt-out/limited appeal for ADMT.
- **Clock**: 10 business days to confirm receipt; 45 calendar days to respond, extendable once by 45 days (90-day maximum) with notice and reason; the clock runs from receipt even while verification is pending.
- **Deletion**: existing systems, service providers, contractors and all third parties to whom the information was sold or shared; archived/backup delay only until restoration or next use; written denial with non-exempt data deleted and opt-out ask if the business sells or shares.
- **Minors**: sale or sharing forbidden without affirmative authorization for consumers under 16; parent or guardian for under 13.
- **New in 2027**: expanded deletion to information collected "from or about" the consumer, retained record plus minimum data to keep it deleted, and an online request method for exclusively online businesses with a direct relationship (SB 923).

---

## 1. Scope, Intake Methods and Deadlines

```typescript
// src/california/ccpa-scope.ts
export interface CcpaScopeInput {
  forProfit: boolean;
  doesBusinessInCalifornia: boolean;
  collectsPersonalInformationOrDeterminesPurposesAndMeans: boolean;
  annualGrossRevenueUsd: number;
  annualConsumersOrHouseholdsWhosePiBoughtSoldShared: number;
  annualRevenueShareFromSellingOrSharing: number;
}

export interface IntakeChannels {
  operatesExclusivelyOnline: boolean;
  hasDirectRelationship: boolean;
  maintainsWebsite: boolean;
  hasTollFreeNumber: boolean;
  hasEmail: boolean;
  hasWebForm: boolean;
  hasMailForm: boolean;
  hasInPersonForm: boolean;
  fromJanuary2027: boolean;
}

export const CCPA_REVENUE_THRESHOLD_2026 = 26_625_000;
export const CCPA_REVENUE_THRESHOLD_2027 = 28_488_750;
export const CCPA_CONSUMER_VOLUME_THRESHOLD = 100_000;
export const CCPA_REVENUE_SHARE_THRESHOLD = 0.5;

export function ccpaRevenueThreshold(year: number): number {
  return year >= 2027 ? CCPA_REVENUE_THRESHOLD_2027 : CCPA_REVENUE_THRESHOLD_2026;
}

export function isCcpaBusiness(input: CcpaScopeInput, year: number): boolean {
  if (!input.forProfit || !input.doesBusinessInCalifornia) return false;
  if (!input.collectsPersonalInformationOrDeterminesPurposesAndMeans) return false;
  return (
    input.annualGrossRevenueUsd > ccpaRevenueThreshold(year) ||
    input.annualConsumersOrHouseholdsWhosePiBoughtSoldShared >=
      CCPA_CONSUMER_VOLUME_THRESHOLD ||
    input.annualRevenueShareFromSellingOrSharing >= CCPA_REVENUE_SHARE_THRESHOLD
  );
}

export function intakeGaps(input: IntakeChannels): string[] {
  const gaps: string[] = [];
  if (input.operatesExclusivelyOnline && input.hasDirectRelationship) {
    if (!input.hasEmail) gaps.push('email address is required');
    if (input.fromJanuary2027 && !input.hasWebForm) {
      gaps.push('online method such as a web form or online portal is required from 1 January 2027');
    }
    if (input.maintainsWebsite && !input.hasWebForm) {
      gaps.push('website must be available as a submission method');
    }
    return gaps;
  }
  const methods = [
    input.hasTollFreeNumber,
    input.hasEmail,
    input.hasWebForm,
    input.hasMailForm,
    input.hasInPersonForm,
  ].filter(Boolean).length;
  if (methods < 2) gaps.push('two or more designated methods are required');
  if (!input.hasTollFreeNumber) gaps.push('a toll-free telephone number is required');
  if (input.maintainsWebsite && !input.hasWebForm) {
    gaps.push('website must be available as a submission method');
  }
  return gaps;
}

export function addCalendarDays(date: string, days: number): string {
  const value = new Date(`${date}T00:00:00Z`);
  value.setUTCDate(value.getUTCDate() + days);
  return value.toISOString().slice(0, 10);
}

export function addBusinessDays(
  date: string,
  days: number,
  holidays: ReadonlySet<string> = new Set<string>(),
): string {
  let remaining = days;
  let current = date;
  while (remaining > 0) {
    current = addCalendarDays(current, 1);
    const weekday = new Date(`${current}T00:00:00Z`).getUTCDay();
    const isWeekend = weekday === 0 || weekday === 6;
    if (!isWeekend && !holidays.has(current)) remaining -= 1;
  }
  return current;
}

export function ccpaDeadlines(
  receivedAt: string,
  holidays: ReadonlySet<string> = new Set<string>(),
  extended = false,
): { confirmDueAt: string; responseDueAt: string } {
  return {
    confirmDueAt: addBusinessDays(receivedAt, 10, holidays),
    responseDueAt: addCalendarDays(receivedAt, extended ? 90 : 45),
  };
}
```

```sql
CREATE TABLE IF NOT EXISTS ca_ccpa_scope (
  determination_year INTEGER PRIMARY KEY,
  for_profit INTEGER NOT NULL CHECK (for_profit IN (0, 1)),
  does_business_in_california INTEGER NOT NULL CHECK (does_business_in_california IN (0, 1)),
  revenue_usd INTEGER NOT NULL CHECK (revenue_usd >= 0),
  consumer_volume INTEGER NOT NULL CHECK (consumer_volume >= 0),
  revenue_share REAL NOT NULL CHECK (revenue_share >= 0 AND revenue_share <= 1),
  is_business INTEGER NOT NULL CHECK (is_business IN (0, 1)),
  determined_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS ca_ccpa_request (
  id TEXT PRIMARY KEY,
  consumer_ref TEXT NOT NULL,
  request_type TEXT NOT NULL CHECK (
    request_type IN (
      'know_categories', 'know_specific', 'delete', 'correct',
      'opt_out_sale_share', 'limit_spi', 'access_admt',
      'opt_out_admt', 'appeal_admt'
    )
  ),
  received_at TEXT NOT NULL,
  channel TEXT NOT NULL,
  confirm_due_at TEXT NOT NULL,
  response_due_at TEXT NOT NULL,
  extended INTEGER NOT NULL DEFAULT 0 CHECK (extended IN (0, 1)),
  extended_due_at TEXT,
  responded_at TEXT,
  outcome TEXT CHECK (
    outcome IS NULL OR outcome IN ('granted', 'denied', 'partially_granted')
  ),
  denial_basis TEXT,
  denial_explanation TEXT
);

CREATE TABLE IF NOT EXISTS ca_ccpa_verification (
  request_id TEXT PRIMARY KEY REFERENCES ca_ccpa_request(id),
  method TEXT NOT NULL,
  certainty TEXT NOT NULL CHECK (
    certainty IN ('account_authentication', 'reasonable', 'reasonably_high')
  ),
  matched_points INTEGER NOT NULL DEFAULT 0 CHECK (matched_points >= 0),
  declaration_retained INTEGER NOT NULL DEFAULT 0 CHECK (declaration_retained IN (0, 1)),
  verified_at TEXT
);

CREATE TABLE IF NOT EXISTS ca_ccpa_agent_authorization (
  request_id TEXT PRIMARY KEY REFERENCES ca_ccpa_request(id),
  agent_kind TEXT NOT NULL CHECK (agent_kind IN ('natural_person', 'business_entity')),
  signed_permission_retained INTEGER NOT NULL CHECK (signed_permission_retained IN (0, 1)),
  consumer_direct_confirmation INTEGER NOT NULL CHECK (consumer_direct_confirmation IN (0, 1)),
  power_of_attorney INTEGER NOT NULL DEFAULT 0 CHECK (power_of_attorney IN (0, 1)),
  resubmission_required INTEGER NOT NULL DEFAULT 0 CHECK (resubmission_required = 0)
);

CREATE TABLE IF NOT EXISTS ca_ccpa_deletion_task (
  id TEXT PRIMARY KEY,
  request_id TEXT NOT NULL REFERENCES ca_ccpa_request(id),
  target_system TEXT NOT NULL,
  recipient_kind TEXT NOT NULL CHECK (
    recipient_kind IN ('business_system', 'service_provider', 'contractor', 'third_party')
  ),
  recipient_ref TEXT,
  action TEXT NOT NULL CHECK (
    action IN ('erase', 'deidentify', 'aggregate', 'notify_delete')
  ),
  status TEXT NOT NULL CHECK (
    status IN (
      'open', 'notified', 'completed', 'backup_deferred',
      'disproportionate_explained'
    )
  ),
  exception_code TEXT,
  exception_explanation TEXT,
  completed_at TEXT,
  delay_trigger TEXT CHECK (
    delay_trigger IS NULL OR delay_trigger IN (
      'restored_to_active', 'next_accessed',
      'next_used_for_sale_disclosure_commercial'
    )
  )
);

CREATE TABLE IF NOT EXISTS ca_ccpa_spi_use (
  id TEXT PRIMARY KEY,
  category TEXT NOT NULL,
  purpose TEXT NOT NULL,
  permitted_under_7027m INTEGER NOT NULL CHECK (permitted_under_7027m IN (0, 1)),
  infers_characteristics INTEGER NOT NULL CHECK (infers_characteristics IN (0, 1)),
  limit_right_required INTEGER NOT NULL CHECK (limit_right_required IN (0, 1))
);

CREATE TABLE IF NOT EXISTS ca_ccpa_opt_out (
  id TEXT PRIMARY KEY,
  profile_ref TEXT NOT NULL,
  source TEXT NOT NULL CHECK (
    source IN ('gpc', 'form', 'account_setting', 'other_oops')
  ),
  received_at TEXT NOT NULL,
  comply_due_at TEXT NOT NULL,
  ceased_at TEXT,
  status TEXT NOT NULL CHECK (status IN ('pending', 'honored', 'fraud_denied')),
  fraud_explanation TEXT,
  opt_in_at TEXT
);

CREATE TABLE IF NOT EXISTS ca_ccpa_risk_assessment (
  id TEXT PRIMARY KEY,
  activity_key TEXT NOT NULL,
  trigger_code TEXT NOT NULL,
  started_before_2026 INTEGER NOT NULL CHECK (started_before_2026 IN (0, 1)),
  initiated_at TEXT,
  assessed_at TEXT,
  next_review_due_at TEXT,
  material_change_at TEXT,
  update_due_at TEXT,
  retained_until TEXT,
  submitted_at TEXT
);

CREATE TABLE IF NOT EXISTS ca_ccpa_admt_use (
  id TEXT PRIMARY KEY,
  decision_domain TEXT NOT NULL CHECK (
    decision_domain IN (
      'financial_lending', 'housing', 'education', 'employment', 'healthcare'
    )
  ),
  pre_use_notice_at TEXT,
  opt_out_available INTEGER NOT NULL CHECK (opt_out_available IN (0, 1)),
  exception_code TEXT,
  appeal_available INTEGER NOT NULL CHECK (appeal_available IN (0, 1)),
  access_request_path INTEGER NOT NULL CHECK (access_request_path IN (0, 1))
);

CREATE TABLE IF NOT EXISTS ca_ccpa_audit_certification (
  id TEXT PRIMARY KEY,
  audit_period_start TEXT NOT NULL,
  audit_period_end TEXT NOT NULL,
  report_completed_at TEXT,
  certifying_executive TEXT NOT NULL,
  certification_due_at TEXT NOT NULL,
  submitted_at TEXT,
  cppa_reference TEXT
);
```

The intake validator models the § 1798.130(a)(1) and § 7020 split. Do not treat a request sent through an unmonitored social account as satisfying a designated-method rule; under § 7020(f), a request sent through a non-designated method or otherwise deficient must either be treated as valid or answered with information on how to submit it. SB 923 changes the exclusively online rule on 1 January 2027 by adding the online method requirement.

## 2. Verification and Authorized Agents

```typescript
// src/california/ccpa-verification.ts
export type CcpaRequestType =
  | 'know_categories'
  | 'know_specific'
  | 'delete'
  | 'correct'
  | 'opt_out_sale_share'
  | 'limit_spi'
  | 'access_admt'
  | 'opt_out_admt'
  | 'appeal_admt';

export type VerificationCertainty =
  | 'account_authentication'
  | 'reasonable'
  | 'reasonably_high';

export function minimumCertainty(
  requestType: CcpaRequestType,
  deletionOrCorrectionIsSensitive = false,
): VerificationCertainty | null {
  if (requestType === 'know_categories') return 'reasonable';
  if (requestType === 'know_specific' || requestType === 'access_admt') {
    return 'reasonably_high';
  }
  if (requestType === 'delete' || requestType === 'correct') {
    return deletionOrCorrectionIsSensitive ? 'reasonably_high' : 'reasonable';
  }
  return null; // opt-out and limit do not require a verifiable request (§§ 7026(d), 7027(e))
}

export interface VerificationEvidence {
  accountAuthenticationUsed: boolean;
  reauthenticated: boolean;
  matchedPoints: number;
  declarationUnderPenaltyOfPerjuryRetained: boolean;
}

export function verificationSufficient(
  required: VerificationCertainty,
  evidence: VerificationEvidence,
): boolean {
  if (required === 'account_authentication') {
    return evidence.accountAuthenticationUsed && evidence.reauthenticated;
  }
  if (required === 'reasonable') return evidence.matchedPoints >= 2;
  return (
    evidence.matchedPoints >= 3 &&
    evidence.declarationUnderPenaltyOfPerjuryRetained
  );
}

export interface AgentSubmission {
  agentKind: 'natural_person' | 'business_entity';
  signedPermissionProvided: boolean;
  consumerDirectlyConfirmedOrVerified: boolean;
  powerOfAttorneyProbateCode: boolean;
}

export function authorizedAgentPathAllowed(input: AgentSubmission): {
  allowed: boolean;
  reason?: string;
} {
  if (input.powerOfAttorneyProbateCode) return { allowed: true };
  if (!input.signedPermissionProvided) {
    return { allowed: false, reason: 'signed permission not provided' };
  }
  if (!input.consumerDirectlyConfirmedOrVerified) {
    return { allowed: false, reason: 'consumer identity or permission not confirmed' };
  }
  return { allowed: true };
}
```

Use the password-protected-account route under § 7061 when available: existing authentication plus re-authentication before delete, correct or disclosure. For non-accountholders, § 7062 sets the certainty standards and gives two data points for categories and three plus a perjury declaration for specific pieces or ADMT access as examples, not rigid universal requirements. Never require Secretary of State registration from an agent, and never require the consumer to resubmit the request in their own name.

## 3. Deletion and Correction Orchestration

```typescript
// src/california/ccpa-deletion.ts
export type DeletionRecipientKind =
  | 'business_system'
  | 'service_provider'
  | 'contractor'
  | 'third_party';

export interface DeletionTarget {
  system: string;
  recipientKind: DeletionRecipientKind;
  recipientRef: string | null;
  isArchivedOrBackup: boolean;
}

export interface DeletionPlanItem extends DeletionTarget {
  action: 'erase' | 'deidentify' | 'aggregate' | 'notify_delete';
  backupDeferred: boolean;
}

export function buildDeletionPlan(
  targets: DeletionTarget[],
  options: { thirdPartyNotificationImpossibleOrDisproportionate?: boolean } = {},
): DeletionPlanItem[] {
  return targets.map((target) => {
    if (target.isArchivedOrBackup) {
      return { ...target, action: 'erase', backupDeferred: true };
    }
    if (target.recipientKind === 'service_provider' || target.recipientKind === 'contractor') {
      return { ...target, action: 'notify_delete', backupDeferred: false };
    }
    if (target.recipientKind === 'third_party') {
      return {
        ...target,
        action: options.thirdPartyNotificationImpossibleOrDisproportionate
          ? 'deidentify'
          : 'notify_delete',
        backupDeferred: false,
      };
    }
    return { ...target, action: 'erase', backupDeferred: false };
  });
}

export const ALLOWED_BACKUP_DELAY_TRIGGERS = [
  'restored_to_active',
  'next_accessed',
  'next_used_for_sale_disclosure_commercial',
] as const;

export interface CorrectionRecord {
  contestedField: string;
  businessIsSource: boolean;
  hasAccuracyDocumentation: boolean;
  moreLikelyThanNotAccurate: boolean;
  consumerProvidedDocumentation: boolean;
}

export function correctionOutcome(record: CorrectionRecord): {
  decision: 'grant' | 'deny';
  mustDiscloseSource: boolean;
  mustInstructProviders: boolean;
  canDelayBackupUntilRestoreOrUse: boolean;
} {
  if (record.hasAccuracyDocumentation && record.moreLikelyThanNotAccurate) {
    return {
      decision: 'deny',
      mustDiscloseSource: !record.businessIsSource,
      mustInstructProviders: false,
      canDelayBackupUntilRestoreOrUse: false,
    };
  }
  if (!record.businessIsSource && !record.hasAccuracyDocumentation) {
    return {
      decision: 'grant',
      mustDiscloseSource: true,
      mustInstructProviders: true,
      canDelayBackupUntilRestoreOrUse: true,
    };
  }
  if (record.consumerProvidedDocumentation || !record.moreLikelyThanNotAccurate) {
    return {
      decision: 'grant',
      mustDiscloseSource: !record.businessIsSource,
      mustInstructProviders: true,
      canDelayBackupUntilRestoreOrUse: true,
    };
  }
  return {
    decision: 'deny',
    mustDiscloseSource: false,
    mustInstructProviders: false,
    canDelayBackupUntilRestoreOrUse: false,
  };
}

export function backupDelayPermitted(trigger: string): boolean {
  return (ALLOWED_BACKUP_DELAY_TRIGGERS as readonly string[]).includes(trigger);
}
```

Deletion propagation is not limited to the trailing 90 days: § 7022(b)(3) requires notifying all third parties to whom the business sold or shared the consumer's information, unless impossible or disproportionate effort, and any such claim must include enough facts for the consumer to understand why. Backup systems are not "excluded" from deletion; § 7022(d) allows only a delay until the backup is restored to active use or next accessed or used for sale, disclosure or a commercial purpose. A denial under § 7022(f) must include a detailed explanation, delete non-exempt information, block provider use except for the exception, and include the opt-out ask and § 7013 notice when the business sells or shares.

## 4. Opt-Out, Sensitive Personal Information and Minors

```typescript
// src/california/ccpa-opt-out-policy.ts
export type SpiCategory =
  | 'government_identifier'
  | 'account_credentials'
  | 'precise_geolocation'
  | 'protected_characteristics'
  | 'communications_contents'
  | 'genetic'
  | 'neural'
  | 'biometric_unique_id'
  | 'health'
  | 'sex_life_or_orientation'
  | 'under_16_actual_knowledge';

export interface SpiUse {
  category: SpiCategory;
  purpose:
    | 'provide_requested_goods_or_services'
    | 'security_incident'
    | 'fraud_or_illegal_actions'
    | 'physical_safety'
    | 'short_term_transient'
    | 'business_services'
    | 'quality_or_safety'
    | 'no_inference'
    | 'other';
  infersCharacteristics: boolean;
}

export function limitRightRequired(use: SpiUse): boolean {
  if (!use.infersCharacteristics && use.purpose === 'no_inference') return false;
  return use.purpose === 'other';
}

export interface MinorSaleContext {
  age: number | null;
  affirmativeAuthorization: boolean;
  parentOrGuardianAuthorization: boolean;
  actualKnowledge: boolean;
  wilfulDisregard: boolean;
}

export function minorSaleOrShareAllowed(input: MinorSaleContext): boolean {
  const actualKnowledge = input.actualKnowledge || input.wilfulDisregard;
  if (!actualKnowledge) return true;
  if (input.age === null) return false;
  if (input.age >= 16) return true;
  if (input.age >= 13) return input.affirmativeAuthorization;
  return input.parentOrGuardianAuthorization;
}
```

The SPI table records the purpose and inference decision so a limit link can be generated only when § 7014 or § 7027 requires it. Under § 7014(g), no Notice of Right to Limit or "Limit the Use of My Sensitive Personal Information" link is required where the business only uses and discloses SPI for § 7027(m) purposes and says so in its privacy policy, or only collects or processes SPI without inferring characteristics and says so. Under-16 sale or sharing is an opt-in rule (§ 1798.120(c)) with actual knowledge or wilful disregard; it is not a general SPI opt-in.

## 5. Recordkeeping, Metrics and Regimes

```typescript
// src/california/ccpa-regimes.ts
export const REQUEST_RECORD_RETENTION_MONTHS = 24;
export const METRICS_REPORTING_THRESHOLD = 10_000_000;
export const RISK_ASSESSMENT_REVIEW_YEARS = 3;
export const RISK_ASSESSMENT_MATERIAL_CHANGE_DAYS = 45;
export const RISK_ASSESSMENT_FIRST_SUBMISSION = '2028-04-01';
export const ADMT_PRE_2027_COMPLIANCE_DATE = '2027-01-01';

export const CYBERSECURITY_AUDIT_COMPONENTS = [
  'authentication',
  'encryption_at_rest_and_in_transit',
  'account_management_and_access_controls',
  'inventory_and_management_of_pi_and_information_system',
  'secure_configuration_of_hardware_and_software',
  'vulnerability_scans_penetration_testing_and_disclosure',
  'audit_log_management',
  'network_monitoring_and_defenses',
  'antivirus_and_antimalware',
  'segmentation',
  'ports_services_and_protocols_control',
  'cybersecurity_awareness',
  'cybersecurity_education_and_training',
  'secure_development_and_coding',
  'service_provider_contractor_and_third_party_oversight',
  'retention_and_disposal',
  'incident_response_management',
  'business_continuity_and_disaster_recovery',
] as const;

export function metricsReportingRequired(annualConsumerPiVolume: number): boolean {
  return annualConsumerPiVolume >= METRICS_REPORTING_THRESHOLD;
}

export function cybersecurityAuditApplicable(input: {
  meetsRevenueShareThreshold: boolean;
  meetsRevenueThreshold: boolean;
  annualConsumersOrHouseholdsProcessed: number;
  annualSensitivePiConsumersProcessed: number;
}): boolean {
  if (input.meetsRevenueShareThreshold) return true;
  if (!input.meetsRevenueThreshold) return false;
  return (
    input.annualConsumersOrHouseholdsProcessed >= 250_000 ||
    input.annualSensitivePiConsumersProcessed >= 50_000
  );
}

export function firstCybersecurityAuditReportDate(input: {
  grossRevenue2026Usd: number;
  grossRevenue2027Usd: number | null;
  grossRevenue2028Usd: number | null;
}): string {
  if (input.grossRevenue2026Usd > 100_000_000) return '2028-04-01';
  if (
    input.grossRevenue2027Usd !== null &&
    input.grossRevenue2027Usd >= 50_000_000 &&
    input.grossRevenue2027Usd <= 100_000_000
  ) {
    return '2029-04-01';
  }
  return '2030-04-01';
}
```

**Risk assessments (Article 10).** Six activities trigger a risk assessment under § 7150(b): selling or sharing personal information; processing SPI (with a narrow employee/contractor compensation, employment-authorization, benefits, accommodation and wage-reporting exception); using ADMT for a significant decision; automated processing to infer or extrapolate listed attributes from systematic observation of educational applicants, job applicants, students, employees or independent contractors; automated processing to infer those attributes based on presence in a sensitive location (excluding sole delivery or transportation there); and processing personal information the business intends to use to train ADMT for a significant decision or facial-recognition, emotion-recognition or identity-verification/profiling technology. Conduct before initiating; for processing begun before 1 January 2026 and continuing, complete by 31 December 2027; review at least every three years and update within 45 calendar days of a material change; retain originals and updates for the longer of ongoing processing or five years after completion; submit 2026–2027 information by 1 April 2028 and later by April 1 of the following year; produce reports within 30 calendar days of a request from CPPA or the Attorney General.

**ADMT (Article 11).** Article 11 applies to a business using ADMT to make a significant decision (provision or denial of financial or lending services, housing, education enrollment or opportunities, employment or independent contracting opportunities or compensation, or healthcare services; advertising is excluded). Compliance was required by 1 January 2027 for pre-2027 uses and applies whenever used on or after that date. Covered businesses provide the § 7220 pre-use notice, the opt-out except where § 7221(b) applies (qualifying human appeal or narrow admission/hiring and work-allocation/compensation exceptions), access under § 7222, and cease use within 15 business days of an opt-out request. Wait at least 12 months before asking an opted-out consumer to consent to the same ADMT.

**Cybersecurity audits (Article 9).** Applicability follows § 7120(b): 50%-revenue-from-sale/share threshold, or the revenue threshold plus 250,000 consumers or households processed or 50,000 consumers' SPI processed in the preceding calendar year. First report deadlines are 1 April 2028 (2026 revenue above $100 million as of 1 January 2027, audit period 1 January 2027–1 January 2028), 1 April 2029 (2027 revenue between $50 million and $100 million as of 1 January 2028, audit period 2028) and 1 April 2030 (2028 revenue below $50 million, audit period 2029); after April 2030 the annual cycle follows § 7121(b). The audit must cover the § 7123(c) components applicable to the information system, use a qualified objective independent auditor (internal permitted with direct reporting to an executive without cybersecurity-program responsibility), base findings primarily on specific evidence rather than management assertions, and retain documents at least five years after completion. The § 7124 certification goes to CPPA through its website by April 1; the audit report itself is retained, not automatically submitted.

## Anti-patterns

- **Treating every incoming message as a designated request channel** — § 7020(f) requires treating a non-designated request as valid or directing the consumer to a designated method; social media is not automatically a designated method.
- **Using two matched data points for specific-piece disclosure** — § 7062(c) sets a reasonably high degree of certainty and may require three pieces plus a signed perjury declaration.
- **Demanding Secretary of State registration from authorized agents** — the current § 7001(d) definition covers any authorized natural person or business entity; § 7063 governs proof and confirmation.
- **Publishing a general appeal form for know, delete or correct denials** — no such appeal right exists; only the ADMT human-appeal route qualifies under § 7221(b)(1).
- **Deleting third-party notices after 90 days** — § 7022(b)(3) reaches all third parties to whom the business sold or shared the information; "disproportionate effort" requires a detailed factual explanation.
- **Relying on an exclusion list only at restore time** — § 7022(d) permits delay only until the backup is restored to active use or next accessed or used for sale, disclosure or commercial purpose.
- **Calling SPI an opt-in right** — the right is to limit use and disclosure beyond § 7027(m); under-16 sale/sharing is the opt-in rule.
- **Using pre-2024 penalty figures** — use $2,663/$7,988 for 2025–2026 and $2,849/$8,547 from 1 January 2027.

## Gotchas

- **Verification does not stop the 45-day clock** — § 7021(b) starts the period on the day of receipt regardless of verification time; confirm receipt within 10 business days even if identity is still unverified.
- **One extension, not repeated** — the total maximum is 90 calendar days from receipt with notice and an explanation during the initial 45 days.
- **Records retention is not an opt-out expiry** — the 24-month rule in § 7101 is retention of request records; it does not end a consumer's opt-out or limit choice.
- **Delete denials still require partial action** — non-exempt data must be deleted, providers instructed not to use retained data except for the exception, and a selling or sharing business must ask about opt-out and provide § 7013 notice.
- **Pre-2027 processing assessments are due 31 December 2027** — the risk-assessment regulation took effect 1 January 2026; only the deadline for already-running activities is deferred.
- **Certification is not the audit report** — § 7124 requires an executive certification by April 1; the report and supporting documents are retained for five years.
- **Thresholds change in 2027** — revenue threshold, fines, penalties and breach damages all increase on 1 January 2027; SB 923 also expands deletion and adds an online intake method.
- **`CF-IPCountry` is not a California-residency test** — apply the CCPA based on the business's scope and the consumer's California residency, not a country header.

## Verification

```sql
-- Businesses that meet a threshold in the latest determination
SELECT determination_year, revenue_usd, consumer_volume, revenue_share
FROM ca_ccpa_scope
WHERE is_business = 1
ORDER BY determination_year DESC
LIMIT 5;

-- Requests past their confirmation or response deadline without a response
SELECT id, request_type, received_at, confirm_due_at, response_due_at, extended_due_at
FROM ca_ccpa_request
WHERE responded_at IS NULL
  AND date('now') > COALESCE(extended_due_at, response_due_at)
ORDER BY received_at ASC;

-- Deletion tasks still open or backup-deferred beyond the permitted triggers
SELECT request_id, target_system, recipient_kind, action, status, delay_trigger
FROM ca_ccpa_deletion_task
WHERE status IN ('open', 'notified', 'backup_deferred')
ORDER BY request_id, target_system;

-- SPI uses that require a right-to-limit notice and link
SELECT id, category, purpose, permitted_under_7027m, infers_characteristics
FROM ca_ccpa_spi_use
WHERE limit_right_required = 1;

-- Opt-outs that must be honored but were not completed by the deadline
SELECT id, profile_ref, source, received_at, comply_due_at, status
FROM ca_ccpa_opt_out
WHERE status = 'pending'
  AND date('now') > comply_due_at;

-- Risk assessments due for review or update
SELECT activity_key, trigger_code, assessed_at, next_review_due_at, update_due_at
FROM ca_ccpa_risk_assessment
WHERE (next_review_due_at IS NOT NULL AND date('now') > next_review_due_at)
   OR (update_due_at IS NOT NULL AND date('now') > update_due_at);

-- ADMT uses without a pre-use notice or opt-out path
SELECT id, decision_domain, pre_use_notice_at, opt_out_available, exception_code
FROM ca_ccpa_admt_use
WHERE pre_use_notice_at IS NULL
   OR (opt_out_available = 0 AND exception_code IS NULL);

-- Cybersecurity audit certifications submitted late or missing
SELECT audit_period_start, audit_period_end, certification_due_at, submitted_at
FROM ca_ccpa_audit_certification
WHERE submitted_at IS NULL OR submitted_at > certification_due_at;
```

## Related

- [California CCPA Opt-Out](ccpa-opt-out.md)
- [CCPA Privacy Policy Requirements](ccpa-privacy-policy-requirements.md)
- [CCPA Data Broker Registration](ccpa-data-broker-registration.md)
- [California CPPA Cybersecurity-Audit Evidence Boundary](california-cppa-cybersecurity-audit-evidence-boundary.md)
- [California DROP Data-Broker Deletion Operations](california-drop-data-broker-deletion-operations.md)
- [California Opt-Out Preference Signal Processing Evidence](california-opt-out-preference-signal-processing-evidence.md)
- [US State Privacy Laws 2026 Multi-State Compliance](us-state-privacy-laws-2026-multi-state-compliance.md)
- [GDPR Data Portability Export](gdpr-data-portability-export.md)
- [Workers GDPR Right to Erasure D1](workers-gdpr-right-to-erasure-d1.md)

## Sources

- California Consumer Privacy Act statute effective 1 January 2026: https://cppa.ca.gov/pdf/20260101_ccpa_statute.pdf
- California Consumer Privacy Act statute effective 1 January 2027: https://cppa.ca.gov/regulations/pdf/20270101_ccpa_statute.pdf
- CCPA regulations effective 29 October 2026: https://privacy.ca.gov/wp-content/uploads/sites/357/2026/03/ccpa_regulations_eff_20260101-1.pdf
- 2025 CCPA updates, cyber, risk, ADMT and insurance regulations: https://cppa.ca.gov/regulations/pdf/ccpa_updates_cyber_risk_admt_appr_text.pdf
- CPPA announcement of the approved 2025 regulations: https://cppa.ca.gov/announcements/2025/20250923.html
- CalPrivacy monetary thresholds in the CCPA: https://privacy.ca.gov/laws-and-regulations/monetary-thresholds-in-the-ccpa/
- CalPrivacy 2027 increases for CCPA fines and penalties: https://privacy.ca.gov/2026/12/california-privacy-protection-agency-announces-2027-increases-for-ccpa-fines-and-penalties/
- SB 923 (Stats. 2026 ch. 482): https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260SB923
- CalPrivacy risk-assessment quick guide: https://privacy.ca.gov/businesses/quick-guides/risk-assessments/
- CalPrivacy risk-assessment checklist: https://privacy.ca.gov/wp-content/uploads/sites/357/2026/12/Risk-assessment-checklist.pdf
- CPPA general notices guide: https://cppa.ca.gov/pdf/general_notices.pdf
- CalPrivacy CCPA cyber, risk, ADMT and insurance rulemaking: https://privacy.ca.gov/laws-and-regulations/ccpa-cyber-risk-admt-insurance/
- California Legislative Information, Civil Code Title 1.81.5: https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?article=&chapter=&division=3.&lawCode=CIV&part=4.&title=1.81.5
- CPPA frequently asked questions: https://cppa.ca.gov/faq
