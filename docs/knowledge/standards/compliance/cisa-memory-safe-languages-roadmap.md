---
title: "CISA Memory Safe Languages Roadmap Governance"
owner: "Documentation Maintainer"
status: "approved"
classification: "public"
last-reviewed: "2026-09-01"
review-cycle: "90 days"
next-review: "2026-11-30"
---

# CISA Memory Safe Languages Roadmap Governance

## Status correction

Corrected on 2026-12-26 against CISA's The Case for Memory Safe Roadmaps resource page and PDF (December 2023), CISA's Secure by Design pages, and the NIST Secure Software Development Framework.

Earlier revisions summarized the publication as "CISA The Case for Memory Safe Roadmaps" and described a generic workflow listing language choices, existing code, dependencies, interoperability, staffing, milestones, metrics and constraints. The December 2023 publication is joint guidance from CISA, NSA, FBI, the Australian Signals Directorate's Australian Cyber Security Centre, the Canadian Centre for Cyber Security, the UK National Cyber Security Centre, the New Zealand National Cyber Security Centre and CERT NZ, titled *The Case for Memory Safe Roadmaps: Why Both C-Suite Executives and Technical Experts Need to Take Memory Safe Coding Seriously*. It strongly encourages software manufacturers to write and publish memory safe roadmaps containing six named elements: defined phases with dates and outcomes; a date for memory safe languages in new systems; an internal developer training and integration plan; an external dependency plan; a transparency plan; and a CVE support program plan. The old card did not name those six elements, the three Secure by Design principles the roadmap signals, or the recommendation that executives publicly identify senior staff and that a CEO or other business executive sign the roadmap. It also cited only the resource landing page. The card now separates the publication's guidance from local governance records with an inventory, versioned roadmaps, milestones mapped to all six elements, migration work items, time-bound unsafe-code exceptions, metrics, TypeScript helpers and six Verification SQL queries.

- **Publication and status:** the guidance is voluntary and non-binding; the authoring agencies "urge" and "strongly encourage" manufacturers to transition to memory safe languages and publish roadmaps. It is not a certification, not a mandate and not a claim that any single language eliminates all vulnerabilities. Publication details: December 2023, TLP:CLEAR.
- **Six roadmap elements:** defined phases with dates and outcomes; date for memory safe languages in new systems; internal developer training and integration plan; external dependency plan covering C, C++ and open source dependencies; transparency plan with regular updates; CVE support program plan committing to CWEs for 100 percent of CVEs in a timely manner.
- **Secure by Design principles:** publishing a roadmap signals taking ownership of customer security outcomes, radical transparency and leading from the top. The guidance urges executives to publicly identify senior staff to drive publication and states that the CEO or another business executive should sign the roadmap.
- **Technical context:** memory safety vulnerabilities are described as the most prevalent type of disclosed software vulnerability; memory safe languages can eliminate that class, while compiler, hardware and sandbox mitigations reduce prevalence or impact but do not eliminate the class. Existing memory-unsafe libraries, foreign function interfaces and explicit unsafe escape hatches can defeat guarantees and need their own decisions and exceptions.
- **Record model and guards:** replaced the generic workflow text with `memory_safety_inventory`, `memory_safety_roadmaps`, `memory_safety_roadmap_elements`, `memory_safety_migrations`, `unsafe_code_exceptions` and `memory_safety_metrics`. Roadmaps start as drafts; publication requires all six elements and a public URL; one published version per roadmap reference is enforced by a partial unique index; superseded versions are immutable; migrations must reference a memory-unsafe component of the same product; exceptions require rationale, compensating control, approval and expiry with one unrevoked exception per component; metrics are append-only with optional denominators.
- **Code and evidence:** replaced the narrative controls with TypeScript helpers for inventory, roadmap creation, element updates, publication, migration lifecycle, exceptions and metrics plus six Verification SQL queries.

## Symptom / Use-case

A software organization adopts CISA's memory safe roadmap guidance but tracks commitments in slide decks, wiki pages and ticket comments. Nobody can prove that a published roadmap contains all six elements, which components and open source dependencies are still memory unsafe, whether migration work is on schedule, whether unsafe-code exceptions are current, or whether reported metrics include denominators. The organization needs a roadmap register that:

- Inventories components with language, memory-safety flag, external dependency flag, criticality and owner.
- Versions each roadmap by reference, product and executive sponsor, with draft, published and superseded states and a public URL.
- Records one milestone per each of the six named roadmap elements with outcome, target date, status and evidence reference.
- Tracks migration work items with approach, owner, due date and lifecycle, scoped to the same product and a memory-unsafe component.
- Records time-bound unsafe-code exceptions with rationale, compensating control, approval and expiry.
- Stores dated metrics for each roadmap, with denominators for ratio metrics.
- Blocks publishing a roadmap that lacks any of the six elements or a public URL, blocks duplicate published versions per roadmap reference, and keeps superseded versions and metrics immutable.
- Provides Verification SQL for inventory exposure, roadmap element coverage, migration workload, exception expiry, latest metrics and incomplete drafts.

## Context

CISA's December 2023 publication states that memory safety vulnerabilities are the most prevalent type of disclosed software vulnerability. They are a class of errors affecting how memory can be accessed, written, allocated or deallocated, and malicious actors routinely exploit them, forcing manufacturers to release security updates and customers to patch. The publication says memory safe programming languages can eliminate memory safety vulnerabilities, so transitioning to them would likely greatly lessen the need to invest in reducing these vulnerabilities or minimizing their impact.

