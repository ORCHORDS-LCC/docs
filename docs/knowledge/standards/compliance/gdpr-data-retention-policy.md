# gdpr-data-retention-policy

**Issue:** Defining and enforcing lawful data retention periods under GDPR Art. 5(1)(e) (storage limitation principle)
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR), in particular Articles 4(1)–(2), 5(1)(c), 5(1)(e), 5(2), 6(1)(c), 17, 18, 30(1)(f), 32 and 89(1), and Recitals 26 and 39.

Earlier revisions presented arbitrary retention periods ("7 years" for billing, "3 years" for support tickets) without a jurisdiction or legal source, relied on a Python snippet that interpolated table names into SQL, treated "operational necessity" as a sufficient retention basis for backups, called anonymization an alternative to deletion without defining irreversibility, and linked non-existent pages. Corrected positions:

- **Storage limitation (§ 5(1)(e))**: personal data must be kept in a form which permits identification of data subjects for no longer than is necessary for the purposes for which the data are processed. Recital 39 explains that the controller should establish time limits for erasure or for a periodic review. The controller is accountable for demonstrating this under § 5(2).
- **Purpose and minimisation (§ 5(1)(c))**: retention is tied to the purpose that justified collection; if the purpose can be met with less data or a shorter period, the longer retention is not lawful.
- **Longer storage for archiving, research or statistics**: personal data may be stored longer only where processed solely for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes in accordance with Article 89(1), subject to appropriate safeguards. Article 89(1) requires technical and organisational measures ensuring respect for data minimisation, which may include pseudonymisation where the purposes can be fulfilled in that manner, and requires that purposes be fulfilled by further processing that does not permit identification where that is possible.
- **Legal obligations are specific**: retention justified by Article 6(1)(c) or Article 17(3)(b) requires a specific Union or Member State law. Retention periods differ by jurisdiction and sector; a template must not assert "7 years" or "3 years" without citing the applicable law, and must state the legal source alongside the retention class.
- **Backups are not a retention exemption**: "operational necessity" is not a free-standing lawful basis for retaining personal data indefinitely. Backups must be limited to what is necessary, secured under Article 32, bounded by a documented expiry or restore-and-delete process, and restored data must have the retention rules re-applied. Document the backup window and test restoration.
- **Anonymization versus pseudonymization (§ 4(1)–(2), Recital 26)**: pseudonymized data remain personal data because they can be attributed to a natural person using additional information; only information that does not relate to an identified or identifiable natural person, or data made anonymous irreversibly taking into account all means reasonably likely to be used, falls outside the GDPR. Hashing, tokenization or aggregation alone is not automatically anonymization.
- **Erasure, restriction and legal hold**: Article 17 erasure is subject to Article 17(3) exceptions, including compliance with a legal obligation, public health, archiving/research/statistics under Article 89(1) and legal claims. Article 18 restriction keeps data stored with processing limited to the permitted grounds. Legal holds must cite their authority and be released and reviewed; a hold suspends deletion only for the covered data and period.
- **Deletion scope**: erasure and expiry purges must cover primary databases, read replicas, caches, search indexes, analytics warehouses, logs, object storage and backups. A purge job limited to the primary table is incomplete.
- **Transparency and records**: Article 13(2)(a) and 14(2)(a) require privacy notices to state retention periods or criteria; Article 30(1)(f) records the envisaged retention periods in the RoPA.
- **Enforcement**: infringements of the basic principles in Article 5 are subject to administrative fines of up to EUR 20,000,000 or 4% of total worldwide annual turnover of the preceding financial year, whichever is higher (§ 83(5)(a)), in addition to supervisory authority corrective powers under Article 58(2).
- **Code and links**: replaced the unsafe Python purge sketch and unsourced table with a D1 retention-class, purge-run, legal-hold and backup-plan schema, TypeScript validation and deadline helpers, a review-due cron worker, relative links to existing compliance cards and official sources.

## Symptom / Use-case

