# California DROP data-broker deletion operations

**Issue:** Beginning August 1, 2026, a covered California data broker must retrieve and process requests through the Delete Request and Opt-out Platform (DROP) at least every 45 days. A one-time delete job is insufficient because associated personal information, including inferences, can exist across active systems, service providers, contractors, archives, and later acquisition feeds.

**Date:** 2026-08-18
**Author:** ORCHORDS
**Status:** documented

## Status correction

Corrected on 2026-12-25 against the Data Broker Registration statute (Civ. Code §§ 1798.99.80–1798.99.89) as effective 1 January 2026 and 1 January 2027, the Data Broker Registration and Accessible Deletion Mechanism regulations (Cal. Code Regs. tit. 11, §§ 7600–7614) as effective 1 January 2026 and 1 January 2027, AB 883 (Stats. 2026 ch. 507), CalPrivacy's DROP instructions, the 2027 registration and access fee schedule, and the CPPA's November 2026 proposed Data Broker Updates and DROP Audits regulations.

Earlier revisions described only the 45-day regime, linked a dead 2025 announcement and a portal placeholder, and omitted the 30-day timeline effective 1 January 2027, the unverifiable-request opt-out rule, ongoing deletion and no-new-sale/share rules, the narrow statutory exceptions, service-provider and contractor directions, the triennial independent audit, the five-business-day agency production and six-year retention, and the elected-official/judge provisions. Corrected positions:

- **Data-broker definition and registration**: a "data broker" is a business that knowingly collects and sells to third parties the personal information of a consumer with whom the business does not have a direct relationship (§ 1798.99.80(c)), subject to the statutory exclusions, including FCRA, GLBA, Insurance Code and § 1798.146 data. A data broker must register annually on or before 31 January following a year in which it met the definition. The 2026 registration fee is $6,000, plus a third-party electronic payment fee not exceeding 2.99%; the fee is non-proratable and nonrefundable. The 2027 fee is $9,500. A registered broker must also compile and disclose its § 1798.99.85 request metrics by 1 July.
- **DROP timeline**: beginning 1 August 2026, a data broker must access DROP at least once every 45 days and process each deletion request and delete related personal information within 45 days of receiving the request. AB 883 amends § 1798.99.86, effective 1 January 2027, replacing those 45-day periods with 30 days for access, request processing, unverifiable-request opt-out processing and recurring deletion.
- **Unverifiable requests and multiple matches**: if a data broker denies a deletion request because it cannot verify the request, it must within the same window (45 days currently; 30 days from 1 January 2027) process the request as an opt-out of sale or sharing under § 1798.120, limited by §§ 1798.105, 1798.145 and 1798.146. Under the current regulations, if the identifiers match multiple consumers, the broker processes the request as an opt-out rather than deleting all matched records. Do not close an unverifiable or multi-match request without an opt-out outcome.
- **Provider directions**: the broker must direct all associated service providers and contractors to delete all personal information in their possession related to matched consumers, or to process an unverifiable/multiple-match request as an opt-out, within the same period. The broker may share only the minimum personal information necessary to facilitate deletion and must keep a record of every provider and contractor with whom it shared that information for at least six years; the DROP audit reviews those directions.
- **Exceptions are narrow**: under § 1798.99.86(c)(2), a broker need not delete personal information that (A) it is reasonably necessary to retain to fulfill a purpose in Civil Code § 1798.105(d), or (B) is exempt under § 1798.145 or § 1798.146. The current regulations also relieve a data broker of deleting personal information it collected directly from the consumer as a first party (§ 7613(b)(1)(A)) and allow deletion in archived or backup systems to be delayed until the system is restored to active use or accessed for a sale, disclosure or other commercial purpose (§ 7613(b)(1)(C)(i)). Information retained under an exception may be used only for that purpose and may not be used or disclosed for any other purpose, including marketing. A blanket operational exception is not permitted.
- **Ongoing deletion and suppression**: after deleting a consumer's data, the broker must continue deleting all personal information of that consumer at least once every 45 days (30 days from 1 January 2027) unless the consumer requests otherwise or an exception applies, and must not sell or share new personal information of that consumer unless the consumer requests otherwise or §§ 1798.145 or 1798.146 permit it. Under the current regulations, a no-match deletion list is retained for the sole purpose of comparing newly collected records before new personal information is sold or shared; "delete" includes permanently erasing from existing systems, including archived and backup systems, deidentifying, or aggregating consumer information as provided in the regulations, subject to the § 7613(b)(1)(C)(i) delay for an archive or backup until restored or accessed. At each access session after the first, report the status code for every request from the previous session: "Record deleted", "Record opted out of sale", "Record exempted" or "Record not found" (§ 7614(b)(2)).
- **Triennial independent audit**: beginning 1 January 2028 and every three years thereafter, a data broker must undergo an audit by an independent third party to determine compliance with § 1798.99.86. The broker must submit the audit report and related materials to the CPPA within five business days of a written request and retain them for at least six years (§ 1798.99.86(e)). The November 2026 proposed DROP audit regulations are not final on 25 December 2026.
- **Consumer-facing rules**: DROP permits a consumer to submit a single verifiable deletion request free of charge, selectively exclude specific data brokers, and alter a previous request after at least 45 days. The platform uses privacy-protecting secure submission methods; consumers can use the CPPA-operated internet service. Confirm current DROP instructions for language access, accessibility, authorized-agent routing and status messages.
- **Elected officials and judges (AB 883 § 1798.99.86.5)**: added by Stats. 2026 ch. 507, effective 1 January 2027 and operative 1 July 2027. The CPPA must create informational material; the Secretary of State, local filing officers, Judicial Council and State Bar of California must notify state and local elected officials and judges that they may use DROP; a data broker receiving such a request processes it under § 1798.99.86. The Attorney General, a county counsel or a city attorney may bring a civil action on behalf of a judge or elected official for declaratory relief, injunctive relief, reasonable attorney's fees and actual damages, plus punitive damages for a willful violation.
- **Enforcement and fees**: a data broker that fails to register is liable for an administrative fine of $200 per day plus the unpaid fees; a registered broker that fails to comply with § 1798.99.86 is liable for an administrative fine of $200 per deletion request per day plus reasonable agency expenses. The CPPA may charge a DROP access fee not exceeding the reasonable cost of providing access. CCPA administrative and civil penalties are $2,663 per violation and $7,988 for an intentional violation or a violation involving a consumer known to be under 16 for 2025–2026, rising to $2,849 and $8,547 from 1 January 2027. An administrative action alleging a violation of the data-broker title may not be commenced more than five years after the violation occurred.
- **Code and links**: replaced the stub with polling, request, deletion-task, provider-direction and audit tables plus matching, suppression and verification logic; removed the dead announcement and portal placeholders; added current statute, regulations, AB 883, fee schedule, DROP guidance and CPPA enforcement advisory sources.

