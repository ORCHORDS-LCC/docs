# gdpr-article-17-erasure

**Issue:** Right to erasure (Article 17) — implementation gotchas
**Date:** 2026-08-09
**Status:** documented

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR), in particular Articles 4(5), 7(3), 12(3)–(6), 17 and 19, Recital 26, and EDPB Guidelines 05/2020 on consent.

Earlier revisions quoted Article 17's "without undue delay" without the Article 12(3) one-month deadline and its two-month extension, omitted the six Article 17(1) grounds and the Article 17(2) public-data step, listed only four of the five Article 17(3) exceptions, treated an audit log as a general "legal obligation" that "can be retained" and "must be anonymized", called a 30- or 90-day grace period a free "UX choice", claimed children's data has an immediate-erasure rule, and linked non-existent pages. Corrected positions:

- **Deadline (§ 12(3))**: the controller must act on an erasure request without undue delay and in any event within one month of receipt, extendable by two further months where necessary for the complexity and number of requests. The controller must tell the data subject of the extension within one month of receipt, with the reasons for the delay. A 90-day grace period without a compliant extension notice is not permitted; a 30-day target is inside the rule only if it does not become a fixed refusal to act earlier on a valid ground.
- **Grounds for erasure (§ 17(1)(a)–(f))**: the data are no longer necessary; the data subject withdraws consent on which processing is based under Article 6(1)(a) or 9(2)(a) and there is no other legal ground; the data subject objects under Article 21(1) and there are no overriding legitimate grounds, or objects under Article 21(2); the data were unlawfully processed; erasure is required by a Union or Member State legal obligation; or the data were collected in relation to the offer of information society services referred to in Article 8(1).
- **Public data (§ 17(2))**: where the controller made the data public and is obliged to erase it, it must take reasonable steps, including technical measures and taking account of available technology and cost, to inform other controllers processing the data that the data subject has requested erasure of links to, or copies or replications of, the data.
- **Exceptions (§ 17(3)(a)–(e))**: processing may continue only to the extent necessary for freedom of expression and information; compliance with a legal obligation, performance of a public-interest task or exercise of official authority; public interest in the area of public health under Article 9(2)(h)–(i) and 9(3); archiving, research or statistical purposes under Article 89(1) where erasure would make the objectives impossible or seriously impair them; or the establishment, exercise or defence of legal claims.
- **Legal-obligation retention is not an audit-log blank cheque**: an audit log may be kept only for the specific data and period a Union or Member State law requires; "KYC, AML, financial records" justify retention only where such a law actually requires the controller to keep those records. Retained data may not be used for unrelated purposes, and one "erased" label per row is not erasure of the personal data still present in free text, metadata or lookup keys.
- **Pseudonymized data remain personal data**: Recital 26 treats pseudonymized data as information about an identifiable person; only data rendered anonymous irreversibly falls outside the GDPR. Replacing an identifier with a reversible token is pseudonymization, not erasure.
- **Children**: the GDPR sets no separate "erase immediately" deadline for children's data. Article 17(1)(f) adds a ground for data collected in relation to information society services under Article 8(1), and the same Article 12(3) clock applies.
- **Recipients (§ 19)**: the controller must communicate the erasure to each recipient to whom the data were disclosed unless this proves impossible or involves disproportionate effort, and must tell the data subject about those recipients if asked.
- **Backups and archives**: the erasure duty covers personal data in backups and archives too. Backups may be handled through a documented restore-and-delete process or a bounded backup expiry cycle, but there is no general backup exemption; email and thread exports retained in backups must be addressed.
- **Links and sources**: replaced the missing file references with existing compliance cards and cited the official GDPR text and EDPB guidance.

## Symptom / Use-case

A user in the EU exercises the right to erasure. You delete the active profile row but leave the email address in audit metadata, support tickets, a search index, an R2 archive and nightly backups. Two months later the user complains to a supervisory authority, or asks whether the data is really gone. The team needs an intake rule that identifies the ground, a one-month clock with an explicit extension record, per-system deletion tasks that prove completion, narrow exceptions backed by a legal source, recipient notices, and a repeatable process for backups and derived data.

## Context

Key requirements in force on 26 December 2026:

- **Instrument**: Regulation (EU) 2016/679 (GDPR). The Digital Omnibus Regulation (COM(2025) 837) remains a proposal awaiting a European Parliament committee decision and does not change Article 17.
- **Who**: a controller processing personal data within the scope of the GDPR; data protection rights apply free of charge (§ 12(5)).
- **Clock**: one month to take action on the request, extendable by two further months (§ 12(3)); the controller informs the data subject of the extension within one month of receipt together with the reasons; failure to act must be explained within one month with notice of the right to complain and seek a remedy (§ 12(4)).
- **Identity doubt**: where the controller has reasonable doubts about identity, it may request only the additional information necessary to confirm identity (§ 12(6)); if the controller cannot identify the data subject, Articles 11(2) and 12(2) apply.
- **Grounds and exceptions**: Article 17(1)(a)–(f) grounds, Article 17(2) public-data step and Article 17(3)(a)–(e) exceptions listed in the status correction.
- **Withdrawal**: consent may be withdrawn at any time and withdrawal must be as easy as giving consent (§ 7(3)); withdrawal does not affect the lawfulness of prior processing.
- **Recipients**: Article 19 communication duty; Article 30 and Article 5(2) accountability require records that show the erasure was carried out.
- **Evidence**: document the request, its ground, the date received, the verification outcome, the response and the systems that were cleared; erasure records are themselves personal data and must be handled under the storage-limitation principle.

---

## 1. Request Intake, Grounds and the One-Month Clock

```typescript
// src/gdpr/erasure.ts
export type ErasureGround =
  | 'no_longer_necessary'            // Art. 17(1)(a)
  | 'consent_withdrawn'              // Art. 17(1)(b)
  | 'objection_no_override'          // Art. 17(1)(c)
  | 'unlawful_processing'            // Art. 17(1)(d)
  | 'legal_obligation'               // Art. 17(1)(e)
  | 'child_information_service';     // Art. 17(1)(f)

export type ErasureException =
  | 'freedom_of_expression'          // Art. 17(3)(a)
  | 'legal_obligation_public_task'   // Art. 17(3)(b)
  | 'public_health'                  // Art. 17(3)(c)
  | 'archiving_research_statistics'  // Art. 17(3)(d)
  | 'legal_claims';                  // Art. 17(3)(e)

export interface ErasureRequest {
  id: string;
  receivedAt: string;
  grounds: ErasureGround[];
  extended: boolean;
  extensionNotifiedAt?: string;
  status: 'received' | 'verifying' | 'in_progress' | 'completed' | 'refused';
}

export function responseDeadline(receivedAt: string, extended = false): string {
  const due = new Date(receivedAt);
  due.setUTCMonth(due.getUTCMonth() + (extended ? 3 : 1));
  return due.toISOString();
}

export function extensionNoticeIsTimely(request: ErasureRequest): boolean {
  if (!request.extended) return true;
  if (!request.extensionNotifiedAt) return false;
  return new Date(request.extensionNotifiedAt) <= new Date(responseDeadline(request.receivedAt, false));
}

export function validateException(
  basis: ErasureException,
  legalSource: string,
  necessity: string,
): string[] {
  const defects: string[] = [];
  if (!legalSource.trim()) defects.push('legalSource');
  if (necessity.trim().length < 20) defects.push('necessity');
  return defects;
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_erasure_request (
  id TEXT PRIMARY KEY,
  subject_key TEXT NOT NULL,
  received_at TEXT NOT NULL,
  grounds TEXT NOT NULL,
  extended INTEGER NOT NULL DEFAULT 0 CHECK (extended IN (0, 1)),
  extension_notified_at TEXT,
  response_due_on TEXT NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('received', 'verifying', 'in_progress', 'completed', 'refused')),
  refusal_basis TEXT,
  completed_at TEXT
);

CREATE TABLE IF NOT EXISTS gdpr_erasure_task (
  id TEXT PRIMARY KEY,
  request_id TEXT NOT NULL,
  system_name TEXT NOT NULL,
  action TEXT NOT NULL CHECK (action IN ('delete', 'anonymise', 'pseudonymise', 'retain_exception')),
  includes_backup INTEGER NOT NULL DEFAULT 0 CHECK (includes_backup IN (0, 1)),
  exception_basis TEXT NOT NULL DEFAULT 'none' CHECK (
    exception_basis IN ('none', 'freedom_of_expression', 'legal_obligation_public_task', 'public_health', 'archiving_research_statistics', 'legal_claims')
  ),
  due_on TEXT NOT NULL,
  verified_at TEXT,
  status TEXT NOT NULL CHECK (status IN ('pending', 'sent', 'done', 'verified', 'failed')),
  FOREIGN KEY (request_id) REFERENCES gdpr_erasure_request(id)
);

CREATE TABLE IF NOT EXISTS gdpr_erasure_exception (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  request_id TEXT NOT NULL,
  basis TEXT NOT NULL CHECK (
    basis IN ('freedom_of_expression', 'legal_obligation_public_task', 'public_health', 'archiving_research_statistics', 'legal_claims')
  ),
  data_category TEXT NOT NULL,
  legal_source TEXT NOT NULL,
  necessity_reason TEXT NOT NULL,
  approved_by TEXT NOT NULL,
  review_on TEXT NOT NULL,
  FOREIGN KEY (request_id) REFERENCES gdpr_erasure_request(id)
);

CREATE TABLE IF NOT EXISTS gdpr_erasure_recipient_notice (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  request_id TEXT NOT NULL,
  recipient_name TEXT NOT NULL,
  notified_at TEXT NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('sent', 'acknowledged', 'failed')),
  FOREIGN KEY (request_id) REFERENCES gdpr_erasure_request(id)
);

CREATE TABLE IF NOT EXISTS gdpr_erasure_backup_plan (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  system_name TEXT NOT NULL,
  backup_cycle_days INTEGER NOT NULL CHECK (backup_cycle_days > 0),
  restore_delete_step TEXT NOT NULL,
  verified_on TEXT NOT NULL
);
```

