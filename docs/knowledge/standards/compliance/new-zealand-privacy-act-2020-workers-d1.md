# New Zealand Privacy Act 2020 — Compliance via Cloudflare Workers and D1

- Date: 2026-08-22
- Author: example.com
- Status: production

## Status correction

Earlier revisions of this card said the Act requires notifiable breach reporting to the Privacy Commissioner "within 72 hours"; described "statutory damages of up to NZD 10,000"; attributed an invented breach matrix ("sensitive data + more than 1 individual, or any data + more than 100 individuals") to s.113; said the Privacy Commissioner may grant an extension to the 20-working-day access period "under section 47"; described section 44 as imposing a flat 20-working-day response without its "as soon as reasonably practicable" limb; described the Act as equivalent to GDPR with a "30-day SAR deadline" comparison; and did not record the Privacy Amendment Act 2025 (2025 No 53) or the current consolidation. Corrected on 2026-12-25 against the Privacy Act 2020 (Public Act 2020 No 31), consolidated to the version as at 8 October 2026, the Privacy Amendment Act 2025 (2025 No 53), and Office of the Privacy Commissioner (OPC) guidance:

- **Notifiable privacy breaches (ss.112–117):** s.112 defines a notifiable privacy breach as one where it is reasonable to believe that the breach has caused serious harm to an affected individual or individuals, or is likely to do so. s.113 sets out the mandatory factors to consider: (a) any action taken by the agency to reduce the risk of harm following the breach; (b) whether the personal information is sensitive in nature; (c) the nature of the harm that may be caused to affected individuals; (d) the person or body that has obtained or may obtain the personal information (if known); (e) whether the personal information is protected by a security measure; and (f) any other relevant matters. There is no numeric threshold, category matrix or affected-count trigger; the "sensitive data + more than 1, or any data + more than 100" matrix is withdrawn. s.114 requires notification to the Commissioner as soon as practicable after becoming aware of a notifiable privacy breach; s.115 requires notification to affected individuals as soon as practicable, or public notice under s.115(2) if individual notice is not reasonably practicable; s.116 provides exceptions and delay; s.117(1) sets the contents of the Commissioner notification and s.117(2) the contents of the individual notification; s.117(5) allows incremental notification, requiring whatever is available to be provided as soon as practicable. The OPC's "within 72 hours" expectation is guidance only ("This timeframe is a guide only"), not a statutory deadline.
- **Damages and fines:** under s.103 the Human Rights Review Tribunal may award damages for (a) pecuniary loss, (b) expenses reasonably incurred, (c) loss of benefit (whether or not it is monetary), and (d) humiliation, loss of dignity and injury to feelings. There is no NZD 10,000 cap on damages; "statutory damages up to NZD 10,000" is withdrawn. The NZD 10,000 figure is the maximum fine for the offence in s.118(1) (failing without reasonable excuse to notify the Commissioner under s.114; s.118(2) says taking steps to address the breach is not a defence, and s.118(3) provides a defence where the agency did not consider the breach notifiable and it was reasonable not to do so) and for failing to comply with an access order under s.104(4).
- **Access requests (IPP 6; ss.43–48):** the agency must transfer an IPP 6 request to another agency within 10 working days (s.43). s.44(1) requires the agency to respond as soon as reasonably practicable and in any case no later than 20 working days after the day the request is received. s.45 sets out the notice when access is given (how the information is available, any charge payable under s.66 and any advance payment required, and the right to complain about the charge); s.46 sets out refusal reasons, complaint rights and grounds; s.47 is the decision to neither confirm nor deny that the agency holds the information (not an extension); s.48 allows the **agency** to extend the period where the request involves a large quantity of information, would unreasonably interfere with the agency's operations, requires consultation, or is complex, with notice to the requestor within 20 working days after the request is received stating the period, reasons, the right to complain to the Commissioner about the extension, and any other necessary information. s.41 requires urgent requests to be considered as a matter of priority. The earlier "Commissioner may grant an extension (section 47)" statement is withdrawn.
- **Correction requests (IPP 7; ss.59–65):** s.59 lets an individual request correction; s.62 requires transfer of the request within 10 working days; s.63(1) requires the agency to decide and notify as soon as reasonably practicable and in any case no later than 20 working days after receiving the request (granting the request or refusing with reasons and the right to complain); s.64 allows the individual to request a statement of correction if the agency refuses; s.65 allows an extension on the same grounds as s.48, with notice within 20 working days specifying the period, reasons and right to complain.
- **Current Act and 2025 amendments:** the version as at 8 October 2026 incorporates the Privacy Amendment Act 2025 (2025 No 53). Part 1, in force 1 May 2026, inserts IPP 3A (collection of personal information other than from the individual concerned) and s.25A (IPP 3A does not apply to personal information collected before 1 May 2026), replaces s.28 and amends s.27 and s.57. Part 2, in force 24 September 2025, made technical amendments including the s.44(1) wording ("If an agency receives an IPP 6 request and section 43 does not apply") and s.63(1). The Statutes Amendment Act 2025 (No 74) replaced IPP 12(1)(e) on 27 November 2025.
- **Extraterritorial application (s.4):** the Act applies to a New Zealand agency, an overseas agency in the course of carrying on business in New Zealand in respect of personal information collected or held by it, and a non-New Zealand-resident individual in respect of personal information collected or held while the individual is present in New Zealand. s.4(2) makes the location of the information irrelevant; s.4(3) allows a person to be treated as carrying on business in New Zealand even without a commercial operation, place of business, monetary payment or intention to profit.
- **Overseas disclosure (IPP 11–12):** IPP 11 restricts disclosure except where an exception applies. IPP 12 adds conditions for disclosing personal information outside New Zealand, depending on which IPP 11 exception is relied on (including consent after express information about the overseas recipient; the recipient carrying on business in New Zealand and being subject to the Act; comparable privacy laws; or a binding scheme). The Commissioner may authorise collection, use, storage or disclosure under s.30, and may issue a transfer prohibition notice under s.193.
- **GDPR comparison removed:** NZ access and correction periods are 20 working days from receipt with an agency extension under s.48/s.65, not GDPR's one-month period under Article 12(3); NZ breach notification is "as soon as practicable" under s.114, not the statutory 72-hour deadline in GDPR Article 33. Do not share pipelines without mapping these differences.

