# soc2-compliance

**Issue:** SOC 2 Type 2 — security + availability audit
**Date:** 2026-08-09
**Status:** documented

## Status correction

Corrected on 2026-12-26 against the AICPA 2017 Trust Services Criteria with revised points of focus (2022), the AICPA SOC 2 and SOC suite guidance pages, ISO/IEC 27001:2022 and Cloudflare D1 documentation.

Earlier revisions presented a collection of slogans and fixed checklists as if they were AICPA requirements: "SOC 2 is the B2B SaaS baseline, implement it", 64 minimum controls, a 13-phase 90-day readiness plan, a 3-4 month Type 1 process and a 3-12 month Type 2 period, 11 or more CEO-signed annual policies, MFA required on every system, quarterly access reviews with 24-hour or 4-hour termination, mandatory 1+ year tamper-proof log retention with a SIEM, fixed Critical 7-day / High 30-day / Medium 90-day patch SLAs, annual penetration testing, AES-256 / TLS 1.2+ / annual key rotation, annual tabletop and DR tests, annual background checks, cost ranges of $25k-$80k and $7k-$100k, a universal SOC 2 versus ISO 27001 lookup table and links to third-party marketing blogs. The AICPA TSC does not contain those fixed controls, timelines, tools, costs or policy counts. A SOC 2 report is an examination report issued by an independent CPA firm on a service organization's system description and controls against selected Trust Services Criteria; management designs the controls, the auditor opines on suitability of design and, for Type 2, operating effectiveness over a specified period. Points of focus such as MFA and encryption are conditional on the entity's risk mitigation strategy, and cadence, tools, retention and performance targets are local policy choices that must match the system description. The card now documents the criteria structure (33 common criteria across CC1-CC9 plus A1.1-A1.3, PI1.1-PI1.5, C1.1-C1.2 and 18 privacy criteria P1.1-P8.1), explains the Type 1 and Type 2 report differences, separates criteria from local control design and replaces the pattern catalogue with an engagement, criteria-scope, control, evidence and gap schema with verification queries.

- **Nature of SOC 2:** an AICPA attestation report on a service organization's system, not a law, certification mark or standard that an entity self-certifies. The Trust Services Criteria are the control criteria used by the auditor; controls are the entity's chosen means of meeting them.
- **Criteria counts corrected:** no "64 control minimum". The common criteria comprise 33 criteria: CC1.1-CC1.5 (5), CC2.1-CC2.3 (3), CC3.1-CC3.4 (4), CC4.1-CC4.2 (2), CC5.1-CC5.3 (3), CC6.1-CC6.8 (8), CC7.1-CC7.5 (5), CC8.1 (1) and CC9.1-CC9.2 (2). Category-specific criteria are A1.1-A1.3 for availability, PI1.1-PI1.5 for processing integrity, C1.1-C1.2 for confidentiality and 18 privacy criteria P1.1-P8.1.
- **Report types corrected:** Type 1 covers the suitability of design of controls relevant to selected criteria at a point in time and does not contain an opinion on operating effectiveness or detailed tests of controls; Type 2 covers suitability of design and operating effectiveness throughout a specified period, includes an opinion on operating effectiveness and a detailed description of the auditor's tests and results. The TSC does not fix the period at 3-12 months or three to four months.
- **Categories corrected:** the practitioner may report on any category or combination; a complete set consists of common criteria plus the category-specific criteria, and all criteria for a category are usually addressed, with limited circumstances where a particular criterion is not applicable. Security is addressed in most engagements, and when security is not addressed the complete set includes the common criteria, the category-specific criteria and common criteria aspects affecting that category.
- **Local practices separated:** MFA, encryption, periodic reviews, scans, incident response, recovery testing, vendor assessment and change control are points of focus or financial/contractual expectations when required; fixed cadences, algorithms, retention periods, tools, costs and policy counts are not AICPA mandates. Cost ranges and the 60% ISO 27001 overlap claim were removed; obtain scoped quotes and compare scope, period and criteria.
- **Code and evidence:** replaced the pattern catalogue with an engagement readiness schema (`soc2_engagements`, `soc2_criteria_scope`, `soc2_controls`, `soc2_evidence_items`, `soc2_gaps_actions`), TypeScript helpers for engagement validation, criteria coverage, controls, SHA-256 evidence collection and gap closure, and six Verification SQL queries.

## Symptom / Use-case

An enterprise customer sends a security questionnaire asking for a SOC 2 Type 2 report. The team has a shared drive of policies, an old checklist claiming "64 controls done", screenshots without dates and a spreadsheet listing a 90-day certification sprint copied from a blog. Nobody can state which Trust Services Criteria are in scope, which report type the customer needs, what period the report covers, which controls map to each criterion, whether evidence falls inside the period, or which gaps remain open. You need:

- An engagement register that validates Type 1 as-of-date versus Type 2 period bounds and records the system description version and auditor reference.
- A criteria scope table that records each criterion in scope or excluded with a written rationale and validates category and criterion formatting.
- Controls linked to in-scope criteria, evidence items with SHA-256 digests and collection windows, and a gap/action tracker.
- Verification queries that find scope mismatches, controls without in-period evidence, invalid evidence digests or ranges and incomplete gap closures.

## Context