A SaaS company keeps every support ticket forever because "storage is cheap", promises seven-year billing retention in its notice without identifying the tax law, treats nightly full-database snapshots as outside GDPR because they are "operational", and runs a purge loop built from table names passed into SQL. Years later a regulator asks for the retention schedule and proof of deletion; the company cannot show which law requires seven years, which data classes have expired, or whether backups still contain the data. The team needs a versioned retention schedule with legal references and explicit criteria, purge execution evidence, legal-hold controls, backup alignment and review triggers.

## Context

Key requirements in force on 26 December 2026:

- **Instrument**: Regulation (EU) 2016/679 (GDPR), Articles 4(1)–(2), 5(1)(c), 5(1)(e), 5(2), 6(1)(c), 17, 18, 30(1)(f), 32 and 89(1), Recitals 26 and 39.
- **Rule**: keep identifiable data no longer than necessary for the purpose; establish time limits for erasure or periodic review; demonstrate compliance.
- **Exceptions**: longer storage only for archiving in the public interest, research or statistics with Article 89(1) safeguards; specific legal obligations under Union/Member State law; legal claims and other Article 17(3) grounds.
- **Security**: appropriate technical and organisational measures under Article 32 for retained and backup data; encryption, access control and monitoring.
- **Transparency**: privacy notice retention period or criteria (§ 13(2)(a), 14(2)(a)); RoPA retention periods (§ 30(1)(f)).
- **Evidence**: versioned schedule, legal references, purge runs with counts and evidence, legal holds with authority, backup plans and restore tests, periodic review dates.

---

## 1. Retention Schedule, Validation and Applicable Deadlines

```typescript
// src/gdpr/retention.ts
export type RetentionBasis =
  | 'consent'
  | 'contract'
  | 'legal_obligation'
  | 'legitimate_interest'
  | 'vital_interests'
  | 'public_task'
  | 'archiving_research_statistics';

export type PurgeAction = 'delete' | 'anonymize' | 'pseudonymize' | 'restrict';

export interface RetentionClass {
  id: string;
  dataCategory: string;
  systemName: string;
  basis: RetentionBasis;
  legalReference: string;
  retentionDays: number | null;
  retentionCriteria: string;
  action: PurgeAction;
  backedUp: boolean;
  backupRetentionDays: number;
  legalHold: boolean;
  effectiveFrom: string;
  nextReviewOn: string;
  owner: string;
}

export function validateRetentionClass(item: RetentionClass): string[] {
  const defects: string[] = [];
  if (!item.dataCategory.trim()) defects.push('dataCategory');
  if (!item.systemName.trim()) defects.push('systemName');
  if (!item.owner.trim()) defects.push('owner');
  if (item.basis === 'legal_obligation' && item.legalReference.trim().length < 10) {
    defects.push('legalReference');
  }
  if (item.basis === 'archiving_research_statistics' && item.legalReference.trim().length < 10) {
    defects.push('legalReference');
  }
  if ((item.retentionDays === null || item.retentionDays <= 0) && item.retentionCriteria.trim().length < 10) {
    defects.push('retentionDays or retentionCriteria');
  }
  if (item.action === 'anonymize' && item.retentionCriteria.trim().length === 0) {
    defects.push('anonymization method or criteria');
  }
  if (item.backedUp && (item.backupRetentionDays <= 0 || item.backupRetentionDays < 1)) {
    defects.push('backupRetentionDays');
  }
  if (new Date(item.nextReviewOn) <= new Date(item.effectiveFrom)) {
    defects.push('nextReviewOn must be after effectiveFrom');
  }
  return defects;
}

export function purgeDueOn(createdAt: string, item: RetentionClass): string | null {
  if (item.legalHold || item.retentionDays === null || item.retentionDays <= 0) return null;
  const due = new Date(createdAt);
  due.setUTCDate(due.getUTCDate() + item.retentionDays);
  return due.toISOString();
}

export function backupExpiryOn(backupCreatedAt: string, plan: { backupRetentionDays: number }): string {
  const due = new Date(backupCreatedAt);
  due.setUTCDate(due.getUTCDate() + plan.backupRetentionDays);
  return due.toISOString();
}
```