## Problem: Implementing NZ Privacy Act 2020 Obligations for a Global SaaS

New Zealand's Privacy Act 2020 (Public Act 2020 No 31) is in force from 1 December 2020 and is consolidated to the version as at 8 October 2026. It imposes binding Information Privacy Principles (IPPs) in Schedule 1 (including IPP 3A, inserted by the Privacy Amendment Act 2025 and in force from 1 May 2026), notifiable breach reporting to the Privacy Commissioner under ss.112–117, and remedies including Human Rights Review Tribunal damages under s.103 (with no NZD 10,000 cap) and fines for offences such as failure to notify under s.118(1) (up to NZD 10,000). The Act has extraterritorial reach under s.4: an overseas agency carrying on business in New Zealand must comply in respect of personal information it collects or holds, regardless of where the information is held, and s.4(3) does not require a commercial operation, place of business, monetary payment or intention to profit.

For a cloud SaaS operating on Cloudflare, the key engineering obligations are: (1) IPP 1 and IPP 3A — collect only information necessary for a lawful purpose and comply with the rules for collecting from someone other than the individual; (2) IPP 5 — store information securely; (3) IPP 6 — respond to access requests as soon as reasonably practicable and by 20 working days after the day the request is received; (4) IPP 7 — correct inaccurate information; (5) IPP 10 — use information only for the purpose it was collected; (6) IPP 11 and IPP 12 — disclose only if an exception applies and meet the separate conditions for overseas disclosure. The breach reporting obligation requires an assessment of whether the breach has caused or is likely to cause serious harm, considering the s.113 factors — not a numeric threshold or category matrix.

