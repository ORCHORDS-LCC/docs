# ISO 27001 Continuous Monitoring Automation — Cloudflare Workers and D1

- Date: 2026-08-22
- Author: example.com
- Status: production

## Status correction

Corrected on 2026-12-26 against ISO/IEC 27001:2022 Clauses 7.5.3, 9.1, 10.1, 10.2 and Annex A controls 5.18, 5.33, 8.2, 8.13, 8.15, 8.16 and 8.17, ISO/IEC 27002:2022, and Cloudflare Workers, Cron Triggers, Workers limits, Logpush, R2 bucket locks and object lifecycles, Cloudflare API rate limits, D1 SQL statements, D1 limits, D1 audit logs and D1 Time Travel documentation.

Earlier revisions said Clause 10.1 requires nonconformities to be actioned and closed, treated evidence rows as append-only enforced through IAM, claimed Workers Logpush to R2 is an external audit trail required by Clause 9.1, called an R2 bucket write-only for Logpush and claimed it satisfies A.8.3 information backup and A.5.33 protection of records, said baselines must live in D1 because D1 has a built-in audit trail, configured Logpush in a `wrangler.toml` `[logpush]` section, compared TLS versions as strings, called the legacy WAF packages endpoint, exposed unauthenticated nonconformity endpoints, created a duplicate nonconformity on every failed run, recorded nonconformity closure as a passing control check, referenced a `users` table absent from the schema, grouped controls by `substr(ref, 1, 2)`, compared ISO text timestamps with a space-separated SQLite cutoff, and skipped verification SQL entirely. Corrected positions:

- **Clause mapping**: Clause 9.1 requires the organization to determine what needs to be monitored and measured including information security processes and controls, the methods for monitoring, measurement, analysis and evaluation that produce valid comparable and reproducible results, when monitoring and measuring shall be performed, who shall monitor and measure, when results shall be analysed and evaluated, and who shall analyse and evaluate them. Documented information must be available as evidence of the results, and the organization shall evaluate information security performance and ISMS effectiveness. Clause 9.1 sets no fixed tool, schedule or event schema. Clause 10.1 requires continual improvement of the suitability, adequacy and effectiveness of the ISMS. Clause 10.2 requires reacting to a nonconformity, evaluating the need for action to eliminate its causes by reviewing the nonconformity, determining causes and determining whether similar nonconformities exist or could occur, implementing action, reviewing the effectiveness of corrective action, making ISMS changes if necessary, and retaining documented information of the nature of nonconformities, subsequent actions and results of corrective action. A failed automated assertion is a monitoring result that requires triage; it becomes a nonconformity only when a requirement is not fulfilled.
- **D1 is not an immutable store**: D1 supports SQLite triggers, including the trigger example in Cloudflare's retry documentation, but triggers are schema objects that anyone with schema or account access can drop. D1 has no per-table IAM or read-only Workers binding, and D1 account Audit Logs record configuration operations (CreateDatabase, DeleteDatabase and TimeTravel), not row-level inserts, updates or deletes. The rewrite adds `BEFORE UPDATE` and `BEFORE DELETE` abort triggers on `control_evidence` and `monitoring_baseline_revisions` as defense in depth, records baseline changes in an explicit revision table, and does not describe D1 as tamper-proof or as having built-in row audit history.
- **Logpush is supplementary, not a Clause 9.1 requirement**: ISO/IEC 27001:2022 does not require Cloudflare Logpush, R2 buckets or any external log destination. Workers Trace Events Logpush is available on the Workers Paid plan and sends request metadata, console logs and uncaught exceptions to a supported destination; Cloudflare documents that Logpush pushes logs in batches as soon as possible, may deliver more than once per minute, pushes logs only once and cannot backfill historical data, and loses logs generated while a job is disabled or failing. Logpush offers no storage or search itself. A Logpush job is configured through the dashboard or API with a dataset and `destination_conf`, not through a `wrangler.toml` `[logpush]` section. For R2, the job requires an R2 API token with Edit permissions (R2 write and Logshare Edit), not a write-only credential, and the destination configuration embeds the R2 access key ID and secret access key as secrets.
- **R2 bucket locks and lifecycle rules are retention controls**: R2 bucket lock rules prevent overwriting and deleting objects matching a prefix for a configured period or indefinitely, can be added or removed through the dashboard, CLI or API, and block emptying a bucket while any rule exists; a single-object request blocked by a bucket lock rule fails with HTTP 409 and `ObjectLockedByBucketPolicy`; bucket lock rules take precedence over lifecycle rules. Object lifecycle rules expire or transition objects, are limited to 1,000 rules per bucket, and objects are typically removed within 24 hours of the expiration value. These are not S3 Object Lock compliance mode and do not make objects immutable against account principals that can remove the rule.
- **Annex A references**: A.8.3 is Information access restriction, not information backup; backup is A.8.13 Information backup. A.5.33 Protection of records requires records to be protected from loss, destruction, falsification, unauthorized access and unauthorized release, and A.8.15 Logging requires logs recording activities, exceptions, faults and other relevant events to be produced, stored, protected and analysed. A.8.16 Monitoring activities and A.8.17 Clock synchronization are separate controls; 5.18 Access rights, 8.2 Privileged access rights and 8.13 Information backup are also relevant only when selected through risk treatment and recorded in the Statement of Applicability under Clause 6.1.3. No ISO 27001 clause imposes a fixed quarterly access review or a 90-day review period; the period is local policy.
- **Platform limits and API endpoints**: Workers Cron Triggers have a 15-minute wall time limit; CPU time is 10 ms on Free and 30 seconds by default on Paid for Cron intervals under one hour (configurable up to 5 minutes), with 15-minute CPU for Cron intervals of one hour or more; memory is 128 MB per isolate; subrequests are 50 per invocation on Free and 10,000 per invocation by default on Paid. D1 limits include 100 bound parameters per query, 100 KB SQL text per statement, 30 seconds per query, 2 MB row size, a 50 MB query result limit effective 4 November 2026 and a 10,000-query-per-invocation default on Paid; a `batch()` call counts as one query against the invocation limit and runs in one SQLite transaction, with failed constraints rolling back the batch. The Cloudflare API global rate limit is 1,200 requests per five minutes per user (200 requests per second per IP) and returns HTTP 429 for the next five minutes when exceeded. Minimum TLS version is read from `/zones/{zone_id}/settings/min_tls_version` and WAF managed rules are read from the `http_request_firewall_managed` phase entrypoint ruleset endpoint, not the legacy firewall WAF packages endpoint. D1 Time Travel retains 30 days on Paid and 7 days on Free with 10 restores per 10 minutes per database.
- **Code and evidence**: replaced the unverifiable monitoring code with `monitoring_controls`, `monitoring_baseline_revisions`, `monitoring_runs`, `control_evidence`, `control_findings`, `nonconformities`, `admin_accounts` and `access_reviews`, append-only triggers, a scheduled scan that records run status and evidence for every active control including failures and unknown check functions, deduplicated open findings, authenticated triage to Clause 10.2 nonconformities, authenticated Clause 10.2 closure, numeric TLS comparison, current Cloudflare API endpoints and six Verification SQL queries.