## Symptom / Use-case

A registered California data broker has a DROP account and a one-time deletion script. A consumer submits a DROP deletion request that matches records across a production profile store, an inference model, an audience export, an archive, a backup, and two downstream providers. Another request matches multiple people sharing a common identifier, and a third cannot be verified. The operations team must poll inside the legal window, decide deletion versus opt-out versus suppression-only or exempted correctly, direct providers, handle exceptions narrowly, keep compliance evidence separate from the deleted data, and prepare for the first independent DROP audit due by 1 January 2028. The scheduler still uses 45 days after 1 January 2027 and has no reconciliation for requests stuck in progress.

## Context

Key 2026–2027 requirements:

- **Who**: a business that knowingly collects and sells to third parties the personal information of consumers with whom it has no direct relationship, subject to the Data Broker Registration title's exclusions and registration duty.
- **DROP**: the Delete Request and Opt-out Platform established under § 1798.99.86; access means retrieving a consumer deletion list, not merely signing in.
- **Current windows (2026)**: access at least once every 45 days; process requests and delete within 45 days of receipt; direct providers within the same period; recur deletion at least every 45 days; unverifiable requests processed as opt-out within 45 days.
- **2027 windows**: AB 883 shortens access, processing, unverifiable opt-out processing and recurring deletion to 30 days from 1 January 2027. The consumer-side ability to alter a prior request remains at least 45 days after the last request.
- **Audit**: from 1 January 2028, independent third-party audit every three years; report produced within five business days of a written CPPA request; six-year retention.
- **Fees**: 2026 registration fee $6,000 plus electronic payment fee up to 2.99%; 2027 fee $9,500; access fee capped at reasonable cost.
- **Proposed rules**: the CPPA's November 2026 Data Broker Updates and DROP Audits rulemaking proposal is not final on 25 December 2026; do not treat proposed audit or amendment mechanics as effective.