Record the ground at intake: a request that cites no ground still triggers the controller's duty to erase where a ground in Article 17(1) applies. Do not ask for more identity evidence than is necessary to confirm identity (§ 12(6)); where an authorised agent acts, check the authority under the applicable agency rules.

## 2. Deletion Across Systems, Derived Data and Backups

Build a per-request task list that covers the production database, search indexes, caches, analytics and event stores, logs, object storage, data-warehouse tables, exports, model-training sets (where personal data is still present), archives and backups. Each task states whether the action is deletion, irreversible anonymization or an exception-backed retention. Pseudonymizing the primary key while leaving the email address, free-text notes or a join key that re-identifies the person is not erasure.

For backups, agree a written plan per system: for example, (a) restore-and-delete from each backup restored into a non-production environment, or (b) a bounded backup-expiry cycle short enough to show the data is not kept longer than necessary, combined with a restore-time deletion step so that a restored primary record is deleted before serving traffic. Record the cycle length and the restore-delete step in `gdpr_erasure_backup_plan`, and verify the step at least annually. A backup is not a licence to keep the data indefinitely.

A `pseudonymise` task is appropriate only where the residual record is genuinely no longer personal data; if it can be re-identified using information held by the controller, it remains in scope and a `delete` or `anonymise` action is needed.

## 3. Exceptions and Retention Boundaries

Article 17(3) exceptions are exceptions "to the extent that processing is necessary" for the stated purpose. For each exception record: the basis, data category, the Union or Member State legal source (for example the statute or regulation that requires retention), why the specific data and period are necessary, the approver and a review date. Retained data may be used only for the purpose that justified the retention; marketing, analytics or model training cannot continue on data kept for an AML or tax obligation.

Typical finance and tax retention laws, KYC/AML obligations and insurance-law retention may justify keeping limited records; an internal desire to keep audit trails, fraud signals or backups does not. Where a legal obligation requires keeping only a subset of fields, delete the rest and restrict access to the retained subset.

## 4. Recipient Notices, Public Data and Refusals

Where the data were disclosed to third parties, send a recipient notice unless notification is impossible or involves disproportionate effort, and record the notice and acknowledgement. Where the data was made public, document the reasonable steps taken under Article 17(2) — for example asking search engines or other controllers to remove links, copies or replications.

If the controller refuses the request, record the Article 17(3) basis or the inability to identify the data subject, and tell the data subject within one month of receipt of the reasons and of the right to lodge a complaint with a supervisory authority and seek a judicial remedy (§ 12(4)).

## Anti-patterns