```sql
-- migrations/0001_gdpr_retention.sql
CREATE TABLE IF NOT EXISTS gdpr_retention_class (
  id TEXT PRIMARY KEY,
  data_category TEXT NOT NULL,
  system_name TEXT NOT NULL,
  basis TEXT NOT NULL CHECK (
    basis IN ('consent', 'contract', 'legal_obligation', 'legitimate_interest', 'vital_interests', 'public_task', 'archiving_research_statistics')
  ),
  legal_reference TEXT NOT NULL DEFAULT '',
  retention_days INTEGER CHECK (retention_days IS NULL OR retention_days > 0),
  retention_criteria TEXT NOT NULL DEFAULT '',
  action TEXT NOT NULL CHECK (action IN ('delete', 'anonymize', 'pseudonymize', 'restrict')),
  backed_up INTEGER NOT NULL DEFAULT 0 CHECK (backed_up IN (0, 1)),
  backup_retention_days INTEGER NOT NULL DEFAULT 0 CHECK (backup_retention_days >= 0),
  legal_hold INTEGER NOT NULL DEFAULT 0 CHECK (legal_hold IN (0, 1)),
  effective_from TEXT NOT NULL,
  next_review_on TEXT NOT NULL,
  owner TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_gdpr_retention_class_review ON gdpr_retention_class(next_review_on);
CREATE INDEX IF NOT EXISTS idx_gdpr_retention_class_hold ON gdpr_retention_class(legal_hold);
```

## 2. Registering Retention Classes and Purge Runs

```typescript
// src/gdpr/retention-store.ts
import { validateRetentionClass, type RetentionClass } from './retention';

export async function upsertRetentionClass(item: RetentionClass, db: D1Database): Promise<void> {
  const defects = validateRetentionClass(item);
  if (defects.length > 0) {
    throw new Error(`Invalid retention class: ${defects.join(', ')}`);
  }
  await db.prepare(`
    INSERT INTO gdpr_retention_class
      (id, data_category, system_name, basis, legal_reference, retention_days,
       retention_criteria, action, backed_up, backup_retention_days, legal_hold,
       effective_from, next_review_on, owner)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12, ?13, ?14)
    ON CONFLICT(id) DO UPDATE SET
      data_category = excluded.data_category,
      system_name = excluded.system_name,
      basis = excluded.basis,
      legal_reference = excluded.legal_reference,
      retention_days = excluded.retention_days,
      retention_criteria = excluded.retention_criteria,
      action = excluded.action,
      backed_up = excluded.backed_up,
      backup_retention_days = excluded.backup_retention_days,
      legal_hold = excluded.legal_hold,
      effective_from = excluded.effective_from,
      next_review_on = excluded.next_review_on,
      owner = excluded.owner
  `).bind(
    item.id,
    item.dataCategory.trim(),
    item.systemName.trim(),
    item.basis,
    item.legalReference.trim(),
    item.retentionDays,
    item.retentionCriteria.trim(),
    item.action,
    item.backedUp ? 1 : 0,
    item.backupRetentionDays,
    item.legalHold ? 1 : 0,
    item.effectiveFrom,
    item.nextReviewOn,
    item.owner.trim(),
  ).run();
}

export interface PurgeRunInput {
  classId: string;
  runOn: string;
  scanned: number;
  purged: number;
  failed: number;
  evidenceRef: string;
}

export async function recordPurgeRun(input: PurgeRunInput, db: D1Database): Promise<void> {
  if (input.failed > 0 && !input.evidenceRef.trim()) {
    throw new Error('Record follow-up evidence for failed purge rows');
  }
  await db.prepare(`
    INSERT INTO gdpr_retention_purge_run
      (id, class_id, run_on, scanned, purged, failed, evidence_ref)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)
  `).bind(
    crypto.randomUUID(),
    input.classId,
    input.runOn,
    input.scanned,
    input.purged,
    input.failed,
    input.evidenceRef.trim(),
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_retention_purge_run (
  id TEXT PRIMARY KEY,
  class_id TEXT NOT NULL REFERENCES gdpr_retention_class(id),
  run_on TEXT NOT NULL,
  scanned INTEGER NOT NULL CHECK (scanned >= 0),
  purged INTEGER NOT NULL CHECK (purged >= 0),
  failed INTEGER NOT NULL DEFAULT 0 CHECK (failed >= 0),
  evidence_ref TEXT NOT NULL DEFAULT ''
);

CREATE INDEX IF NOT EXISTS idx_gdpr_retention_purge_class ON gdpr_retention_purge_run(class_id);
CREATE INDEX IF NOT EXISTS idx_gdpr_retention_purge_run_on ON gdpr_retention_purge_run(run_on);
```