## Symptom / Use-case

An ISO/IEC 27001:2022 ISMS team runs a Worker on a Cron Trigger to check TLS configuration, WAF managed rules, privileged account MFA and access review freshness. The existing implementation writes evidence with no way to prove what changed, creates a new nonconformity every hour for the same failing check, uses an unauthenticated HTTP handler to close nonconformities, compares TLS versions lexically, relies on an obsolete WAF endpoint, claims D1 enforces append-only through IAM, and treats Logpush to R2 as a required immutable audit trail. An auditor asks how the team knows the checks ran, who reviewed a failure, how a nonconformity was closed and what evidence supports Clause 9.1. You need:

- Control definitions with baseline revision history and explicit run records.
- Append-only evidence rows with distinct pass, fail, error and unknown-check results.
- Findings that are triaged once, deduplicated per control, and either closed as false positive or resolved or promoted to a Clause 10.2 nonconformity with cause, correction, corrective action and effectiveness review.
- Authenticated staff actions only; cron runs every active control and records failures as evidence rather than silently skipping unknown check functions.
- Six verification queries for evidence recency, baseline drift, MFA, access review freshness, untriaged findings and incomplete nonconformity closures.

## Context

ISO/IEC 27001:2022 Clause 9.1 requires the organization to define what is monitored and measured, how, when and by whom, and to evaluate results. Clause 10.2 defines nonconformity handling and corrective action; Clause 10.1 requires continual improvement of ISMS suitability, adequacy and effectiveness. Clause 7.5.3 requires documented information to be controlled for availability, protection, storage, retention and disposition. Annex A controls are selected through Clause 6.1.3 and recorded in the Statement of Applicability; relevant examples include 8.15 Logging, 8.16 Monitoring activities, 8.17 Clock synchronization, 5.33 Protection of records, 8.2 Privileged access rights, 5.18 Access rights and 8.13 Information backup. ISO/IEC 27002:2022 provides implementation guidance.

Automated checks produce monitoring evidence. A failed check is an exception to investigate; it is not automatically proof of a nonconformity. The workflow records every check result as evidence, opens a finding for each failing control, and requires a human reviewer to triage the finding. A reviewer can close the finding as a false positive with a recorded reason, mark it resolved, or promote it to a nonconformity with the Clause 10.2 fields. Only after triage does the nonconformity register track correction, root cause, corrective action, effectiveness review and closure. Because the current schema allows only one open finding per control via a partial unique index, a persistent failure does not flood the register with duplicate open findings.

Cloudflare platform boundaries:

- Workers Cron Triggers execute the `scheduled()` handler. The handler in this card awaits `runControlScan` rather than firing and forgetting, so a failed invocation is visible in invocation outcomes and the scheduled invocation has a maximum wall time of 15 minutes. Use `controller.scheduledTime` in milliseconds when recording the scheduled time. To test locally, invoke the scheduled route exposed by local development, such as `/cdn-cgi/local/scheduled` for a Worker development server; the endpoint is a development tool, not a production API.
- D1 supports `CREATE TRIGGER`, `RETURNING` and `batch()`. D1 rejects SQL transaction-control statements such as `BEGIN`, `COMMIT`, `ROLLBACK` and `SAVEPOINT` through bindings. `batch()` executes statements in order within one SQLite transaction and rolls back all changes if a statement fails or commit fails. D1 account Audit Logs cover CreateDatabase, DeleteDatabase and TimeTravel actions only. Time Travel allows point-in-time restoration within the plan retention window (30 days Paid, 7 days Free), subject to 10 restores per 10 minutes per database.
- Workers Logpush is optional supplementary telemetry on the Workers Paid plan. It pushes Workers Trace Event Logs including request metadata, console logs and exceptions, with fields such as `Event`, `EventTimestampMs`, `Outcome`, `Exceptions`, `Logs` and `ScriptName`. Logpush delivers batches as quickly as possible, never backfills, loses logs when disabled or failing, and does not provide query or storage. R2 destination configuration requires Edit permissions on an R2 token and stores access credentials in the job configuration; protect the job configuration and token as sensitive. If you send logs to R2, remember that R2 bucket lock rules and object lifecycle rules are removable account-level retention controls, not immutable WORM storage. Do not log secrets or unnecessary personal data in `console.log()` because Workers Logpush captures console output.
- Cloudflare API calls consume the global rate limit of 1,200 requests per five minutes per user and 200 per second per IP; an HTTP 429 blocks calls for the next five minutes. Stagger checks across cron schedules or limit the number of controls that call the Cloudflare API in a single invocation. D1 queries and Cloudflare API fetches both count toward Workers subrequest and invocation limits.