This is engineering and operations guidance, not legal advice. Confirm current statutory text, regulations, DROP account instructions and exceptions with California counsel and CalPrivacy before relying on them.

---

## 1. Scope, Timeline and D1 Schema

```typescript
// src/california/drop.ts
export interface DataBrokerFacts {
  knowinglyCollectsPersonalInformation: boolean;
  sellsToThirdParties: boolean;
  hasDirectRelationshipWithConsumer: boolean;
  excludedByFcraGlbaInsuranceOr1798146: boolean;
}

export function isCaliforniaDataBroker(facts: DataBrokerFacts): boolean {
  return (
    facts.knowinglyCollectsPersonalInformation &&
    facts.sellsToThirdParties &&
    !facts.hasDirectRelationshipWithConsumer &&
    !facts.excludedByFcraGlbaInsuranceOr1798146
  );
}

export function dropWindowDays(triggerDate: string): 45 | 30 {
  return triggerDate < '2027-01-01' ? 45 : 30;
}

export function addDays(date: string, days: number): string {
  const value = new Date(`${date}T00:00:00Z`);
  value.setUTCDate(value.getUTCDate() + days);
  return value.toISOString().slice(0, 10);
}

export function nextAccessDue(lastAccessDate: string): string {
  return addDays(lastAccessDate, dropWindowDays(lastAccessDate));
}

export function processDue(receivedDate: string): string {
  return addDays(receivedDate, dropWindowDays(receivedDate));
}

export type MatchDecision =
  | 'matched'
  | 'no_match'
  | 'multiple_match'
  | 'unverifiable';

export type RequestOutcome = 'deletion' | 'opt_out' | 'suppression_only' | 'exempt';

export function requiredOutcome(
  decision: MatchDecision,
  allMatchedDataExempt: boolean,
): RequestOutcome {
  if (decision === 'multiple_match' || decision === 'unverifiable') {
    return 'opt_out';
  }
  if (decision === 'no_match') {
    return 'suppression_only';
  }
  return allMatchedDataExempt ? 'exempt' : 'deletion';
}

export interface ExceptionDecision {
  basis: '1798_105_d' | '1798_145' | '1798_146';
  purpose: string;
  approvedBy: string;
  approvedOn: string;
}

export function validateException(
  decision: ExceptionDecision | null,
): string[] {
  if (!decision) return [];
  const defects: string[] = [];
  if (!decision.purpose.trim()) defects.push('purpose');
  if (!decision.approvedBy.trim()) defects.push('approvedBy');
  if (!/^\d{4}-\d{2}-\d{2}$/.test(decision.approvedOn)) defects.push('approvedOn');
  return defects;
}
```

