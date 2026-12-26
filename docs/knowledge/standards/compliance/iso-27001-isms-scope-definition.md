# iso-27001-isms-scope-definition

**Issue:** Defining the ISO 27001 ISMS scope boundary (Clause 4.3) correctly
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against ISO/IEC 27001:2022 Clauses 4.1, 4.2, 4.3, 4.4, 6.3, 7.5, 8.2 and 9.3, and the ISO/IEC 27002:2022, ISO/IEC 27006-1:2024, ISO/IEC 17021-1:2015 and ISO 31000:2018 publications.

Earlier revisions said excluded scope elements must be justified, that the scope must be reviewed annually and that scope changes require stage 1 audit re-evaluation by the certification body, offered a scope template containing placeholder fields, claimed a cloud or hosted services scope can exclude physical offices, and said an ISO 27001 scope and a SOC 2 scope must be reconcilable. Corrected positions:

- **Clause 4.3 is a three-factor determination and documentation requirement**: the organization shall determine the boundaries and applicability of the ISMS to establish its scope. When doing so it shall consider (a) the external and internal issues referred to in 4.1, (b) the requirements referred to in 4.2 and (c) interfaces and dependencies between activities performed by the organization and those performed by other organizations. The scope shall be available as documented information. Clause 4.3 does not prescribe an annual review, does not contain a template, and does not itself state a justification requirement for excluding a boundary element. Clause 6.1.3 d) separately requires justification for excluding any Annex A controls in the Statement of Applicability.
- **Context inputs**: Clause 4.1 requires the organization to determine external and internal issues relevant to its purpose that affect its ability to achieve the intended outcomes of the ISMS; a note links this to the external and internal context in Clause 5.4.1 of ISO 31000:2018. Clause 4.2 requires determining interested parties relevant to the ISMS, their relevant requirements and which of those requirements will be addressed through the ISMS. The standard does not require PESTLE, SWOT or any other named analysis technique; the organization chooses a method and records the result.
- **Boundaries and applicability are broader than a product statement**: an adequate documented scope identifies organizational, physical, technological and activity boundaries, the in-scope organizational units and roles, the environments and services covered, and the interfaces and dependencies with other organizations. A cloud-hosted product still has offices, endpoints, personnel and provider dependencies; relying on a cloud provider's data centre controls does not remove the organization's need to define its own boundaries and document the dependency. Recording a rationale for out-of-scope elements is useful local documentation practice, not a quoted Clause 4.3 requirement.
- **Interfaces and dependencies are explicit**: cloud providers, identity providers, payment processors, suppliers, contractors, shared offices, group companies and customer-side systems can affect in-scope information. Clause 4.3 c) requires considering these interfaces and dependencies when determining scope; the schema records each interface with direction, counterparty, control owner and evidence reference.
- **No fixed review calendar or stage 1 re-evaluation rule**: Clause 6.3 requires changes to the ISMS to be carried out in a planned manner, Clause 7.5 controls documented information and Clause 9.3.2 b) and c) include changes in external and internal issues and changes in interested-party needs among management review inputs. Certification bodies handle scope changes under ISO/IEC 17021-1:2015 and ISO/IEC 27006-1:2024; Clause 4.3 contains no annual review mandate and no automatic stage 1 re-audit rule.
- **ISO 27001 and SOC 2 scopes are separate**: an ISO/IEC 27001 scope defines the ISMS boundary audited by a certification body against a certifiable management system standard; a SOC 2 system description defines the system and the Trust Services Criteria examined by a CPA firm. Aligning them may reduce duplication, but no requirement makes them identical.
- **Code and evidence**: replaced the prose template with `isms_context_issues`, `interested_party_requirements`, `isms_scope_statements`, `scope_boundaries`, `scope_interfaces` and `scope_reviews`, a Clause 4.3 completeness helper, atomic batch creation and approval helpers, a review recorder and six Verification SQL queries.

## Symptom / Use-case