## 1. Schema — Controls, Baselines, Runs, Evidence, Findings, Nonconformities and Access Data

```sql
-- migrations/0001_continuous_monitoring.sql
CREATE TABLE IF NOT EXISTS monitoring_controls (
  control_id TEXT PRIMARY KEY,
  annex_ref TEXT NOT NULL CHECK (length(trim(annex_ref)) > 0),
  title TEXT NOT NULL CHECK (length(trim(title)) > 0),
  check_fn TEXT NOT NULL CHECK (length(trim(check_fn)) > 0),
  expected_value TEXT NOT NULL DEFAULT '',
  owner TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  cadence_note TEXT NOT NULL CHECK (length(trim(cadence_note)) > 0),
  active INTEGER NOT NULL CHECK (active IN (0, 1)),
  baseline_version INTEGER NOT NULL CHECK (baseline_version > 0),
  updated_at INTEGER NOT NULL,
  updated_by TEXT NOT NULL CHECK (length(trim(updated_by)) > 0)
);

CREATE TABLE IF NOT EXISTS monitoring_baseline_revisions (
  revision_id INTEGER PRIMARY KEY AUTOINCREMENT,
  control_id TEXT NOT NULL REFERENCES monitoring_controls(control_id),
  baseline_version INTEGER NOT NULL CHECK (baseline_version > 0),
  expected_value TEXT NOT NULL,
  changed_at INTEGER NOT NULL,
  changed_by TEXT NOT NULL CHECK (length(trim(changed_by)) > 0),
  change_reason TEXT NOT NULL CHECK (length(trim(change_reason)) > 0),
  UNIQUE (control_id, baseline_version)
);

CREATE TRIGGER IF NOT EXISTS monitoring_baseline_revisions_no_update
BEFORE UPDATE ON monitoring_baseline_revisions
BEGIN
  SELECT RAISE(ABORT, 'monitoring_baseline_revisions is append-only');
END;

CREATE TRIGGER IF NOT EXISTS monitoring_baseline_revisions_no_delete
BEFORE DELETE ON monitoring_baseline_revisions
BEGIN
  SELECT RAISE(ABORT, 'monitoring_baseline_revisions is append-only');
END;

CREATE TABLE IF NOT EXISTS monitoring_runs (
  run_id TEXT PRIMARY KEY,
  scheduled_at INTEGER NOT NULL,
  started_at INTEGER NOT NULL,
  finished_at INTEGER,
  status TEXT NOT NULL CHECK (
    status IN ('running', 'completed', 'partial', 'failed')
  ),
  controls_checked INTEGER NOT NULL DEFAULT 0 CHECK (controls_checked >= 0),
  controls_failed INTEGER NOT NULL DEFAULT 0 CHECK (controls_failed >= 0),
  error_note TEXT,
  CHECK (status = 'running' OR finished_at IS NOT NULL)
);

CREATE TABLE IF NOT EXISTS control_evidence (
  evidence_id INTEGER PRIMARY KEY AUTOINCREMENT,
  control_id TEXT NOT NULL REFERENCES monitoring_controls(control_id),
  run_id TEXT NOT NULL REFERENCES monitoring_runs(run_id),
  checked_at INTEGER NOT NULL,
  passed INTEGER NOT NULL CHECK (passed IN (0, 1)),
  result_code TEXT NOT NULL CHECK (
    result_code IN ('pass', 'fail', 'error', 'unknown_check')
  ),
  detail TEXT NOT NULL DEFAULT '',
  UNIQUE (control_id, run_id),
  CHECK (
    (passed = 1 AND result_code = 'pass')
    OR (passed = 0 AND result_code IN ('fail', 'error', 'unknown_check'))
  )
);

CREATE INDEX IF NOT EXISTS idx_control_evidence_control_time
  ON control_evidence (control_id, checked_at DESC);

CREATE TRIGGER IF NOT EXISTS control_evidence_no_update
BEFORE UPDATE ON control_evidence
BEGIN
  SELECT RAISE(ABORT, 'control_evidence is append-only');
END;

CREATE TRIGGER IF NOT EXISTS control_evidence_no_delete
BEFORE DELETE ON control_evidence
BEGIN
  SELECT RAISE(ABORT, 'control_evidence is append-only');
END;

CREATE TABLE IF NOT EXISTS control_findings (
  finding_id TEXT PRIMARY KEY,
  control_id TEXT NOT NULL REFERENCES monitoring_controls(control_id),
  run_id TEXT NOT NULL REFERENCES monitoring_runs(run_id),
  evidence_id INTEGER NOT NULL REFERENCES control_evidence(evidence_id),
  detected_at INTEGER NOT NULL,
  status TEXT NOT NULL CHECK (
    status IN (
      'open',
      'triaged_nonconformity',
      'closed_false_positive',
      'closed_resolved'
    )
  ),
  triage_note TEXT,
  triaged_by TEXT,
  triaged_at INTEGER,
  nonconformity_id TEXT,
  CHECK (
    status = 'open'
    OR (
      triage_note IS NOT NULL
      AND length(trim(triage_note)) > 0
      AND triaged_by IS NOT NULL
      AND triaged_at IS NOT NULL
    )
  )
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_control_findings_one_open
  ON control_findings (control_id)
  WHERE status = 'open';

CREATE TABLE IF NOT EXISTS nonconformities (
  nc_id TEXT PRIMARY KEY,
  finding_id TEXT,
  source TEXT NOT NULL CHECK (
    source IN (
      'internal_audit',
      'certification_audit',
      'management_review',
      'monitoring',
      'other'
    )
  ),
  clause_ref TEXT,
  description TEXT NOT NULL CHECK (length(trim(description)) > 0),
  detected_at INTEGER NOT NULL,
  owner TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  due_at INTEGER,
  correction TEXT,
  root_cause TEXT,
  corrective_action TEXT,
  effectiveness_review TEXT,
  effectiveness_reviewed_at INTEGER,
  status TEXT NOT NULL CHECK (
    status IN ('open', 'correction_done', 'action_implemented', 'closed')
  ),
  CHECK (
    status <> 'closed'
    OR (
      correction IS NOT NULL
      AND length(trim(correction)) > 0
      AND root_cause IS NOT NULL
      AND length(trim(root_cause)) > 0
      AND corrective_action IS NOT NULL
      AND length(trim(corrective_action)) > 0
      AND effectiveness_review IS NOT NULL
      AND length(trim(effectiveness_review)) > 0
      AND effectiveness_reviewed_at IS NOT NULL
    )
  )
);

CREATE TABLE IF NOT EXISTS admin_accounts (
  account_id TEXT PRIMARY KEY,
  role TEXT NOT NULL CHECK (role IN ('admin', 'owner')),
  mfa_enrolled INTEGER NOT NULL CHECK (mfa_enrolled IN (0, 1)),
  active INTEGER NOT NULL CHECK (active IN (0, 1))
);

CREATE TABLE IF NOT EXISTS access_reviews (
  review_id TEXT PRIMARY KEY,
  completed_at INTEGER NOT NULL,
  reviewer TEXT NOT NULL CHECK (length(trim(reviewer)) > 0),
  scope TEXT NOT NULL CHECK (length(trim(scope)) > 0)
);
```