```sql
CREATE TABLE IF NOT EXISTS ca_drop_poll (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  access_started_at TEXT NOT NULL,
  access_completed_at TEXT,
  window_days INTEGER NOT NULL CHECK (window_days IN (45, 30)),
  next_access_due_on TEXT NOT NULL,
  batch_count INTEGER NOT NULL DEFAULT 0,
  status TEXT NOT NULL CHECK (status IN ('completed', 'failed', 'partial'))
);

CREATE TABLE IF NOT EXISTS ca_drop_request (
  id TEXT PRIMARY KEY,
  drop_request_ref TEXT NOT NULL UNIQUE,
  retrieved_at TEXT NOT NULL,
  received_on TEXT NOT NULL,
  window_days INTEGER NOT NULL CHECK (window_days IN (45, 30)),
  process_due_on TEXT NOT NULL,
  match_decision TEXT NOT NULL CHECK (
    match_decision IN ('matched', 'no_match', 'multiple_match', 'unverifiable')
  ),
  outcome TEXT NOT NULL CHECK (
    outcome IN ('deletion', 'opt_out', 'suppression_only', 'exempt')
  ),
  exception_basis TEXT NOT NULL DEFAULT 'none' CHECK (
    exception_basis IN ('none', '1798_105_d', '1798_145', '1798_146')
  ),
  exception_purpose TEXT,
  exception_approved_by TEXT,
  completed_at TEXT,
  status TEXT NOT NULL CHECK (
    status IN ('open', 'in_progress', 'completed', 'blocked')
  )
);

CREATE TABLE IF NOT EXISTS ca_drop_deletion_task (
  id TEXT PRIMARY KEY,
  request_id TEXT NOT NULL,
  system_name TEXT NOT NULL,
  data_category TEXT NOT NULL,
  includes_inference INTEGER NOT NULL CHECK (includes_inference IN (0, 1)),
  task_type TEXT NOT NULL CHECK (task_type IN ('delete', 'opt_out', 'suppress')),
  provider_ref TEXT,
  directed_at TEXT,
  acknowledged_at TEXT,
  verified_at TEXT,
  status TEXT NOT NULL CHECK (
    status IN ('pending', 'sent', 'acknowledged', 'verified', 'failed')
  ),
  FOREIGN KEY (request_id) REFERENCES ca_drop_request(id)
);

CREATE TABLE IF NOT EXISTS ca_drop_provider_direction (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  request_id TEXT NOT NULL,
  provider_name TEXT NOT NULL,
  direction_type TEXT NOT NULL CHECK (direction_type IN ('delete', 'opt_out')),
  minimum_info_shared TEXT NOT NULL,
  directed_at TEXT NOT NULL,
  acknowledged_at TEXT,
  forwarded_to_other_providers INTEGER CHECK (
    forwarded_to_other_providers IN (0, 1)
  ),
  record_retained_until TEXT NOT NULL,
  FOREIGN KEY (request_id) REFERENCES ca_drop_request(id)
);

CREATE TABLE IF NOT EXISTS ca_drop_audit (
  id TEXT PRIMARY KEY,
  audit_year INTEGER NOT NULL CHECK (audit_year >= 2028),
  auditor_name TEXT NOT NULL,
  independent INTEGER NOT NULL CHECK (independent IN (0, 1)),
  audit_period_start TEXT NOT NULL,
  audit_period_end TEXT NOT NULL,
  report_completed_on TEXT NOT NULL,
  requested_by_agency_on TEXT,
  produced_on TEXT,
  retain_until TEXT NOT NULL
);
```

## 2. Polling, Matching, Deletion and Suppression

Poll DROP automatically on a schedule comfortably inside the applicable window, with an alert before the boundary in case a download fails. A poll counts as access only when it retrieves the consumer deletion list; signing in to the DROP account without retrieval is not access. Record the poll start and completion, the batch and each request ID, and reconcile every retrieved request to a terminal state. If automated retrieval fails, use the DROP account's manual path and record the reason and agency notification as instructed.

Match requests only with the identifiers authorized by DROP and bounded matching logic. A single unambiguous match proceeds to deletion unless a specific exception applies. Multiple matches, or an unverifiable request that the broker denies, become a sale/share opt-out, not a deletion of every matched person's records. No-match requests become suppression records: retain the minimum consumer deletion list needed to compare newly collected records before new personal information is sold or shared. Do not expose whether a person exists in a dataset through consumer-facing status or timing.

For a deleted consumer, discover and delete associated personal information, including inferences and derived data, across active systems, audiences, exports, caches, archives and backups, and direct all service providers and contractors to delete their possession of related data. Under the current regulations, "delete" may be accomplished by permanently and completely erasing from existing systems including archived or backup systems, deidentifying, or aggregating consumer information as allowed. Do not stop at deleting a source field while retaining an inference derived from it.

Exceptions must cite § 1798.105(d) or §§ 1798.145 or 1798.146, have a documented purpose and approval, and remain limited to that purpose; retained data may not be used or disclosed for any other purpose, including marketing. Record provider directions with the minimum information shared, direction time, acknowledgment, and six-year retention. After deletion, keep running recurring deletion and suppression inside the window, and block new sale or sharing of that consumer's personal information unless the consumer requests it or §§ 1798.145 or 1798.146 permit it.

## 3. DROP Audit and Evidence

Beginning 1 January 2028 and every three years thereafter, engage an independent third party to audit compliance with § 1798.99.86. The audit scope includes service providers and contractors to the extent they process personal information on the broker's behalf, matching and suppression logic, recurring deletion, provider directions, DROP status reporting and exceptions. Keep the audit report, related materials and provider-direction records for at least six years. On a written CPPA request, produce the report and related materials within five business days. The CPPA's November 2026 proposed DROP audit rules are not final; do not assume proposed report templates or deadlines beyond the statute.

## 4. Consumer Requests, Officials, Fees and Penalties

