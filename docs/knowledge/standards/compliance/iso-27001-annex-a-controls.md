# iso-27001-annex-a-controls

**Issue:** Selecting and implementing ISO 27001:2022 Annex A controls for a SaaS company's Statement of Applicability (SoA)
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against ISO/IEC 27001:2022 Clauses 6.1.3, 7.5.3 and Annex A Table A.1, ISO/IEC 27002:2022, ISO/IEC 27006-1:2024, ISO/IEC 17021-1:2015, ISO/IEC 27005:2022 and Cloudflare D1 documentation.

Earlier revisions said a certification requires a Statement of Applicability that justifies which controls are included or excluded, claimed an exclusion is valid only when a control's threat is genuinely absent and that convenience exclusions fail accreditation bodies, prescribed fixed patch service levels (Critical within 7 days, High within 30 days) and annual business-continuity testing as Annex A requirements, claimed internal audits must cover the full scope once per three-year certification cycle, and listed a partial implementation status without explaining that Clause 6.1.3 d) requires a binary implemented-or-not statement. Corrected positions:

- **Annex A structure and counts**: ISO/IEC 27001:2022 Annex A is normative and lists 93 controls across four themes: 37 Organizational controls (5.1 to 5.37), 8 People controls (6.1 to 6.8), 14 Physical controls (7.1 to 7.14) and 34 Technological controls (8.1 to 8.34). Table A.1 states the controls are directly derived from and aligned with ISO/IEC 27002:2022 Clauses 5 to 8 and shall be used in context with Clause 6.1.3. The 2013 edition had 114 controls; the 2022 edition consolidated them into 93, including 11 new controls.
- **Selection is risk-driven, not a yes/no checklist**: Clause 6.1.3 requires the organization to select risk treatment options, determine all controls necessary to implement them, compare those controls with Annex A to verify no necessary controls are omitted, and produce a Statement of Applicability. Annex A Note 2 directs users to Annex A to avoid overlooking necessary controls, and Note 3 states the list is not exhaustive and additional controls can be included. Annex A is a reference set, not a mandate to implement all 93 controls.
- **Statement of Applicability content**: Clause 6.1.3 d) requires the SoA to contain the necessary controls, justification for their inclusion, whether the necessary controls are implemented or not, and justification for excluding any Annex A controls. Listing every Annex A control with a disposition is common audit practice, but the normative requirements are the four content elements. The standard does not say an exclusion is valid only when the threat is absent; it requires a justification that the certification body evaluates under ISO/IEC 17021-1:2015 and ISO/IEC 27006-1:2024, its accreditation and scheme rules.
- **Control examples are local policy, not quoted clauses**: 5.23 Information security for use of cloud services, 5.30 ICT readiness for business continuity, 8.2 Privileged access rights, 8.8 Management of technical vulnerabilities, 8.23 Web filtering, 8.28 Secure coding and 8.34 Protection of information systems during audit testing are valid 2022 control identifiers. Their general requirements do not set a Critical or High patch deadline, a weekly or quarterly scan cadence or an annual continuity test; those are local policy choices adopted through risk treatment. Control 5.30 requires ICT readiness to be planned, implemented, maintained and tested, but the standard does not fix the test interval.
- **Cloud and supplier boundaries**: 5.23 Information security for use of cloud services and 5.19 through 5.22 supplier controls require the organization to understand shared responsibilities and retain evidence for controls it owns. Provider certifications cover the provider's scope, not the customer's; the SoA should state how provider-controlled controls are monitored and which residual controls the organization implements. Where a physical control is delegated to a cloud provider, document that dependency rather than treating the control as having no residual organizational responsibility.
- **Internal audit coverage**: Clause 9.2 requires internal audits at planned intervals and an audit programme that includes frequency, methods, responsibilities, planning requirements and reporting, considering the importance of processes and results of previous audits. It does not require a full-scope internal audit once per three-year certification cycle; the three-year cycle in ISO/IEC 17021-1:2015 is the certification body's audit programme, not the internal audit rule.
- **Code and evidence**: replaced the checklist prose with `annex_a_controls`, `soa_entries`, `soa_entry_history`, `soa_risk_links` and `soa_approvals`, Clause 6.1.3 validation, an atomic D1 batch save, a canonical SHA-256 SoA snapshot digest for approvals, a theme completeness helper and six Verification SQL queries.