## 3. Legal Holds and Backup Plans

```typescript
// src/gdpr/retention-hold.ts
export interface LegalHoldInput {
  id: string;
  classId: string;
  subjectKey?: string;
  holdReason: string;
  authorityRef: string;
  placedOn: string;
  reviewOn: string;
}

export async function placeLegalHold(input: LegalHoldInput, db: D1Database): Promise<void> {
  if (input.holdReason.trim().length < 10 || input.authorityRef.trim().length < 5) {
    throw new Error('Record the hold reason and authority reference');
  }
  await db.batch([
    db.prepare(`
      INSERT INTO gdpr_retention_legal_hold
        (id, class_id, subject_key, hold_reason, authority_ref, placed_on, review_on)
      VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)
    `).bind(
      input.id,
      input.classId,
      input.subjectKey ?? null,
      input.holdReason.trim(),
      input.authorityRef.trim(),
      input.placedOn,
      input.reviewOn,
    ),
    db.prepare(`
      UPDATE gdpr_retention_class SET legal_hold = 1 WHERE id = ?1
    `).bind(input.classId),
  ]);
}

export async function releaseLegalHold(
  holdId: string,
  classId: string,
  releasedOn: string,
  db: D1Database,
): Promise<void> {
  const { results } = await db.prepare(`
    UPDATE gdpr_retention_legal_hold
    SET released_on = ?1
    WHERE id = ?2 AND released_on IS NULL
    RETURNING id
  `).bind(releasedOn, holdId).all<{ id: string }>();
  if (results.length === 0) throw new Error('Active legal hold not found');

  const { results: remaining } = await db.prepare(`
    SELECT COUNT(*) AS active FROM gdpr_retention_legal_hold
    WHERE class_id = ?1 AND released_on IS NULL
  `).bind(classId).all<{ active: number }>();

  if ((remaining[0]?.active ?? 0) === 0) {
    await db.prepare(`
      UPDATE gdpr_retention_class SET legal_hold = 0 WHERE id = ?1
    `).bind(classId).run();
  }
}

export interface BackupPlanInput {
  classId: string;
  systemName: string;
  backupFrequency: string;
  backupRetentionDays: number;
  restoreDeleteProcess: string;
}

export async function recordBackupPlan(input: BackupPlanInput, db: D1Database): Promise<void> {
  if (input.restoreDeleteProcess.trim().length < 20) {
    throw new Error('Document the restore-and-delete or expiry process');
  }
  await db.batch([
    db.prepare(`
      INSERT INTO gdpr_retention_backup_plan
        (id, class_id, system_name, backup_frequency, backup_retention_days, restore_delete_process, verified_on)
      VALUES (?1, ?2, ?3, ?4, ?5, ?6, date('now'))
    `).bind(
      crypto.randomUUID(),
      input.classId,
      input.systemName.trim(),
      input.backupFrequency.trim(),
      input.backupRetentionDays,
      input.restoreDeleteProcess.trim(),
    ),
    db.prepare(`
      UPDATE gdpr_retention_class
      SET backed_up = 1, backup_retention_days = ?1
      WHERE id = ?2
    `).bind(input.backupRetentionDays, input.classId),
  ]);
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_retention_legal_hold (
  id TEXT PRIMARY KEY,
  class_id TEXT NOT NULL REFERENCES gdpr_retention_class(id),
  subject_key TEXT,
  hold_reason TEXT NOT NULL,
  authority_ref TEXT NOT NULL,
  placed_on TEXT NOT NULL,
  review_on TEXT NOT NULL,
  released_on TEXT
);

CREATE TABLE IF NOT EXISTS gdpr_retention_backup_plan (
  id TEXT PRIMARY KEY,
  class_id TEXT NOT NULL REFERENCES gdpr_retention_class(id),
  system_name TEXT NOT NULL,
  backup_frequency TEXT NOT NULL,
  backup_retention_days INTEGER NOT NULL CHECK (backup_retention_days > 0),
  restore_delete_process TEXT NOT NULL,
  verified_on TEXT
);

CREATE INDEX IF NOT EXISTS idx_gdpr_retention_hold_class ON gdpr_retention_legal_hold(class_id);
CREATE INDEX IF NOT EXISTS idx_gdpr_retention_hold_review ON gdpr_retention_legal_hold(review_on);
CREATE INDEX IF NOT EXISTS idx_gdpr_retention_backup_class ON gdpr_retention_backup_plan(class_id);
```