An organization is preparing for ISO/IEC 27001:2022 certification and its scope statement is disputed in a readiness review. The statement names the product but not the teams, environments or physical locations; it lists suppliers without explaining which dependencies cross the boundary; the last revision has no record of the context or interested-party requirements it considered; and the team assumes the scope must be reviewed every year and that any change forces a new stage 1 audit. You need:

- A versioned scope statement with separate boundaries, interfaces and review records.
- Evidence that Clauses 4.1 and 4.2 were considered when the scope was determined.
- A controlled approval step that checks completeness and preserves the prior scope.
- Queries that find incomplete boundaries, missing review inputs, unaddressed requirements, out-of-scope elements and stale context changes.

## Context

Clause 4.3 sits inside Clause 4 Context of the organization. It links to Clause 4.1 external and internal issues, Clause 4.2 interested parties and their requirements, and Clause 4.4 where the organization establishes, implements, maintains and continually improves the ISMS. The scope is documented information under Clause 7.5, so it must be identified, reviewed and approved for suitability and adequacy, controlled for availability and protection, and retained with disposition rules.

Boundaries commonly cover four dimensions:

- Organizational: legal entities, divisions, departments, teams, roles and contractors included in or excluded from the ISMS.
- Physical: offices, data centres, cloud regions, employee locations and equipment locations.
- Technological: applications, APIs, Workers, databases, storage, networks, identity systems and third-party services.
- Activity: design, build, deploy, operate, support, monitor and dispose activities performed by the organization and by third parties.

Interfaces and dependencies record activities performed by other organizations that interact with in-scope activities. Examples include a cloud provider hosting compute and storage, an identity provider authenticating workforce users, a payment processor handling card data, a managed support contractor with production access, or a group company operating a shared service. The clause requires these to be considered when establishing the scope, not necessarily listed in every public scope statement; internal ISMS records can hold the detailed register.

The schema uses text scope identifiers generated by the application, Unix-second timestamps, `CHECK` constraints for status and review fields, and foreign keys to link boundaries, interfaces and reviews to a specific scope revision. D1 enforces declared foreign keys only when the connection enables them; D1 documentation describes foreign key support, and the application validates parent scope existence before batch inserts. D1 batch calls execute statements in order in one SQLite transaction and reject SQL transaction-control statements through bindings, so the draft creation and approval transitions each use one `batch()` call.

## 1. Schema — Context, Requirements, Scope Statements, Boundaries, Interfaces and Reviews