The guidance was jointly developed by CISA, NSA, FBI and the cybersecurity authorities of Australia, Canada, the United Kingdom and New Zealand as part of the Secure by Design campaign. It asks senior executives at every software manufacturer to reduce customer risk by prioritizing design and development practices that implement memory safe languages and to create and publish memory safe roadmaps explaining how they will eliminate memory safety vulnerabilities in their products. It states that publishing roadmaps signals taking ownership of customer security outcomes, embracing radical transparency and taking a top-down approach, and urges executives to lead from the top by publicly naming senior staff who will drive publication and assist with realigning resources as needed.

The publication's roadmap section states that software developers and support staff should develop the roadmap, which should detail how the manufacturer will modify its software development lifecycle to dramatically reduce and eventually eliminate memory unsafe code in its products. It should include six elements:

1. **Defined phases with dates and outcomes.** Break the effort into smaller projects with clear outcomes; possible phases include evaluating memory safe languages, piloting a new component or incorporating a memory safe language into an existing component, threat modeling to find the most dangerous memory unsafe code, and refactoring memory unsafe code.
2. **Date for memory safe languages in new systems.** Publish the date after which the company will write new code solely in a memory safe language, capping the number of potential new memory safety vulnerabilities.
3. **Internal developer training and integration plan.** Set aside time for developers to become proficient in writing software in the selected language, debugging, tooling, integrating the language into builds and quality control processes.
4. **External dependency plan.** Document the plan to handle dependencies on libraries written in C and C++, including open source software, because a roadmap is incomplete without covering dependencies most products use.
5. **Transparency plan.** Keep the information current with regular updates, for example quarterly or semi-annually, and publish analysis of wins and challenges, especially software development lifecycle improvements.
6. **CVE support program plan.** Publicly commit to supplying CWEs for 100 percent of CVEs in a timely manner and additional context so the industry can distinguish memory safety defects from other classes.

Planning considerations in the publication include:

- **Prioritization guidance:** start with new and smaller projects; replace self-contained memory-unsafe components by running the new component in parallel and comparing outputs; prioritize security-critical code such as handlers of user-generated content, secret-key handling, network connection code, authentication and authorization, low-level firmware and cryptographic components or roots of trust; use instrumentation; evaluate performance and complexity needs; determine which modules are CPU-bound; ramp migration with parallel systems; and wrap applications where the existing memory-unsafe application cannot be rewritten immediately.
- **Picking a language:** evaluate multiple memory safe languages before integrating them; no single language is right for all programming needs; follow standard risk management and supply chain and secure development lifecycle practices such as the NIST Risk Management Framework and Secure Software Development Framework; memory safe languages are not free from other critical vulnerabilities.
- **Staff capabilities and resourcing:** plan learning time, integration time, internal and external communities, hiring and onboarding, and a staffing pipeline.
- **Implementation challenges:** shifting security left, performance impact, existing memory-unsafe libraries and foreign function interfaces, memory protection exceptions such as the `unsafe` keyword in Rust, computer science education, and OT, low-power and IoT systems that have constrained resources and availability or real-time requirements.

The publication's mitigations section describes methods to reduce the prevalence of memory safety vulnerabilities, such as developer training, code coverage, secure coding guidelines, fuzzing, static and dynamic analysis and safer language subsets, and methods to reduce impact, such as non-executable memory, control flow integrity, address space layout randomization, compiler mitigations, sandboxing and hardened memory allocators. It presents memory safe languages as the path to eliminate the vulnerability class and allows that short-term mitigations may coexist with migration. It also notes that memory safety guarantees are qualified when data flows across language boundaries, and that the `unsafe` keyword in Rust and similar escape hatches can defeat memory protection guarantees.

For local governance, the publication is voluntary guidance. Organizations should define which products, components, milestones, metrics and exception approvals they use, and should not describe a published roadmap as CISA-endorsed or certified. The schema in this card models that local work: an inventory of components, versioned roadmaps with an executive sponsor, milestones keyed by all six elements, migration work items tied to the same product and a memory-unsafe component, time-bound exceptions, and append-only metrics with denominators for coverage ratios. Publication is guarded so a draft roadmap must contain all six elements and a public URL before it can become published, and only one version per roadmap reference can be published at a time.

## 1. Schema — Inventory, Versioned Roadmaps, Six Elements, Migrations, Exceptions and Metrics