## 2. TypeScript — Control Checks, Scheduled Scan, Baseline Revision, Triage and Closure

```ts
// src/scheduled/control-scan.ts
export {};
interface Env {
  DB: D1Database;
  CF_ZONE_ID: string;
  CF_API_TOKEN: string;
}

interface ControlRow {
  control_id: string;
  check_fn: string;
  expected_value: string;
}

type CheckResultCode = 'pass' | 'fail' | 'error' | 'unknown_check';
type RunStatus = 'completed' | 'partial' | 'failed';
type TriageDecision = 'nonconformity' | 'false_positive' | 'resolved';

interface CheckResult {
  passed: boolean;
  resultCode: CheckResultCode;
  detail: string;
}

interface RunSummary {
  runId: string;
  checked: number;
  failed: number;
  status: RunStatus;
}

interface TriageInput {
  findingId: string;
  decision: TriageDecision;
  note: string;
  ncDescription: string | null;
  ncOwner: string | null;
}

interface ClosureInput {
  correction: string;
  rootCause: string;
  correctiveAction: string;
  effectivenessReview: string;
}

function hasText(value: string | null): boolean {
  return typeof value === 'string' && value.trim().length > 0;
}

function parseTlsVersion(value: string): number | null {
  switch (value) {
    case '1.0':
      return 10;
    case '1.1':
      return 11;
    case '1.2':
      return 12;
    case '1.3':
      return 13;
    default:
      return null;
  }
}

async function checkTlsMinVersion(env: Env, expected: string): Promise<CheckResult> {
  const expectedRank = parseTlsVersion(expected);
  if (expectedRank === null) {
    return { passed: false, resultCode: 'error', detail: `invalid expected TLS version: ${expected}` };
  }
  const res = await fetch(
    `https://api.cloudflare.com/client/v4/zones/${env.CF_ZONE_ID}/settings/min_tls_version`,
    { headers: { Authorization: `Bearer ${env.CF_API_TOKEN}` } },
  );
  if (!res.ok) {
    return { passed: false, resultCode: 'error', detail: `Cloudflare API HTTP ${res.status}` };
  }
  const data = await res.json() as {
    success?: boolean;
    result?: { value?: string };
  };
  const actualValue = data.result?.value ?? '';
  const actualRank = parseTlsVersion(actualValue);
  if (data.success !== true || actualRank === null) {
    return { passed: false, resultCode: 'error', detail: 'unexpected min_tls_version response' };
  }
  const passed = actualRank >= expectedRank;
  return {
    passed,
    resultCode: passed ? 'pass' : 'fail',
    detail: `min_tls_version=${actualValue}, expected>=${expected}`,
  };
}

