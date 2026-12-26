# gdpr-data-subject-rights-api

**Issue:** Implementing a compliant API to handle GDPR data subject requests (access, rectification, erasure, portability, restriction, objection)
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR), in particular Articles 11, 12, 15–22 and 28(3)(e), Article 29 Working Party Guidelines on the right to data portability (WP242 rev.01, endorsed by the EDPB) and EDPB Guidelines 01/2022 on data subject rights — right of access.

Earlier revisions used a fixed 30-day deadline, trusted a `requester_verified` flag supplied in the request body, returned an example address and a client-supplied deadline, described only six rights without the Article 12 modalities, and treated erasure, restriction and backup duties loosely. Corrected positions:

- **Deadline (§ 12(3))**: act on a request without undue delay and in any event within one month of receipt; extendable by two further months where necessary, taking into account the complexity and number of requests. The controller must tell the data subject of the extension within one month of receipt, with the reasons for the delay. Where the request is made by electronic means, the information must be provided by electronic means where possible, unless the data subject requests otherwise. There is no 30-day statutory window and the deadline is not computed from a later "validation" date.
- **Failure to act (§ 12(4))**: inform the data subject without delay and at latest within one month of receipt of the request of the reasons for not acting and of the possibility of lodging a complaint with a supervisory authority and seeking a judicial remedy.
- **Free of charge (§ 12(5))**: information and actions under Articles 15–22 are free. Only for manifestly unfounded or excessive requests, in particular because of their repetitive character, may the controller charge a reasonable fee based on administrative costs or refuse to act; the controller bears the burden of demonstrating that character. A first copy under Article 15(3) is free; further copies may carry a reasonable fee based on administrative costs.
- **Identity and facilitation (§ 12(2), 12(6), 11(2))**: the controller must facilitate the exercise of data subject rights. Where there are reasonable doubts about identity, it may request only the additional information necessary to confirm identity; verification must be decided server-side, not by a `requester_verified` field in the request body. Where the controller cannot identify the data subject, the Article 11(2)/12(2) rule applies. Do not demand an identity document or extra data by default.
- **Format and language (§ 12(1)–(3), 12(7)–(8))**: information must be concise, transparent, intelligible and easily accessible, in clear and plain language, especially for information addressed to a child; written or electronic by default, oral on request when identity is proven by other means. Standardised icons may supplement the information and must be machine-readable when presented electronically.
- **Access (§ 15)**: confirmation of processing and a copy of the personal data, plus the Article 15(1)(a)–(h) information (purposes, categories, recipients, retention, rights, complaint right, source, automated decision-making details) and Article 15(2) third-country safeguards. The copy must not adversely affect the rights and freedoms of others (§ 15(4)); electronic requests receive a commonly used electronic form unless otherwise requested (§ 15(3)).
- **Rectification, erasure, restriction and recipients (§§ 16–19)**: rectification without undue delay, including completion by supplementary statement (§ 16); erasure grounds and exceptions under § 17; restriction only on the four § 18(1) grounds, with storage-only processing during restriction subject to § 18(2), and notice before lifting under § 18(3); recipient communication under § 19 unless impossible or disproportionate effort, with recipient identities on request.
- **Portability and objection (§§ 20–21)**: portability applies only where processing is based on consent under Article 6(1)(a) or 9(2)(a) or a contract under Article 6(1)(b), and is carried out by automated means; direct transmission where technically feasible; without prejudice to Article 17; not for public-interest tasks; not adverse to others' rights. Objection under § 21(1) requires compelling legitimate grounds to continue, while direct-marketing objection under § 21(2)–(3) is unconditional; § 21(4) requires explicit separate notice at latest at the first communication; § 21(5) permits automated means; § 21(6) addresses research and statistics.
- **Automated decisions (§ 22)**: include the right not to be subject to solely automated decisions with legal or similarly significant effects, unless § 22(2)(a)–(c) applies; where § 22(2)(a) or (c) applies, § 22(3) safeguards include human intervention, expressing a view and contesting the decision; § 22(4) restricts special-category data.
- **Processors and tenants (§ 28(3)(e))**: a processor must assist the controller in ensuring compliance with Articles 15–22, taking into account the nature of the processing and information available. A multi-tenant API can orchestrate tasks for customer controllers, but the controller remains responsible for the decision and response unless it is itself the controller.
- **Evidence, not hoarding**: keep only the request record, verification outcome, actions and response evidence needed to demonstrate compliance; erase or anonymize the rest under Article 5(1)(e). A "tombstone" is not a licence to keep the whole erased record.
- **Code and links**: replaced the illustrative Python snippet and non-existent or non-link references with a D1 schema, TypeScript request/extension/task functions, relative links to existing compliance cards and official sources; removed the example email address.