SOC 2 is one report type in the AICPA System and Organization Controls suite. A service organization's management prepares a system description and assertion, and an independent CPA firm performs an examination and issues a report. The AICPA 2017 Trust Services Criteria with revised points of focus (2022) provides the criteria. The report is used by customers and their auditors to evaluate controls at the service organization; it is not a certification that the entity can self-issue, and SOC 3 is a shorter general-use report that also contains an opinion on operating effectiveness but no detailed test description. SOC 1 addresses controls at a service organization relevant to user entities' internal control over financial reporting and is a separate engagement from SOC 2. SOC for Cybersecurity and SOC for Supply Chain are also separate examination types.

### Criteria structure

The criteria are grouped into five categories. The common criteria apply across the trust services categories, and the category-specific criteria are added for the additional categories selected.

| Category | Criteria | Complete set for the category |
|---|---|---|
| Security | CC1.1-CC9.2 (33 common criteria) | Common criteria |
| Availability | A1.1-A1.3 (3) | Common criteria plus A1 series |
| Processing integrity | PI1.1-PI1.5 (5) | Common criteria plus PI1 series |
| Confidentiality | C1.1-C1.2 (2) | Common criteria plus C1 series |
| Privacy | P1.1-P8.1 (18) | Common criteria plus P series |

The common criteria span control environment (CC1), communication and information (CC2), risk assessment (CC3), monitoring activities (CC4), control activities (CC5), logical and physical access controls (CC6), system operations (CC7), change management (CC8) and risk mitigation (CC9). They are outcomes, not a checklist of 64 controls; an entity designs controls to satisfy the criteria and the auditor tests those controls. Paragraphs .10 and .11 of the TSC describe the complete set and state that the practitioner may report on any category individually or in combination and that, for each category addressed, all criteria for that category are usually addressed; in limited circumstances a particular criterion may not be relevant to the services provided and consequently not applicable, with a rationale such as P3.1 for an entity that does not directly collect personal information. Paragraph .14 notes that security is addressed in most trust services engagements; paragraph .15 addresses the uncommon case where security is not addressed and still requires the common criteria plus the category-specific criteria and aspects affecting that category.

### Type 1 and Type 2 reports

The AICPA TSC paragraph .16 describes the subject matter of a SOC 2 examination:

- A Type 2 SOC 2 engagement reports on the suitability of design and operating effectiveness of controls included in management's description of a service organization's system relevant to one or more trust services criteria over security, availability, processing integrity, confidentiality or privacy throughout a specified period. It includes an opinion on the operating effectiveness of controls and a detailed description of the service auditor's tests of controls and results.
- A Type 1 SOC 2 engagement addresses the same subject matter as Type 2, but the report does not contain an opinion on the operating effectiveness of controls nor a detailed description of tests of controls and results. It reports on suitability of design at a point in time (the as-of date).

The TSC does not state a minimum or maximum length for the Type 2 period; the period is specified in the engagement and disclosed in the report. A customer may require a particular period or a bridge letter for time after the report period; those are contractual expectations, not TSC rules.

### Local control choices and boundaries

Points of focus are characteristics that may help meet a criterion. For example, CC6.1 lists multifactor authentication and encryption "when such protections are deemed appropriate based on its risk mitigation strategy"; CC7.2 lists logging of unusual system activities; CC7.4 lists incident roles, containment, communication and periodic evaluation; CC8.1 lists testing prior to production and segregation of responsibilities; A1.3 lists periodic recovery plan testing and backup integrity testing. The TSC does not prescribe a specific MFA product, encryption algorithm, TLS version, key rotation interval, SIEM product, vulnerability scanner, one-year log retention, quarterly review cadence, 24-hour termination window, 30/90-day patch SLA, annual penetration test, annual tabletop exercise, background check renewal or CEO signature on each policy. Those choices belong in management's control descriptions and system description, and they should be tested consistently over the period if presented as controls.

Evidence is not a fixed checklist either. For a Type 2 readiness effort, retain the artifacts that show the described controls operated during the specified period: approvals, tickets, logs, review decisions, screenshots with timestamps, test results and reconciliations. A SHA-256 digest of the exact artifact bytes, collector identity, collection time and applicable period make the evidence index tamper-evident and verifiable. The auditor determines sampling and testing; the entity should not claim that a screenshot, a certificate or a policy document alone is a SOC 2 report.

ISO/IEC 27001:2022 is a certifiable management system standard; SOC 2 is an attestation report against the AICPA Trust Services Criteria. They overlap in topic but have different governance, scope, evidence and report mechanisms, and no official ISO or AICPA source publishes a fixed overlap percentage. Contracts, customer due diligence, industry regulation or a government authorization program such as FedRAMP determine whether one, both or another assurance mechanism is needed.

## 1. Schema — Engagements, Criteria Scope, Controls, Evidence and Gap Actions

The schema validates report-type date shapes, ties controls to in-scope criteria through a composite foreign key and trigger, stores evidence with a 64-character lowercase SHA-256 digest and optional evidence period bounded by the engagement period, and tracks gaps with closure evidence. All timestamps are Unix seconds. D1 rejects SQL transaction-control statements through bindings; use `batch()` for multi-statement atomic writes and check `RETURNING` or `meta.changes`.