```sql
-- migrations/0001_isms_scope.sql
CREATE TABLE IF NOT EXISTS isms_context_issues (
  issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
  category TEXT NOT NULL CHECK (category IN ('external', 'internal')),
  summary TEXT NOT NULL CHECK (length(trim(summary)) > 0),
  impact_on_isms TEXT NOT NULL CHECK (length(trim(impact_on_isms)) > 0),
  owner TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  reviewed_at INTEGER NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_context_issues_reviewed
  ON isms_context_issues (reviewed_at DESC);

CREATE TABLE IF NOT EXISTS interested_party_requirements (
  requirement_id INTEGER PRIMARY KEY AUTOINCREMENT,
  party_name TEXT NOT NULL CHECK (length(trim(party_name)) > 0),
  requirement TEXT NOT NULL CHECK (length(trim(requirement)) > 0),
  addressed_in_isms INTEGER NOT NULL CHECK (addressed_in_isms IN (0, 1)),
  rationale TEXT,
  reviewed_at INTEGER NOT NULL,
  CHECK (
    addressed_in_isms = 1
    OR (rationale IS NOT NULL AND length(trim(rationale)) > 0)
  )
);

CREATE TABLE IF NOT EXISTS isms_scope_statements (
  scope_id TEXT PRIMARY KEY,
  version INTEGER NOT NULL UNIQUE CHECK (version > 0),
  statement TEXT NOT NULL CHECK (length(trim(statement)) > 0),
  status TEXT NOT NULL CHECK (status IN ('draft', 'approved', 'superseded')),
  supersedes_scope_id TEXT REFERENCES isms_scope_statements(scope_id),
  context_reviewed_at INTEGER,
  requirements_reviewed_at INTEGER,
  interfaces_reviewed_at INTEGER,
  created_at INTEGER NOT NULL,
  approved_at INTEGER,
  approved_by TEXT,
  CHECK (
    status <> 'approved'
    OR (
      approved_at IS NOT NULL
      AND approved_by IS NOT NULL
      AND length(trim(approved_by)) > 0
    )
  )
);

CREATE TABLE IF NOT EXISTS scope_boundaries (
  boundary_id INTEGER PRIMARY KEY AUTOINCREMENT,
  scope_id TEXT NOT NULL REFERENCES isms_scope_statements(scope_id),
  boundary_type TEXT NOT NULL CHECK (
    boundary_type IN ('organizational', 'physical', 'technological', 'activity')
  ),
  description TEXT NOT NULL CHECK (length(trim(description)) > 0),
  in_scope INTEGER NOT NULL CHECK (in_scope IN (0, 1)),
  rationale TEXT
);

CREATE INDEX IF NOT EXISTS idx_scope_boundaries_scope
  ON scope_boundaries (scope_id);

CREATE TABLE IF NOT EXISTS scope_interfaces (
  interface_id INTEGER PRIMARY KEY AUTOINCREMENT,
  scope_id TEXT NOT NULL REFERENCES isms_scope_statements(scope_id),
  counterparty TEXT NOT NULL CHECK (length(trim(counterparty)) > 0),
  dependency_type TEXT NOT NULL CHECK (
    dependency_type IN (
      'cloud_provider',
      'supplier',
      'customer',
      'identity_provider',
      'office_landlord',
      'subsidiary',
      'contractor',
      'other'
    )
  ),
  direction TEXT NOT NULL CHECK (direction IN ('inbound', 'outbound', 'two_way')),
  description TEXT NOT NULL CHECK (length(trim(description)) > 0),
  control_owner TEXT NOT NULL CHECK (length(trim(control_owner)) > 0),
  evidence_ref TEXT,
  reviewed_at INTEGER NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_scope_interfaces_scope
  ON scope_interfaces (scope_id);

CREATE TABLE IF NOT EXISTS scope_reviews (
  review_id INTEGER PRIMARY KEY AUTOINCREMENT,
  scope_id TEXT NOT NULL REFERENCES isms_scope_statements(scope_id),
  trigger TEXT NOT NULL CHECK (
    trigger IN (
      'planned',
      'context_change',
      'interested_party_change',
      'management_review',
      'audit',
      'certification_scope_change'
    )
  ),
  reviewed_at INTEGER NOT NULL,
  reviewed_by TEXT NOT NULL CHECK (length(trim(reviewed_by)) > 0),
  outcome TEXT NOT NULL CHECK (outcome IN ('retained', 'amended', 'superseded')),
  notes TEXT NOT NULL CHECK (length(trim(notes)) > 0)
);

CREATE INDEX IF NOT EXISTS idx_scope_reviews_scope
  ON scope_reviews (scope_id, reviewed_at DESC);
```

## 2. TypeScript — Draft Creation, Completeness Checks, Approval and Review Recording