## Symptom / Use-case

A customer raises an access request through a web form and an erasure request through support email. The API accepts a JSON body with `requester_verified: true`, calculates a 30-day due date from the payload, fans out deletion tasks, and never records why a restriction request was treated as deletion. One request is actually from someone who guessed another person's address, an extension is applied after the one-month response window, and a tenant asks the platform whether it can refuse a repetitive requester. The team needs a server-verified intake record, an accurate one-month clock with noticed extensions, a rights-to-task mapping, recipient notifications, and evidence of each action and refusal.

## Context

Key requirements in force on 26 December 2026:

- **Instrument**: Regulation (EU) 2016/679 (GDPR), Articles 11, 12 and 15–22, plus Article 28(3)(e) for processors and Article 32 for security of processing.
- **Clock**: one month from receipt, two further months maximum with notice within one month of receipt and reasons (§ 12(3)); failure-to-act notice within one month with complaint and remedy information (§ 12(4)).
- **Cost**: free; manifestly unfounded or excessive requests only, with the burden of proof on the controller (§ 12(5)); first copy free, further copies reasonable administrative fee (§ 15(3)).
- **Identity**: server-side verification proportionate to the sensitivity of the data and harm of unauthorized access; additional information limited to what is necessary to confirm identity (§ 12(6)).
- **Rights**: access (§ 15), rectification (§ 16), erasure (§ 17), restriction (§ 18), portability (§ 20), objection (§ 21), automated decisions (§ 22), with recipient notices (§ 19).
- **Format**: plain language (§ 12(1)); electronic response for electronic requests where possible (§ 12(3)); commonly used electronic form for access copies (§ 15(3)).
- **Evidence**: request intake, identity checks, extension notices, tasks and completion evidence, refusal basis, recipient notifications and appended audit events.

---

## 1. Request Intake, Rights Map and the One-Month Clock