DROP allows a single verifiable consumer request to ask every data broker to delete related personal information and to selectively exclude specific brokers. A consumer may alter a previous request after at least 45 days; the request is free; the mechanism offers secure privacy-protecting submission methods and a CPPA-operated internet service, and must not disclose extra personal information to accessing brokers. From 1 July 2027, § 1798.99.86.5 requires CalPrivacy informational material and notifications by the Secretary of State, local filing officers, Judicial Council and State Bar of California to elected officials and judges; the Attorney General, a county counsel or a city attorney may bring a civil action on behalf of a judge or elected official for declaratory relief, injunctive relief, reasonable attorney's fees and actual damages, with punitive damages for a willful violation.

The 2026 registration fee is $6,000 plus a third-party electronic payment fee not exceeding 2.99%; the fee is non-proratable and nonrefundable. The 2027 registration fee is $9,500. The CPPA may charge a DROP access fee not exceeding the reasonable cost of providing access. Enforcement includes $200 per day for failure to register plus unpaid fees, $200 per deletion request per day for failure to delete as required, and reasonable agency expenses. CCPA administrative and civil penalties are $2,663 per violation and $7,988 for an intentional violation or a violation involving a consumer known to be under 16 for 2025–2026, rising to $2,849 and $8,547 from 1 January 2027. Administrative actions under the data-broker title are subject to a five-year limitations period.

## Anti-patterns

- **One-time deletion job**: the law requires recurring deletion at least every 45 days (30 days from 1 January 2027) and ongoing suppression; a one-off cleanup is insufficient.
- **Leaving the poll or processing interval at 45 days after 1 January 2027**: both the access and processing periods change to 30 days under AB 883, including recurring deletion and unverifiable-request opt-out processing.
- **Closing an unverifiable or multiple-match request without an opt-out**: § 1798.99.86(c)(1)(B) and the current regulations require an opt-out outcome within the window.
- **Deleting only source fields while keeping inferences**: "personal information" includes inferences; associated derived data must be included unless a specific exception applies.
- **Ignoring service providers and contractors**: the broker must direct all associated providers to delete or opt-out and keep records for six years.
- **Blanket legal-exception bypass**: only § 1798.105(d) purposes and §§ 1798.145 or 1798.146 support non-deletion, and retained data cannot be used for marketing or any other purpose.
- **Deleting the compliance evidence with the consumer data**: keep the minimum request and completion record separate, including provider directions and audit materials.
- **Waiting until the audit year to start collecting evidence**: the first independent audit covers compliance beginning 1 January 2028 and will test 2026–2027 polling, matching, deletion and provider directions.

## Gotchas

- The 45-day value in the preserved Issue line describes the 2026 rule; from 1 January 2027 AB 883 changes access, processing, unverifiable opt-out processing and recurring deletion to 30 days.
- The consumer right to alter a prior DROP request remains at least 45 days under § 1798.99.86(a)(4); do not shorten that consumer-side period when you shorten broker processing to 30 days.
- "Access the DROP" means retrieving a consumer deletion list, not simply signing in.
- A no-match request still creates an obligation: retain the minimum deletion list for suppression and compare new records before selling or sharing new personal information.
- A multiple-match request is not a safe reason to delete every candidate; the current regulation routes it to opt-out only. An unverifiable request that the broker denies is also processed as an opt-out within the window.
- The current regulation's deletion definition includes archived and backup systems, deidentification and aggregation, but § 7613(b)(1)(C)(i) permits delaying deletion in an archived or backup system until that system is restored to an active system or accessed for a sale, disclosure or other commercial purpose; do not treat that delay as permission to keep selling from the archive.
- § 7613(b)(1)(A) also excludes personal information the data broker collected directly from the consumer as a first party (§ 7001); when all data for a matched consumer is exempt, report "Record exempted" rather than "Record deleted" or "Record opted out of sale" (§ 7614(b)(2)).
- Keep the record of providers and contractors with whom the minimum DROP information was shared for at least six years (§ 7613(e)); the triennial audit specifically checks provider directions.
- The audit report production deadline is five **business days** from a written CPPA request, not five calendar days; retain report and related materials six years.
- The registration fee is non-proratable and nonrefundable; a business registering mid-year does not receive a reduced fee. The electronic payment fee is capped at 2.99%.
- The 2027 fee is $9,500; the 2026 fee is $6,000. Do not use the old $5,000 or $7,500 figures.
- AB 883 is effective 1 January 2027, but the elected-official/judge notice and civil-action section § 1798.99.86.5 is operative 1 July 2027. A data broker still processes such requests under § 1798.99.86.
- The CPPA's November 2026 Data Broker Updates and DROP Audits rulemaking proposal is not final; proposed changes to the 45/30-day mechanics, DROP audit scope and account failure notices are not effective on 25 December 2026.
- Administrative actions under the data-broker title have a five-year limitations period; preserve evidence long enough to cover the audit and limitations tail.