The architecture uses Workers for the access/correction API endpoints and a scheduled breach-assessment Worker, D1 for the personal data register and breach log, and Queues for the privacy-breach notification workflow. New Zealand users must be identifiable in the data store so that access requests are scoped accurately.

## Context

- Runtime: Cloudflare Workers (ES modules)
- Database: D1 (personal data register, breach log, access request tracker)
- Queue: Cloudflare Queues (breach assessment and notification dispatch)
- Regulation: Privacy Act 2020 (NZ), version as at 8 October 2026; IPPs 1–13 including IPP 3A; ss.112–117 (breach reporting); Privacy Amendment Act 2025 (2025 No 53)
- Privacy Commissioner contact and breach notification: privacy.org.nz

## IPP 6 — Access Request API (20 Working Day Rule)

The access request endpoint accepts authenticated requests and returns all personal information held about the individual across the D1 tables registered in `personal_data_inventory`. Section 44(1) requires a response as soon as reasonably practicable and in any case no later than 20 working days after the day the request is received. The Worker calculates the 20-working-day deadline (excluding weekends and New Zealand national public holidays) and records the request for monitoring. Regional anniversary days vary by location and are not included in the national holiday set; account for the agency's region separately if needed.

```ts
// src/handlers/access-request.ts
import { Env } from '../types';

// New Zealand national public holidays 2026 (extend annually). Regional
// anniversary days vary by location and are deliberately excluded here.
const NZ_HOLIDAYS = new Set([
  '2026-01-01','2026-01-02','2026-02-06','2026-04-03',
  '2026-04-06','2026-04-27','2026-06-01','2026-07-10','2026-10-26',
  '2026-12-25','2026-12-28',
]);

// Counts working days after the day of `start`, in UTC, skipping weekends
// and the national public holidays above.
export function addWorkingDays(start: Date, days: number): Date {
  const d = new Date(Date.UTC(start.getUTCFullYear(), start.getUTCMonth(), start.getUTCDate()));
  let count = 0;
  while (count < days) {
    d.setUTCDate(d.getUTCDate() + 1);
    const iso = d.toISOString().slice(0, 10);
    const dow = d.getUTCDay();
    if (dow !== 0 && dow !== 6 && !NZ_HOLIDAYS.has(iso)) count++;
  }
  return d;
}

export async function handleAccessRequest(req: Request, env: Env): Promise<Response> {
  const userId = (req as { userId?: string }).userId as string;
  const now = new Date();
  // s.44(1): no later than 20 working days after the day the request is received.
  const deadline = addWorkingDays(now, 20);

  await env.DB.prepare(
    `INSERT INTO access_requests (user_id, requested_at, deadline, status)
     VALUES (?, ?, ?, 'pending')`
  ).bind(userId, now.toISOString(), deadline.toISOString()).run();

  // Collect data across registered tables.
  const inventory = await env.DB.prepare(
    `SELECT table_name, pii_columns FROM personal_data_inventory WHERE active = 1`
  ).all<{ table_name: string; pii_columns: string }>();

  const data: Record<string, unknown[]> = {};
  for (const table of inventory.results) {
    const cols = JSON.parse(table.pii_columns) as string[];
    const rows = await env.DB.prepare(
      `SELECT ${cols.join(', ')} FROM "${table.table_name}" WHERE user_id = ?`
    ).bind(userId).all();
    data[table.table_name] = rows.results;
  }

  await env.DB.prepare(
    `UPDATE access_requests SET status='completed', completed_at=? WHERE user_id=? AND status='pending'`
  ).bind(new Date().toISOString(), userId).run();

  // This sketch does not implement identity verification, transfer to another
  // agency within 10 working days (s.43), charges (s.45 and s.66), refusal
  // grounds and notice (s.46), neither-confirm-nor-deny (s.47), extensions
  // (s.48) or urgent requests (s.41).
  return Response.json({
    requestedAt: now.toISOString(),
    deadlineAt: deadline.toISOString(),
    data,
    note: 'Provided under IPP 6 (Privacy Act 2020 (NZ), s.44(1)). To request correction of any information, submit an IPP 7 correction request under s.59.',
  });
}
```