- **Hard-deleting only the primary row**: email addresses, names and user IDs remain in logs, audit metadata, search indexes, exports and analytics; treat every store as a task.
- **Calling pseudonymization "erasure"**: reversible tokens and lookup tables keep the data personal.
- **Treating a 90-day grace period as a legal right**: the one-month deadline and the two-month extension require a timely notice with reasons.
- **Using "legal obligation" as a blanket audit-log exception**: cite the specific legal source and keep only the data it requires.
- **Assuming backups are exempt**: document a backup-expiry or restore-delete process and verify it.
- **Replacing deletion with a flag only**: a `deleted_at` flag leaves the personal data processed and is not erasure.
- **Ignoring recipients and public copies**: Article 19 notices and Article 17(2) steps are part of the duty.

## Gotchas

- **The clock starts on receipt**, not when the ground is confirmed. If you cannot act, say so with reasons within one month (§ 12(4)).
- **The on-month extension notice is mandatory**: an extension without notice inside the first month fails § 12(3).
- **Withdrawal alone may not trigger erasure** if another legal ground applies; record the analysis, not just the withdrawal.
- **Objection under Article 21(1) and Article 21(2) differ**: only Article 21(1) depends on overriding legitimate grounds.
- **Erasure records are evidence but also personal data**: keep the minimum, restrict access and set a retention period.
- **Search-engine deindexing is not deletion**: it is evidence for Article 17(2), not a substitute for removing the underlying copy.
- **Children's data has no separate immediate deadline**: Article 17(1)(f) is a ground; Article 12(3) sets the clock.
- **Recipients may re-identify**: hashed identifiers sent to analytics providers are personal data where the recipient can combine them.

## Verification

```sql
-- Requests past the statutory response date and not completed
SELECT id, received_at, response_due_on, status
FROM gdpr_erasure_request
WHERE status <> 'completed'
  AND julianday(response_due_on) < julianday('now');

-- Extensions recorded without a notice inside the first month
SELECT id, received_at, extension_notified_at
FROM gdpr_erasure_request
WHERE extended = 1
  AND (extension_notified_at IS NULL
       OR julianday(extension_notified_at) > julianday(received_at, '+1 month'));

-- Completed requests with tasks not verified
SELECT t.id, t.request_id, t.system_name, t.status
FROM gdpr_erasure_task t
JOIN gdpr_erasure_request r ON r.id = t.request_id
WHERE r.status = 'completed' AND t.status <> 'verified';

-- Exception rows missing a legal source or past their review date
SELECT id, request_id, basis, legal_source, review_on
FROM gdpr_erasure_exception
WHERE legal_source = '' OR julianday(review_on) < julianday('now');

-- Recipient notices not acknowledged
SELECT id, request_id, recipient_name, notified_at
FROM gdpr_erasure_recipient_notice
WHERE status <> 'acknowledged';

-- Systems without a documented backup plan
SELECT DISTINCT t.system_name
FROM gdpr_erasure_task t
WHERE t.includes_backup = 1
  AND NOT EXISTS (
    SELECT 1 FROM gdpr_erasure_backup_plan b WHERE b.system_name = t.system_name
  );
```

```bash
# Inspect open erasure requests and their task status
npx wrangler d1 execute DB --command \
  "SELECT r.id, r.status, r.response_due_on, COUNT(t.id) AS tasks FROM gdpr_erasure_request r LEFT JOIN gdpr_erasure_task t ON t.request_id = r.id GROUP BY r.id ORDER BY r.response_due_on"
```

## Related

- [GDPR Right to Erasure Implementation](gdpr-right-to-erasure-implementation.md)
- [GDPR Right to Erasure D1 R2 Pipeline](gdpr-right-to-erasure-d1-r2-pipeline.md)
- [Workers GDPR Right to Erasure D1](workers-gdpr-right-to-erasure-d1.md)
- [Workers GDPR Data Deletion Pipeline](workers-gdpr-data-deletion-pipeline.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Pseudonymization and Anonymization Workers](gdpr-pseudonymization-anonymization-workers-d1.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)
- [GDPR Article 30 RoPA Automation](gdpr-article-30-ropa-automation.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- EDPB Guidelines 05/2020 on consent under Regulation 2016/679: https://www.edpb.europa.eu/documents/guideline/guidelines-052020-on-consent-under-regulation-2016679_en
- EDPB endorsed WP29 guidelines (including WP248 rev.01 on DPIAs): https://www.edpb.europa.eu/endorsed-wp29-guidelines_en
- EDPB Guidelines 9/2022 on personal data breach notification under GDPR: https://www.edpb.europa.eu/documents/guidelines/guidelines-92022-on-personal-data-breach-notification-under-gdpr_en
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