```sql
-- migrations/0021_cisa_memory_safe_roadmap.sql
CREATE TABLE IF NOT EXISTS memory_safety_inventory (
  id                  TEXT PRIMARY KEY,
  component_ref       TEXT NOT NULL UNIQUE CHECK (length(trim(component_ref)) > 0),
  product             TEXT NOT NULL CHECK (length(trim(product)) > 0),
  language            TEXT NOT NULL CHECK (length(trim(language)) > 0),
  memory_safe         INTEGER NOT NULL CHECK (memory_safe IN (0,1)),
  external_dependency INTEGER NOT NULL CHECK (external_dependency IN (0,1)),
  criticality         TEXT NOT NULL CHECK (
    criticality IN ('LOW','MEDIUM','HIGH','CRITICAL')
  ),
  owner               TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  recorded_at         INTEGER NOT NULL,
  notes               TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS memory_safety_roadmaps (
  id                TEXT PRIMARY KEY,
  roadmap_ref       TEXT NOT NULL CHECK (length(trim(roadmap_ref)) > 0),
  version           TEXT NOT NULL CHECK (length(trim(version)) > 0),
  product           TEXT NOT NULL CHECK (length(trim(product)) > 0),
  executive_sponsor TEXT NOT NULL CHECK (length(trim(executive_sponsor)) > 0),
  public_url        TEXT CHECK (public_url IS NULL OR length(trim(public_url)) > 0),
  status            TEXT NOT NULL CHECK (status IN ('DRAFT','PUBLISHED','SUPERSEDED')),
  created_at        INTEGER NOT NULL,
  published_at      INTEGER,
  superseded_at     INTEGER,
  UNIQUE (roadmap_ref, version),
  CHECK (
    (status = 'DRAFT' AND published_at IS NULL AND superseded_at IS NULL)
    OR (status = 'PUBLISHED' AND public_url IS NOT NULL
        AND published_at IS NOT NULL AND published_at >= created_at
        AND superseded_at IS NULL)
    OR (status = 'SUPERSEDED' AND public_url IS NOT NULL
        AND published_at IS NOT NULL AND published_at >= created_at
        AND superseded_at IS NOT NULL AND superseded_at >= published_at)
  )
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_memory_roadmap_published
  ON memory_safety_roadmaps(roadmap_ref)
  WHERE status = 'PUBLISHED';

CREATE TABLE IF NOT EXISTS memory_safety_roadmap_elements (
  id           TEXT PRIMARY KEY,
  roadmap_id   TEXT NOT NULL REFERENCES memory_safety_roadmaps(id),
  element      TEXT NOT NULL CHECK (
    element IN (
      'DEFINED_PHASES',
      'MSL_NEW_SYSTEM_DATE',
      'DEVELOPER_TRAINING',
      'EXTERNAL_DEPENDENCIES',
      'TRANSPARENCY_UPDATES',
      'CVE_SUPPORT_PROGRAM'
    )
  ),
  outcome      TEXT NOT NULL CHECK (length(trim(outcome)) > 0),
  target_at    INTEGER NOT NULL,
  status       TEXT NOT NULL CHECK (
    status IN ('PLANNED','IN_PROGRESS','ACHIEVED','MISSED')
  ),
  evidence_ref TEXT,
  updated_at   INTEGER NOT NULL,
  UNIQUE (roadmap_id, element),
  CHECK (
    status != 'ACHIEVED'
    OR (evidence_ref IS NOT NULL AND length(trim(evidence_ref)) > 0)
  )
);

CREATE TABLE IF NOT EXISTS memory_safety_migrations (
  id           TEXT PRIMARY KEY,
  roadmap_id   TEXT NOT NULL REFERENCES memory_safety_roadmaps(id),
  inventory_id TEXT REFERENCES memory_safety_inventory(id),
  approach     TEXT NOT NULL CHECK (
    approach IN (
      'REWRITE',
      'WRAPPER',
      'ISOLATION',
      'REPLACE_DEPENDENCY',
      'NEW_CODE_MSL',
      'MITIGATION'
    )
  ),
  description  TEXT NOT NULL CHECK (length(trim(description)) > 0),
  owner        TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  status       TEXT NOT NULL CHECK (
    status IN ('PLANNED','IN_PROGRESS','BLOCKED','COMPLETED','CANCELLED')
  ),
  opened_at    INTEGER NOT NULL,
  due_at       INTEGER,
  completed_at INTEGER,
  CHECK (due_at IS NULL OR due_at >= opened_at),
  CHECK (
    (status IN ('COMPLETED','CANCELLED') AND completed_at IS NOT NULL
      AND completed_at >= opened_at)
    OR (status IN ('PLANNED','IN_PROGRESS','BLOCKED') AND completed_at IS NULL)
  )
);

CREATE TABLE IF NOT EXISTS unsafe_code_exceptions (
  id                   TEXT PRIMARY KEY,
  inventory_id         TEXT NOT NULL REFERENCES memory_safety_inventory(id),
  rationale            TEXT NOT NULL CHECK (length(trim(rationale)) > 0),
  compensating_control TEXT NOT NULL CHECK (length(trim(compensating_control)) > 0),
  approved_by          TEXT NOT NULL CHECK (length(trim(approved_by)) > 0),
  approved_at          INTEGER NOT NULL,
  expires_at           INTEGER NOT NULL,
  revoked_at           INTEGER,
  revoked_by           TEXT,
  CHECK (expires_at > approved_at),
  CHECK (
    (revoked_at IS NULL AND revoked_by IS NULL)
    OR (revoked_at IS NOT NULL AND revoked_by IS NOT NULL
        AND length(trim(revoked_by)) > 0 AND revoked_at >= approved_at)
  )
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_unsafe_code_exception_active
  ON unsafe_code_exceptions(inventory_id)
  WHERE revoked_at IS NULL;

CREATE TABLE IF NOT EXISTS memory_safety_metrics (
  id           TEXT PRIMARY KEY,
  roadmap_id   TEXT NOT NULL REFERENCES memory_safety_roadmaps(id),
  metric       TEXT NOT NULL CHECK (
    metric IN (
      'UNSAFE_COMPONENTS',
      'MIGRATED_COMPONENTS',
      'NEW_UNSAFE_CODE',
      'OPEN_EXCEPTIONS',
      'TRAINING_HOURS',
      'CVE_CWE_COVERAGE'
    )
  ),
  metric_value INTEGER NOT NULL CHECK (metric_value >= 0),
  denominator  INTEGER CHECK (denominator IS NULL OR denominator > 0),
  measured_at  INTEGER NOT NULL,
  source_ref   TEXT NOT NULL CHECK (length(trim(source_ref)) > 0),
  UNIQUE (roadmap_id, metric, measured_at),
  CHECK (
    metric != 'CVE_CWE_COVERAGE'
    OR (denominator IS NOT NULL AND metric_value <= denominator)
  )
);

CREATE TRIGGER IF NOT EXISTS trg_memory_roadmap_insert_draft
BEFORE INSERT ON memory_safety_roadmaps
WHEN NEW.status != 'DRAFT'
BEGIN
  SELECT RAISE(ABORT, 'memory safety roadmap must start as DRAFT');
END;

CREATE TRIGGER IF NOT EXISTS trg_memory_roadmap_publish_guard
BEFORE UPDATE OF status ON memory_safety_roadmaps
WHEN NEW.status = 'PUBLISHED' AND OLD.status = 'DRAFT'
BEGIN
  SELECT CASE
    WHEN NEW.published_at IS NULL OR NEW.public_url IS NULL
      OR length(trim(NEW.public_url)) = 0
    THEN RAISE(ABORT, 'publishing requires published_at and public_url')
    WHEN (
      SELECT COUNT(DISTINCT e.element)
      FROM memory_safety_roadmap_elements e
      WHERE e.roadmap_id = NEW.id
    ) != 6
    THEN RAISE(ABORT, 'publishing requires all six roadmap elements')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_memory_roadmap_update_guard
BEFORE UPDATE ON memory_safety_roadmaps
BEGIN
  SELECT CASE
    WHEN OLD.status = 'SUPERSEDED'
      THEN RAISE(ABORT, 'superseded roadmap is immutable')
    WHEN OLD.status = 'DRAFT' AND NEW.status = 'SUPERSEDED'
      THEN RAISE(ABORT, 'only a published roadmap can be superseded')
    WHEN OLD.status = 'PUBLISHED' AND NEW.status = 'DRAFT'
      THEN RAISE(ABORT, 'published roadmap cannot revert to draft')
    WHEN NEW.roadmap_ref != OLD.roadmap_ref OR NEW.version != OLD.version
      OR NEW.product != OLD.product OR NEW.executive_sponsor != OLD.executive_sponsor
      OR NEW.created_at != OLD.created_at
      THEN RAISE(ABORT, 'roadmap identity fields are immutable')
    WHEN OLD.status = 'PUBLISHED'
      AND NEW.status IN ('PUBLISHED','SUPERSEDED')
      AND (NEW.public_url IS NOT OLD.public_url
        OR NEW.published_at IS NOT OLD.published_at)
      THEN RAISE(ABORT, 'published roadmap content is immutable; publish a new version')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_memory_roadmap_no_delete
BEFORE DELETE ON memory_safety_roadmaps
WHEN OLD.status IN ('PUBLISHED','SUPERSEDED')
BEGIN
  SELECT RAISE(ABORT, 'published or superseded roadmap is not deleted');
END;

CREATE TRIGGER IF NOT EXISTS trg_roadmap_element_insert_guard
BEFORE INSERT ON memory_safety_roadmap_elements
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1 FROM memory_safety_roadmaps r
      WHERE r.id = NEW.roadmap_id AND r.created_at <= NEW.updated_at
    )
    THEN RAISE(ABORT, 'element must reference a roadmap and not precede its creation')
    WHEN EXISTS (
      SELECT 1 FROM memory_safety_roadmaps r
      WHERE r.id = NEW.roadmap_id AND r.status = 'SUPERSEDED'
    )
    THEN RAISE(ABORT, 'cannot add elements to a superseded roadmap')
    WHEN NEW.target_at < (
      SELECT r.created_at FROM memory_safety_roadmaps r WHERE r.id = NEW.roadmap_id
    )
    THEN RAISE(ABORT, 'element target must not precede roadmap creation')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_roadmap_element_update_guard
BEFORE UPDATE ON memory_safety_roadmap_elements
BEGIN
  SELECT CASE
    WHEN NEW.id != OLD.id OR NEW.roadmap_id != OLD.roadmap_id
      OR NEW.element != OLD.element
      THEN RAISE(ABORT, 'roadmap element identity is immutable')
    WHEN EXISTS (
      SELECT 1 FROM memory_safety_roadmaps r
      WHERE r.id = NEW.roadmap_id AND r.status = 'SUPERSEDED'
    )
    THEN RAISE(ABORT, 'cannot update elements of a superseded roadmap')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_memory_migration_insert_guard
BEFORE INSERT ON memory_safety_migrations
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1 FROM memory_safety_roadmaps r
      WHERE r.id = NEW.roadmap_id AND r.created_at <= NEW.opened_at
    )
    THEN RAISE(ABORT, 'migration must reference a roadmap and not precede its creation')
    WHEN EXISTS (
      SELECT 1 FROM memory_safety_roadmaps r
      WHERE r.id = NEW.roadmap_id AND r.status = 'SUPERSEDED'
    )
    THEN RAISE(ABORT, 'cannot add migrations to a superseded roadmap')
    WHEN NEW.inventory_id IS NOT NULL AND NOT EXISTS (
      SELECT 1
      FROM memory_safety_inventory i
      JOIN memory_safety_roadmaps r ON r.id = NEW.roadmap_id
      WHERE i.id = NEW.inventory_id
        AND i.product = r.product
        AND i.memory_safe = 0
    )
    THEN RAISE(ABORT, 'migration inventory must be a memory-unsafe component of the same product')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_memory_migration_update_guard
BEFORE UPDATE ON memory_safety_migrations
BEGIN
  SELECT CASE
    WHEN OLD.status IN ('COMPLETED','CANCELLED')
      THEN RAISE(ABORT, 'completed or cancelled migration is immutable')
    WHEN NEW.id != OLD.id OR NEW.roadmap_id != OLD.roadmap_id
      OR NEW.inventory_id IS NOT OLD.inventory_id
      OR NEW.approach != OLD.approach OR NEW.description != OLD.description
      OR NEW.opened_at != OLD.opened_at OR NEW.due_at IS NOT OLD.due_at
      THEN RAISE(ABORT, 'migration identity fields are immutable')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_memory_migration_no_delete
BEFORE DELETE ON memory_safety_migrations
BEGIN
  SELECT RAISE(ABORT, 'memory safety migrations are not deleted');
END;

CREATE TRIGGER IF NOT EXISTS trg_unsafe_code_exception_scope
BEFORE INSERT ON unsafe_code_exceptions
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1 FROM memory_safety_inventory i
      WHERE i.id = NEW.inventory_id AND i.memory_safe = 0
    )
    THEN RAISE(ABORT, 'unsafe-code exception requires a memory-unsafe component')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_unsafe_code_exception_no_delete
BEFORE DELETE ON unsafe_code_exceptions
BEGIN
  SELECT RAISE(ABORT, 'unsafe-code exceptions are retained');
END;

CREATE TRIGGER IF NOT EXISTS trg_memory_metric_insert_guard
BEFORE INSERT ON memory_safety_metrics
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1 FROM memory_safety_roadmaps r
      WHERE r.id = NEW.roadmap_id AND r.created_at <= NEW.measured_at
    )
    THEN RAISE(ABORT, 'metric must reference a roadmap and not precede its creation')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_memory_metric_no_update
BEFORE UPDATE ON memory_safety_metrics
BEGIN
  SELECT RAISE(ABORT, 'memory_safety_metrics is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_memory_metric_no_delete
BEFORE DELETE ON memory_safety_metrics
BEGIN
  SELECT RAISE(ABORT, 'memory_safety_metrics is append-only');
END;

CREATE INDEX IF NOT EXISTS idx_memory_inventory_product
  ON memory_safety_inventory(product, memory_safe, criticality);
CREATE INDEX IF NOT EXISTS idx_memory_elements_roadmap
  ON memory_safety_roadmap_elements(roadmap_id, element, status);
CREATE INDEX IF NOT EXISTS idx_memory_migrations_roadmap
  ON memory_safety_migrations(roadmap_id, status, due_at);
CREATE INDEX IF NOT EXISTS idx_memory_metrics_roadmap
  ON memory_safety_metrics(roadmap_id, metric, measured_at);
```