async function checkManagedWaf(env: Env, _expected: string): Promise<CheckResult> {
  const res = await fetch(
    `https://api.cloudflare.com/client/v4/zones/${env.CF_ZONE_ID}/rulesets/phases/http_request_firewall_managed/entrypoint`,
    { headers: { Authorization: `Bearer ${env.CF_API_TOKEN}` } },
  );
  if (res.status === 404) {
    return { passed: false, resultCode: 'fail', detail: 'no http_request_firewall_managed entrypoint ruleset' };
  }
  if (!res.ok) {
    return { passed: false, resultCode: 'error', detail: `Cloudflare API HTTP ${res.status}` };
  }
  const data = await res.json() as {
    success?: boolean;
    result?: { rules?: Array<{ action?: string; enabled?: boolean }> };
  };
  if (data.success !== true) {
    return { passed: false, resultCode: 'error', detail: 'unexpected ruleset response' };
  }
  const rules = data.result?.rules ?? [];
  const enabledExecute = rules.filter(
    (rule) => rule.action === 'execute' && rule.enabled !== false,
  ).length;
  const passed = enabledExecute > 0;
  return {
    passed,
    resultCode: passed ? 'pass' : 'fail',
    detail: `enabled execute rules in managed WAF phase=${enabledExecute}`,
  };
}

async function checkAdminMfa(env: Env, _expected: string): Promise<CheckResult> {
  const row = await env.DB.prepare(
    `SELECT COUNT(*) AS missing
     FROM admin_accounts
     WHERE active = 1 AND mfa_enrolled = 0`,
  ).first<{ missing: number }>();
  const missing = row?.missing ?? 1;
  const passed = missing === 0;
  return {
    passed,
    resultCode: passed ? 'pass' : 'fail',
    detail: `active privileged accounts without MFA=${missing}`,
  };
}

async function checkAccessReviewFreshness(env: Env, expected: string): Promise<CheckResult> {
  const limitDays = Number.parseInt(expected, 10);
  if (!Number.isInteger(limitDays) || limitDays <= 0) {
    return { passed: false, resultCode: 'error', detail: `invalid review freshness limit: ${expected}` };
  }
  const row = await env.DB.prepare(
    `SELECT completed_at FROM access_reviews ORDER BY completed_at DESC LIMIT 1`,
  ).first<{ completed_at: number }>();
  if (!row) {
    return { passed: false, resultCode: 'fail', detail: 'no completed access review' };
  }
  const nowSec = Math.floor(Date.now() / 1000);
  const ageDays = Math.floor((nowSec - row.completed_at) / 86400);
  const passed = ageDays <= limitDays;
  return {
    passed,
    resultCode: passed ? 'pass' : 'fail',
    detail: `latest access review age days=${ageDays}, limit days=${limitDays}`,
  };
}

const CHECKS: Record<
  string,
  (env: Env, expected: string) => Promise<CheckResult>
> = {
  tls_min_version: checkTlsMinVersion,
  waf_managed: checkManagedWaf,
  admin_mfa: checkAdminMfa,
  access_review_freshness: checkAccessReviewFreshness,
};

async function runControlScan(
  env: Env,
  scheduledAt: number = Math.floor(Date.now() / 1000),
): Promise<RunSummary> {
  const runId = crypto.randomUUID();
  const startedAt = Math.floor(Date.now() / 1000);
  await env.DB.prepare(
    `INSERT INTO monitoring_runs
       (run_id, scheduled_at, started_at, finished_at, status,
        controls_checked, controls_failed, error_note)
     VALUES (?1, ?2, ?3, NULL, 'running', 0, 0, NULL)`,
  ).bind(runId, scheduledAt, startedAt).run();
  try {
    const controls = await env.DB.prepare(
      `SELECT control_id, check_fn, expected_value
       FROM monitoring_controls
       WHERE active = 1
       ORDER BY control_id`,
    ).all<ControlRow>();
    const statements: D1PreparedStatement[] = [];
    let checked = 0;
    let failed = 0;
    let unknown = 0;
    for (const control of controls.results) {
      checked += 1;
      const check = CHECKS[control.check_fn];
      let result: CheckResult;
      if (!check) {
        unknown += 1;
        result = {
          passed: false,
          resultCode: 'unknown_check',
          detail: `unknown check_fn: ${control.check_fn}`,
        };
      } else {
        try {
          result = await check(env, control.expected_value);
        } catch (error) {
          const message = error instanceof Error ? error.message : String(error);
          result = { passed: false, resultCode: 'error', detail: message };
        }
      }
      if (!result.passed) failed += 1;
      const checkedAt = Math.floor(Date.now() / 1000);
      statements.push(
        env.DB.prepare(
          `INSERT INTO control_evidence
             (control_id, run_id, checked_at, passed, result_code, detail)
           VALUES (?1, ?2, ?3, ?4, ?5, ?6)`,
        ).bind(
          control.control_id,
          runId,
          checkedAt,
          result.passed ? 1 : 0,
          result.resultCode,
          result.detail.slice(0, 500),
        ),
      );
      if (!result.passed) {
        statements.push(
          env.DB.prepare(
            `INSERT INTO control_findings
               (finding_id, control_id, run_id, evidence_id, detected_at, status)
             SELECT ?1, e.control_id, e.run_id, e.evidence_id, ?4, 'open'
             FROM control_evidence e
             WHERE e.control_id = ?2
               AND e.run_id = ?3
               AND NOT EXISTS (
                 SELECT 1 FROM control_findings f
                 WHERE f.control_id = ?2 AND f.status = 'open'
               )`,
          ).bind(crypto.randomUUID(), control.control_id, runId, checkedAt),
        );
      }
    }
    if (statements.length > 0) {
      await env.DB.batch(statements);
    }
    const status: RunStatus = unknown > 0 ? 'partial' : 'completed';
    const errorNote = unknown > 0 ? `${unknown} control(s) use an unknown check_fn` : null;
    await env.DB.prepare(
      `UPDATE monitoring_runs
       SET finished_at = ?2, status = ?3, controls_checked = ?4,
           controls_failed = ?5, error_note = ?6
       WHERE run_id = ?1`,
    ).bind(
      runId,
      Math.floor(Date.now() / 1000),
      status,
      checked,
      failed,
      errorNote,
    ).run();
    return { runId, checked, failed, status };
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    await env.DB.prepare(
      `UPDATE monitoring_runs
       SET finished_at = ?2, status = 'failed', error_note = ?3
       WHERE run_id = ?1`,
    ).bind(runId, Math.floor(Date.now() / 1000), message.slice(0, 500)).run();
    throw error;
  }
}

