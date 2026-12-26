# SOC 2 Type II Audit Preparation

**Date:** 2026-08-16
**Author:** the platform team
**Status:** published

## Status correction

Corrected on 2026-12-26 against the AICPA 2017 Trust Services Criteria with revised points of focus (2022), the AICPA SOC 2 guidance pages and Cloudflare D1 documentation.

Earlier revisions treated SOC 2 as a certification and stated that prospects require "SOC 2 certification", described Type II as a 6-12 month observation period as if the TSC fixed that length, presented the Trust Services Criteria categories as "Security always included", "Availability usually included" and "Privacy rarely (use GDPR instead)", published engineering control checklists as universal audit requirements (SSO/MFA on every system, quarterly access reviews, 24-hour offboarding, TLS 1.2+, specific scanning and logging tools), drew a fixed month-by-month audit timeline and a platform-accelerated timeline, compared Vanta, Drata, Secureframe and Sprinto with annual prices and integration counts, named CPA firms with $20k-$80k cost ranges, asserted that the observation period is non-negotiable at 6-12 months, and cited third-party marketing blogs as sources. None of those durations, prices, vendors, tools, firm names or fixed control requirements is stated by the AICPA TSC. SOC 2 is an examination report issued by an independent CPA firm on a service organization's system description and controls against selected Trust Services Criteria; it is not a certification. The Type 2 period is specified in the engagement, category scope is determined by the engagement and applicable criteria, and cadence, tools and control design are local choices that should be described in the system description. The card now replaces the timeline and platform comparison with an engagement, scope, readiness-control, gap, evidence-plan and readiness-assessment schema with category-scope triggers, a READY assessment guard, TypeScript helpers and six Verification SQL queries.

- **Report, not certification:** SOC 2 is an attestation report on a service organization's system description and controls against selected Trust Services Criteria. There is no certificate, certification mark or self-issued credential; buyers should be pointed to the examination report and its period.
- **Engagement-specific period:** a Type 2 engagement covers a specified period and a Type 1 engagement addresses a point in time (the as-of date). The TSC does not set a minimum, maximum or default period; the schema requires a single date for Type 1 and a start-before-end period for Type 2.
- **Category scope:** TSC paragraphs .11, .14 and .15 state that the practitioner may report on any category individually or in combination, that security is addressed in most trust services engagements and that the uncommon case where security is not addressed still requires the common criteria plus category-specific criteria and relevant aspects of the common criteria. For each selected category a complete criteria set includes the common criteria plus that category's criteria; limited non-applicability requires a rationale.
- **Local control design:** controls, ownership, evidence sources, review cadence and tooling are management's design choices that should match the system description and be tested consistently across the period. The schema tracks controls by criterion, gaps by severity, evidence plan items and readiness assessments; the `READY` guard blocks an assessment while high-severity gaps remain open, a selected category lacks an implemented or operating control, or an implemented control lacks an evidence plan item.
- **Code and evidence:** replaced the checklists and timelines with `audit_engagements`, `engagement_categories`, `readiness_controls`, `preparation_gaps`, `evidence_plan_items` and `readiness_assessments`, TypeScript helpers and six Verification SQL queries.

## Symptom / Use-case

An enterprise prospect asks for a SOC 2 report. The team has tribal knowledge about access, change and incident practices, scattered policies, no readiness record mapping criteria to controls, and no way to show which controls exist, which gaps remain and whether evidence collection is planned before fieldwork starts. Sales has also repeated the misconception that SOC 2 is a certification and that the report automatically covers six or twelve months. They need a preparation register that:

- Records the engagement type (Type 1 or Type 2), its audit period or as-of date, the auditor organisation and the selected trust services categories.
- Maps readiness controls to criteria and tracks implementation and operating status with timestamps.
- Tracks readiness gaps by severity and owner through closure.
- Plans the evidence items each implemented control will need during the engagement period.
- Records internal readiness assessments while preventing a `READY` result when high gaps or coverage blockers exist.
- Provides verification queries for category coverage, open gaps, missing evidence plans, post-period-start implementation and assessment blockers.

## Context

SOC 2 is one report type in the AICPA System and Organization Controls suite. Management prepares a system description and assertion, and an independent CPA firm performs an examination and issues a report using the AICPA 2017 Trust Services Criteria with revised points of focus (2022). The five trust services categories are security, availability, processing integrity, confidentiality and privacy. The common criteria (CC1.1-CC9.2) apply across the categories, and each additional category adds its own criteria: A1.1-A1.3 for availability, PI1.1-PI1.5 for processing integrity, C1.1-C1.2 for confidentiality and 18 privacy criteria P1.1-P8.1.

TSC paragraph .11 states that the practitioner may report on any category individually or in combination, and paragraph .14 notes that security is addressed in most trust services engagements and that, when security is included, the common criteria are suitable for evaluating the effectiveness of controls related to security. Paragraph .15 addresses the uncommon case where security is not addressed. For an added category, the complete criteria set is the common criteria plus the category's criteria. A particular criterion may be not applicable in limited circumstances, with a rationale; for example, P3.1 is unlikely to apply to a service organization that does not directly collect personal information from data subjects. Privacy criteria are an AICPA trust services category; GDPR is a legal regulation in the European Union and is not a substitute for scoping the privacy category in an engagement.