## 4. Review Scheduler and Runbook

```typescript
// workers/retention-review-cron.ts
interface Env {
  RETENTION_DB: D1Database;
  RETENTION_WEBHOOK_URL: string;
}

export default {
  async scheduled(_event: ScheduledEvent, env: Env): Promise<void> {
    const { results } = await env.RETENTION_DB.prepare(`
      SELECT id, data_category, system_name, owner, next_review_on
      FROM gdpr_retention_class
      WHERE julianday(next_review_on) <= julianday('now', '+30 days')
      ORDER BY next_review_on ASC
    `).all();

    if (!results.length) return;

    await fetch(env.RETENTION_WEBHOOK_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        alert: 'GDPR retention schedule review due',
        count: results.length,
        items: results,
      }),
    });
  },
} satisfies ExportedHandler<Env>;
```

```sql
-- Retention classes that are due for review but not yet reviewed
SELECT id, data_category, system_name, owner, next_review_on
FROM gdpr_retention_class
WHERE julianday(next_review_on) < julianday('now');
```

## Anti-patterns

- Declaring fixed retention periods such as "7 years" or "3 years" across a product without citing the specific Union or Member State law, or copying one jurisdiction's rule into another market.
- Using "operational necessity" or "backups" as a blanket justification for indefinite retention; backups remain personal data and need a bounded expiry or restore-and-delete process.
- Purging only the primary database while leaving read replicas, caches, search indexes, logs, analytics warehouses, object storage and backups untouched.
- Interpolating table names into SQL from a configuration map or request input; use allowlisted identifiers and parameterised queries.
- Treating pseudonymization, hashing or aggregation as automatic anonymization; assess identifiability under Recital 26 and document the method.
- Deleting data that is under a legal hold or required by a specific legal obligation, or using legal hold to avoid reviewing stale holds.
- Relying on "as long as necessary" in privacy notices without stating the period or the criteria (§ 13(2)(a)/14(2)(a)).
- Changing retention rules without versioning the schedule, updating the RoPA and privacy notice, or recording who approved the change.

## Gotchas