## IPP 7 — Correction Request Handler

```ts
// src/handlers/correction-request.ts
import { addWorkingDays } from './access-request';

interface CorrectionPayload {
  table: string;
  field: string;
  currentValue: string;
  correctedValue: string;
  reason: string;
}

export async function handleCorrectionRequest(req: Request, env: Env): Promise<Response> {
  const userId = (req as { userId?: string }).userId as string;
  const body = await req.json<CorrectionPayload>();

  // Validate field is in the PII inventory for this table.
  const inv = await env.DB.prepare(
    `SELECT pii_columns FROM personal_data_inventory WHERE table_name = ? AND active = 1`
  ).bind(body.table).first<{ pii_columns: string }>();
  if (!inv) return new Response('Table not in PII inventory', { status: 400 });

  const allowedCols = JSON.parse(inv.pii_columns) as string[];
  if (!allowedCols.includes(body.field)) {
    return new Response('Field not in PII inventory', { status: 400 });
  }

  const now = new Date().toISOString();
  // s.63(1): decide and notify as soon as reasonably practicable and no later
  // than 20 working days after receiving the request. If correction is refused,
  // the notice must give reasons and the right to complain to the Commissioner;
  // s.64 lets the individual request a statement of correction.
  const noticeDueAt = addWorkingDays(new Date(now), 20).toISOString();

  // Record the request before applying the correction (immutable audit).
  await env.DB.prepare(
    `INSERT INTO correction_log (user_id, table_name, field, old_value, new_value, reason, requested_at, notice_due_at, status)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'pending')`
  ).bind(userId, body.table, body.field, body.currentValue, body.correctedValue, body.reason, now, noticeDueAt).run();

  // Apply correction.
  await env.DB.prepare(
    `UPDATE "${body.table}" SET "${body.field}" = ? WHERE user_id = ?`
  ).bind(body.correctedValue, userId).run();

  await env.DB.prepare(
    `UPDATE correction_log SET status='applied', applied_at=? WHERE user_id=? AND table_name=? AND field=? AND status='pending'`
  ).bind(new Date().toISOString(), userId, body.table, body.field).run();

  return Response.json({ corrected: true, appliedAt: new Date().toISOString(), noticeDueAt });
}
```

## Sections 112–117 — Notifiable Privacy Breach Assessment

A scheduled Worker runs daily to triage security events flagged by other Workers. It does not decide notifiability mechanically: s.112 sets the threshold (a reasonable belief that the breach has caused serious harm, or is likely to), and s.113 lists the mandatory factors to consider — any action taken to reduce the risk of harm; whether the personal information is sensitive in nature; the nature of the harm that may be caused; the person or body that has obtained or may obtain the information (if known); whether the information is protected by a security measure; and any other relevant matters. The Worker flags the event for human assessment and initialises the s.113 factor record; a reviewer completes the factors and records the determination. If the breach is notifiable, s.114 requires notice to the Commissioner as soon as practicable and s.115 requires notice to affected individuals as soon as practicable (or public notice under s.115(2)), with the contents required by s.117 and incremental notification permitted by s.117(5). The OPC's expectation of notification within 72 hours is guidance only.