Inventory rows distinguish memory-safe from memory-unsafe components and internal code from external dependencies, with criticality and an owner. Roadmaps are unique per reference and version. Roadmap rows start as `DRAFT`; the check constraint requires published versions to carry a public URL, publication and supersession timestamps, and the partial unique index allows only one `PUBLISHED` version per roadmap reference. The publish trigger requires all six element values to be present, and superseded rows cannot be updated or deleted. Each roadmap element is unique per roadmap and element, and an `ACHIEVED` element requires an evidence reference. Migrations can target a roadmap without an inventory row or a memory-unsafe component of the same product, cannot start before the roadmap was created, and cannot be added to a superseded roadmap; completed or cancelled migrations are immutable and migrations are never deleted. Exceptions apply only to memory-unsafe components; an exception needs a compensating control and an expiry later than approval, and only one unrevoked exception per component is allowed. Metrics are append-only, unique per roadmap, metric and measurement time, and coverage metrics require a denominator at least as large as the numerator.

## 2. TypeScript — Inventory, Roadmap, Element, Publication, Migration, Exception and Metric Helpers

```typescript
export {};

type Criticality = 'LOW' | 'MEDIUM' | 'HIGH' | 'CRITICAL';
type RoadmapElement =
  | 'DEFINED_PHASES'
  | 'MSL_NEW_SYSTEM_DATE'
  | 'DEVELOPER_TRAINING'
  | 'EXTERNAL_DEPENDENCIES'
  | 'TRANSPARENCY_UPDATES'
  | 'CVE_SUPPORT_PROGRAM';
type ElementStatus = 'PLANNED' | 'IN_PROGRESS' | 'ACHIEVED' | 'MISSED';
type MigrationApproach =
  | 'REWRITE'
  | 'WRAPPER'
  | 'ISOLATION'
  | 'REPLACE_DEPENDENCY'
  | 'NEW_CODE_MSL'
  | 'MITIGATION';
type MigrationStatus = 'PLANNED' | 'IN_PROGRESS' | 'BLOCKED' | 'COMPLETED' | 'CANCELLED';
type MetricName =
  | 'UNSAFE_COMPONENTS'
  | 'MIGRATED_COMPONENTS'
  | 'NEW_UNSAFE_CODE'
  | 'OPEN_EXCEPTIONS'
  | 'TRAINING_HOURS'
  | 'CVE_CWE_COVERAGE';

interface DbResult<T> {
  results: T[];
  success: boolean;
  meta: { changes: number };
}

interface PreparedStatement {
  bind(...values: unknown[]): PreparedStatement;
  first<T = Record<string, unknown>(): Promise<T | null>;
  all<T = Record<string, unknown>(): Promise<{ results: T[] }>;
  run<T = Record<string, unknown>(): Promise<DbResult<T>>;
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

export async function registerMemoryComponent(
  env: Env,
  input: {
    componentRef: string;
    product: string;
    language: string;
    memorySafe: boolean;
    externalDependency: boolean;
    criticality: Criticality;
    owner: string;
    recordedAt?: number;
    notes?: string;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO memory_safety_inventory
       (id, component_ref, product, language, memory_safe,
        external_dependency, criticality, owner, recorded_at, notes)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    requireText(input.componentRef, 'componentRef'),
    requireText(input.product, 'product'),
    requireText(input.language, 'language'),
    input.memorySafe ? 1 : 0,
    input.externalDependency ? 1 : 0,
    input.criticality,
    requireText(input.owner, 'owner'),
    input.recordedAt ?? epochSeconds(),
    (input.notes ?? '').trim(),
  ).run();
  return id;
}

export async function createMemorySafetyRoadmap(
  env: Env,
  input: {
    roadmapRef: string;
    version: string;
    product: string;
    executiveSponsor: string;
    createdAt?: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO memory_safety_roadmaps
       (id, roadmap_ref, version, product, executive_sponsor, status, created_at)
     VALUES (?, ?, ?, ?, ?, 'DRAFT', ?)`,
  ).bind(
    id,
    requireText(input.roadmapRef, 'roadmapRef'),
    requireText(input.version, 'version'),
    requireText(input.product, 'product'),
    requireText(input.executiveSponsor, 'executiveSponsor'),
    input.createdAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function upsertRoadmapElement(
  env: Env,
  input: {
    roadmapId: string;
    element: RoadmapElement;
    outcome: string;
    targetAt: number;
    status: ElementStatus;
    evidenceRef?: string | null;
    updatedAt?: number;
  },
): Promise<void> {
  const evidenceRef = input.evidenceRef ? requireText(input.evidenceRef, 'evidenceRef') : null;
  await env.DB.prepare(
    `INSERT INTO memory_safety_roadmap_elements
       (id, roadmap_id, element, outcome, target_at, status, evidence_ref, updated_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)
     ON CONFLICT(roadmap_id, element) DO UPDATE SET
       outcome = excluded.outcome,
       target_at = excluded.target_at,
       status = excluded.status,
       evidence_ref = excluded.evidence_ref,
       updated_at = excluded.updated_at`,
  ).bind(
    crypto.randomUUID(),
    requireText(input.roadmapId, 'roadmapId'),
    input.element,
    requireText(input.outcome, 'outcome'),
    input.targetAt,
    input.status,
    evidenceRef,
    input.updatedAt ?? epochSeconds(),
  ).run();
}

export async function publishMemorySafetyRoadmap(
  env: Env,
  input: {
    roadmapId: string;
    publicUrl: string;
    publishedAt?: number;
  },
): Promise<void> {
  const publishedAt = input.publishedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE memory_safety_roadmaps
        SET status = 'PUBLISHED', public_url = ?, published_at = ?
      WHERE id = ? AND status = 'DRAFT'`,
  ).bind(
    requireText(input.publicUrl, 'publicUrl'),
    publishedAt,
    requireText(input.roadmapId, 'roadmapId'),
  ).run();
  if (result.meta.changes === 0) {
    throw new Error('roadmap must exist in DRAFT status to publish');
  }
}

export async function publishMemorySafetyRoadmapVersion(
  env: Env,
  input: {
    roadmapId: string;
    publicUrl: string;
    publishedAt?: number;
  },
): Promise<void> {
  const roadmapId = requireText(input.roadmapId, 'roadmapId');
  const publicUrl = requireText(input.publicUrl, 'publicUrl');
  const publishedAt = input.publishedAt ?? epochSeconds();
  const check = await env.DB.prepare(
    `SELECT r.roadmap_ref AS roadmap_ref,
            r.status AS status,
            (SELECT COUNT(DISTINCT e.element)
               FROM memory_safety_roadmap_elements e
              WHERE e.roadmap_id = r.id) AS elements
       FROM memory_safety_roadmaps r
      WHERE r.id = ?`,
  ).bind(roadmapId).first<{ roadmap_ref: string; status: string; elements: number }>();
  if (!check) {
    throw new Error('roadmap not found');
  }
  if (check.status !== 'DRAFT') {
    throw new Error('roadmap must be DRAFT before publication');
  }
  if (check.elements !== 6) {
    throw new Error('roadmap must define all six elements before publication');
  }
  await env.DB.batch([
    env.DB.prepare(
      `UPDATE memory_safety_roadmaps
          SET status = 'SUPERSEDED', superseded_at = ?
        WHERE roadmap_ref = ? AND status = 'PUBLISHED' AND id != ?`,
    ).bind(publishedAt, check.roadmap_ref, roadmapId),
    env.DB.prepare(
      `UPDATE memory_safety_roadmaps
          SET status = 'PUBLISHED', public_url = ?, published_at = ?
        WHERE id = ? AND status = 'DRAFT'`,
    ).bind(publicUrl, publishedAt, roadmapId),
  ]);
}

export async function supersedeMemorySafetyRoadmap(
  env: Env,
  input: { roadmapId: string; supersededAt?: number },
): Promise<void> {
  const result = await env.DB.prepare(
    `UPDATE memory_safety_roadmaps
        SET status = 'SUPERSEDED', superseded_at = ?
      WHERE id = ? AND status = 'PUBLISHED'`,
  ).bind(
    input.supersededAt ?? epochSeconds(),
    requireText(input.roadmapId, 'roadmapId'),
  ).run();
  if (result.meta.changes === 0) {
    throw new Error('published roadmap not found');
  }
}

export async function createMemoryMigration(
  env: Env,
  input: {
    roadmapId: string;
    inventoryId?: string | null;
    approach: MigrationApproach;
    description: string;
    owner: string;
    dueAt?: number | null;
    openedAt?: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO memory_safety_migrations
       (id, roadmap_id, inventory_id, approach, description, owner,
        status, opened_at, due_at)
     VALUES (?, ?, ?, ?, ?, ?, 'PLANNED', ?, ?)`,
  ).bind(
    id,
    requireText(input.roadmapId, 'roadmapId'),
    input.inventoryId ? requireText(input.inventoryId, 'inventoryId') : null,
    input.approach,
    requireText(input.description, 'description'),
    requireText(input.owner, 'owner'),
    input.openedAt ?? epochSeconds(),
    input.dueAt ?? null,
  ).run();
  return id;
}