async function updateControlBaseline(
  env: Env,
  actor: string,
  controlId: string,
  expectedValue: string,
  changeReason: string,
  now: number = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!hasText(actor)) throw new Error('An authenticated actor is required.');
  if (!hasText(controlId) || !hasText(expectedValue) || !hasText(changeReason)) {
    throw new Error('Control identifier, expected value and change reason are required.');
  }
  const control = await env.DB.prepare(
    `SELECT baseline_version FROM monitoring_controls WHERE control_id = ?1`,
  ).bind(controlId).first<{ baseline_version: number }>();
  if (!control) throw new Error('Control not found.');
  const nextVersion = control.baseline_version + 1;
  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO monitoring_baseline_revisions
         (control_id, baseline_version, expected_value, changed_at, changed_by, change_reason)
       VALUES (?1, ?2, ?3, ?4, ?5, ?6)`,
    ).bind(
      controlId,
      nextVersion,
      expectedValue.trim(),
      now,
      actor.trim(),
      changeReason.trim(),
    ),
    env.DB.prepare(
      `UPDATE monitoring_controls
       SET expected_value = ?2, baseline_version = ?3, updated_at = ?4, updated_by = ?5
       WHERE control_id = ?1`,
    ).bind(controlId, expectedValue.trim(), nextVersion, now, actor.trim()),
  ]);
}

async function triageFinding(
  env: Env,
  actor: string,
  input: TriageInput,
  now: number = Math.floor(Date.now() / 1000),
): Promise<{ ncId: string | null; status: string }> {
  if (!hasText(actor)) throw new Error('An authenticated reviewer is required.');
  if (!hasText(input.note)) throw new Error('A triage note is required.');
  const finding = await env.DB.prepare(
    `SELECT f.finding_id, f.control_id, f.status, c.annex_ref
     FROM control_findings f
     JOIN monitoring_controls c ON c.control_id = f.control_id
     WHERE f.finding_id = ?1`,
  ).bind(input.findingId).first<{
    finding_id: string;
    control_id: string;
    status: string;
    annex_ref: string;
  }>();
  if (!finding) throw new Error('Finding not found.');
  if (finding.status !== 'open') throw new Error('Only an open finding can be triaged.');
  if (
    input.decision !== 'nonconformity'
    && input.decision !== 'false_positive'
    && input.decision !== 'resolved'
  ) {
    throw new Error('Triage decision is not recognized.');
  }
  if (input.decision === 'nonconformity') {
    if (!hasText(input.ncDescription) || !hasText(input.ncOwner)) {
      throw new Error('A nonconformity description and owner are required.');
    }
    const ncId = crypto.randomUUID();
    await env.DB.batch([
      env.DB.prepare(
        `INSERT INTO nonconformities
           (nc_id, finding_id, source, clause_ref, description, detected_at,
            owner, status)
         VALUES (?1, ?2, 'monitoring', ?3, ?4, ?5, ?6, 'open')`,
      ).bind(
        ncId,
        finding.finding_id,
        finding.annex_ref,
        input.ncDescription.trim(),
        now,
        input.ncOwner.trim(),
      ),
      env.DB.prepare(
        `UPDATE control_findings
         SET status = 'triaged_nonconformity',
             triage_note = ?2,
             triaged_by = ?3,
             triaged_at = ?4,
             nonconformity_id = ?5
         WHERE finding_id = ?1 AND status = 'open'`,
      ).bind(
        finding.finding_id,
        input.note.trim(),
        actor.trim(),
        now,
        ncId,
      ),
    ]);
    return { ncId, status: 'triaged_nonconformity' };
  }
  const status = input.decision === 'false_positive'
    ? 'closed_false_positive'
    : 'closed_resolved';
  await env.DB.prepare(
    `UPDATE control_findings
     SET status = ?2, triage_note = ?3, triaged_by = ?4, triaged_at = ?5
     WHERE finding_id = ?1 AND status = 'open'`,
  ).bind(
    finding.finding_id,
    status,
    input.note.trim(),
    actor.trim(),
    now,
  ).run();
  return { ncId: null, status };
}

async function closeNonconformity(
  env: Env,
  actor: string,
  ncId: string,
  input: ClosureInput,
  now: number = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!hasText(actor)) throw new Error('An authenticated reviewer is required.');
  if (
    !hasText(input.correction)
    || !hasText(input.rootCause)
    || !hasText(input.correctiveAction)
    || !hasText(input.effectivenessReview)
  ) {
    throw new Error('Clause 10.2 closure requires correction, root cause, action and effectiveness review.');
  }
  const row = await env.DB.prepare(
    `UPDATE nonconformities
     SET correction = ?2,
         root_cause = ?3,
         corrective_action = ?4,
         effectiveness_review = ?5,
         effectiveness_reviewed_at = ?6,
         status = 'closed'
     WHERE nc_id = ?1 AND status <> 'closed'
     RETURNING nc_id`,
  ).bind(
    ncId,
    input.correction.trim(),
    input.rootCause.trim(),
    input.correctiveAction.trim(),
    input.effectivenessReview.trim(),
    now,
  ).first<{ nc_id: string }>();
  if (!row) throw new Error('Open nonconformity not found.');
}

export default {
  async scheduled(
    controller: ScheduledController,
    env: Env,
    _ctx: ExecutionContext,
  ): Promise<void> {
    await runControlScan(env, Math.floor(controller.scheduledTime / 1000));
  },
};

export {
  CHECKS,
  checkAccessReviewFreshness,
  checkAdminMfa,
  checkManagedWaf,
  checkTlsMinVersion,
  closeNonconformity,
  parseTlsVersion,
  runControlScan,
  triageFinding,
  updateControlBaseline,
};
export type {
  CheckResult,
  CheckResultCode,
  ClosureInput,
  Env,
  RunStatus,
  RunSummary,
  TriageDecision,
  TriageInput,
};
```