```ts
// src/scheduled/breach-assessment.ts
interface BreachEvent {
  id: number;
  event_type: string;
  data_categories: string;   // JSON array
  affected_count: number;
  detected_at: string;
  assessment_status: string;
  factors_json?: string | null;
}

// s.113 factors. No numeric threshold or category matrix applies.
export interface Section113Factors {
  action_taken_to_reduce_risk: string | null;
  sensitive_in_nature: boolean | null;
  nature_of_harm: string | null;
  obtainer_known: string | null;
  protected_by_security_measure: boolean | null;
  other_relevant_matters: string | null;
}

export async function assessBreaches(env: Env): Promise<void> {
  const pending = await env.DB.prepare(
    `SELECT * FROM breach_events WHERE assessment_status = 'pending'`
  ).all<BreachEvent>();

  const now = new Date().toISOString();
  for (const evt of pending.results) {
    const categories = JSON.parse(evt.data_categories) as string[];
    // Do not derive a determination from category counts. Flag the event for
    // human review, which must record each s.113 factor before deciding
    // whether the breach is notifiable under s.112.
    const draftFactors: Section113Factors = {
      action_taken_to_reduce_risk: null,
      sensitive_in_nature: null,
      nature_of_harm: null,
      obtainer_known: null,
      protected_by_security_measure: null,
      other_relevant_matters: null,
    };

    await env.DB.prepare(
      `UPDATE breach_events SET assessment_status=?, factors_json=?, assessed_at=? WHERE id=?`
    ).bind('assessment_required', JSON.stringify(draftFactors), now, evt.id).run();

    await env.BREACH_QUEUE.send({
      type: 'NZ_SECTION_113_ASSESSMENT_REQUIRED',
      breachId: evt.id,
      detectedAt: evt.detected_at,
      affectedCount: evt.affected_count,
      dataCategories: categories,
    });
  }
}

// After human review: record the s.113 factors and the s.112 determination.
// If notifiable, notify the Commissioner under s.114 and affected individuals
// under s.115 as soon as practicable (or publicise under s.115(2)); s.117
// sets the notice contents and s.117(5) allows incremental notification.
export async function recordAssessment(
  env: Env,
  breachId: number,
  factors: Section113Factors,
  determination: 'notifiable' | 'not_notifiable',
  assessedBy: string
): Promise<void> {
  await env.DB.prepare(
    `UPDATE breach_events
     SET assessment_status=?, serious_harm=?, factors_json=?, assessed_by=?, assessed_at=?
     WHERE id=?`
  ).bind(
    determination,
    determination === 'notifiable' ? 1 : 0,
    JSON.stringify(factors),
    assessedBy,
    new Date().toISOString(),
    breachId
  ).run();
}
```

## D1 Schema

```sql
-- D1 schema: nz_privacy_act.sql
CREATE TABLE IF NOT EXISTS personal_data_inventory (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  table_name TEXT NOT NULL UNIQUE,
  pii_columns TEXT NOT NULL,  -- JSON array of column names
  purpose TEXT NOT NULL,       -- IPP 1 / IPP 3A: lawful purpose
  retention_days INTEGER,
  active INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS access_requests (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id TEXT NOT NULL,
  requested_at TEXT NOT NULL,
  deadline TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending',
  completed_at TEXT
);

CREATE TABLE IF NOT EXISTS correction_log (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id TEXT NOT NULL,
  table_name TEXT NOT NULL,
  field TEXT NOT NULL,
  old_value TEXT,
  new_value TEXT NOT NULL,
  reason TEXT,
  requested_at TEXT NOT NULL,
  notice_due_at TEXT,
  applied_at TEXT,
  status TEXT NOT NULL DEFAULT 'pending'
);

CREATE TABLE IF NOT EXISTS breach_events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  event_type TEXT NOT NULL,
  data_categories TEXT NOT NULL,  -- JSON array
  affected_count INTEGER NOT NULL DEFAULT 0,
  detected_at TEXT NOT NULL,
  assessment_status TEXT NOT NULL DEFAULT 'pending',
  assessed_at TEXT,
  assessed_by TEXT,
  factors_json TEXT,              -- s.113 factors (JSON)
  serious_harm INTEGER,
  notified_commissioner_at TEXT,
  notified_individuals_at TEXT
);
```