export async function closeMemoryMigration(
  env: Env,
  input: {
    migrationId: string;
    status: 'COMPLETED' | 'CANCELLED';
    completedAt?: number;
  },
): Promise<void> {
  const result = await env.DB.prepare(
    `UPDATE memory_safety_migrations
        SET status = ?, completed_at = ?
      WHERE id = ? AND status IN ('PLANNED','IN_PROGRESS','BLOCKED')`,
  ).bind(
    input.status,
    input.completedAt ?? epochSeconds(),
    requireText(input.migrationId, 'migrationId'),
  ).run();
  if (result.meta.changes === 0) {
    throw new Error('open memory migration not found');
  }
}

export async function setMemoryMigrationStatus(
  env: Env,
  input: { migrationId: string; status: 'PLANNED' | 'IN_PROGRESS' | 'BLOCKED' },
): Promise<void> {
  const result = await env.DB.prepare(
    `UPDATE memory_safety_migrations
        SET status = ?
      WHERE id = ? AND status IN ('PLANNED','IN_PROGRESS','BLOCKED')`,
  ).bind(
    input.status,
    requireText(input.migrationId, 'migrationId'),
  ).run();
  if (result.meta.changes === 0) {
    throw new Error('open memory migration not found');
  }
}

export async function approveUnsafeCodeException(
  env: Env,
  input: {
    inventoryId: string;
    rationale: string;
    compensatingControl: string;
    approvedBy: string;
    approvedAt?: number;
    expiresAt: number;
  },
): Promise<string> {
  const approvedAt = input.approvedAt ?? epochSeconds();
  if (input.expiresAt <= approvedAt) {
    throw new Error('expiresAt must be later than approvedAt');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO unsafe_code_exceptions
       (id, inventory_id, rationale, compensating_control,
        approved_by, approved_at, expires_at)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    requireText(input.inventoryId, 'inventoryId'),
    requireText(input.rationale, 'rationale'),
    requireText(input.compensatingControl, 'compensatingControl'),
    requireText(input.approvedBy, 'approvedBy'),
    approvedAt,
    input.expiresAt,
  ).run();
  return id;
}