```sql
-- migrations/0010_soc2_readiness.sql
CREATE TABLE IF NOT EXISTS soc2_engagements (
  id                         TEXT PRIMARY KEY,
  label                      TEXT NOT NULL CHECK (length(trim(label)) > 0),
  report_type                TEXT NOT NULL CHECK (report_type IN ('TYPE_1','TYPE_2')),
  as_of_date                 INTEGER,
  period_start               INTEGER,
  period_end                 INTEGER,
  status                     TEXT NOT NULL CHECK (status IN ('PLANNING','FIELDWORK','REPORT_ISSUED')),
  auditor_ref                TEXT,
  system_description_version TEXT NOT NULL CHECK (length(trim(system_description_version)) > 0),
  created_at                 INTEGER NOT NULL,
  CHECK (
    (report_type = 'TYPE_1' AND as_of_date IS NOT NULL AND period_start IS NULL AND period_end IS NULL)
    OR (report_type = 'TYPE_2' AND as_of_date IS NULL AND period_start IS NOT NULL
        AND period_end IS NOT NULL AND period_end > period_start)
  ),
  CHECK (
    status != 'REPORT_ISSUED'
    OR (auditor_ref IS NOT NULL AND length(trim(auditor_ref)) > 0)
  )
);

CREATE TABLE IF NOT EXISTS soc2_criteria_scope (
  engagement_id       TEXT NOT NULL REFERENCES soc2_engagements(id),
  category            TEXT NOT NULL CHECK (
    category IN ('SECURITY','AVAILABILITY','PROCESSING_INTEGRITY','CONFIDENTIALITY','PRIVACY')
  ),
  criterion_code      TEXT NOT NULL,
  in_scope            INTEGER NOT NULL CHECK (in_scope IN (0,1)),
  exclusion_rationale TEXT,
  PRIMARY KEY (engagement_id, criterion_code),
  CHECK (
    (in_scope = 1 AND exclusion_rationale IS NULL)
    OR (in_scope = 0 AND exclusion_rationale IS NOT NULL
        AND length(trim(exclusion_rationale)) > 0)
  ),
  CHECK (
    (category = 'SECURITY' AND criterion_code GLOB 'CC[1-9].*')
    OR (category = 'AVAILABILITY' AND criterion_code GLOB 'A1.*')
    OR (category = 'PROCESSING_INTEGRITY' AND criterion_code GLOB 'PI1.*')
    OR (category = 'CONFIDENTIALITY' AND criterion_code GLOB 'C1.*')
    OR (category = 'PRIVACY' AND criterion_code GLOB 'P[0-9]*')
  )
);

CREATE TABLE IF NOT EXISTS soc2_controls (
  id              TEXT PRIMARY KEY,
  engagement_id   TEXT NOT NULL REFERENCES soc2_engagements(id),
  criterion_code  TEXT NOT NULL,
  title           TEXT NOT NULL CHECK (length(trim(title)) > 0),
  description     TEXT NOT NULL CHECK (length(trim(description)) > 0),
  control_owner   TEXT NOT NULL CHECK (length(trim(control_owner)) > 0),
  control_type    TEXT NOT NULL CHECK (control_type IN ('PREVENTIVE','DETECTIVE','CORRECTIVE')),
  frequency       TEXT NOT NULL CHECK (
    frequency IN ('CONTINUOUS','DAILY','WEEKLY','MONTHLY','QUARTERLY','ANNUAL','EVENT_DRIVEN')
  ),
  evidence_source TEXT NOT NULL CHECK (length(trim(evidence_source)) > 0),
  status          TEXT NOT NULL CHECK (status IN ('DESIGNED','IMPLEMENTED','OPERATING','DEFICIENT')),
  created_at      INTEGER NOT NULL,
  UNIQUE (engagement_id, criterion_code, title),
  FOREIGN KEY (engagement_id, criterion_code)
    REFERENCES soc2_criteria_scope(engagement_id, criterion_code)
);

CREATE TRIGGER IF NOT EXISTS trg_soc2_controls_in_scope
BEFORE INSERT ON soc2_controls
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1
      FROM soc2_criteria_scope s
      WHERE s.engagement_id = NEW.engagement_id
        AND s.criterion_code = NEW.criterion_code
        AND s.in_scope = 1
    )
    THEN RAISE(ABORT, 'control criterion must be in scope for the engagement')
  END;
END;

CREATE TABLE IF NOT EXISTS soc2_evidence_items (
  id           TEXT PRIMARY KEY,
  control_id   TEXT NOT NULL REFERENCES soc2_controls(id),
  collected_at INTEGER NOT NULL,
  period_start INTEGER,
  period_end   INTEGER,
  sha256       TEXT NOT NULL CHECK (length(sha256) = 64 AND sha256 NOT GLOB '*[^0-9a-f]*'),
  source_ref   TEXT NOT NULL CHECK (length(trim(source_ref)) > 0),
  collector    TEXT NOT NULL CHECK (length(trim(collector)) > 0),
  description  TEXT NOT NULL CHECK (length(trim(description)) > 0),
  CHECK (
    (period_start IS NULL AND period_end IS NULL)
    OR (period_start IS NOT NULL AND period_end IS NOT NULL AND period_end >= period_start)
  ),
  UNIQUE (control_id, source_ref, sha256)
);

CREATE TRIGGER IF NOT EXISTS trg_soc2_evidence_no_update
BEFORE UPDATE ON soc2_evidence_items
BEGIN
  SELECT RAISE(ABORT, 'soc2_evidence_items is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_soc2_evidence_no_delete
BEFORE DELETE ON soc2_evidence_items
BEGIN
  SELECT RAISE(ABORT, 'soc2_evidence_items is append-only');
END;

CREATE TABLE IF NOT EXISTS soc2_gaps_actions (
  id           TEXT PRIMARY KEY,
  engagement_id TEXT NOT NULL REFERENCES soc2_engagements(id),
  control_id   TEXT REFERENCES soc2_controls(id),
  description  TEXT NOT NULL CHECK (length(trim(description)) > 0),
  severity     TEXT NOT NULL CHECK (severity IN ('HIGH','MEDIUM','LOW')),
  owner        TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  due_at       INTEGER,
  status       TEXT NOT NULL CHECK (status IN ('OPEN','IN_PROGRESS','CLOSED')),
  resolution   TEXT,
  closed_by    TEXT,
  created_at   INTEGER NOT NULL,
  closed_at    INTEGER,
  CHECK (
    (status = 'CLOSED' AND closed_at IS NOT NULL AND closed_by IS NOT NULL
      AND length(trim(closed_by)) > 0 AND resolution IS NOT NULL AND length(trim(resolution)) > 0)
    OR (status != 'CLOSED' AND closed_at IS NULL AND closed_by IS NULL AND resolution IS NULL)
  ),
  CHECK (closed_at IS NULL OR closed_at >= created_at)
);

CREATE INDEX IF NOT EXISTS idx_soc2_scope_category
  ON soc2_criteria_scope(engagement_id, category, in_scope);
CREATE INDEX IF NOT EXISTS idx_soc2_controls_criterion
  ON soc2_controls(engagement_id, criterion_code);
CREATE INDEX IF NOT EXISTS idx_soc2_evidence_control
  ON soc2_evidence_items(control_id, collected_at);
CREATE INDEX IF NOT EXISTS idx_soc2_gaps_engagement
  ON soc2_gaps_actions(engagement_id, status, due_at);
```