```typescript
// src/gdpr/dsr.ts
export type DsrRight =
  | 'access'              // Art. 15
  | 'rectification'       // Art. 16
  | 'erasure'             // Art. 17
  | 'restriction'         // Art. 18
  | 'portability'         // Art. 20
  | 'objection'           // Art. 21
  | 'automated_decision'; // Art. 22

export type TaskAction =
  | 'export'
  | 'rectify'
  | 'erase'
  | 'restrict'
  | 'object'
  | 'notify_recipient'
  | 'transmit'
  | 'assess';

export const DSR_RIGHTS: Record<DsrRight, { article: string; taskAction: TaskAction }> = {
  access: { article: 'Art. 15', taskAction: 'export' },
  rectification: { article: 'Art. 16', taskAction: 'rectify' },
  erasure: { article: 'Art. 17', taskAction: 'erase' },
  restriction: { article: 'Art. 18', taskAction: 'restrict' },
  portability: { article: 'Art. 20', taskAction: 'export' },
  objection: { article: 'Art. 21', taskAction: 'object' },
  automated_decision: { article: 'Art. 22', taskAction: 'assess' },
};

export type IdentityMethod =
  | 'authenticated_session'
  | 'email_otp'
  | 'sms_otp'
  | 'document_check'
  | 'existing_credential'
  | 'other';

export type RequestChannel = 'web_form' | 'email' | 'api' | 'post' | 'phone' | 'in_person';

export interface NewDsrInput {
  subjectKey: string;
  tenantKey?: string;
  right: DsrRight;
  receivedAt: string;
  channel: RequestChannel;
  identityVerifiedByServer: boolean;
  verificationMethod?: IdentityMethod;
}

export function addUtcMonths(iso: string, months: number): string {
  const date = new Date(iso);
  date.setUTCMonth(date.getUTCMonth() + months);
  return date.toISOString();
}

export function responseDeadline(receivedAt: string, extended = false): string {
  return addUtcMonths(receivedAt, extended ? 3 : 1);
}

export function extensionNoticeDeadline(receivedAt: string): string {
  return addUtcMonths(receivedAt, 1);
}

export async function appendEvent(
  requestId: string,
  eventType: string,
  actor: string,
  detail: string,
  db: D1Database,
): Promise<void> {
  await db.prepare(`
    INSERT INTO gdpr_dsr_event (id, request_id, event_type, actor, detail)
    VALUES (?1, ?2, ?3, ?4, ?5)
  `).bind(crypto.randomUUID(), requestId, eventType, actor, detail).run();
}

export async function createDsrRequest(
  input: NewDsrInput,
  db: D1Database,
): Promise<{ id: string; dueOn: string; status: string }> {
  if (!input.subjectKey.trim()) throw new Error('subjectKey is required');
  const id = crypto.randomUUID();
  const dueOn = responseDeadline(input.receivedAt, false);
  const status = input.identityVerifiedByServer ? 'in_progress' : 'received';
  const statements = [
    db.prepare(`
      INSERT INTO gdpr_dsr_request
        (id, tenant_key, subject_key, right_type, received_at, channel,
         identity_state, identity_verified_at, due_on, status)
      VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10)
    `).bind(
      id,
      input.tenantKey ?? 'default',
      input.subjectKey.trim(),
      input.right,
      input.receivedAt,
      input.channel,
      input.identityVerifiedByServer ? 'verified' : 'unverified',
      input.identityVerifiedByServer ? input.receivedAt : null,
      dueOn,
      status,
    ),
    db.prepare(`
      INSERT INTO gdpr_dsr_event (id, request_id, event_type, actor, detail)
      VALUES (?1, ?2, 'received', 'api', ?3)
    `).bind(crypto.randomUUID(), id, `${DSR_RIGHTS[input.right].article} via ${input.channel}`),
  ];

  if (input.identityVerifiedByServer) {
    statements.push(
      db.prepare(`
        INSERT INTO gdpr_dsr_identity_check
          (id, request_id, method, requested_at, completed_at, outcome, notes)
        VALUES (?1, ?2, ?3, ?4, ?4, 'matched', ?5)
      `).bind(
        crypto.randomUUID(),
        id,
        input.verificationMethod ?? 'authenticated_session',
        input.receivedAt,
        'Server-side verification at intake',
      ),
    );
  }

  await db.batch(statements);
  return { id, dueOn, status };
}
```

```sql
-- migrations/0001_gdpr_dsr.sql
CREATE TABLE IF NOT EXISTS gdpr_dsr_request (
  id TEXT PRIMARY KEY,
  tenant_key TEXT NOT NULL DEFAULT 'default',
  subject_key TEXT NOT NULL,
  right_type TEXT NOT NULL CHECK (
    right_type IN ('access', 'rectification', 'erasure', 'restriction', 'portability', 'objection', 'automated_decision')
  ),
  received_at TEXT NOT NULL,
  channel TEXT NOT NULL CHECK (channel IN ('web_form', 'email', 'api', 'post', 'phone', 'in_person')),
  identity_state TEXT NOT NULL DEFAULT 'unverified' CHECK (
    identity_state IN ('unverified', 'verification_requested', 'verified', 'unable_to_identify')
  ),
  identity_verified_at TEXT,
  extension_requested INTEGER NOT NULL DEFAULT 0 CHECK (extension_requested IN (0, 1)),
  extension_notified_at TEXT,
  extension_reason TEXT NOT NULL DEFAULT '',
  due_on TEXT NOT NULL,
  response_by TEXT,
  response_channel TEXT CHECK (response_channel IS NULL OR response_channel IN ('electronic', 'post', 'oral')),
  status TEXT NOT NULL DEFAULT 'received' CHECK (
    status IN ('received', 'verification_pending', 'in_progress', 'awaiting_third_party', 'completed', 'partially_refused', 'refused')
  ),
  refusal_basis TEXT NOT NULL DEFAULT '',
  completed_at TEXT
);

CREATE INDEX IF NOT EXISTS idx_gdpr_dsr_request_due ON gdpr_dsr_request(due_on);
CREATE INDEX IF NOT EXISTS idx_gdpr_dsr_request_subject ON gdpr_dsr_request(subject_key);
CREATE INDEX IF NOT EXISTS idx_gdpr_dsr_request_status ON gdpr_dsr_request(status);
```