```ts
// src/isms/scope.ts
export {};
interface ScopeEnv {
  DB: D1Database;
}

type BoundaryType = 'organizational' | 'physical' | 'technological' | 'activity';
type DependencyType =
  | 'cloud_provider'
  | 'supplier'
  | 'customer'
  | 'identity_provider'
  | 'office_landlord'
  | 'subsidiary'
  | 'contractor'
  | 'other';
type InterfaceDirection = 'inbound' | 'outbound' | 'two_way';
type ReviewTrigger =
  | 'planned'
  | 'context_change'
  | 'interested_party_change'
  | 'management_review'
  | 'audit'
  | 'certification_scope_change';
type ReviewOutcome = 'retained' | 'amended' | 'superseded';

interface ScopeBoundaryInput {
  boundaryType: BoundaryType;
  description: string;
  inScope: boolean;
  rationale: string | null;
}

interface ScopeInterfaceInput {
  counterparty: string;
  dependencyType: DependencyType;
  direction: InterfaceDirection;
  description: string;
  controlOwner: string;
  evidenceRef: string | null;
  reviewedAt: number;
}

interface ScopeDraftInput {
  statement: string;
  supersedesScopeId: string | null;
  contextReviewedAt: number | null;
  requirementsReviewedAt: number | null;
  interfacesReviewedAt: number | null;
  boundaries: ScopeBoundaryInput[];
  interfaces: ScopeInterfaceInput[];
  actor: string;
}

interface ScopeReviewInput {
  scopeId: string;
  trigger: ReviewTrigger;
  reviewedAt: number;
  reviewedBy: string;
  outcome: ReviewOutcome;
  notes: string;
}

interface ScopeSummaryRow {
  scope_id: string;
  version: number;
  statement: string;
  boundary_count: number;
  in_scope_count: number;
  interface_count: number;
  review_count: number;
}

function hasText(value: string | null): boolean {
  return typeof value === 'string' && value.trim().length > 0;
}

function validateScopeDraft(input: ScopeDraftInput): string[] {
  const errors: string[] = [];
  if (!hasText(input.actor)) errors.push('An authenticated actor is required.');
  if (!hasText(input.statement)) errors.push('The scope statement is required.');
  if (input.boundaries.length === 0) {
    errors.push('At least one scope boundary is required.');
  }
  if (!input.boundaries.some((boundary) => boundary.inScope)) {
    errors.push('At least one boundary element must be in scope.');
  }
  for (const boundary of input.boundaries) {
    if (!hasText(boundary.description)) {
      errors.push('Every boundary element requires a description.');
    }
  }
  for (const item of input.interfaces) {
    if (!hasText(item.counterparty) || !hasText(item.description)) {
      errors.push('Every interface requires a counterparty and description.');
    }
    if (!hasText(item.controlOwner)) {
      errors.push('Every interface requires a control owner.');
    }
  }
  return errors;
}

async function createScopeDraft(
  env: ScopeEnv,
  input: ScopeDraftInput,
  now: number = Math.floor(Date.now() / 1000),
): Promise<{ scopeId: string; version: number }> {
  const errors = validateScopeDraft(input);
  if (errors.length > 0) throw new Error(errors.join('; '));
  if (input.supersedesScopeId !== null) {
    const parent = await env.DB.prepare(
      `SELECT scope_id FROM isms_scope_statements
       WHERE scope_id = ?1 AND status = 'approved'`,
    ).bind(input.supersedesScopeId).first<{ scope_id: string }>();
    if (!parent) {
      throw new Error('The superseded scope must exist and be approved.');
    }
  }
  const maxRow = await env.DB.prepare(
    `SELECT COALESCE(MAX(version), 0) AS max_version FROM isms_scope_statements`,
  ).first<{ max_version: number }>();
  const version = (maxRow?.max_version ?? 0) + 1;
  const scopeId = crypto.randomUUID();
  const statements = [
    env.DB.prepare(
      `INSERT INTO isms_scope_statements
         (scope_id, version, statement, status, supersedes_scope_id,
          context_reviewed_at, requirements_reviewed_at, interfaces_reviewed_at,
          created_at, approved_at, approved_by)
       VALUES (?1, ?2, ?3, 'draft', ?4, ?5, ?6, ?7, ?8, NULL, NULL)`,
    ).bind(
      scopeId,
      version,
      input.statement.trim(),
      input.supersedesScopeId,
      input.contextReviewedAt,
      input.requirementsReviewedAt,
      input.interfacesReviewedAt,
      now,
    ),
  ];
  for (const boundary of input.boundaries) {
    statements.push(
      env.DB.prepare(
        `INSERT INTO scope_boundaries
           (scope_id, boundary_type, description, in_scope, rationale)
         VALUES (?1, ?2, ?3, ?4, ?5)`,
      ).bind(
        scopeId,
        boundary.boundaryType,
        boundary.description.trim(),
        boundary.inScope ? 1 : 0,
        hasText(boundary.rationale) ? boundary.rationale!.trim() : null,
      ),
    );
  }
  for (const item of input.interfaces) {
    statements.push(
      env.DB.prepare(
        `INSERT INTO scope_interfaces
           (scope_id, counterparty, dependency_type, direction, description,
            control_owner, evidence_ref, reviewed_at)
         VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8)`,
      ).bind(
        scopeId,
        item.counterparty.trim(),
        item.dependencyType,
        item.direction,
        item.description.trim(),
        item.controlOwner.trim(),
        hasText(item.evidenceRef) ? item.evidenceRef!.trim() : null,
        item.reviewedAt,
      ),
    );
  }
  await env.DB.batch(statements);
  return { scopeId, version };
}

async function approveScope(
  env: ScopeEnv,
  actor: string,
  scopeId: string,
  now: number = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!hasText(actor)) throw new Error('An authenticated approver is required.');
  const scope = await env.DB.prepare(
    `SELECT scope_id, status, supersedes_scope_id, context_reviewed_at,
            requirements_reviewed_at, interfaces_reviewed_at
     FROM isms_scope_statements
     WHERE scope_id = ?1`,
  ).bind(scopeId).first<{
    scope_id: string;
    status: string;
    supersedes_scope_id: string | null;
    context_reviewed_at: number | null;
    requirements_reviewed_at: number | null;
    interfaces_reviewed_at: number | null;
  }>();
  if (!scope) throw new Error('Scope statement not found.');
  if (scope.status !== 'draft') throw new Error('Only a draft scope can be approved.');
  if (
    scope.context_reviewed_at === null
    || scope.requirements_reviewed_at === null
    || scope.interfaces_reviewed_at === null
  ) {
    throw new Error('Clause 4.3 inputs must be reviewed before approval.');
  }
  const boundary = await env.DB.prepare(
    `SELECT
       COUNT(*) AS total,
       SUM(CASE WHEN in_scope = 1 THEN 1 ELSE 0 END) AS in_scope
     FROM scope_boundaries
     WHERE scope_id = ?1`,
  ).bind(scopeId).first<{ total: number; in_scope: number | null }>();
  if (!boundary || boundary.total === 0 || (boundary.in_scope ?? 0) === 0) {
    throw new Error('At least one in-scope boundary is required.');
  }
  if (scope.supersedes_scope_id === null) {
    const current = await env.DB.prepare(
      `SELECT scope_id FROM isms_scope_statements WHERE status = 'approved' LIMIT 1`,
    ).first<{ scope_id: string }>();
    if (current) {
      throw new Error('An approved scope exists; create a replacement that supersedes it.');
    }
  }
  const updates = [];
  if (scope.supersedes_scope_id !== null) {
    updates.push(
      env.DB.prepare(
        `UPDATE isms_scope_statements
         SET status = 'superseded'
         WHERE scope_id = ?1 AND status = 'approved'`,
      ).bind(scope.supersedes_scope_id),
    );
  }
  updates.push(
    env.DB.prepare(
      `UPDATE isms_scope_statements
       SET status = 'approved', approved_at = ?2, approved_by = ?3
       WHERE scope_id = ?1 AND status = 'draft'`,
    ).bind(scopeId, now, actor.trim()),
  );
  await env.DB.batch(updates);
}

async function recordScopeReview(
  env: ScopeEnv,
  input: ScopeReviewInput,
  now: number = Math.floor(Date.now() / 1000),
): Promise<{ reviewId: number }> {
  if (!hasText(input.reviewedBy)) {
    throw new Error('A reviewer is required.');
  }
  if (!hasText(input.notes)) {
    throw new Error('Review notes are required.');
  }
  const scope = await env.DB.prepare(
    `SELECT status FROM isms_scope_statements WHERE scope_id = ?1`,
  ).bind(input.scopeId).first<{ status: string }>();
  if (!scope) throw new Error('Scope statement not found.');
  const row = await env.DB.prepare(
    `INSERT INTO scope_reviews
       (scope_id, trigger, reviewed_at, reviewed_by, outcome, notes)
     VALUES (?1, ?2, ?3, ?4, ?5, ?6)
     RETURNING review_id`,
  ).bind(
    input.scopeId,
    input.trigger,
    input.reviewedAt ?? now,
    input.reviewedBy.trim(),
    input.outcome,
    input.notes.trim(),
  ).first<{ review_id: number }>();
  if (!row) throw new Error('Review insert failed.');
  return { reviewId: row.review_id };
}

async function getApprovedScopeSummary(env: ScopeEnv): Promise<ScopeSummaryRow[]> {
  const result = await env.DB.prepare(
    `SELECT s.scope_id, s.version, s.statement,
            (SELECT COUNT(*) FROM scope_boundaries b WHERE b.scope_id = s.scope_id) AS boundary_count,
            (SELECT COUNT(*) FROM scope_boundaries b
             WHERE b.scope_id = s.scope_id AND b.in_scope = 1) AS in_scope_count,
            (SELECT COUNT(*) FROM scope_interfaces i WHERE i.scope_id = s.scope_id) AS interface_count,
            (SELECT COUNT(*) FROM scope_reviews r WHERE r.scope_id = s.scope_id) AS review_count
     FROM isms_scope_statements s
     WHERE s.status = 'approved'
     ORDER BY s.version DESC
     LIMIT 5`,
  ).all<ScopeSummaryRow>();
  return result.results;
}

export {
  approveScope,
  createScopeDraft,
  getApprovedScopeSummary,
  recordScopeReview,
  validateScopeDraft,
};
export type {
  BoundaryType,
  DependencyType,
  InterfaceDirection,
  ReviewOutcome,
  ReviewTrigger,
  ScopeBoundaryInput,
  ScopeDraftInput,
  ScopeEnv,
  ScopeInterfaceInput,
  ScopeReviewInput,
  ScopeSummaryRow,
};
```