## Anti-patterns

- Assuming NZ Privacy Act 2020 is equivalent to GDPR and sharing the same access or breach pipeline — NZ access and correction responses are due as soon as reasonably practicable and by 20 working days after receipt (s.44(1), s.63(1)) with an agency extension under s.48/s.65, while GDPR's right of access runs to one month under Article 12(3); NZ breach notification is "as soon as practicable" under s.114, while GDPR Article 33 sets a statutory 72-hour deadline.
- Calculating the 20-working-day period in calendar days or ignoring national public holidays — weekends and national public holidays must be excluded, while regional anniversary days vary. A miscalculation breaches s.44(1) for access or s.63(1) for correction.
- Treating a notifiable breach as a GDPR-style 72-hour filing — under s.114 the notification to the Commissioner is as soon as practicable, and s.115 separately requires notice to affected individuals as soon as practicable (or public notice under s.115(2)); s.117 sets the contents and s.117(5) allows incremental notification. The OPC's 72-hour expectation is guidance only.
- Deleting breach event records once the incident is resolved — these are regulatory evidence that should be retained for the duration of any investigation.
- Using a category or affected-count matrix to auto-decide notifiability — s.113 requires the listed factors to be considered; there is no numeric threshold.

## Gotchas

- The access extension is made by the **agency** under s.48 (not by the Commissioner) where the request involves a large quantity of information, would unreasonably interfere with the agency's operations, requires consultation, or is complex. Notice must be given within 20 working days after the request is received and must state the period, the reasons, the right to complain to the Commissioner about the extension, and any other necessary information. s.47 is the decision to neither confirm nor deny that the agency holds the information, not an extension. s.65 mirrors the s.48 extension for correction requests.
- When giving access, the s.45 notice must state how the information is available, any charge payable under s.66 and any advance payment required, and the right to complain about the charge. s.46 sets out refusal reasons, complaint rights and grounds. s.41 requires urgent IPP 6 requests to be considered as a matter of priority.
- IPP 11 restricts disclosure except where an exception applies; IPP 12 imposes additional conditions for disclosing personal information outside New Zealand (for example consent after express information, the recipient carrying on business in New Zealand and subject to the Act, comparable privacy laws, or a binding scheme). The Commissioner may authorise collection, use, storage or disclosure under s.30 and may issue a transfer prohibition notice under s.193. Log the legal basis alongside any third-party disclosure in the audit trail.
- Extraterritorial reach (s.4): the Act applies to a New Zealand agency, an overseas agency in the course of carrying on business in New Zealand in respect of personal information it collected or holds, and a non-New Zealand-resident individual in respect of personal information collected or held while the individual is present in New Zealand. The location of the information is irrelevant (s.4(2)), and a person may be treated as carrying on business in New Zealand without a commercial operation, place of business, monetary payment or intention to profit (s.4(3)).
- Correction (IPP 7): s.59 lets the individual request correction; s.62 requires transfer within 10 working days; s.63(1) requires a decision and notice as soon as reasonably practicable and no later than 20 working days after receipt, with reasons and the right to complain if refused; s.64 allows an associated statement of correction to be requested; s.65 allows an agency extension.
- Damages under s.103 are not capped at NZD 10,000. The Tribunal may award pecuniary loss, expenses reasonably incurred, loss of benefit (whether or not monetary), and damages for humiliation, loss of dignity and injury to feelings. The NZD 10,000 maximum fine is an offence penalty under s.118(1) (failure without reasonable excuse to notify the Commissioner under s.114) and s.104(4) (failure to comply with an access order).
- Current Act version: as at 8 October 2026. The Privacy Amendment Act 2025 (2025 No 53) inserted IPP 3A and s.25A from 1 May 2026 (IPP 3A does not apply to personal information collected before that date), replaced s.28 and amended s.27 and s.57; Part 2 made technical amendments from 24 September 2025, including s.44(1) and s.63(1). The Statutes Amendment Act 2025 (No 74) replaced IPP 12(1)(e) on 27 November 2025.
- The OPC's "within 72 hours" expectation is a guideline only: "Our expectation is that you will do this within 72 hours... This timeframe is a guide only." NotifyUs says ideally within 72 hours, and s.117(5) permits incremental notification.