## 2. Identity Verification and Extension Handling

```typescript
// src/gdpr/dsr-clock.ts
import { appendEvent, extensionNoticeDeadline, responseDeadline, type IdentityMethod } from './dsr';

export interface IdentityCheckInput {
  requestId: string;
  method: IdentityMethod;
  infoRequested: string;
  outcome: 'pending' | 'matched' | 'mismatch' | 'unable_to_identify';
  notes?: string;
}

export async function requestIdentityCheck(
  input: IdentityCheckInput,
  db: D1Database,
): Promise<void> {
  if (!input.infoRequested.trim() && input.outcome === 'pending') {
    throw new Error('Describe the additional information requested under Article 12(6)');
  }
  const now = new Date().toISOString();
  await db.batch([
    db.prepare(`
      INSERT INTO gdpr_dsr_identity_check
        (id, request_id, method, info_requested, requested_at, completed_at, outcome, notes)
      VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8)
    `).bind(
      crypto.randomUUID(),
      input.requestId,
      input.method,
      input.infoRequested.trim(),
      now,
      input.outcome === 'pending' ? null : now,
      input.outcome,
      input.notes?.trim() ?? '',
    ),
    db.prepare(`
      UPDATE gdpr_dsr_request
      SET identity_state = CASE
            WHEN ?1 = 'matched' THEN 'verified'
            WHEN ?1 = 'unable_to_identify' THEN 'unable_to_identify'
            WHEN ?1 = 'pending' THEN 'verification_requested'
            ELSE identity_state
          END,
          status = CASE WHEN ?1 = 'matched' AND status IN ('received', 'verification_pending') THEN 'in_progress' ELSE status END,
          identity_verified_at = CASE WHEN ?1 = 'matched' THEN ?2 ELSE identity_verified_at END
      WHERE id = ?3
    `).bind(input.outcome, now, input.requestId),
  ]);
  await appendEvent(input.requestId, 'identity_check', 'api', `${input.method}:${input.outcome}`, db);
}

export interface ExtensionInput {
  requestId: string;
  noticedAt: string;
  reason: string;
}

export async function recordExtension(input: ExtensionInput, db: D1Database): Promise<{ dueOn: string }> {
  const { results } = await db.prepare(`
    SELECT received_at FROM gdpr_dsr_request WHERE id = ?1
  `).bind(input.requestId).all<{ received_at: string }>();

  if (results.length === 0) throw new Error('DSR request not found');
  if (input.reason.trim().length < 10) throw new Error('Record the reasons for the extension');

  const receivedAt = results[0].received_at;
  if (new Date(input.noticedAt) > new Date(extensionNoticeDeadline(receivedAt))) {
    throw new Error('Extension notice must be sent within one month of receipt');
  }

  const dueOn = responseDeadline(receivedAt, true);
  await db.prepare(`
    UPDATE gdpr_dsr_request
    SET extension_requested = 1,
        extension_notified_at = ?1,
        extension_reason = ?2,
        due_on = ?3
    WHERE id = ?4
  `).bind(input.noticedAt, input.reason.trim(), dueOn, input.requestId).run();

  await appendEvent(input.requestId, 'extension', 'api', input.reason.trim(), db);
  return { dueOn };
}

export interface RefusalInput {
  requestId: string;
  basis: string;
  refusedAt: string;
}

export async function recordRefusal(input: RefusalInput, db: D1Database): Promise<void> {
  if (input.basis.trim().length < 10) throw new Error('Record the reasons for not taking action');
  await db.prepare(`
    UPDATE gdpr_dsr_request
    SET status = 'refused',
        refusal_basis = ?1,
        response_by = ?2,
        completed_at = ?2
    WHERE id = ?3
  `).bind(input.basis.trim(), input.refusedAt, input.requestId).run();
  await appendEvent(input.requestId, 'refused', 'api', input.basis.trim(), db);
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_dsr_identity_check (
  id TEXT PRIMARY KEY,
  request_id TEXT NOT NULL REFERENCES gdpr_dsr_request(id),
  method TEXT NOT NULL CHECK (
    method IN ('authenticated_session', 'email_otp', 'sms_otp', 'document_check', 'existing_credential', 'other')
  ),
  info_requested TEXT NOT NULL DEFAULT '',
  requested_at TEXT,
  completed_at TEXT,
  outcome TEXT NOT NULL CHECK (outcome IN ('pending', 'matched', 'mismatch', 'unable_to_identify')),
  notes TEXT NOT NULL DEFAULT ''
);

CREATE INDEX IF NOT EXISTS idx_gdpr_dsr_identity_request ON gdpr_dsr_identity_check(request_id);
```