`FOREIGN KEY (engagement_id, criterion_code) REFERENCES soc2_criteria_scope (engagement_id, criterion_code)` prevents a control from referencing a criterion row that does not exist for the engagement, and the `trg_soc2_controls_in_scope` trigger prevents referencing a criterion marked `in_scope = 0`. A composite primary key on scope also prevents duplicate rows for the same criterion. The evidence digest check accepts only 64 lowercase hexadecimal characters, and evidence rows are append-only.

## 2. TypeScript — Engagement Validation, Criteria Coverage, Controls, Evidence and Gaps

`CRITERIA_BY_CATEGORY` contains the 33 common criteria and the category-specific criteria published in the AICPA TSC. `assertCriteriaCoverage` requires a scope row for every criterion in every selected category and in the common criteria set (because the common criteria are part of the complete criteria set for every category); rows marked out of scope must carry a rationale, allowing the limited-circumstance treatment described in TSC .11. The `recordEvidence` helper enforces local period policy: Type 2 evidence must be collected within the engagement period and any evidence period must sit inside it; Type 1 evidence must be collected on or before the as-of date and uses no period range.

```typescript
export {};

type Category = 'SECURITY' | 'AVAILABILITY' | 'PROCESSING_INTEGRITY' | 'CONFIDENTIALITY' | 'PRIVACY';
type ReportType = 'TYPE_1' | 'TYPE_2';
type ControlStatus = 'DESIGNED' | 'IMPLEMENTED' | 'OPERATING' | 'DEFICIENT';
type ControlType = 'PREVENTIVE' | 'DETECTIVE' | 'CORRECTIVE';
type Frequency = 'CONTINUOUS' | 'DAILY' | 'WEEKLY' | 'MONTHLY' | 'QUARTERLY' | 'ANNUAL' | 'EVENT_DRIVEN';

const CRITERIA_BY_CATEGORY: Record<Category, readonly string[]> = {
  SECURITY: [
    'CC1.1', 'CC1.2', 'CC1.3', 'CC1.4', 'CC1.5',
    'CC2.1', 'CC2.2', 'CC2.3',
    'CC3.1', 'CC3.2', 'CC3.3', 'CC3.4',
    'CC4.1', 'CC4.2',
    'CC5.1', 'CC5.2', 'CC5.3',
    'CC6.1', 'CC6.2', 'CC6.3', 'CC6.4', 'CC6.5', 'CC6.6', 'CC6.7', 'CC6.8',
    'CC7.1', 'CC7.2', 'CC7.3', 'CC7.4', 'CC7.5',
    'CC8.1',
    'CC9.1', 'CC9.2',
  ],
  AVAILABILITY: ['A1.1', 'A1.2', 'A1.3'],
  PROCESSING_INTEGRITY: ['PI1.1', 'PI1.2', 'PI1.3', 'PI1.4', 'PI1.5'],
  CONFIDENTIALITY: ['C1.1', 'C1.2'],
  PRIVACY: [
    'P1.1', 'P2.1', 'P3.1', 'P3.2',
    'P4.1', 'P4.2', 'P4.3',
    'P5.1', 'P5.2',
    'P6.1', 'P6.2', 'P6.3', 'P6.4', 'P6.5', 'P6.6', 'P6.7',
    'P7.1', 'P8.1',
  ],
};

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

function isCategory(value: string): value is Category {
  return Object.prototype.hasOwnProperty.call(CRITERIA_BY_CATEGORY, value);
}

async function sha256Hex(content: string): Promise<string> {
  const bytes = new TextEncoder().encode(content);
  const hash = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(hash), (byte) =>
    byte.toString(16).padStart(2, '0'),
  ).join('');
}

export async function createEngagement(
  env: Env,
  input: {
    label: string;
    reportType: ReportType;
    asOfDate?: number | null;
    periodStart?: number | null;
    periodEnd?: number | null;
    systemDescriptionVersion: string;
    auditorRef?: string | null;
    createdAt?: number;
  },
): Promise<string> {
  const asOfDate = input.asOfDate ?? null;
  const periodStart = input.periodStart ?? null;
  const periodEnd = input.periodEnd ?? null;

  if (input.reportType === 'TYPE_1') {
    if (asOfDate === null || periodStart !== null || periodEnd !== null) {
      throw new Error('Type 1 engagement requires asOfDate and no period bounds');
    }
  } else {
    if (asOfDate !== null || periodStart === null || periodEnd === null) {
      throw new Error('Type 2 engagement requires periodStart and periodEnd and no asOfDate');
    }
    if (periodEnd <= periodStart) {
      throw new Error('Type 2 periodEnd must be later than periodStart');
    }
  }

  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO soc2_engagements
       (id, label, report_type, as_of_date, period_start, period_end, status,
        auditor_ref, system_description_version, created_at)
     VALUES (?, ?, ?, ?, ?, ?, 'PLANNING', ?, ?, ?)`,
  ).bind(
    id,
    requireText(input.label, 'label'),
    input.reportType,
    asOfDate,
    periodStart,
    periodEnd,
    input.auditorRef ?? null,
    requireText(input.systemDescriptionVersion, 'systemDescriptionVersion'),
    input.createdAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function setCriteriaScope(
  env: Env,
  input: {
    engagementId: string;
    category: string;
    criterionCode: string;
    inScope: boolean;
    exclusionRationale?: string | null;
  },
): Promise<void> {
  if (!isCategory(input.category)) {
    throw new Error('category is not a trust services category');
  }
  const code = requireText(input.criterionCode, 'criterionCode');
  if (!CRITERIA_BY_CATEGORY[input.category].includes(code)) {
    throw new Error(`${code} is not a ${input.category} criterion`);
  }
  const rationale = input.inScope ? null : requireText(input.exclusionRationale ?? '', 'exclusionRationale');
  await env.DB.prepare(
    `INSERT INTO soc2_criteria_scope
       (engagement_id, category, criterion_code, in_scope, exclusion_rationale)
     VALUES (?, ?, ?, ?, ?)
     ON CONFLICT(engagement_id, criterion_code) DO UPDATE SET
       category = excluded.category,
       in_scope = excluded.in_scope,
       exclusion_rationale = excluded.exclusion_rationale`,
  ).bind(input.engagementId, input.category, code, input.inScope ? 1 : 0, rationale).run();
}

export async function assertCriteriaCoverage(
  env: Env,
  engagementId: string,
): Promise<{ categories: Category[]; criteriaCount: number }> {
  const rows = await env.DB.prepare(
    `SELECT category, criterion_code, in_scope
     FROM soc2_criteria_scope
     WHERE engagement_id = ?`,
  ).bind(engagementId).all<{
    category: Category;
    criterion_code: string;
    in_scope: number;
  }>();

  const selected = new Set<Category>();
  const present = new Set<string>();
  for (const row of rows.results) {
    present.add(row.criterion_code);
    if (row.in_scope === 1) {
      if (!isCategory(row.category)) {
        throw new Error(`unrecognized category ${row.category}`);
      }
      selected.add(row.category);
    }
  }

  if (selected.size === 0) {
    throw new Error('at least one criterion must be in scope');
  }

  const required = new Set<Category>(selected);
  required.add('SECURITY');
  const missing: string[] = [];
  let criteriaCount = 0;
  for (const category of required) {
    for (const code of CRITERIA_BY_CATEGORY[category]) {
      criteriaCount += 1;
      if (!present.has(code)) {
        missing.push(code);
      }
    }
  }

  if (missing.length > 0) {
    throw new Error(`criteria scope is incomplete: ${missing.join(', ')}`);
  }

  return { categories: Array.from(selected), criteriaCount };
}

export async function registerControl(
  env: Env,
  input: {
    engagementId: string;
    criterionCode: string;
    title: string;
    description: string;
    controlOwner: string;
    controlType: ControlType;
    frequency: Frequency;
    evidenceSource: string;
    status?: ControlStatus;
    createdAt?: number;
  },
): Promise<string> {
  const criterionCode = requireText(input.criterionCode, 'criterionCode');
  const scope = await env.DB.prepare(
    `SELECT in_scope FROM soc2_criteria_scope
     WHERE engagement_id = ? AND criterion_code = ?`,
  ).bind(input.engagementId, criterionCode).first<{ in_scope: number }>();
  if (!scope || scope.in_scope !== 1) {
    throw new Error('criterion must be in scope for the engagement');
  }

  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO soc2_controls
       (id, engagement_id, criterion_code, title, description, control_owner,
        control_type, frequency, evidence_source, status, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    input.engagementId,
    criterionCode,
    requireText(input.title, 'title'),
    requireText(input.description, 'description'),
    requireText(input.controlOwner, 'controlOwner'),
    input.controlType,
    input.frequency,
    requireText(input.evidenceSource, 'evidenceSource'),
    input.status ?? 'DESIGNED',
    input.createdAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function recordEvidence(
  env: Env,
  input: {
    controlId: string;
    content: string;
    sourceRef: string;
    collector: string;
    description: string;
    collectedAt?: number;
    periodStart?: number | null;
    periodEnd?: number | null;
  },
): Promise<{ evidenceId: string; sha256: string }> {
  const control = await env.DB.prepare(
    `SELECT c.id, c.engagement_id, e.report_type, e.as_of_date, e.period_start, e.period_end
     FROM soc2_controls c
     JOIN soc2_engagements e ON e.id = c.engagement_id
     WHERE c.id = ?`,
  ).bind(input.controlId).first<{
    id: string;
    engagement_id: string;
    report_type: ReportType;
    as_of_date: number | null;
    period_start: number | null;
    period_end: number | null;
  }>();
  if (!control) {
    throw new Error('control not found');
  }

  const collectedAt = input.collectedAt ?? epochSeconds();
  const periodStart = input.periodStart ?? null;
  const periodEnd = input.periodEnd ?? null;

  if ((periodStart === null) !== (periodEnd === null)) {
    throw new Error('periodStart and periodEnd must be supplied together');
  }
  if (periodStart !== null && periodEnd !== null && periodEnd < periodStart) {
    throw new Error('periodEnd must not be earlier than periodStart');
  }

  if (control.report_type === 'TYPE_2') {
    if (control.period_start === null || control.period_end === null) {
      throw new Error('Type 2 engagement period is missing');
    }
    if (collectedAt < control.period_start || collectedAt > control.period_end) {
      throw new Error('evidence must be collected inside the Type 2 engagement period');
    }
    if (
      periodStart !== null
      && periodEnd !== null
      && (periodStart < control.period_start || periodEnd > control.period_end)
    ) {
      throw new Error('evidence period must sit inside the Type 2 engagement period');
    }
  } else {
    if (control.as_of_date === null) {
      throw new Error('Type 1 as-of date is missing');
    }
    if (periodStart !== null || periodEnd !== null) {
      throw new Error('Type 1 evidence is point-in-time and must not have a period range');
    }
    if (collectedAt > control.as_of_date) {
      throw new Error('Type 1 evidence must be collected on or before the as-of date');
    }
  }

  const digest = await sha256Hex(input.content);
  if (!/^[0-9a-f]{64}$/.test(digest)) {
    throw new Error('SHA-256 digest is malformed');
  }
  const evidenceId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO soc2_evidence_items
       (id, control_id, collected_at, period_start, period_end, sha256,
        source_ref, collector, description)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    evidenceId,
    control.id,
    collectedAt,
    periodStart,
    periodEnd,
    digest,
    requireText(input.sourceRef, 'sourceRef'),
    requireText(input.collector, 'collector'),
    requireText(input.description, 'description'),
  ).run();
  return { evidenceId, sha256: digest };
}

export async function openGap(
  env: Env,
  input: {
    engagementId: string;
    controlId?: string | null;
    description: string;
    severity: 'HIGH' | 'MEDIUM' | 'LOW';
    owner: string;
    dueAt?: number | null;
    createdAt?: number;
  },
): Promise<string> {
  if (input.controlId) {
    const control = await env.DB.prepare(
      `SELECT engagement_id FROM soc2_controls WHERE id = ?`,
    ).bind(input.controlId).first<{ engagement_id: string }>();
    if (!control || control.engagement_id !== input.engagementId) {
      throw new Error('control does not belong to the engagement');
    }
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO soc2_gaps_actions
       (id, engagement_id, control_id, description, severity, owner, due_at, status, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, 'OPEN', ?)`,
  ).bind(
    id,
    input.engagementId,
    input.controlId ?? null,
    requireText(input.description, 'description'),
    input.severity,
    requireText(input.owner, 'owner'),
    input.dueAt ?? null,
    input.createdAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function closeGap(
  env: Env,
  input: {
    gapId: string;
    resolution: string;
    closedBy: string;
    closedAt?: number;
  },
): Promise<void> {
  const closedAt = input.closedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE soc2_gaps_actions
     SET status = 'CLOSED', resolution = ?, closed_by = ?, closed_at = ?
     WHERE id = ? AND status != 'CLOSED'
     RETURNING id`,
  ).bind(
    requireText(input.resolution, 'resolution'),
    requireText(input.closedBy, 'closedBy'),
    closedAt,
    input.gapId,
  ).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('gap not found or already closed');
  }
}
```

The evidence helper checks the engagement period before hashing, and the schema digest check plus the append-only triggers ensure imported rows cannot silently change. `assertCriteriaCoverage` is a readiness check, not an assertion about audit scope; document any in-scope or out-of-scope decision and let the auditor confirm the final criteria and system description.

## 3. Verification

```sql
SELECT id, label, report_type, as_of_date, period_start, period_end,
       status, auditor_ref, system_description_version
FROM soc2_engagements
WHERE (report_type = 'TYPE_1' AND (as_of_date IS NULL OR period_start IS NOT NULL OR period_end IS NOT NULL))
   OR (report_type = 'TYPE_2' AND (as_of_date IS NOT NULL OR period_start IS NULL OR period_end IS NULL OR period_end <= period_start))
   OR (status = 'REPORT_ISSUED' AND (auditor_ref IS NULL OR length(trim(auditor_ref)) = 0))
ORDER BY created_at;
```

```sql
SELECT engagement_id, category, criterion_code, in_scope, exclusion_rationale
FROM soc2_criteria_scope
WHERE (category = 'SECURITY' AND criterion_code NOT GLOB 'CC[1-9].*')
   OR (category = 'AVAILABILITY' AND criterion_code NOT GLOB 'A1.*')
   OR (category = 'PROCESSING_INTEGRITY' AND criterion_code NOT GLOB 'PI1.*')
   OR (category = 'CONFIDENTIALITY' AND criterion_code NOT GLOB 'C1.*')
   OR (category = 'PRIVACY' AND criterion_code NOT GLOB 'P[0-9]*')
   OR (in_scope = 0 AND (exclusion_rationale IS NULL OR length(trim(exclusion_rationale)) = 0))
ORDER BY engagement_id, category, criterion_code;
```

```sql
SELECT c.id, c.engagement_id, c.criterion_code, c.title, c.status,
       COALESCE(s.in_scope, 0) AS criteria_in_scope
FROM soc2_controls c
LEFT JOIN soc2_criteria_scope s
  ON s.engagement_id = c.engagement_id
 AND s.criterion_code = c.criterion_code
WHERE s.criterion_code IS NULL
   OR s.in_scope != 1
ORDER BY c.engagement_id, c.criterion_code, c.id;
```

```sql
SELECT c.id, c.engagement_id, c.criterion_code, c.title, c.status,
       e.report_type, e.period_start, e.period_end, e.as_of_date
FROM soc2_controls c
JOIN soc2_engagements e ON e.id = c.engagement_id
WHERE c.status = 'OPERATING'
  AND NOT EXISTS (
    SELECT 1
    FROM soc2_evidence_items ev
    WHERE ev.control_id = c.id
      AND (
        (e.report_type = 'TYPE_2'
          AND ev.collected_at >= e.period_start
          AND ev.collected_at <= e.period_end)
        OR (e.report_type = 'TYPE_1'
          AND ev.collected_at <= e.as_of_date)
      )
  )
ORDER BY e.id, c.id;
```

```sql
SELECT ev.id, ev.control_id, ev.collected_at, ev.period_start, ev.period_end,
       ev.sha256, ev.source_ref,
       CASE
         WHEN length(ev.sha256) != 64 OR ev.sha256 GLOB '*[^0-9a-f]*' THEN 'BAD_DIGEST'
         WHEN ev.period_start IS NOT NULL AND ev.period_end IS NOT NULL
              AND ev.period_end < ev.period_start THEN 'BAD_RANGE'
         WHEN e.report_type = 'TYPE_2'
              AND (ev.collected_at < e.period_start OR ev.collected_at > e.period_end)
           THEN 'OUTSIDE_PERIOD'
         WHEN e.report_type = 'TYPE_1' AND ev.collected_at > e.as_of_date
           THEN 'AFTER_AS_OF'
         WHEN e.report_type = 'TYPE_2'
              AND ev.period_start IS NOT NULL AND ev.period_end IS NOT NULL
              AND (ev.period_start < e.period_start OR ev.period_end > e.period_end)
           THEN 'EVIDENCE_RANGE_OUTSIDE_ENGAGEMENT'
         ELSE NULL
       END AS issue
FROM soc2_evidence_items ev
JOIN soc2_controls c ON c.id = ev.control_id
JOIN soc2_engagements e ON e.id = c.engagement_id
WHERE length(ev.sha256) != 64
   OR ev.sha256 GLOB '*[^0-9a-f]*'
   OR (ev.period_start IS NOT NULL AND ev.period_end IS NOT NULL
       AND ev.period_end < ev.period_start)
   OR (e.report_type = 'TYPE_2'
       AND (ev.collected_at < e.period_start OR ev.collected_at > e.period_end))
   OR (e.report_type = 'TYPE_1' AND ev.collected_at > e.as_of_date)
   OR (e.report_type = 'TYPE_2'
       AND ev.period_start IS NOT NULL AND ev.period_end IS NOT NULL
       AND (ev.period_start < e.period_start OR ev.period_end > e.period_end))
ORDER BY ev.id;
```

```sql
SELECT g.id, g.engagement_id, g.control_id, g.severity, g.owner, g.due_at, g.status,
       CASE
         WHEN g.status != 'CLOSED' AND g.due_at IS NOT NULL
              AND g.due_at < CAST(strftime('%s','now') AS INTEGER) THEN 'OVERDUE'
         WHEN g.status = 'CLOSED'
              AND (g.closed_at IS NULL OR g.closed_by IS NULL
                   OR g.resolution IS NULL OR length(trim(g.resolution)) = 0)
           THEN 'CLOSURE_INCOMPLETE'
         ELSE 'OPEN'
       END AS gap_flag
FROM soc2_gaps_actions g
WHERE g.status != 'CLOSED'
   OR g.closed_at IS NULL
   OR g.closed_by IS NULL
   OR g.resolution IS NULL
   OR length(trim(g.resolution)) = 0
ORDER BY g.engagement_id, g.due_at;
```

## Anti-patterns

- Treating SOC 2 as a certification or standard the entity can self-attest. A report is issued by an independent CPA firm on management's system description and controls; the entity cannot issue its own SOC 2 report.
- Presenting a 64-control checklist or a 13-phase 90-day plan as AICPA requirements. The criteria are 33 common criteria plus category-specific criteria; controls are entity-designed and the readiness timeline is a project plan.
- Saying Type 1 takes three to four months and Type 2 takes three to twelve months as TSC definitions. Type 1 reports on suitability of design at a point in time; Type 2 reports on design and operating effectiveness over the specified period. Period length is an engagement term.
- Assuming security is always mandatory by rule or that Security plus Availability plus Confidentiality is required for every B2B SaaS company. TSC .11 permits any category or combination; customer contracts and the engagement determine scope, and .14 only observes that security is addressed in most engagements.
- Copying generic thresholds such as 24-hour termination, quarterly access reviews, 1+ year log retention, 7/30/90-day patch SLAs, annual penetration tests, AES-256, TLS 1.2+ or annual key rotation from a blog and calling them TSC criteria. Document them as local policies if used and map them to criteria.
- Marking controls operating or evidence complete without a digest, collector or period, or editing evidence rows after review. Use append-only evidence with SHA-256 digests and verify period boundaries against the engagement.
- Quoting cost ranges or an overlap percentage with ISO 27001 without a scoped quote and a scope comparison. Pricing depends on scope, size, complexity, auditor and remediation; ISO 27001 certification and a SOC 2 report are different assurance mechanisms.

## Gotchas

- The common criteria count is 33: CC1.1-CC1.5 (5), CC2.1-CC2.3 (3), CC3.1-CC3.4 (4), CC4.1-CC4.2 (2), CC5.1-CC5.3 (3), CC6.1-CC6.8 (8), CC7.1-CC7.5 (5), CC8.1 (1) and CC9.1-CC9.2 (2). A "64 control minimum" conflates criteria, points of focus and entity controls.
- TSC .10 states that the criteria for each trust services category are considered complete only if all criteria associated with that category are addressed. .11 notes limited circumstances where a particular criterion may not be relevant, such as P3.1 for an organization that does not directly collect personal information; record the rationale rather than silently dropping the criterion.
- The security category is composed of the common criteria only. Availability, processing integrity, confidentiality and privacy each require the common criteria plus their category-specific criteria. When security is not addressed (uncommon, per .15), the complete set still includes the common criteria, the category-specific criteria and common criteria aspects affecting that category.
- TSC .16 distinguishes Type 2 (opinion on operating effectiveness plus detailed tests of controls and results) from Type 1 (same subject matter, no operating effectiveness opinion and no detailed tests/results). Do not promise a Type 2 opinion from a Type 1 readiness effort.
- Points of focus are not criteria; CC6.1 lists MFA and encryption "when such protections are deemed appropriate based on its risk mitigation strategy", and CC7.2 lists logging of unusual system activities as a possible detection procedure. An entity may choose different controls to meet the same criterion.
- The TSC does not set a universal log retention period, tool list, algorithm list, TLS version, password policy, background check rule or policy count. Sector regulation and contracts may require these; cite the actual source and keep local policy consistent with the system description.
- Evidence collected by the entity supports the auditor's tests; it is not a substitute for the auditor's independent opinion. Keep management's assertion, system description version and evidence index aligned with the period under examination.
- The local period rules in `recordEvidence` (Type 2 collection and evidence range within the engagement period; Type 1 collection on or before the as-of date with no range) are implementation policy for this schema. If the auditor accepts different sampling conventions, update the policy and verification query consistently.
- D1 limits include 100 bound parameters per statement, 100 KB SQL text, 2 MB per row and 30-second query duration; `recordEvidence` binds nine parameters and `registerControl` binds eleven, well within limits, and batch calls roll back on constraint failure. The composite foreign key and trigger prevent controls from pointing at excluded criteria.
- ISO/IEC 27001 and SOC 2 can both be useful, but the choice depends on customer, regulatory and contractual requirements. Do not advise "both" or "SOC 2 as the baseline" without knowing those requirements.

## Related

- [ISO 27001 compliance](iso-27001-compliance.md)
- [SOC 2 CC6 logical access controls](soc2-cc6-logical-access-controls.md)
- [SOC 2 CC7 system operations](soc2-cc7-system-operations.md)
- [SOC 2 CC8 change management](soc2-cc8-change-management.md)
- [SOC 2 Availability monitoring with Workers and D1](soc2-availability-monitoring-workers-d1.md)
- [SOC 2 continuous compliance](soc2-continuous-compliance.md)
- [SOC 2 Type 1 vs Type 2 certification path](soc2-type1-vs-type2-certification-path.md)

## Sources

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA Trust Services Criteria resource page: https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA SOC 2 audit and assurance topic: https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2/
- AICPA SOC suite of services: https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services
- AICPA maintaining high standards for SOC engagements: https://www.aicpa-cima.com/professional-insights/video/maintaining-high-standards-for-soc-engagements
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