## 3. Verification

```sql
SELECT c.control_id, c.annex_ref, c.title, c.owner
FROM monitoring_controls c
WHERE c.active = 1
  AND NOT EXISTS (
    SELECT 1 FROM control_evidence e
    WHERE e.control_id = c.control_id
      AND e.passed = 1
      AND e.checked_at >= unixepoch() - 30 * 86400
  )
ORDER BY c.control_id;
```

```sql
SELECT c.control_id,
       c.expected_value AS current_expected,
       c.baseline_version AS control_baseline_version,
       r.expected_value AS latest_revision_value,
       r.baseline_version AS latest_revision_version
FROM monitoring_controls c
LEFT JOIN monitoring_baseline_revisions r
  ON r.revision_id = (
    SELECT revision_id
    FROM monitoring_baseline_revisions
    WHERE control_id = c.control_id
    ORDER BY baseline_version DESC, revision_id DESC
    LIMIT 1
  )
WHERE c.active = 1
  AND (
    r.revision_id IS NULL
    OR r.expected_value <> c.expected_value
    OR r.baseline_version <> c.baseline_version
  )
ORDER BY c.control_id;
```

```sql
SELECT account_id, role
FROM admin_accounts
WHERE active = 1 AND mfa_enrolled = 0
ORDER BY role, account_id;
```

```sql
SELECT latest_completed_at, age_days
FROM (
  SELECT COALESCE(MAX(completed_at), 0) AS latest_completed_at,
         (unixepoch() - COALESCE(MAX(completed_at), 0)) / 86400 AS age_days
  FROM access_reviews
)
WHERE latest_completed_at = 0 OR age_days > 90;
```

```sql
SELECT f.finding_id, f.control_id, f.run_id, f.detected_at, f.status
FROM control_findings f
WHERE f.status = 'open'
  AND f.detected_at < unixepoch() - 7 * 86400
ORDER BY f.detected_at ASC
LIMIT 100;
```

```sql
SELECT nc_id, description, correction, root_cause, corrective_action, effectiveness_review
FROM nonconformities
WHERE status = 'closed'
  AND (
    correction IS NULL OR length(trim(correction)) = 0
    OR root_cause IS NULL OR length(trim(root_cause)) = 0
    OR corrective_action IS NULL OR length(trim(corrective_action)) = 0
    OR effectiveness_review IS NULL OR length(trim(effectiveness_review)) = 0
    OR effectiveness_reviewed_at IS NULL
  )
ORDER BY detected_at ASC;
```

```ts
// tests/control-scan.test.ts
import { expect, test } from 'vitest';
import { parseTlsVersion } from '../src/scheduled/control-scan';

test('orders TLS versions by numeric rank', () => {
  expect(parseTlsVersion('1.0')).toBe(10);
  expect(parseTlsVersion('1.1')).toBe(11);
  expect(parseTlsVersion('1.2')).toBe(12);
  expect(parseTlsVersion('1.3')).toBe(13);
  expect(parseTlsVersion('1.10')).toBeNull();
  expect(parseTlsVersion('')).toBeNull();
});
```

## Anti-patterns

- Updating or deleting rows in `control_evidence` or `monitoring_baseline_revisions` to correct a result. Insert a new evidence row from a new run and record the correction or false-positive triage in `control_findings`.
- Treating an automated failure as a nonconformity without human evaluation. Record the failed assertion as evidence and a finding, then triage: false positive, resolved or Clause 10.2 nonconformity with cause analysis and effectiveness review.
- Relying on D1 triggers as proof of immutability or claiming D1 has built-in row-level audit logs. Triggers can be dropped by a privileged administrator; account Audit Logs cover database configuration actions only. Protect database access, retain exports, use Time Travel within its window and review access.
- Describing Workers Logpush as a Clause 9.1 requirement or as immutable audit storage. Logpush is optional Workers Paid telemetry that pushes batches once, cannot backfill and loses logs when disabled or failing; R2 bucket lock rules can be removed and lifecycle rules delete objects.
- Claiming an R2 bucket is write-only for Logpush or that a provider's retention setting satisfies A.8.3 and A.5.33 without evidence. A.8.3 is Information access restriction and A.8.13 is Information backup; A.5.33 applies only if selected in the SoA and needs evidence of record protection.
- Hardcoding expected baselines in Worker source. Store baselines in `monitoring_controls` and record every change in `monitoring_baseline_revisions` with actor, timestamp and reason; redeploying code otherwise changes the expected state with no trail.
- Exposing nonconformity listing or closure endpoints without authentication. Triage and closure helpers take an authenticated actor from the surrounding session or Access-protected route; do not trust a request body or header for identity.
- Running all Cloudflare API checks in one tight loop without rate-limit planning. The Cloudflare API allows 1,200 requests per five minutes per user and 200 per second per IP; stagger controls across cron schedules and handle HTTP 429 by recording an error result rather than hammering the API.