export async function revokeUnsafeCodeException(
  env: Env,
  input: { exceptionId: string; revokedBy: string; revokedAt?: number },
): Promise<void> {
  const result = await env.DB.prepare(
    `UPDATE unsafe_code_exceptions
        SET revoked_at = ?, revoked_by = ?
      WHERE id = ? AND revoked_at IS NULL`,
  ).bind(
    input.revokedAt ?? epochSeconds(),
    requireText(input.revokedBy, 'revokedBy'),
    requireText(input.exceptionId, 'exceptionId'),
  ).run();
  if (result.meta.changes === 0) {
    throw new Error('active unsafe-code exception not found');
  }
}

export async function recordMemorySafetyMetric(
  env: Env,
  input: {
    roadmapId: string;
    metric: MetricName;
    metricValue: number;
    denominator?: number | null;
    measuredAt?: number;
    sourceRef: string;
  },
): Promise<string> {
  if (!Number.isInteger(input.metricValue) || input.metricValue < 0) {
    throw new Error('metricValue must be a non-negative integer');
  }
  if (input.metric === 'CVE_CWE_COVERAGE') {
    if (!Number.isInteger(input.denominator) || (input.denominator ?? 0) <= 0) {
      throw new Error('CVE_CWE_COVERAGE requires a positive denominator');
    }
    if (input.metricValue > (input.denominator ?? 0)) {
      throw new Error('CVE_CWE_COVERAGE value cannot exceed denominator');
    }
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO memory_safety_metrics
       (id, roadmap_id, metric, metric_value, denominator, measured_at, source_ref)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    requireText(input.roadmapId, 'roadmapId'),
    input.metric,
    input.metricValue,
    input.denominator ?? null,
    input.measuredAt ?? epochSeconds(),
    requireText(input.sourceRef, 'sourceRef'),
  ).run();
  return id;
}
```

The helpers enforce required text fields, keep roadmap creation in draft state, upsert at most one milestone per roadmap and element, and publish a version by superseding the current published version and publishing the draft in one batch after checking the six elements. Publication helpers return clear errors when a roadmap is not draft or incomplete; database triggers and the partial unique index remain authoritative. Migration helpers create planned work and close it with a completion timestamp; closed migrations cannot be reopened by the helpers or triggers. Exception helpers validate the expiry ordering and revoke active exceptions; the partial unique index prevents a second unrevoked exception for the same component. Metric helpers validate non-negative counts and require a positive denominator with numerator not exceeding denominator for CVE CWE coverage.

## 3. Verification

```sql
SELECT
  i.memory_safe,
  i.external_dependency,
  i.criticality,
  COUNT(*) AS components,
  SUM(CASE WHEN e.id IS NOT NULL THEN 1 ELSE 0 END) AS active_exceptions