## Symptom / Use-case

An organization is implementing ISO/IEC 27001:2022 and needs its Statement of Applicability to survive a certification audit. The current spreadsheet mixes included and excluded controls, has no link from included controls to risk treatment, uses vague exclusion reasons, records an undocumented "partial" status and is not versioned. You need:

- A control catalogue that matches the 93 Annex A controls and their four themes.
- An SoA record that enforces inclusion justification, exclusion justification and implemented-or-not status in the schema and application.
- Traceability from included controls to risk treatment decisions.
- An immutable history of SoA changes and a digest record for each management approval.
- Verification SQL that finds missing entries, unlinked included controls, incomplete approval and implementation gaps.

## Context

ISO/IEC 27001:2022 Clauses 4 to 10 define the ISMS requirements. Clause 6.1.2 requires a risk assessment process that identifies risks associated with the loss of confidentiality, integrity and availability for information within the scope of the ISMS, identifies risk owners, analyses consequences and realistic likelihood, evaluates risks against risk criteria and prioritizes them for treatment. Clause 6.1.3 requires a risk treatment process that selects treatment options, determines all controls necessary to implement those options, compares them with Annex A, produces the SoA, formulates a risk treatment plan and obtains risk owners' approval of the plan and acceptance of residual risks.

Annex A Table A.1 groups the 93 controls into Organizational (5.1 to 5.37, 37 controls), People (6.1 to 6.8, 8 controls), Physical (7.1 to 7.14, 14 controls) and Technological (8.1 to 8.34, 34 controls). ISO/IEC 27002:2022 provides implementation guidance for those control areas, is used in context with 6.1.3, and is guidance rather than a certifiable management system standard. ISO/IEC 27006-1:2024 adds ISMS-specific requirements for certification bodies that complement ISO/IEC 17021-1:2015. ISO/IEC 27005:2022 provides risk management guidance aligned with ISO 31000:2018.

The database uses Unix-second timestamps, text control identifiers and SQLite foreign keys. D1 supports `CREATE TABLE`, `CREATE INDEX`, `CHECK` constraints, `FOREIGN KEY` declarations, `RETURNING` and `batch()`; D1 rejects SQL transaction-control statements through bindings, so the multi-row save uses one `batch()` call, which D1 executes in order within one SQLite transaction.

## 1. Schema — Control Catalogue, SoA Entries, History, Risk Links and Approvals