## Verification

```ts
// tests/access-request.spec.ts
import { expect, test } from 'vitest';
import { addWorkingDays } from '../src/handlers/access-request';
import { assessBreaches } from '../src/scheduled/breach-assessment';

test('20-working-day deadline excludes NZ public holidays', () => {
  // Start on 2026-04-01 (Wednesday before Good Friday 3 Apr, Easter Monday
  // 6 Apr and ANZAC Day observed 27 Apr); 20 working days ends 2026-05-04.
  const start = new Date('2026-04-01T00:00:00Z');
  const deadline = addWorkingDays(start, 20);
  expect(deadline.toISOString().slice(0, 10)).toBe('2026-05-04');
});

test('breach assessment records s.113 factors and leaves the determination to review', async () => {
  const env = getMiniflareEnv();
  await env.DB.prepare(
    `INSERT INTO breach_events (event_type, data_categories, affected_count, detected_at, assessment_status)
     VALUES ('unauthorised_access', '["health"]', 1, datetime('now'), 'pending')`
  ).run();

  await assessBreaches(env);

  const evt = await env.DB.prepare(
    `SELECT assessment_status, serious_harm, factors_json FROM breach_events`
  ).first<{ assessment_status: string; serious_harm: number | null; factors_json: string }>();
  expect(evt?.assessment_status).toBe('assessment_required');
  expect(evt?.serious_harm).toBeNull();
  expect(JSON.parse(evt?.factors_json ?? '{}')).toHaveProperty('sensitive_in_nature', null);
});
```

## Related

- [gdpr-breach-notification-72h.md](gdpr-breach-notification-72h.md)
- [gdpr-data-subject-rights-api.md](gdpr-data-subject-rights-api.md)
- [australia-privacy-act-reform-2026.md](australia-privacy-act-reform-2026.md)
- [data-retention-automated-deletion-workers.md](data-retention-automated-deletion-workers.md)
- [singapore-pdpa-notifiable-breach-assessment-clock.md](singapore-pdpa-notifiable-breach-assessment-clock.md)

## Sources

- Privacy Act 2020 (Public Act 2020 No 31), version as at 8 October 2026: https://www.legislation.govt.nz/act/public/2020/31/en/latest/
- Privacy Amendment Act 2025 (2025 No 53): https://www.legislation.govt.nz/act/public/2025/53/en/2025-09-23/
- NZ Privacy Commissioner — Notifying a privacy breach (NotifyUs): https://www.privacy.org.nz/responsibilities/privacy-breaches/notify-us/
- NZ Privacy Commissioner — Privacy breaches: https://www.privacy.org.nz/responsibilities/privacy-breaches/
- NZ Privacy Commissioner — "How long is 72 hours?" (guidance only): https://www.privacy.org.nz/tuhono-connect/statements-media-releases/how-long-is-72-hours/
- NZ Privacy Commissioner — Breach management guidance (PDF): https://www.privacy.org.nz/assets/New-order/Your-responsibilities/Poupou-Matatapu/12-0724-Breach-Management-A994911.pdf
- Employment New Zealand — Public holidays and anniversary dates: https://www.employment.govt.nz/leave-and-holidays/public-holidays/public-holidays-and-anniversary-dates
- Cloudflare D1 Documentation: https://developers.cloudflare.com/d1/
- Cloudflare Queues Documentation: https://developers.cloudflare.com/queues/