FROM memory_safety_inventory i
LEFT JOIN unsafe_code_exceptions e
  ON e.inventory_id = i.id AND e.revoked_at IS NULL
GROUP BY i.memory_safe, i.external_dependency, i.criticality
ORDER BY i.memory_safe, i.criticality, i.external_dependency;
```

```sql
SELECT
  r.id,
  r.roadmap_ref,
  r.version,
  r.product,
  r.status,
  COUNT(DISTINCT e.element) AS elements_defined,
  COALESCE(SUM(CASE WHEN e.status = 'ACHIEVED' THEN 1 ELSE 0 END), 0) AS elements_achieved,
  MAX(CASE WHEN e.element = 'MSL_NEW_SYSTEM_DATE' THEN e.target_at END) AS new_system_msl_at
FROM memory_safety_roadmaps r
LEFT JOIN memory_safety_roadmap_elements e ON e.roadmap_id = r.id
GROUP BY r.id
ORDER BY r.roadmap_ref, r.version;
```

```sql
SELECT
  m.id,
  m.roadmap_id,
  m.inventory_id,
  m.approach,
  m.owner,
  m.status,
  m.opened_at,
  m.due_at,
  CASE
    WHEN m.due_at IS NOT NULL
      AND m.status IN ('PLANNED','IN_PROGRESS','BLOCKED')
      AND m.due_at < CAST(strftime('%s','now') AS INTEGER)
    THEN 1 ELSE 0
  END AS overdue