- Article 5(1)(e) applies to pseudonymized data too; only data that cannot identify a person by any means reasonably likely to be used is outside the GDPR.
- Article 89(1) longer storage is not a blanket exemption: it requires safeguards including data minimisation, pseudonymisation where purposes allow, and non-identifying processing where purposes can be met that way.
- Legal-obligation retention must be tied to a specific law, not a generic "tax" label; the legal reference and applicability by jurisdiction belong in the schedule.
- Retention periods in days need careful month/leap-year handling; compute deadlines in UTC and record the exact timestamp used by purge jobs.
- Backups: document the backup window, encryption, access control and restore-and-delete process; after a restore, re-run retention so expired data is not resurrected into production.
- Legal holds can cover a class or a specific subject key; releasing one hold must not clear the class flag while other active holds remain.
- A purge run that fails on some rows needs follow-up evidence; record scanned, purged and failed counts and investigate failures rather than silently retrying forever.
- Consent-withdrawal-driven deletion is event-driven: when consent is the basis, withdrawal under Article 7(3) triggers the erasure assessment rather than waiting for the regular retention date.
- If a privacy notice changes retention, update the notice version and the RoPA; prior notice or re-consent may be needed where the basis is consent or the change is incompatible.
- Aggregated analytics can support statistics purposes only with Article 89(1) safeguards and genuine irreversibility; keep the linkage risk assessment.

## Verification

```sql
-- Legal-obligation or research retention classes without a legal reference
SELECT id, data_category, basis, legal_reference
FROM gdpr_retention_class
WHERE basis IN ('legal_obligation', 'archiving_research_statistics')
  AND trim(legal_reference) = '';

-- Classes with neither retention days nor criteria
SELECT id, data_category, system_name
FROM gdpr_retention_class
WHERE retention_days IS NULL AND trim(retention_criteria) = '';

-- Backed-up classes without a backup plan
SELECT c.id, c.data_category, c.system_name
FROM gdpr_retention_class c
WHERE c.backed_up = 1
  AND NOT EXISTS (SELECT 1 FROM gdpr_retention_backup_plan b WHERE b.class_id = c.id);

-- Backup retention longer than primary retention where a fixed period exists
SELECT c.id, c.data_category, c.retention_days, c.backup_retention_days
FROM gdpr_retention_class c
WHERE c.backed_up = 1
  AND c.retention_days IS NOT NULL
  AND c.backup_retention_days > c.retention_days + 90;

-- Retention classes overdue for review
SELECT id, data_category, owner, next_review_on
FROM gdpr_retention_class
WHERE julianday(next_review_on) < julianday('now');

-- Purge runs with failures
SELECT id, class_id, run_on, scanned, purged, failed, evidence_ref
FROM gdpr_retention_purge_run
WHERE failed > 0;

-- Active legal holds past their review date
SELECT id, class_id, subject_key, authority_ref, placed_on, review_on
FROM gdpr_retention_legal_hold
WHERE released_on IS NULL AND julianday(review_on) < julianday('now');

-- Classes flagged as on legal hold with no active hold record
SELECT id, data_category
FROM gdpr_retention_class c
WHERE c.legal_hold = 1
  AND NOT EXISTS (
    SELECT 1 FROM gdpr_retention_legal_hold h
    WHERE h.class_id = c.id AND h.released_on IS NULL
  );
```

```bash
# List retention classes with fixed periods and their next review dates
npx wrangler d1 execute RETENTION_DB --command \
  "SELECT id, data_category, system_name, retention_days, next_review_on FROM gdpr_retention_class ORDER BY next_review_on"
```

## Related

- [GDPR Article 17 Erasure](gdpr-article-17-erasure.md)
- [GDPR Article 30 RoPA Automation](gdpr-article-30-ropa-automation.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Privacy Notice Template](gdpr-privacy-notice-template.md)
- [GDPR Pseudonymization vs Anonymization — Technical Controls in Workers + D1](gdpr-pseudonymization-anonymization-workers-d1.md)
- [GDPR Consent Management](gdpr-consent-management.md)
- [GDPR Article 35 DPIA High-Risk Processing Workers](gdpr-article-35-dpia-high-risk-processing-workers.md)
- [Data Classification Policy](data-classification-policy.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
- Cloudflare Workers Cron Triggers documentation: https://developers.cloudflare.com/workers/configuration/cron-triggers/