TSC paragraph .16 describes the subject matter of Type 1 and Type 2 engagements. A Type 2 SOC 2 engagement reports on the suitability of design and operating effectiveness of controls included in management's description of a service organization's system relevant to one or more trust services criteria throughout a specified period; it includes an opinion on operating effectiveness and the auditor's detailed description of tests of controls and results. A Type 1 engagement addresses the same subject matter, but the report does not contain an opinion on operating effectiveness or a detailed description of tests and results; it covers the design at a point in time. The TSC does not state a fixed period length. The period, scope, fieldwork timing, evidence requests and report delivery dates are agreed in the engagement and disclosed in the report.

Preparation is local planning, not a TSC-defined calendar. Teams often start with a gap assessment against the selected criteria, assign owners, implement missing controls and design the evidence each control will produce before fieldwork. Durations and sequencing depend on the entity's starting state and the auditor's schedule; the card avoids fixed timelines, cost ranges, vendor prices and firm names. The schema records an engagement, its categories, controls linked to criteria, gaps with owners and target dates, evidence plan items, and readiness assessments. Triggers keep control and gap criteria inside the selected category scope and guard `READY` assessments. In the schema, a Type 1 as-of date is represented as `period_start = period_end`, and a Type 2 period requires `period_end > period_start`.

The system description should match actual operation. A control that is described as operating monthly or quarterly must operate at that cadence during the period; an automated control still needs change management and failure review; evidence should show who performed the control, when, on what scope and what result followed. Readiness assessments are internal checkpoints and do not replace the auditor's examination.

## 1. Schema — Engagements, Categories, Controls, Gaps, Evidence Plan and Assessments