## Verification

```sql
-- Polls whose next due date does not equal the applicable window after access
SELECT id, access_completed_at, window_days, next_access_due_on
FROM ca_drop_poll
WHERE access_completed_at IS NOT NULL
  AND next_access_due_on <> date(access_completed_at, '+' || window_days || ' days');

-- Polls not completed inside the window or overdue
SELECT id, access_started_at, access_completed_at, status
FROM ca_drop_poll
WHERE access_completed_at IS NULL
   OR julianday(access_completed_at) - julianday(access_started_at) > window_days
   OR (status = 'completed' AND next_access_due_on < date('now'));

-- Requests whose process due date does not match the window or is overdue
SELECT id, received_on, window_days, process_due_on, status
FROM ca_drop_request
WHERE process_due_on <> date(received_on, '+' || window_days || ' days')
   OR (status <> 'completed' AND process_due_on < date('now'));

-- Unverifiable or multiple-match requests that were not given an opt-out outcome
SELECT id, match_decision, outcome, status
FROM ca_drop_request
WHERE match_decision IN ('multiple_match', 'unverifiable')
  AND outcome <> 'opt_out';

-- No-match requests not routed to suppression
SELECT id, match_decision, outcome
FROM ca_drop_request
WHERE match_decision = 'no_match' AND outcome <> 'suppression_only';

-- Exception records missing purpose or approval
SELECT id, exception_basis, exception_approved_by
FROM ca_drop_request
WHERE exception_basis <> 'none'
  AND (exception_purpose IS NULL OR exception_approved_by IS NULL);

-- Deletion outcomes with no inference task recorded
SELECT r.id, r.received_on
FROM ca_drop_request r
WHERE r.outcome = 'deletion'
  AND NOT EXISTS (
    SELECT 1 FROM ca_drop_deletion_task t
    WHERE t.request_id = r.id AND t.includes_inference = 1
  );

-- Deletion or opt-out tasks still pending or failed while the request is completed
SELECT t.id, t.request_id, t.status, t.task_type
FROM ca_drop_deletion_task t
JOIN ca_drop_request r ON r.id = t.request_id
WHERE r.status = 'completed' AND t.status <> 'verified';

-- Provider directions missing acknowledgment or six-year retention
SELECT id, request_id, provider_name, directed_at, record_retained_until
FROM ca_drop_provider_direction
WHERE acknowledged_at IS NULL
   OR record_retained_until < date(directed_at, '+6 years');

-- Audits before 2028, not independent or retained too short
SELECT id, audit_year, auditor_name, report_completed_on, retain_until
FROM ca_drop_audit
WHERE audit_year < 2028
   OR independent = 0
   OR retain_until < date(report_completed_on, '+6 years');

-- Audit reports produced more than five business days after a written agency request
-- (counts Monday-Friday; CPPA holidays are not modelled)
WITH RECURSIVE business_days(requested_on, produced_on, counted_on, n) AS (
  SELECT requested_by_agency_on, produced_on, date(requested_by_agency_on, '+1 day'), 0
  FROM ca_drop_audit
  WHERE requested_by_agency_on IS NOT NULL AND produced_on IS NOT NULL
  UNION ALL
  SELECT requested_on, produced_on, date(counted_on, '+1 day'),
         n + CASE WHEN strftime('%w', counted_on) BETWEEN '1' AND '5' THEN 1 ELSE 0 END
  FROM business_days
  WHERE counted_on <= produced_on AND n <= 5
)
SELECT requested_on, produced_on, MAX(n) AS business_days
FROM business_days
WHERE counted_on = date(produced_on, '+1 day')
GROUP BY requested_on, produced_on
HAVING MAX(n) > 5;

-- Audit gaps in the three-year cycle
SELECT id, audit_year,
       LAG(audit_year) OVER (ORDER BY audit_year) AS prior_audit_year
FROM ca_drop_audit;

-- Requests completed without any provider direction where providers were involved
SELECT r.id, r.received_on
FROM ca_drop_request r
JOIN ca_drop_deletion_task t ON t.request_id = r.id
LEFT JOIN ca_drop_provider_direction d
  ON d.request_id = r.id AND d.provider_name = t.provider_ref
WHERE t.provider_ref IS NOT NULL
  AND r.status = 'completed'
  AND d.id IS NULL;
```