## 3. Verification

```sql
SELECT s.scope_id, s.version, s.statement
FROM isms_scope_statements s
WHERE s.status = 'approved'
  AND (
    NOT EXISTS (
      SELECT 1 FROM scope_boundaries b WHERE b.scope_id = s.scope_id
    )
    OR NOT EXISTS (
      SELECT 1 FROM scope_boundaries b
      WHERE b.scope_id = s.scope_id AND b.in_scope = 1
    )
  )
ORDER BY s.version DESC;
```

```sql
SELECT scope_id, version, context_reviewed_at, requirements_reviewed_at, interfaces_reviewed_at
FROM isms_scope_statements
WHERE status = 'approved'
  AND (
    context_reviewed_at IS NULL
    OR requirements_reviewed_at IS NULL
    OR interfaces_reviewed_at IS NULL
  )
ORDER BY version DESC;
```

```sql
SELECT b.scope_id, b.boundary_type, b.description, b.rationale
FROM scope_boundaries b
JOIN isms_scope_statements s ON s.scope_id = b.scope_id
WHERE s.status = 'approved' AND b.in_scope = 0
ORDER BY b.scope_id, b.boundary_id
LIMIT 100;
```

```sql
SELECT requirement_id, party_name, requirement, rationale, reviewed_at
FROM interested_party_requirements
WHERE addressed_in_isms = 0
ORDER BY reviewed_at ASC;
```