## 3. Fulfilment Tasks and Audit Evidence

```typescript
// src/gdpr/dsr-tasks.ts
import { appendEvent, DSR_RIGHTS, type DsrRight, type TaskAction } from './dsr';

export async function createTasks(
  requestId: string,
  right: DsrRight,
  systems: string[],
  db: D1Database,
): Promise<number> {
  const { results } = await db.prepare(`
    SELECT due_on FROM gdpr_dsr_request WHERE id = ?1
  `).bind(requestId).all<{ due_on: string }>();

  if (results.length === 0) throw new Error('DSR request not found');
  const action: TaskAction = DSR_RIGHTS[right].taskAction;
  const uniqueSystems = [...new Set(systems.filter((name) => name.trim().length > 0))];
  if (uniqueSystems.length === 0) throw new Error('Provide at least one processing system');

  const statements = uniqueSystems.map((systemName) =>
    db.prepare(`
      INSERT INTO gdpr_dsr_task (id, request_id, system_name, action, status)
      VALUES (?1, ?2, ?3, ?4, 'pending')
    `).bind(crypto.randomUUID(), requestId, systemName, action),
  );

  if (right === 'rectification' || right === 'erasure' || right === 'restriction') {
    statements.push(
      db.prepare(`
        INSERT INTO gdpr_dsr_task (id, request_id, system_name, action, status)
        VALUES (?1, ?2, 'recipients', 'notify_recipient', 'pending')
      `).bind(crypto.randomUUID(), requestId),
    );
  }

  await db.batch(statements);
  await appendEvent(requestId, 'tasks_created', 'api', `${uniqueSystems.length} systems: ${action}`, db);
  return statements.length;
}

export interface TaskCompletion {
  taskId: string;
  status: 'done' | 'failed' | 'not_applicable';
  evidenceRef: string;
}

export async function completeTask(input: TaskCompletion, db: D1Database): Promise<void> {
  if (input.status === 'done' && !input.evidenceRef.trim()) {
    throw new Error('Record evidence for a completed task');
  }
  const { results } = await db.prepare(`
    UPDATE gdpr_dsr_task
    SET status = ?1,
        evidence_ref = ?2,
        completed_at = datetime('now')
    WHERE id = ?3
    RETURNING request_id
  `).bind(input.status, input.evidenceRef.trim(), input.taskId).all<{ request_id: string }>();

  if (results.length === 0) throw new Error('Task not found');
  await appendEvent(results[0].request_id, 'task_updated', 'api', `${input.taskId}:${input.status}`, db);
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_dsr_task (
  id TEXT PRIMARY KEY,
  request_id TEXT NOT NULL REFERENCES gdpr_dsr_request(id),
  system_name TEXT NOT NULL,
  action TEXT NOT NULL CHECK (
    action IN ('export', 'rectify', 'erase', 'restrict', 'object', 'notify_recipient', 'transmit', 'assess')
  ),
  status TEXT NOT NULL DEFAULT 'pending' CHECK (
    status IN ('pending', 'sent', 'done', 'failed', 'not_applicable')
  ),
  evidence_ref TEXT NOT NULL DEFAULT '',
  completed_at TEXT
);

CREATE TABLE IF NOT EXISTS gdpr_dsr_event (
  id TEXT PRIMARY KEY,
  request_id TEXT NOT NULL REFERENCES gdpr_dsr_request(id),
  event_type TEXT NOT NULL,
  actor TEXT NOT NULL,
  detail TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_gdpr_dsr_task_request ON gdpr_dsr_task(request_id);
CREATE INDEX IF NOT EXISTS idx_gdpr_dsr_task_status ON gdpr_dsr_task(status);
CREATE INDEX IF NOT EXISTS idx_gdpr_dsr_event_request ON gdpr_dsr_event(request_id);
```