```sql
-- migrations/0014_soc2_type2_preparation.sql
CREATE TABLE IF NOT EXISTS audit_engagements (
  id           TEXT PRIMARY KEY,
  report_type  TEXT NOT NULL CHECK (report_type IN ('TYPE_1','TYPE_2')),
  period_start INTEGER NOT NULL,
  period_end   INTEGER NOT NULL,
  auditor_org  TEXT NOT NULL CHECK (length(trim(auditor_org)) > 0),
  status       TEXT NOT NULL CHECK (status IN ('PLANNED','IN_PROGRESS','FIELDWORK','REPORTED')),
  issued_at    INTEGER,
  created_at   INTEGER NOT NULL,
  CHECK (period_end >= period_start),
  CHECK (
    (report_type = 'TYPE_1' AND period_start = period_end)
    OR (report_type = 'TYPE_2' AND period_end > period_start)
  ),
  CHECK (
    (status = 'REPORTED' AND issued_at IS NOT NULL AND issued_at >= period_end)
    OR (status != 'REPORTED' AND issued_at IS NULL)
  )
);

CREATE TABLE IF NOT EXISTS engagement_categories (
  engagement_id TEXT NOT NULL REFERENCES audit_engagements(id),
  category      TEXT NOT NULL CHECK (
    category IN ('SECURITY','AVAILABILITY','PROCESSING_INTEGRITY','CONFIDENTIALITY','PRIVACY')
  ),
  rationale     TEXT NOT NULL CHECK (length(trim(rationale)) > 0),
  added_at      INTEGER NOT NULL,
  PRIMARY KEY (engagement_id, category)
);

CREATE TABLE IF NOT EXISTS readiness_controls (
  id                  TEXT PRIMARY KEY,
  engagement_id       TEXT NOT NULL REFERENCES audit_engagements(id),
  criterion_code      TEXT NOT NULL CHECK (length(trim(criterion_code)) > 0),
  control_ref         TEXT NOT NULL CHECK (length(trim(control_ref)) > 0),
  control_description TEXT NOT NULL CHECK (length(trim(control_description)) > 0),
  control_owner       TEXT NOT NULL CHECK (length(trim(control_owner)) > 0),
  control_kind        TEXT NOT NULL CHECK (control_kind IN ('MANUAL','AUTOMATED')),
  status              TEXT NOT NULL CHECK (
    status IN ('NOT_STARTED','IMPLEMENTED','OPERATING','RETIRED')
  ),
  implemented_at      INTEGER,
  retired_at          INTEGER,
  UNIQUE (engagement_id, control_ref),
  CHECK (
    (status = 'NOT_STARTED' AND implemented_at IS NULL AND retired_at IS NULL)
    OR (status IN ('IMPLEMENTED','OPERATING') AND implemented_at IS NOT NULL
        AND retired_at IS NULL)
    OR (status = 'RETIRED' AND retired_at IS NOT NULL
        AND (implemented_at IS NULL OR retired_at >= implemented_at))
  )
);

CREATE TABLE IF NOT EXISTS preparation_gaps (
  id              TEXT PRIMARY KEY,
  engagement_id   TEXT NOT NULL REFERENCES audit_engagements(id),
  criterion_code  TEXT NOT NULL CHECK (length(trim(criterion_code)) > 0),
  gap_description TEXT NOT NULL CHECK (length(trim(gap_description)) > 0),
  owner           TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  severity        TEXT NOT NULL CHECK (severity IN ('LOW','MEDIUM','HIGH')),
  status          TEXT NOT NULL CHECK (status IN ('OPEN','IN_PROGRESS','REMEDIATED','ACCEPTED')),
  opened_at       INTEGER NOT NULL,
  target_date     INTEGER,
  closed_at       INTEGER,
  CHECK (target_date IS NULL OR target_date >= opened_at),
  CHECK (
    (status IN ('REMEDIATED','ACCEPTED') AND closed_at IS NOT NULL
      AND closed_at >= opened_at)
    OR (status IN ('OPEN','IN_PROGRESS') AND closed_at IS NULL)
  )
);

CREATE TABLE IF NOT EXISTS evidence_plan_items (
  id                   TEXT PRIMARY KEY,
  control_id           TEXT NOT NULL REFERENCES readiness_controls(id),
  evidence_description TEXT NOT NULL CHECK (length(trim(evidence_description)) > 0),
  source_system        TEXT NOT NULL CHECK (length(trim(source_system)) > 0),
  collection_method    TEXT NOT NULL CHECK (collection_method IN ('MANUAL','AUTOMATED')),
  owner                TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  status               TEXT NOT NULL CHECK (status IN ('PENDING','READY','NOT_APPLICABLE')),
  created_at           INTEGER NOT NULL,
  UNIQUE (control_id, evidence_description, source_system)
);

CREATE TABLE IF NOT EXISTS readiness_assessments (
  id            TEXT PRIMARY KEY,
  engagement_id TEXT NOT NULL REFERENCES audit_engagements(id),
  assessed_at   INTEGER NOT NULL,
  assessor      TEXT NOT NULL CHECK (length(trim(assessor)) > 0),
  result        TEXT NOT NULL CHECK (result IN ('READY','CONDITIONAL','NOT_READY')),
  summary       TEXT NOT NULL CHECK (length(trim(summary)) > 0),
  UNIQUE (engagement_id, assessed_at)
);

CREATE TRIGGER IF NOT EXISTS trg_readiness_control_category_in_scope
BEFORE INSERT ON readiness_controls
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1
      FROM engagement_categories ec
      WHERE ec.engagement_id = NEW.engagement_id
        AND ec.category = CASE
          WHEN NEW.criterion_code GLOB 'CC[1-9]*' THEN 'SECURITY'
          WHEN NEW.criterion_code GLOB 'A1.*' THEN 'AVAILABILITY'
          WHEN NEW.criterion_code GLOB 'PI1.*' THEN 'PROCESSING_INTEGRITY'
          WHEN NEW.criterion_code GLOB 'C1.*' THEN 'CONFIDENTIALITY'
          WHEN NEW.criterion_code GLOB 'P[1-8]*' THEN 'PRIVACY'
          ELSE NULL
        END
    )
    THEN RAISE(ABORT, 'control criterion category is not in engagement scope')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_preparation_gap_category_in_scope
BEFORE INSERT ON preparation_gaps
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1
      FROM engagement_categories ec
      WHERE ec.engagement_id = NEW.engagement_id
        AND ec.category = CASE
          WHEN NEW.criterion_code GLOB 'CC[1-9]*' THEN 'SECURITY'
          WHEN NEW.criterion_code GLOB 'A1.*' THEN 'AVAILABILITY'
          WHEN NEW.criterion_code GLOB 'PI1.*' THEN 'PROCESSING_INTEGRITY'
          WHEN NEW.criterion_code GLOB 'C1.*' THEN 'CONFIDENTIALITY'
          WHEN NEW.criterion_code GLOB 'P[1-8]*' THEN 'PRIVACY'
          ELSE NULL
        END
    )
    THEN RAISE(ABORT, 'gap criterion category is not in engagement scope')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_readiness_control_identity_immutable
BEFORE UPDATE OF engagement_id, criterion_code, control_ref ON readiness_controls
BEGIN
  SELECT RAISE(ABORT, 'control engagement, criterion and reference are immutable');
END;

CREATE TRIGGER IF NOT EXISTS trg_readiness_assessment_ready_guard
BEFORE INSERT ON readiness_assessments
BEGIN
  SELECT CASE
    WHEN NEW.result = 'READY' AND (
      NOT EXISTS (
        SELECT 1 FROM engagement_categories ec
        WHERE ec.engagement_id = NEW.engagement_id
      )
      OR EXISTS (
        SELECT 1 FROM preparation_gaps g
        WHERE g.engagement_id = NEW.engagement_id
          AND g.severity = 'HIGH'
          AND g.status IN ('OPEN','IN_PROGRESS')
      )
      OR EXISTS (
        SELECT 1
        FROM engagement_categories ec
        WHERE ec.engagement_id = NEW.engagement_id
          AND NOT EXISTS (
            SELECT 1
            FROM readiness_controls c
            WHERE c.engagement_id = ec.engagement_id
              AND c.status IN ('IMPLEMENTED','OPERATING')
              AND CASE
                WHEN ec.category = 'SECURITY' THEN c.criterion_code GLOB 'CC[1-9]*'
                WHEN ec.category = 'AVAILABILITY' THEN c.criterion_code GLOB 'A1.*'
                WHEN ec.category = 'PROCESSING_INTEGRITY' THEN c.criterion_code GLOB 'PI1.*'
                WHEN ec.category = 'CONFIDENTIALITY' THEN c.criterion_code GLOB 'C1.*'
                WHEN ec.category = 'PRIVACY' THEN c.criterion_code GLOB 'P[1-8]*'
                ELSE 0
              END
          )
      )
      OR EXISTS (
        SELECT 1
        FROM readiness_controls c
        JOIN engagement_categories ec ON ec.engagement_id = c.engagement_id
        WHERE c.engagement_id = NEW.engagement_id
          AND c.status IN ('IMPLEMENTED','OPERATING')
          AND CASE
            WHEN ec.category = 'SECURITY' THEN c.criterion_code GLOB 'CC[1-9]*'
            WHEN ec.category = 'AVAILABILITY' THEN c.criterion_code GLOB 'A1.*'
            WHEN ec.category = 'PROCESSING_INTEGRITY' THEN c.criterion_code GLOB 'PI1.*'
            WHEN ec.category = 'CONFIDENTIALITY' THEN c.criterion_code GLOB 'C1.*'
            WHEN ec.category = 'PRIVACY' THEN c.criterion_code GLOB 'P[1-8]*'
            ELSE 0
          END
          AND NOT EXISTS (
            SELECT 1 FROM evidence_plan_items e
            WHERE e.control_id = c.id AND e.status != 'NOT_APPLICABLE'
          )
      )
    )
    THEN RAISE(ABORT, 'READY assessment requires high gaps closed and evidence-planned controls per selected category')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_readiness_assessments_no_update
BEFORE UPDATE ON readiness_assessments
BEGIN
  SELECT RAISE(ABORT, 'readiness_assessments is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_readiness_assessments_no_delete
BEFORE DELETE ON readiness_assessments
BEGIN
  SELECT RAISE(ABORT, 'readiness_assessments is append-only');
END;

CREATE INDEX IF NOT EXISTS idx_readiness_controls_engagement
  ON readiness_controls(engagement_id, criterion_code, status);
CREATE INDEX IF NOT EXISTS idx_preparation_gaps_engagement
  ON preparation_gaps(engagement_id, status, severity);
CREATE INDEX IF NOT EXISTS idx_evidence_plan_control
  ON evidence_plan_items(control_id, status);
CREATE INDEX IF NOT EXISTS idx_readiness_assessments_engagement
  ON readiness_assessments(engagement_id, assessed_at);
```