```sql
SELECT s.scope_id, s.version, MAX(c.reviewed_at) AS latest_context_review
FROM isms_scope_statements s
JOIN isms_context_issues c
WHERE s.status = 'approved'
  AND c.reviewed_at > COALESCE(s.approved_at, 0)
  AND NOT EXISTS (
    SELECT 1 FROM scope_reviews r
    WHERE r.scope_id = s.scope_id
      AND r.reviewed_at > c.reviewed_at
  )
GROUP BY s.scope_id, s.version
ORDER BY s.version DESC;
```

```sql
SELECT s.scope_id, s.version, s.statement,
       (SELECT COUNT(*) FROM scope_boundaries b WHERE b.scope_id = s.scope_id) AS boundary_count,
       (SELECT COUNT(*) FROM scope_boundaries b
        WHERE b.scope_id = s.scope_id AND b.in_scope = 1) AS in_scope_count,
       (SELECT COUNT(*) FROM scope_interfaces i WHERE i.scope_id = s.scope_id) AS interface_count,
       (SELECT COUNT(*) FROM scope_reviews r WHERE r.scope_id = s.scope_id) AS review_count
FROM isms_scope_statements s
WHERE s.status = 'approved'
ORDER BY s.version DESC
LIMIT 5;
```

## Anti-patterns