```sql
-- migrations/0001_soa.sql
CREATE TABLE IF NOT EXISTS annex_a_controls (
  control_id TEXT PRIMARY KEY,
  theme TEXT NOT NULL CHECK (theme IN ('organizational', 'people', 'physical', 'technological')),
  title TEXT NOT NULL CHECK (length(trim(title)) > 0),
  sort_order INTEGER NOT NULL,
  UNIQUE (theme, sort_order)
);

CREATE TABLE IF NOT EXISTS soa_entries (
  control_id TEXT PRIMARY KEY REFERENCES annex_a_controls(control_id),
  included INTEGER NOT NULL CHECK (included IN (0, 1)),
  inclusion_justification TEXT,
  exclusion_justification TEXT,
  implemented INTEGER NOT NULL CHECK (implemented IN (0, 1)),
  status_note TEXT,
  updated_at INTEGER NOT NULL,
  updated_by TEXT NOT NULL,
  CHECK (
    (included = 1 AND inclusion_justification IS NOT NULL AND length(trim(inclusion_justification)) > 0)
    OR
    (included = 0 AND exclusion_justification IS NOT NULL AND length(trim(exclusion_justification)) > 0)
  ),
  CHECK (included = 1 OR implemented = 0)
);

CREATE TABLE IF NOT EXISTS soa_entry_history (
  history_id INTEGER PRIMARY KEY AUTOINCREMENT,
  control_id TEXT NOT NULL,
  included INTEGER NOT NULL CHECK (included IN (0, 1)),
  implemented INTEGER NOT NULL CHECK (implemented IN (0, 1)),
  inclusion_justification TEXT,
  exclusion_justification TEXT,
  status_note TEXT,
  changed_at INTEGER NOT NULL,
  changed_by TEXT NOT NULL,
  reason TEXT NOT NULL CHECK (length(trim(reason)) > 0)
);

CREATE INDEX IF NOT EXISTS idx_soa_history_control
  ON soa_entry_history (control_id, changed_at);

CREATE TABLE IF NOT EXISTS soa_risk_links (
  control_id TEXT NOT NULL,
  risk_id TEXT NOT NULL,
  treatment_action TEXT NOT NULL CHECK (length(trim(treatment_action)) > 0),
  linked_at INTEGER NOT NULL,
  linked_by TEXT NOT NULL,
  PRIMARY KEY (control_id, risk_id)
);

CREATE TABLE IF NOT EXISTS soa_approvals (
  approval_id INTEGER PRIMARY KEY AUTOINCREMENT,
  revision_digest TEXT NOT NULL UNIQUE,
  approved_at INTEGER NOT NULL,
  approved_by TEXT NOT NULL,
  scope_note TEXT NOT NULL CHECK (length(trim(scope_note)) > 0),
  entry_count INTEGER NOT NULL CHECK (entry_count >= 0)
);

CREATE INDEX IF NOT EXISTS idx_soa_approvals_time
  ON soa_approvals (approved_at DESC);
```

## 2. TypeScript — Clause 6.1.3 Validation, Atomic Save, Snapshot Digest and Theme Completeness

```ts
// src/soa/soa.ts
export {};
interface DbEnv {
  DB: D1Database;
}

type Theme = 'organizational' | 'people' | 'physical' | 'technological';

const ANNEX_A_THEME_COUNTS: Record<Theme, number> = {
  organizational: 37,
  people: 8,
  physical: 14,
  technological: 34,
};

const ANNEX_A_TOTAL = 93;

interface SoaEntryInput {
  controlId: string;
  included: boolean;
  inclusionJustification: string | null;
  exclusionJustification: string | null;
  implemented: boolean;
  statusNote: string | null;
  reason: string;
}

interface SoaValidationError {
  field: string;
  message: string;
}

interface SoaCompletenessRow {
  theme: Theme;
  total_controls: number;
  entries: number;
  missing_entries: number;
  included: number;
  excluded: number;
  implemented: number;
  linked_controls: number;
}

function hasText(value: string | null): boolean {
  return typeof value === 'string' && value.trim().length > 0;
}

function validateSoaEntry(entry: SoaEntryInput): SoaValidationError[] {
  const errors: SoaValidationError[] = [];
  if (!/^[5-8]\.\d{1,2}$/.test(entry.controlId)) {
    errors.push({ field: 'controlId', message: 'Control identifier must use Annex A numbering.' });
  }
  if (!hasText(entry.reason)) {
    errors.push({ field: 'reason', message: 'A change reason is required for the history record.' });
  }
  if (entry.included) {
    if (!hasText(entry.inclusionJustification)) {
      errors.push({
        field: 'inclusionJustification',
        message: 'Clause 6.1.3 d) requires justification for including a necessary control.',
      });
    }
  } else {
    if (!hasText(entry.exclusionJustification)) {
      errors.push({
        field: 'exclusionJustification',
        message: 'Clause 6.1.3 d) requires justification for excluding an Annex A control.',
      });
    }
    if (entry.implemented) {
      errors.push({
        field: 'implemented',
        message: 'An excluded control cannot be recorded as implemented.',
      });
    }
  }
  return errors;
}

async function saveSoaEntry(
  env: DbEnv,
  actor: string,
  entry: SoaEntryInput,
  now: number = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!hasText(actor)) {
    throw new Error('An authenticated actor is required.');
  }
  const errors = validateSoaEntry(entry);
  if (errors.length > 0) {
    throw new Error(errors.map((error) => error.message).join('; '));
  }
  const exists = await env.DB.prepare(
    `SELECT 1 AS present FROM annex_a_controls WHERE control_id = ?1`,
  ).bind(entry.controlId).first<{ present: number }>();
  if (!exists) {
    throw new Error('Control identifier is not present in annex_a_controls.');
  }
  const included = entry.included ? 1 : 0;
  const implemented = entry.implemented ? 1 : 0;
  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO soa_entry_history
         (control_id, included, implemented, inclusion_justification,
          exclusion_justification, status_note, changed_at, changed_by, reason)
       VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9)`,
    ).bind(
      entry.controlId,
      included,
      implemented,
      entry.inclusionJustification,
      entry.exclusionJustification,
      entry.statusNote,
      now,
      actor,
      entry.reason.trim(),
    ),
    env.DB.prepare(
      `INSERT INTO soa_entries
         (control_id, included, inclusion_justification, exclusion_justification,
          implemented, status_note, updated_at, updated_by)
       VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8)
       ON CONFLICT(control_id) DO UPDATE SET
         included = excluded.included,
         inclusion_justification = excluded.inclusion_justification,
         exclusion_justification = excluded.exclusion_justification,
         implemented = excluded.implemented,
         status_note = excluded.status_note,
         updated_at = excluded.updated_at,
         updated_by = excluded.updated_by`,
    ).bind(
      entry.controlId,
      included,
      entry.inclusionJustification,
      entry.exclusionJustification,
      implemented,
      entry.statusNote,
      now,
      actor,
    ),
  ]);
}