## Gotchas

- The scan function awaits every check sequentially. That keeps subrequest bursts small and avoids racing the baseline, but a Worker Cron invocation has a 15-minute wall time and 30-second default CPU for intervals under one hour; keep the number of active Cloudflare API checks bounded, stagger schedules and split expensive checks across Workers or Cron expressions.
- `runControlScan` records evidence for every active control, including unknown `check_fn` values as `unknown_check` with the run status set to `partial`. Control rows must be validated when added so a typo does not silently produce failures for months.
- The `control_findings` partial unique index allows one open finding per control. When a finding is triaged and the control fails again later, the next run inserts a new open finding; this preserves the triage history while avoiding hourly duplicates.
- Evidence and finding inserts for a run share one `batch()` call. If a statement fails, D1 rolls back the batch; the catch block updates the run to `failed` and rethrows so the scheduled invocation fails visibly rather than leaving a `running` row.
- `parseTlsVersion` returns `null` for unrecognized values and `checkTlsMinVersion` reports an `error` result. Do not compare version strings with `>=`; lexical comparison would order versions incorrectly if additional values were added.
- The WAF check queries the `http_request_firewall_managed` phase entrypoint ruleset and passes when at least one enabled rule uses the `execute` action. A 404 means no entrypoint ruleset exists for that phase and is recorded as a failure, not as an error.
- `checkAccessReviewFreshness` expects a positive integer number of days in `monitoring_controls.expected_value`. The 90-day review threshold and the 30-day evidence window in Verification are local policy examples, not ISO 27001 cadences; adjust controls, policy and queries together if the organization chooses other intervals.
- The Cloudflare API token used by the Worker needs read permissions for zone settings and rulesets; a token with write permissions grants unnecessary capability. Store it as a Workers secret binding, never in source or in a D1 table.
- Logpush jobs are created through the Cloudflare dashboard or API with the `workers_trace_events` dataset and a destination configuration that may include R2 credentials. Treat the Logpush job definition and R2 token as sensitive; a leaked token exposes the bucket. Logpush requires the Workers Paid plan and is not available on the Cloudflare China Network.
- D1 limits include 100 bound parameters per query, 100 KB SQL text per statement, 30 seconds per query, 2 MB row size and a 50 MB result limit; `batch()` counts as one query against the Worker invocation limit. Keep detail text bounded as the code does and avoid unbounded scan loops.
- Local verification can invoke the scheduled handler through the development server's scheduled endpoint or the Local Explorer Cron Trigger view; those routes exist only in local development and must not be deployed as public endpoints.

## Related

- [ISO 27001 Annex A controls](iso-27001-annex-a-controls.md)
- [ISO 27001 compliance](iso-27001-compliance.md)
- [ISO 27001 risk assessment methodology](iso-27001-risk-assessment-methodology.md)
- [ISO 27001 management review](iso-27001-management-review.md)
- [ISO 27001 internal audit process](iso-27001-internal-audit-process.md)
- [Workers ISO 27001 access log with D1](workers-iso-27001-access-log-d1.md)
- [SOC 2 evidence collection automation](soc2-evidence-collection-automation.md)
- [Audit log mandatory](audit-log-mandatory.md)

## Sources

- ISO/IEC 27001:2022: https://www.iso.org/standard/27001
- ISO/IEC 27002:2022: https://www.iso.org/standard/27002
- Cloudflare Workers Cron Triggers: https://developers.cloudflare.com/workers/configuration/cron-triggers/
- Cloudflare Workers Scheduled Handler: https://developers.cloudflare.com/workers/runtime-apis/handlers/scheduled/
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- Cloudflare Workers Logpush: https://developers.cloudflare.com/workers/observability/logs/logpush/
- Cloudflare Logpush overview: https://developers.cloudflare.com/logs/logpush/
- Cloudflare Logpush R2 destination: https://developers.cloudflare.com/logs/logpush/logpush-job/enable-destinations/r2/
- Cloudflare R2 bucket locks: https://developers.cloudflare.com/r2/buckets/bucket-locks/
- Cloudflare R2 object lifecycles: https://developers.cloudflare.com/r2/buckets/object-lifecycles/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 Audit Logs: https://developers.cloudflare.com/d1/observability/audit-logs/
- Cloudflare D1 Time Travel: https://developers.cloudflare.com/d1/reference/time-travel/
- Cloudflare API rate limits: https://developers.cloudflare.com/fundamentals/api/reference/limits/
- Cloudflare Minimum TLS Version: https://developers.cloudflare.com/ssl/edge-certificates/additional-options/minimum-tls/
- Cloudflare WAF managed rules deploy via API: https://developers.cloudflare.com/waf/managed-rules/deploy-api/