```bash
# Check DROP request queue and audit status
npx wrangler d1 execute DB --command \
  "SELECT match_decision, outcome, status, COUNT(*) AS requests FROM ca_drop_request GROUP BY 1, 2, 3"
npx wrangler d1 execute DB --command \
  "SELECT audit_year, auditor_name, report_completed_on, retain_until FROM ca_drop_audit ORDER BY audit_year"
```

## Related

- [CCPA Data Broker Registration](ccpa-data-broker-registration.md)
- [CCPA/CPRA Consumer Rights Operations](ccpa-cpra-consumer-rights-operations.md)
- [CCPA Opt-Out](ccpa-opt-out.md)
- [CCPA Privacy Policy Requirements](ccpa-privacy-policy-requirements.md)
- [California CPPA Cybersecurity-Audit Evidence Boundary](california-cppa-cybersecurity-audit-evidence-boundary.md)
- [California Opt-Out Preference Signal Processing Evidence](california-opt-out-preference-signal-processing-evidence.md)
- [US State Privacy Laws 2026 Multi-State Compliance](us-state-privacy-laws-2026-multi-state-compliance.md)
- [GDPR Article 17 Erasure](gdpr-article-17-erasure.md)

## Sources

- Data Broker Registry / Delete Act statute effective 1 January 2026: https://cppa.ca.gov/regulations/pdf/data_broker_reg_delete_act_statute_eff_20260101.pdf
- Data Broker Registry / Delete Act statute effective 1 January 2027: https://privacy.ca.gov/wp-content/uploads/sites/357/2026/12/data_broker_reg_delete_act_statute_eff_20270101.pdf
- Data Broker Regulations effective 1 January 2026: https://cppa.ca.gov/regulations/pdf/data_broker_drop_reg.pdf
- Data Broker Regulations effective 1 January 2027: https://cppa.ca.gov/regulations/pdf/data_broker_drop_reg_eff_20270101.pdf
- CalPrivacy 2027 Data Broker Registration and Access Fee schedule: https://privacy.ca.gov/wp-content/uploads/sites/357/2026/11/2027_db_reg_acc_fee_frt.pdf
- CalPrivacy DROP for data brokers: https://privacy.ca.gov/drop-for-data-brokers/
- CalPrivacy processing DROP requests: https://privacy.ca.gov/drop-for-data-brokers/processing-drop-requests/
- CalPrivacy Delete Act obligations quick guide: https://privacy.ca.gov/businesses/quick-guides/delete-act-obligations/
- CPPA information for data brokers: https://cppa.ca.gov/data_brokers/
- CPPA Enforcement Advisory No. 2026-01, accuracy of data broker registration information: https://privacy.ca.gov/wp-content/uploads/sites/357/2026/09/Enforcement-Advisory-No.-2026-01-Accuracy-of-Data-Broker-Registration-Information.pdf
- CPPA proposed Data Broker Updates and DROP Audits regulations: https://cppa.ca.gov/regulations/pdf/data_broker_updates_and_drop_audits_topr.pdf
- CalPrivacy "New Year, New Privacy Protections" blog: https://privacy.ca.gov/2026/12/new-year-new-protections-blog/
- CalPrivacy "What's new in the new year" 2027 summary: https://privacy.ca.gov/wp-content/uploads/sites/357/2026/12/Whats-new-in-the-new-year_2027.pdf
- AB 883 bill information: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB883
- AB 883 bill text: https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB883
- California Legislative Information, Civil Code Title 1.81.48: https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?article=&chapter=&division=3.&lawCode=CIV&part=4.&title=1.81.48
- California Consumer Privacy Act statute effective 1 January 2027: https://cppa.ca.gov/regulations/pdf/20270101_ccpa_statute.pdf
- CalPrivacy 2027 increases for CCPA fines and penalties: https://privacy.ca.gov/2026/12/california-privacy-protection-agency-announces-2027-increases-for-ccpa-fines-and-penalties/