async function computeSoaDigest(
  env: DbEnv,
): Promise<{ digest: string; entryCount: number }> {
  const rows = await env.DB.prepare(
    `SELECT control_id, included, inclusion_justification, exclusion_justification,
            implemented, status_note
     FROM soa_entries
     ORDER BY control_id`,
  ).all<{
    control_id: string;
    included: number;
    inclusion_justification: string | null;
    exclusion_justification: string | null;
    implemented: number;
    status_note: string | null;
  }>();
  const canonical = rows.results.map((row) => [
    row.control_id,
    row.included,
    row.inclusion_justification ?? '',
    row.exclusion_justification ?? '',
    row.implemented,
    row.status_note ?? '',
  ]);
  const bytes = new TextEncoder().encode(JSON.stringify(canonical));
  const hash = await crypto.subtle.digest('SHA-256', bytes);
  const digest = Array.from(new Uint8Array(hash), (byte) =>
    byte.toString(16).padStart(2, '0'),
  ).join('');
  return { digest, entryCount: rows.results.length };
}

async function approveSoa(
  env: DbEnv,
  approver: string,
  scopeNote: string,
  now: number = Math.floor(Date.now() / 1000),
): Promise<{ digest: string; entryCount: number }> {
  if (!hasText(approver)) {
    throw new Error('An authenticated approver is required.');
  }
  if (!hasText(scopeNote)) {
    throw new Error('An approval scope note is required.');
  }
  const snapshot = await computeSoaDigest(env);
  if (snapshot.entryCount !== ANNEX_A_TOTAL) {
    throw new Error('The SoA snapshot does not cover all 93 Annex A controls.');
  }
  await env.DB.prepare(
    `INSERT INTO soa_approvals
       (revision_digest, approved_at, approved_by, scope_note, entry_count)
     VALUES (?1, ?2, ?3, ?4, ?5)`,
  ).bind(
    snapshot.digest,
    now,
    approver,
    scopeNote.trim(),
    snapshot.entryCount,
  ).run();
  return snapshot;
}