- Writing a one-sentence product scope with no boundary breakdown, no interested-party inputs and no interface register. Clause 4.3 requires all three considerations and documented information.
- Treating a public marketing statement as the full internal scope record. A concise public scope can be published, while the controlled internal record holds boundaries, dependencies, inputs and approvals.
- Claiming annual scope review as an ISO/IEC 27001 requirement. Set a review cadence in policy or management review planning; when the cadence exists, record it as an organizational decision rather than quoting Clause 4.3.
- Excluding a group company or supplier from the boundary without examining interfaces and dependencies. Activities performed by other organizations that interact with in-scope activities are explicitly part of the Clause 4.3 consideration.
- Assuming a provider's certification covers the organization's scope. The provider's certificate covers the provider's management system; the organization documents its own boundary, dependency management and evidence.
- Overwriting an approved scope statement in place. Create a new draft version, approve it, mark the prior version superseded and keep the history.

## Gotchas

- `context_reviewed_at`, `requirements_reviewed_at` and `interfaces_reviewed_at` are timestamps showing that the Clause 4.3 b) and c) inputs were considered before approval. They are evidence fields for this implementation, not extra ISO 27001 clauses.
- A record belongs to one scope statement version. If context issues or requirements change after approval, create a new draft version and a `scope_reviews` row rather than editing the approved scope.
- `scope_interfaces.evidence_ref` is optional; interfaces can exist without an attached contract or report. Verification should still review interfaces with no evidence reference as a documentation gap, not as proof that the dependency is absent.
- Clause 4.3 requires interfaces and dependencies to be considered, not necessarily that an interface row exists for every supplier. If a particular type of dependency is genuinely absent at the boundary, the interfaces review timestamp records the assessment; record the conclusion in the scope statement or review notes.
- D1 does not enable foreign key enforcement on every connection by default in all APIs. The helper checks parent existence before inserting child rows and uses one batch for the draft; keep schema migrations and application validation aligned.
- The scope statement can include a subsidiary or business unit as out of scope only after examining interfaces and dependencies. Use `scope_boundaries` with `in_scope = 0` and document the review in `scope_reviews`.
- Certification body rules on scope changes come from ISO/IEC 17021-1:2015 and ISO/IEC 27006-1:2024; coordinate a boundary change that affects the certified scope with the certification body rather than assuming the audit outcome.

## Related

- [ISO 27001 risk assessment methodology](iso-27001-risk-assessment-methodology.md)
- [ISO 27001 Annex A controls](iso-27001-annex-a-controls.md)
- [ISO 27001 management review](iso-27001-management-review.md)
- [ISO 27001 compliance](iso-27001-compliance.md)
- [ISO 27001 internal audit process](iso-27001-internal-audit-process.md)
- [ISO 27001 continuous monitoring automation with Workers and D1](iso-27001-continuous-monitoring-automation-workers-d1.md)
- [ISO 27001 asset inventory automation with Workers and D1](iso-27001-asset-inventory-automation-workers-d1.md)
- [Vendor security assessment](vendor-security-assessment.md)

## Sources

- ISO/IEC 27001:2022: https://www.iso.org/standard/27001
- ISO/IEC 27002:2022: https://www.iso.org/standard/27002
- ISO/IEC 27006-1:2024: https://www.iso.org/standard/82908.html
- ISO/IEC 17021-1:2015: https://www.iso.org/standard/61651.html
- ISO/IEC 27005:2022: https://www.iso.org/standard/80585.html
- ISO 31000:2018: https://www.iso.org/standard/65694.html
- Cloudflare D1 limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