## 4. Closing a Request and Handling Refusals

```typescript
// src/gdpr/dsr-response.ts
import { appendEvent } from './dsr';

export interface CompletionInput {
  requestId: string;
  responseChannel: 'electronic' | 'post' | 'oral';
  responseRef: string;
  partialRefusalBasis?: string;
}

export async function completeRequest(input: CompletionInput, db: D1Database): Promise<void> {
  if (!input.responseRef.trim()) throw new Error('Record the response reference');
  const { results } = await db.prepare(`
    SELECT COUNT(*) AS open_tasks
    FROM gdpr_dsr_task
    WHERE request_id = ?1 AND status IN ('pending', 'sent', 'failed')
  `).bind(input.requestId).all<{ open_tasks: number }>();

  if ((results[0]?.open_tasks ?? 0) > 0) {
    throw new Error('Close or mark remaining tasks before completing the request');
  }

  const partiallyRefused = (input.partialRefusalBasis?.trim().length ?? 0) >= 10;
  await db.prepare(`
    UPDATE gdpr_dsr_request
    SET status = ?1,
        response_channel = ?2,
        refusal_basis = CASE WHEN ?3 = 1 THEN ?4 ELSE refusal_basis END,
        completed_at = datetime('now')
    WHERE id = ?5
  `).bind(
    partiallyRefused ? 'partially_refused' : 'completed',
    input.responseChannel,
    partiallyRefused ? 1 : 0,
    input.partialRefusalBasis?.trim() ?? '',
    input.requestId,
  ).run();

  await appendEvent(input.requestId, 'completed', 'api', input.responseRef.trim(), db);
}
```

```sql
-- Requests with electronic channel and non-electronic response unless otherwise requested
SELECT id, channel, response_channel, completed_at
FROM gdpr_dsr_request
WHERE channel IN ('web_form', 'email', 'api')
  AND response_channel IN ('post', 'oral')
  AND response_channel IS NOT NULL;
```

## Anti-patterns

- Trusting a client-supplied `requester_verified` flag or email address in the request body; identity verification belongs on the server and must be proportionate to the data's sensitivity.
- Using a hard-coded 30-day deadline or starting the clock from an internal "validated" timestamp instead of the date the controller received the request.
- Extending a request without notifying the data subject within one month of receipt and recording the reasons, or extending beyond two further months.
- Charging a fee for the first access copy or requiring a paid plan to exercise a right.
- Routing every right through one delete endpoint: restriction under Article 18 is not erasure, objection under Article 21 requires a balancing assessment, and portability under Article 20 only covers consent or contract bases processed by automated means.
- Emailing an unencrypted full export or placing personal data in URL query strings; use short-lived authenticated access instead.
- Returning another person's data because it appears in the same record; redact or omit it under Article 15(4) and 20(4).
- Deleting everything without retaining the minimal evidence of compliance, or retaining the whole record forever after erasure; keep only what Article 5(1)(e) and a specific legal obligation require.

## Gotchas