async function getSoaCompleteness(env: DbEnv): Promise<SoaCompletenessRow[]> {
  const result = await env.DB.prepare(
    `SELECT c.theme AS theme,
            COUNT(*) AS total_controls,
            SUM(CASE WHEN e.control_id IS NULL THEN 0 ELSE 1 END) AS entries,
            SUM(CASE WHEN e.control_id IS NULL THEN 1 ELSE 0 END) AS missing_entries,
            SUM(CASE WHEN e.included = 1 THEN 1 ELSE 0 END) AS included,
            SUM(CASE WHEN e.included = 0 THEN 1 ELSE 0 END) AS excluded,
            SUM(CASE WHEN e.included = 1 AND e.implemented = 1 THEN 1 ELSE 0 END) AS implemented,
            SUM(CASE WHEN EXISTS (
              SELECT 1 FROM soa_risk_links l WHERE l.control_id = c.control_id
            ) THEN 1 ELSE 0 END) AS linked_controls
     FROM annex_a_controls c
     LEFT JOIN soa_entries e ON e.control_id = c.control_id
     GROUP BY c.theme
     ORDER BY c.theme`,
  ).all<SoaCompletenessRow>();
  return result.results;
}

const SOA_THEME_TOTALS: Record<Theme, number> = ANNEX_A_THEME_COUNTS;
const SOA_CONTROL_TOTAL = ANNEX_A_TOTAL;
export {
  ANNEX_A_THEME_COUNTS,
  ANNEX_A_TOTAL,
  SOA_CONTROL_TOTAL,
  SOA_THEME_TOTALS,
  approveSoa,
  computeSoaDigest,
  getSoaCompleteness,
  saveSoaEntry,
  validateSoaEntry,
};
export type { DbEnv, SoaCompletenessRow, SoaEntryInput, SoaValidationError, Theme };
```

## 3. Verification

```sql
SELECT c.control_id, c.theme, c.title
FROM annex_a_controls c
LEFT JOIN soa_entries e ON e.control_id = c.control_id
WHERE e.control_id IS NULL
ORDER BY c.sort_order
LIMIT 100;
```

```sql
SELECT e.control_id, c.title, e.inclusion_justification, e.updated_at
FROM soa_entries e
JOIN annex_a_controls c ON c.control_id = e.control_id
WHERE e.included = 1
  AND NOT EXISTS (
    SELECT 1 FROM soa_risk_links l WHERE l.control_id = e.control_id
  )