A Type 1 engagement uses `period_start = period_end` for its as-of date and a Type 2 engagement requires `period_end > period_start`. Controls and gaps can only reference criteria in categories selected for the engagement; the mapping uses the criterion prefix (`CC` for security, `A1` for availability, `PI1` for processing integrity, `C1` for confidentiality, `P` for privacy). A `READY` assessment requires at least one selected category, no open or in-progress high-severity gap, at least one implemented or operating control for each selected category, and at least one non-`NOT_APPLICABLE` evidence plan item for every implemented or operating control. Assessments are append-only so the readiness history cannot be rewritten.

## 2. TypeScript — Engagement, Control, Gap, Evidence Plan and Assessment Helpers

```typescript
export {};

type ReportType = 'TYPE_1' | 'TYPE_2';
type Category =
  | 'SECURITY'
  | 'AVAILABILITY'
  | 'PROCESSING_INTEGRITY'
  | 'CONFIDENTIALITY'
  | 'PRIVACY';
type ControlKind = 'MANUAL' | 'AUTOMATED';
type ControlStatus = 'NOT_STARTED' | 'IMPLEMENTED' | 'OPERATING' | 'RETIRED';
type GapSeverity = 'LOW' | 'MEDIUM' | 'HIGH';
type GapStatus = 'OPEN' | 'IN_PROGRESS' | 'REMEDIATED' | 'ACCEPTED';
type EvidenceStatus = 'PENDING' | 'READY' | 'NOT_APPLICABLE';
type AssessmentResult = 'READY' | 'CONDITIONAL' | 'NOT_READY';

interface DbResult<T> {
  results: T[];
  success: boolean;
  meta: { changes: number };
}

interface PreparedStatement {
  bind(...values: unknown[]): PreparedStatement;
  first<T = Record<string, unknown>>(): Promise<T | null>;
  all<T = Record<string, unknown>>(): Promise<{ results: T[] }>;
  run<T = Record<string, unknown>>(): Promise<DbResult<T>>;
}

interface Database {
  prepare(sql: string): PreparedStatement;
  batch<T = Record<string, unknown>>(statements: PreparedStatement[]): Promise<DbResult<T>[]>;
}

interface Env {
  DB: Database;
}

const CATEGORY_BY_PREFIX: ReadonlyArray<{ pattern: RegExp; category: Category }> = [
  { pattern: /^CC[1-9]\./, category: 'SECURITY' },
  { pattern: /^A1\./, category: 'AVAILABILITY' },
  { pattern: /^PI1\./, category: 'PROCESSING_INTEGRITY' },
  { pattern: /^C1\./, category: 'CONFIDENTIALITY' },
  { pattern: /^P[1-8]\./, category: 'PRIVACY' },
];

function requireText(value: string, field: string): string {
  const trimmed = value.trim();
  if (trimmed.length === 0) {
    throw new Error(`${field} is required`);
  }
  return trimmed;
}

function epochSeconds(): number {
  return Math.floor(Date.now() / 1000);
}

function categoryForCriterion(code: string): Category {
  const normalized = requireText(code, 'criterionCode');
  const match = CATEGORY_BY_PREFIX.find((entry) => entry.pattern.test(normalized));
  if (!match) {
    throw new Error(`unsupported criterion code: ${normalized}`);
  }
  return match.category;
}

export async function createAuditEngagement(
  env: Env,
  input: {
    reportType: ReportType;
    periodStart: number;
    periodEnd: number;
    auditorOrg: string;
    createdAt?: number;
  },
): Promise<string> {
  if (input.reportType === 'TYPE_1' && input.periodStart !== input.periodEnd) {
    throw new Error('Type 1 engagement requires periodStart equal to periodEnd (as-of date)');
  }
  if (input.reportType === 'TYPE_2' && input.periodEnd <= input.periodStart) {
    throw new Error('Type 2 engagement requires periodEnd later than periodStart');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO audit_engagements
       (id, report_type, period_start, period_end, auditor_org, status, created_at)
     VALUES (?, ?, ?, ?, ?, 'PLANNED', ?)`,
  ).bind(
    id,
    input.reportType,
    input.periodStart,
    input.periodEnd,
    requireText(input.auditorOrg, 'auditorOrg'),
    input.createdAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function addEngagementCategory(
  env: Env,
  input: { engagementId: string; category: Category; rationale: string; addedAt?: number },
): Promise<void> {
  await env.DB.prepare(
    `INSERT INTO engagement_categories (engagement_id, category, rationale, added_at)
     VALUES (?, ?, ?, ?)`,
  ).bind(
    input.engagementId,
    input.category,
    requireText(input.rationale, 'rationale'),
    input.addedAt ?? epochSeconds(),
  ).run();
}

export async function registerReadinessControl(
  env: Env,
  input: {
    engagementId: string;
    criterionCode: string;
    controlRef: string;
    description: string;
    owner: string;
    kind: ControlKind;
    status?: ControlStatus;
    implementedAt?: number | null;
    retiredAt?: number | null;
  },
): Promise<string> {
  const category = categoryForCriterion(input.criterionCode);
  const scope = await env.DB.prepare(
    `SELECT 1 AS scoped FROM engagement_categories
     WHERE engagement_id = ? AND category = ?`,
  ).bind(input.engagementId, category).first<{ scoped: number }>();
  if (!scope) {
    throw new Error(`category ${category} is not selected for this engagement`);
  }
  const status: ControlStatus = input.status ?? 'NOT_STARTED';
  const implementedAt = status === 'NOT_STARTED' ? null : input.implementedAt ?? epochSeconds();
  const retiredAt = status === 'RETIRED' ? input.retiredAt ?? epochSeconds() : null;
  if (status === 'RETIRED' && implementedAt !== null && retiredAt !== null && retiredAt < implementedAt) {
    throw new Error('retiredAt must not be earlier than implementedAt');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO readiness_controls
       (id, engagement_id, criterion_code, control_ref, control_description,
        control_owner, control_kind, status, implemented_at, retired_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    input.engagementId,
    input.criterionCode,
    requireText(input.controlRef, 'controlRef'),
    requireText(input.description, 'description'),
    requireText(input.owner, 'owner'),
    input.kind,
    status,
    implementedAt,
    retiredAt,
  ).run();
  return id;
}

export async function markControlOperating(
  env: Env,
  input: { controlId: string; at?: number },
): Promise<void> {
  const at = input.at ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE readiness_controls
     SET status = 'OPERATING', implemented_at = COALESCE(implemented_at, ?), retired_at = NULL
     WHERE id = ? AND status IN ('NOT_STARTED','IMPLEMENTED')
     RETURNING id`,
  ).bind(at, input.controlId).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('control not found or cannot transition to OPERATING');
  }
}

export async function retireControl(
  env: Env,
  input: { controlId: string; retiredAt?: number },
): Promise<void> {
  const retiredAt = input.retiredAt ?? epochSeconds();
  const row = await env.DB.prepare(
    `SELECT id, implemented_at FROM readiness_controls WHERE id = ?`,
  ).bind(input.controlId).first<{ id: string; implemented_at: number | null }>();
  if (!row) {
    throw new Error('control not found');
  }
  if (row.implemented_at !== null && retiredAt < row.implemented_at) {
    throw new Error('retiredAt must not be earlier than implementedAt');
  }
  await env.DB.prepare(
    `UPDATE readiness_controls SET status = 'RETIRED', retired_at = ?
     WHERE id = ? AND status != 'RETIRED'`,
  ).bind(retiredAt, row.id).run();
}

export async function recordPreparationGap(
  env: Env,
  input: {
    engagementId: string;
    criterionCode: string;
    description: string;
    owner: string;
    severity: GapSeverity;
    openedAt?: number;
    targetDate?: number | null;
  },
): Promise<string> {
  const category = categoryForCriterion(input.criterionCode);
  const scope = await env.DB.prepare(
    `SELECT 1 AS scoped FROM engagement_categories
     WHERE engagement_id = ? AND category = ?`,
  ).bind(input.engagementId, category).first<{ scoped: number }>();
  if (!scope) {
    throw new Error(`category ${category} is not selected for this engagement`);
  }
  const openedAt = input.openedAt ?? epochSeconds();
  if (input.targetDate !== undefined && input.targetDate !== null && input.targetDate < openedAt) {
    throw new Error('targetDate must not be earlier than openedAt');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO preparation_gaps
       (id, engagement_id, criterion_code, gap_description, owner, severity, status,
        opened_at, target_date)
     VALUES (?, ?, ?, ?, ?, ?, 'OPEN', ?, ?)`,
  ).bind(
    id,
    input.engagementId,
    input.criterionCode,
    requireText(input.description, 'description'),
    requireText(input.owner, 'owner'),
    input.severity,
    openedAt,
    input.targetDate ?? null,
  ).run();
  return id;
}

export async function closePreparationGap(
  env: Env,
  input: { gapId: string; status: 'REMEDIATED' | 'ACCEPTED'; closedAt?: number },
): Promise<void> {
  const closedAt = input.closedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE preparation_gaps
     SET status = ?, closed_at = ?
     WHERE id = ? AND status IN ('OPEN','IN_PROGRESS') AND closed_at IS NULL
     RETURNING id`,
  ).bind(input.status, closedAt, input.gapId).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('gap not found, already closed or closedAt is invalid');
  }
}

export async function addEvidencePlanItem(
  env: Env,
  input: {
    controlId: string;
    description: string;
    sourceSystem: string;
    method: 'MANUAL' | 'AUTOMATED';
    owner: string;
    status?: EvidenceStatus;
    createdAt?: number;
  },
): Promise<string> {
  const control = await env.DB.prepare(
    `SELECT id FROM readiness_controls WHERE id = ?`,
  ).bind(input.controlId).first<{ id: string }>();
  if (!control) {
    throw new Error('readiness control not found');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO evidence_plan_items
       (id, control_id, evidence_description, source_system, collection_method,
        owner, status, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    control.id,
    requireText(input.description, 'description'),
    requireText(input.sourceSystem, 'sourceSystem'),
    input.method,
    requireText(input.owner, 'owner'),
    input.status ?? 'PENDING',
    input.createdAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function recordReadinessAssessment(
  env: Env,
  input: {
    engagementId: string;
    assessor: string;
    result: AssessmentResult;
    summary: string;
    assessedAt?: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO readiness_assessments
       (id, engagement_id, assessed_at, assessor, result, summary)
     VALUES (?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    input.engagementId,
    input.assessedAt ?? epochSeconds(),
    requireText(input.assessor, 'assessor'),
    input.result,
    requireText(input.summary, 'summary'),
  ).run();
  return id;
}
```

The helpers validate date semantics and category scope before inserting, and the triggers independently enforce the same rules so a direct write cannot bypass them. `recordReadinessAssessment` inserts directly and lets the `READY` trigger abort when high gaps are open, a selected category has no implemented or operating control, or an implemented control has no evidence plan item. `recordPreparationGap` and `registerReadinessControl` check that the criterion's category is selected for the engagement, and `closePreparationGap` only closes open or in-progress gaps, setting `closed_at`. Assessments are append-only; a new checkpoint is a new row.

## 3. Verification

```sql
SELECT e.id, e.report_type, e.period_start, e.period_end, e.status, e.issued_at,
       COUNT(ec.category) AS selected_categories,
       COALESCE(GROUP_CONCAT(ec.category, ','), '') AS categories,
       CASE
         WHEN e.report_type = 'TYPE_1' AND e.period_start != e.period_end
           THEN 'TYPE1_NOT_POINT_IN_TIME'
         WHEN e.report_type = 'TYPE_2' AND e.period_end <= e.period_start
           THEN 'TYPE2_PERIOD_INVALID'
         WHEN e.status = 'REPORTED' AND e.issued_at IS NULL
           THEN 'MISSING_ISSUE_DATE'
         ELSE 'OK'
       END AS engagement_check
FROM audit_engagements e
LEFT JOIN engagement_categories ec ON ec.engagement_id = e.id
GROUP BY e.id, e.report_type, e.period_start, e.period_end, e.status, e.issued_at
ORDER BY e.period_end, e.id;
```

```sql
SELECT g.id, g.engagement_id, g.criterion_code, g.severity, g.status,
       g.owner, g.opened_at, g.target_date, g.gap_description,
       CASE
         WHEN g.target_date IS NOT NULL
          AND g.target_date < CAST(strftime('%s','now') AS INTEGER)
           THEN 1 ELSE 0
       END AS overdue
FROM preparation_gaps g
WHERE g.status IN ('OPEN','IN_PROGRESS')
ORDER BY overdue DESC,
         CASE g.severity WHEN 'HIGH' THEN 1 WHEN 'MEDIUM' THEN 2 ELSE 3 END,
         g.target_date, g.id;
```

```sql
SELECT ec.engagement_id, ec.category,
       COUNT(c.id) AS controls,
       COALESCE(SUM(CASE WHEN c.status IN ('IMPLEMENTED','OPERATING') THEN 1 ELSE 0 END), 0) AS implemented_controls,
       COALESCE(SUM(CASE
         WHEN c.status IN ('IMPLEMENTED','OPERATING')
          AND EXISTS (
            SELECT 1 FROM evidence_plan_items e
            WHERE e.control_id = c.id AND e.status != 'NOT_APPLICABLE'
          )
         THEN 1 ELSE 0 END), 0) AS evidence_planned_controls
FROM engagement_categories ec
LEFT JOIN readiness_controls c
  ON c.engagement_id = ec.engagement_id
 AND CASE
       WHEN ec.category = 'SECURITY' THEN c.criterion_code GLOB 'CC[1-9]*'
       WHEN ec.category = 'AVAILABILITY' THEN c.criterion_code GLOB 'A1.*'
       WHEN ec.category = 'PROCESSING_INTEGRITY' THEN c.criterion_code GLOB 'PI1.*'
       WHEN ec.category = 'CONFIDENTIALITY' THEN c.criterion_code GLOB 'C1.*'
       WHEN ec.category = 'PRIVACY' THEN c.criterion_code GLOB 'P[1-8]*'
       ELSE 0
     END
GROUP BY ec.engagement_id, ec.category
HAVING COUNT(c.id) = 0
    OR SUM(CASE WHEN c.status IN ('IMPLEMENTED','OPERATING') THEN 1 ELSE 0 END) = 0
    OR SUM(CASE
         WHEN c.status IN ('IMPLEMENTED','OPERATING')
          AND NOT EXISTS (
            SELECT 1 FROM evidence_plan_items e
            WHERE e.control_id = c.id AND e.status != 'NOT_APPLICABLE'
          )
         THEN 1 ELSE 0 END) > 0
ORDER BY ec.engagement_id, ec.category;
```

```sql
SELECT a.id, a.engagement_id, a.assessed_at, a.assessor, a.result,
       (SELECT COUNT(*) FROM preparation_gaps g
        WHERE g.engagement_id = a.engagement_id
          AND g.status IN ('OPEN','IN_PROGRESS')) AS open_gaps,
       (SELECT COUNT(*) FROM preparation_gaps g
        WHERE g.engagement_id = a.engagement_id
          AND g.severity = 'HIGH'
          AND g.status IN ('OPEN','IN_PROGRESS')) AS open_high_gaps,
       (SELECT COUNT(*) FROM engagement_categories ec
        WHERE ec.engagement_id = a.engagement_id) AS categories
FROM readiness_assessments a
WHERE a.result = 'READY'
  AND (
    (SELECT COUNT(*) FROM engagement_categories ec
     WHERE ec.engagement_id = a.engagement_id) = 0
    OR EXISTS (
      SELECT 1 FROM preparation_gaps g
      WHERE g.engagement_id = a.engagement_id
        AND g.severity = 'HIGH'
        AND g.status IN ('OPEN','IN_PROGRESS')
    )
  )
ORDER BY a.assessed_at;
```

```sql
SELECT c.id, c.engagement_id, c.control_ref, c.criterion_code, c.status,
       c.implemented_at, e.period_start, e.report_type,
       CASE
         WHEN c.implemented_at IS NULL THEN 'NOT_IMPLEMENTED'
         WHEN c.implemented_at > e.period_start THEN 'IMPLEMENTED_AFTER_PERIOD_START'
         ELSE 'OK'
       END AS timing_check
FROM readiness_controls c
JOIN audit_engagements e ON e.id = c.engagement_id
WHERE c.status IN ('IMPLEMENTED','OPERATING')
  AND (c.implemented_at IS NULL OR c.implemented_at > e.period_start)
ORDER BY c.engagement_id, c.control_ref;
```

```sql
SELECT c.engagement_id, c.criterion_code, c.control_ref, c.status AS control_status,
       COUNT(e.id) AS plan_items,
       SUM(CASE WHEN e.status = 'PENDING' THEN 1 ELSE 0 END) AS pending_items,
       SUM(CASE WHEN e.status = 'READY' THEN 1 ELSE 0 END) AS ready_items
FROM readiness_controls c
LEFT JOIN evidence_plan_items e ON e.control_id = c.id
WHERE c.status IN ('IMPLEMENTED','OPERATING')
GROUP BY c.engagement_id, c.criterion_code, c.control_ref, c.status
HAVING COUNT(e.id) = 0
    OR SUM(CASE WHEN e.status != 'NOT_APPLICABLE' THEN 1 ELSE 0 END) = 0
ORDER BY c.engagement_id, c.control_ref;
```

## Anti-patterns

- Calling SOC 2 a certification or promising a "SOC 2 certificate". It is an examination report issued by an independent CPA firm on a system description and controls against selected Trust Services Criteria for an agreed scope and period.
- Treating 6 or 12 months as a TSC-mandated Type 2 period. The period is specified in the engagement; customer procurement may request an annual period or a bridge letter, but those are contract expectations, not criteria.
- Repeating the category table as "Security always included" or "Privacy rarely used, use GDPR instead". TSC .11, .14 and .15 describe category selection and the security category as addressed in most engagements; privacy criteria are a trust services category and are separate from GDPR obligations.
- Copying a generic checklist (SSO/MFA everywhere, quarterly access reviews, 24-hour offboarding, TLS 1.2+, named scanning or SIEM tools) as if the TSC required it. Controls, cadence and tools are local design choices that should be described and operated consistently.
- Publishing fixed month-by-month timelines, platform prices, vendor integration counts, firm names or "$20k-$80k" cost ranges. Engagement duration, fees and auditor selection are engagement-specific and not TSC content.
- Declaring readiness `READY` while high-severity gaps are open or selected categories lack implemented controls and evidence plans. The schema guard blocks `READY` in those states; record `CONDITIONAL` or `NOT_READY` instead.

## Gotchas

- The TSC does not fix the Type 2 examination period. TSC .16 says a Type 2 engagement reports on design and operating effectiveness throughout a specified period and includes an opinion on operating effectiveness plus a detailed description of tests and results; a Type 1 report covers the same subject matter without the operating-effectiveness opinion or detailed test description. The schema represents a Type 1 as-of date by setting `period_start = period_end`.
- Category selection matters for criteria coverage: security uses the 33 common criteria; adding availability, processing integrity, confidentiality or privacy adds the respective category criteria set. A criterion may be not applicable only in limited circumstances with a rationale, such as P3.1 where the service organization does not directly collect personal information.
- The category-scope trigger derives the category from the criterion prefix. Use full criterion codes (`CC6.1`, `A1.2`, `PI1.2`, `C1.1`, `P4.1`); malformed or unknown codes are rejected because the mapping cannot be resolved.
- A `READY` assessment requires at least one selected category, no open or in-progress high-severity gaps, at least one implemented or operating control in each selected category, and a non-`NOT_APPLICABLE` evidence plan item for every implemented or operating control. The helper inserts directly and relies on the trigger to abort invalid `READY` rows.
- Type 2 controls that are implemented after the period start cannot have operated for the full period. Verification query 5 flags implemented or operating controls with `implemented_at > period_start`; document the actual implementation date and how the auditor should treat the earlier part of the period.
- The engagement `CHECK` constraint enforces that a `REPORTED` engagement has `issued_at` on or after `period_end` and non-reported engagements have no `issued_at`. Update status and `issued_at` together when the report is issued.
- Readiness assessments are append-only. Do not rewrite a prior `NOT_READY` assessment when gaps close; record a new assessment with a later `assessed_at`.
- The schema does not include auditor names, prices, vendor tools, firms or timeline durations. Those are engagement or local planning details; keep them in the engagement letter or internal plan, not in a claim about TSC requirements.

## Related

- [SOC 2 compliance overview](soc2-compliance.md)
- [SOC 2 continuous compliance](soc2-continuous-compliance.md)
- [SOC 2 evidence collection automation](soc2-evidence-collection-automation.md)
- [SOC 2 Type 1 vs Type 2 certification path](soc2-type1-vs-type2-certification-path.md)
- [SOC 2 Type II controls for engineering teams](soc2-type2-controls-engineering.md)
- [SOC 2 Type 2 controls mapping](soc2-type2-controls-mapping.md)
- [SOC 2 CC6 logical access controls](soc2-cc6-logical-access-controls.md)

## Sources

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA Trust Services Criteria resource page: https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA SOC 2 audit and assurance topic: https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2/
- AICPA SOC suite of services: https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services
- AICPA maintaining high standards for SOC engagements: https://www.aicpa-cima.com/professional-insights/video/maintaining-high-standards-for-soc-engagements
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