FROM memory_safety_migrations m
ORDER BY overdue DESC, m.due_at, m.opened_at;
```

```sql
SELECT
  e.id,
  e.inventory_id,
  i.component_ref,
  i.product,
  i.criticality,
  e.approved_by,
  e.approved_at,
  e.expires_at,
  CAST((e.expires_at - CAST(strftime('%s','now') AS INTEGER)) / 86400 AS INTEGER) AS days_remaining
FROM unsafe_code_exceptions e
JOIN memory_safety_inventory i ON i.id = e.inventory_id
WHERE e.revoked_at IS NULL
ORDER BY e.expires_at;
```

```sql
SELECT
  m.roadmap_id,
  m.metric,
  m.metric_value,
  m.denominator,
  m.measured_at,
  CASE
    WHEN m.denominator IS NOT NULL AND m.denominator > 0
    THEN ROUND(100.0 * m.metric_value / m.denominator, 1)
    ELSE NULL
  END AS pct
FROM memory_safety_metrics m
WHERE m.measured_at = (
  SELECT MAX(x.measured_at)
  FROM memory_safety_metrics x
  WHERE x.roadmap_id = m.roadmap_id AND x.metric = m.metric
)
ORDER BY m.roadmap_id, m.metric;
```

```sql
SELECT
  r.id,
  r.roadmap_ref,
  r.version,
  r.status,
  GROUP_CONCAT(e.element, ',') AS elements_present
FROM memory_safety_roadmaps r
LEFT JOIN memory_safety_roadmap_elements e ON e.roadmap_id = r.id
WHERE r.status = 'DRAFT'
GROUP BY r.id
HAVING COUNT(DISTINCT e.element) < 6
ORDER BY r.roadmap_ref, r.version;
```

## Anti-patterns

- Treating a language choice as eliminating all vulnerabilities; memory safe languages do not remove logic, design or configuration defects.
- Counting bindings, wrappers or foreign function interfaces as memory safe while unsafe code remains exposed without boundary analysis, input bounds checks and isolation.
- Publishing a roadmap that omits any of the six named elements, has no public URL, or has no executive sponsor and named senior owner.
- Presenting a published roadmap as a CISA certification or as evidence that CISA reviewed or endorsed the plan.
- Rewriting legacy code without dependency analysis, measuring only lines migrated, or hiding memory-unsafe exceptions instead of recording compensating controls and expiry.
- Reporting completion percentages without denominators or blind spots, or counting short-term mitigations as elimination of the vulnerability class.
- Editing or deleting a published or superseded roadmap instead of creating a new version with its own publication date.

## Gotchas

- Memory safety guarantees are qualified across foreign function interfaces and language boundaries; marshalling, error handling, concurrency, debugging and versioning need explicit testing.
- The `unsafe` keyword in Rust and equivalent escape hatches can defeat guarantees; exceptions should name the component, rationale, compensating control, approver and expiry rather than being implicit.
- External dependencies are in scope: the external dependency element must cover open source and C/C++ libraries, not only first-party code.
- The CVE support program element expects a public commitment to supply CWEs for 100 percent of CVEs in a timely manner; store coverage metrics with a denominator.
- Roadmaps should be updated regularly, for example quarterly or semi-annually; keep version history instead of overwriting the prior published plan.
- OT, low-power and IoT systems may lack memory safe language availability or real-time tooling; record constraints and dates instead of claiming a transition that cannot be tested.
- The partial unique index permits only one published version per roadmap reference; publish the new version in the same batch that supersedes the old one so the transaction does not leave no published version.
- Draft roadmaps are allowed to have fewer than six elements; the publish guard is the enforcement point, and the final Verification query surfaces incomplete drafts for review.

## Related

- [CISA federal government vulnerability response playbook](cisa-federal-vulnerability-response-playbook.md)
- [CISA secure by design bad-practice exception register](cisa-secure-by-design-bad-practice-exception-register.md)
- [CISA secure by default product governance](cisa-secure-by-default-governance.md)
- [CISA cross-sector cybersecurity performance goals](cisa-cross-sector-cybersecurity-performance-goals.md)
- [NIST CSF 2.0 implementation on Workers](nist-csf-2-0-implementation-workers.md)
- [CIS Controls v8.1 overview](cis-controls-v8-1-overview.md)

## Sources

- CISA The Case for Memory Safe Roadmaps: https://www.cisa.gov/resources-tools/resources/case-memory-safe-roadmaps
- CISA The Case for Memory Safe Roadmaps PDF: https://www.cisa.gov/sites/default/files/2023-12/The-Case-for-Memory-Safe-Roadmaps-508c.pdf
- CISA Secure by Design: https://www.cisa.gov/securebydesign
- CISA Secure-by-Design joint guidance: https://www.cisa.gov/resources-tools/resources/secure-by-design
- CISA Secure by Design Pledge: https://www.cisa.gov/securebydesign/pledge
- CISA Exploring Memory Safety in Critical Open Source Projects: https://www.cisa.gov/resources-tools/resources/exploring-memory-safety-critical-open-source-projects
- CISA Secure by Demand Guide: https://www.cisa.gov/resources-tools/resources/secure-demand-guide
- NIST Secure Software Development Framework: https://csrc.nist.gov/Projects/ssdf