ORDER BY e.control_id
LIMIT 100;
```

```sql
WITH expected(theme, expected_count) AS (
  VALUES
    ('organizational', 37),
    ('people', 8),
    ('physical', 14),
    ('technological', 34)
)
SELECT e.theme, e.expected_count, COUNT(c.control_id) AS actual_count
FROM expected e
LEFT JOIN annex_a_controls c ON c.theme = e.theme
GROUP BY e.theme, e.expected_count
HAVING COUNT(c.control_id) <> e.expected_count
ORDER BY e.theme;
```

```sql
SELECT e.control_id, e.updated_at, a.approved_at, a.approved_by
FROM soa_entries e
LEFT JOIN soa_approvals a ON a.approval_id = (
  SELECT approval_id
  FROM soa_approvals
  ORDER BY approved_at DESC, approval_id DESC
  LIMIT 1
)
WHERE a.approval_id IS NULL OR e.updated_at > a.approved_at
ORDER BY e.control_id
LIMIT 100;
```

```sql
SELECT c.theme, COUNT(*) AS included_not_implemented
FROM soa_entries e
JOIN annex_a_controls c ON c.control_id = e.control_id
WHERE e.included = 1 AND e.implemented = 0
GROUP BY c.theme
ORDER BY c.theme;
```

```sql
SELECT approval_id, approved_at, approved_by, scope_note, entry_count
FROM soa_approvals
WHERE entry_count = 0
ORDER BY approved_at DESC;
```

## Anti-patterns

- Treating Annex A as a mandatory 93-item checklist and marking every control implemented without evidence. Clause 6.1.3 derives controls from risk treatment options and requires the SoA to state implementation truthfully.
- Recording "partial" as the implementation state without a binary implemented-or-not value. Clause 6.1.3 d) asks whether the necessary controls are implemented or not; progress detail belongs in a status note or risk treatment plan action.
- Writing an exclusion justification such as "not applicable" with no explanation. The standard requires a justification for excluding any Annex A controls; an unexplained exclusion is likely to be challenged by the certification body.
- Storing the SoA as an unversioned spreadsheet and approving a new digest without retaining the entry history. Keep the change reason, actor, timestamp and prior values for every entry.
- Linking included controls to a risk identifier only in a separate spreadsheet that is not maintained with the SoA. The treatment decision, control and SoA entry need a traceable link that auditors can sample.
- Assuming a cloud provider's certificate covers the organization's own controls. Provider reports support the assessment of provider-controlled controls; the organization still needs its own evidence for controls it implements and monitors.

## Gotchas

- The 93 controls and four theme counts are fixed by ISO/IEC 27001:2022 Annex A. The 2013 edition's 114 controls and 14 clauses are withdrawn; when importing a catalogue, verify every identifier against the 2022 numbering, especially 5.23 cloud services, 5.30 ICT readiness and 8.16 monitoring activities.
- Annex A Note 3 allows additional controls beyond Annex A when needed. A schema that only accepts identifiers matching 5.x to 8.x is suitable for the Annex A catalogue, but custom controls should be tracked in the risk treatment plan or a separate custom-control register.
- The schema enforces one justification per included or excluded entry. Changing a control from included to excluded requires clearing the inclusion justification, setting an exclusion justification and setting `implemented` to 0; the `CHECK` constraint rejects inconsistent rows.
- `approveSoa` requires exactly 93 entries in `soa_entries`, not necessarily all included. Excluded controls still need an entry with a justification under Clause 6.1.3 d).
- D1 limits include 100 bound parameters per query, 100 KB of SQL text per statement and 30 seconds per query. The batch save uses nine and eight bound parameters across two statements and stays within those limits; a full 93-entry seed should be inserted in bounded batches.
- D1 audit logs record account-level configuration actions such as database creation, deletion and Time Travel restoration, not row-level inserts or updates. The explicit `soa_entry_history` and `soa_approvals` tables provide the SoA change trail.
- The snapshot digest is a content-integrity check for a specific approval, not an external timestamp. Export approved digests to an independently controlled record if you need evidence that an approval existed at a given time.

## Related

- [ISO 27001 ISMS scope definition](iso-27001-isms-scope-definition.md)
- [ISO 27001 risk assessment methodology](iso-27001-risk-assessment-methodology.md)
- [ISO 27001 management review](iso-27001-management-review.md)
- [ISO 27001 compliance](iso-27001-compliance.md)
- [ISO 27001 internal audit process](iso-27001-internal-audit-process.md)
- [ISO 27001 continuous monitoring automation with Workers and D1](iso-27001-continuous-monitoring-automation-workers-d1.md)
- [ISO 27001 asset inventory automation with Workers and D1](iso-27001-asset-inventory-automation-workers-d1.md)
- [SOC 2 Type II controls mapping](soc2-type2-controls-mapping.md)

## Sources

- ISO/IEC 27001:2022: https://www.iso.org/standard/27001
- ISO/IEC 27002:2022: https://www.iso.org/standard/27002
- ISO/IEC 27006-1:2024: https://www.iso.org/standard/82908.html
- ISO/IEC 17021-1:2015: https://www.iso.org/standard/61651.html
- ISO/IEC 27005:2022: https://www.iso.org/standard/80585.html
- ISO 31000:2018: https://www.iso.org/standard/65694.html
- Cloudflare D1 limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