- The one-month clock starts at receipt. If identity is genuinely in doubt, Article 12(6) allows requesting only the additional information necessary to confirm identity, but do not use identity checks to stall a requester indefinitely.
- If the controller cannot identify the data subject, Articles 11(2) and 12(2) apply; keep a record of the attempts and do not pretend the request was never received.
- Extension notice: within one month of receipt, with reasons; the total period can reach three months from receipt (one month plus two further months).
- Electronic request: response should be electronic where possible unless the data subject requests otherwise; oral responses are available on request where identity is proven by other means.
- Manifestly unfounded or excessive requests: the controller bears the burden of demonstrating this; do not label repetitive requests as excessive without a documented assessment.
- Recipient notifications under Article 19 are separate from erasure tasks; if notification is impossible or disproportionately costly, record why.
- Restriction under Article 18 keeps the data stored; processing is limited to consent, legal claims, protection of another person's rights or important public interest, and the data subject must be told before the restriction is lifted.
- Offboarding a tenant is not itself a data subject request; each customer controller decides on its own Article 12 responses while the platform assists under Article 28(3)(e).
- Backups: document the backup expiry cycle or restore-and-delete process; do not claim data is gone from immutable backups on day one.
- Automated decision-making requests under Article 22 may require human intervention, an opportunity to express views and contest the decision; a plain data deletion task does not discharge Article 22(3).

## Verification

```sql
-- Open requests past their due date
SELECT id, subject_key, right_type, received_at, due_on, status
FROM gdpr_dsr_request
WHERE status NOT IN ('completed', 'refused', 'partially_refused')
  AND julianday(due_on) < julianday('now');

-- Extension notices recorded after one month from receipt
SELECT id, right_type, received_at, extension_notified_at
FROM gdpr_dsr_request
WHERE extension_requested = 1
  AND julianday(extension_notified_at) > julianday(received_at, '+1 month');

-- Deadlines beyond one month plus the two-month extension
SELECT id, right_type, received_at, due_on
FROM gdpr_dsr_request
WHERE julianday(due_on) > julianday(received_at, '+3 months');

-- Refusals without a recorded basis
SELECT id, right_type, status, refusal_basis
FROM gdpr_dsr_request
WHERE status IN ('refused', 'partially_refused')
  AND trim(refusal_basis) = '';

-- Tasks still open for open requests
SELECT t.request_id, t.system_name, t.action, t.status
FROM gdpr_dsr_task t
JOIN gdpr_dsr_request r ON r.id = t.request_id
WHERE r.status NOT IN ('completed', 'refused')
  AND t.status IN ('pending', 'sent', 'failed');

-- Requests with no audit events
SELECT r.id, r.right_type
FROM gdpr_dsr_request r
WHERE NOT EXISTS (
  SELECT 1 FROM gdpr_dsr_event e WHERE e.request_id = r.id
);

-- Identity checks left pending for more than seven days
SELECT id, request_id, method, requested_at
FROM gdpr_dsr_identity_check
WHERE outcome = 'pending'
  AND julianday(requested_at) < julianday('now', '-7 days');
```

```bash
# Count open data subject requests by right and status
npx wrangler d1 execute DSR_DB --command \
  "SELECT right_type, status, COUNT(*) AS requests FROM gdpr_dsr_request GROUP BY right_type, status ORDER BY right_type, status"
```

## Related

- [GDPR Article 17 Erasure](gdpr-article-17-erasure.md)
- [GDPR Data Portability Export](gdpr-data-portability-export.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)
- [GDPR Privacy Notice Template](gdpr-privacy-notice-template.md)
- [GDPR Consent Management](gdpr-consent-management.md)
- [GDPR Article 30 RoPA Automation](gdpr-article-30-ropa-automation.md)
- [GDPR Article 35 DPIA High-Risk Processing Workers](gdpr-article-35-dpia-high-risk-processing-workers.md)
- [GDPR DPO Role Requirements](gdpr-dpo-role-requirements.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- WP242 rev.01, Article 29 Working Party Guidelines on the right to data portability: https://ec.europa.eu/newsroom/article29/items/611233
- EDPB Guidelines 01/2022 on data subject rights — right of access: https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-012022-data-subject-rights-right-access_en
- EDPB endorsed WP29 guidelines: https://www.edpb.europa.eu/endorsed-wp29-guidelines_en
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
