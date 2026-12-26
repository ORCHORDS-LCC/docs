---
title: "CISA Secure by Default Product Governance"
owner: "Documentation Maintainer"
status: "approved"
classification: "public"
last-reviewed: "2026-09-01"
review-cycle: "90 days"
next-review: "2026-11-30"
---

# CISA Secure by Default Product Governance

## Status correction

Corrected on 2026-12-26 against CISA's Secure by Design landing page, the Secure-by-Design joint guidance resource page and October 25, 2023 revision of *Shifting the Balance of Cybersecurity Risk: Principles and Approaches for Secure by Design Software*, CISA's Secure by Design Pledge page, and CISA and FBI's Product Security Bad Practices guidance.

Earlier revisions summarized the publication as "CISA Secure by Design guidance: Secure by Default" and cited only the Secure by Design landing page. The old narrative said Secure by Default examples include eliminating default passwords, enabling multifactor authentication and logging, supporting single sign-on, reducing dangerous legacy features and making security settings understandable; those practices are supported by the joint guidance's Secure-by-Default tactics, but the old card did not name the joint guidance, its three Secure by Design principles, the updated October 2023 revision, or the separate voluntary Secure by Design Pledge. The old workflow also presented local control choices as publication requirements, including defining abuse cases before defaults, requiring executive approval for commercial exceptions, and testing recovery and tenant creation; CISA does not state those specific approval and test rules. The landing page states that out-of-the-box products should be secure with additional security features such as multi-factor authentication, logging and single sign-on available at no extra cost, and it points to the joint guidance whitepaper and the pledge of over 200 software manufacturers. The updated joint guidance defines Secure-by-Default products as resilient against prevalent exploitation techniques out of the box without added charge, protects against prevalent threats without end-users taking additional steps, and makes customers aware that deviating from safe defaults increases compromise likelihood unless compensating controls are applied. The voluntary pledge has seven goals and CISA states that it does not enforce or verify adherence. The card now separates publication guidance from local product governance records with current default-control decisions, time-bound exceptions, release checks, exception reviews and hashed evidence, TypeScript helpers and six Verification SQL queries.

- **Definition and source:** Secure by default is a form of secure by design. The joint guidance's three principles are taking ownership of customer security outcomes, embracing radical transparency and accountability, and leading from the top. A secure configuration should be the default baseline; manufacturers should automatically enable the most important security controls and provide the ability to use and further configure controls at no additional cost; the complexity of security configuration should not be a customer problem.
- **Secure-by-Default tactics:** eliminate default passwords; mandate multifactor authentication for privileged users and make it opt-out rather than opt-in; prioritize forward-looking security over backwards compatibility by removing insecure features even when that causes breaking changes; track and reduce the size of hardening guides; consider the user experience consequences of security settings; provide loosening guides that explain in plain language the risk of deviating from safe defaults instead of hardening guides that shift configuration work to customers.
- **Voluntary pledge:** the Secure by Design Pledge is voluntary and not legally binding, focused on enterprise software products and services including on-premises software, cloud services and software as a service; physical IoT and consumer products are not scoped. Its seven goals cover multi-factor authentication, default passwords, reducing entire classes of vulnerability, security patches, vulnerability disclosure policy, CVEs, and evidence of intrusions, with measurable progress within one year and public reporting encouraged. CISA does not enforce or verify adherence.
- **Related bad-practice guidance:** CISA and FBI's Product Security Bad Practices Version 2 (January 2025) is voluntary and non-binding and lists concrete risky defaults, including default passwords, IT products lacking MFA including phishing-resistant MFA in the baseline or not enabling MFA by default for administrator accounts, and insufficient logging; it notes specific exceptions for announced end-of-support dates and OT safety cases.
- **Record model and guards:** replaced the generic workflow with `products`, `default_control_decisions`, `default_exceptions`, `release_checks`, `default_exception_reviews` and `default_control_evidence`. Each product has one current decision per control via a partial unique index; superseded decisions are immutable. Exceptions require scope, rationale, compensating control, approver, approval time and expiry, with one unrevoked exception per control. A release check marked `PASS` is rejected when a current control is not enabled by default or requires extra cost and lacks an active unexpired exception at the check time. Reviews and evidence are append-only and evidence records a SHA-256 digest.
- **Code and evidence:** replaced narrative controls with TypeScript helpers for products, decisions, exceptions, release checks, reviews and evidence plus six Verification SQL queries.

## Symptom / Use-case

A software manufacturer publishes a secure-by-design statement but tracks product defaults in release notes, license comparison sheets and support tickets. Nobody can prove which controls are enabled by default in the baseline, which exceptions are current, whether a release passed secure-default checks, or whether exception reviews and evidence exist. The organization needs a default-governance register that:

- Registers products with delivery model and accountable owner.
- Records current and superseded default-control decisions per product and control, including whether the control is enabled by default and whether it requires extra cost.
- Records time-bound exceptions with scope, rationale, compensating control, approver, approval time and expiry.
- Records release checks for fresh install, upgrade, recovery and tenant creation with pass or fail results and notes.
- Blocks a `PASS` release check when a current control is disabled, opt-in, unavailable or charged extra without an active unexpired exception at the check time.
- Records append-only exception reviews and control evidence with SHA-256 digests.
- Provides Verification SQL for current posture, unexcepted risky controls, expiring exceptions, release check outcomes, review coverage and evidence gaps.

## Context

CISA's Secure by Design page states that products designed with Secure by Design principles prioritize customer security as a core business requirement rather than merely treating it as a technical feature. During design, companies should implement the principles to decrease the number of exploitable flaws before introducing products to the market. It states: "Out-of-the-box, products should be secure with additional security features such as multi-factor authentication (MFA), logging, and single sign-on (SSO) available at no extra cost." The page invites software manufacturers to take the Secure by Design Pledge and describes over 200 manufacturers committing to specific, measurable actions, and it links the initial joint guidance whitepaper and related resources including the memory-safe roadmap guidance and Secure by Demand procurement guide.

The joint guidance resource page identifies *Shifting the Balance of Cybersecurity Risk: Principles and Approaches for Secure by Design Software* as initially published in April 2023 and revised October 25, 2023 with 17 U.S. and international partners. The October 2023 update expands the three principles: take ownership of customer security outcomes, embrace radical transparency and accountability, and lead from the top. The guidance covers Secure-by-Design and Secure-by-Default practices. The Secure-by-Default section states that these products are resilient against prevalent exploitation techniques out of the box without added charge, protect against prevalent threats and vulnerabilities without end-users taking additional steps, and are designed to make customers acutely aware that deviating from safe defaults increases the likelihood of compromise unless they implement additional compensatory controls.

The joint guidance's Secure-by-Default tactics include:

- **Default baseline:** a secure configuration should be the default baseline; products should automatically enable the most important security controls and provide the ability to use and further configure controls at no additional cost.
- **Eliminate default passwords:** products should not ship with universally shared passwords; manufacturers should require administrators to set a strong password during installation and configuration, use instance-unique or time-limited setup credentials, require physical access for setup, or run migration campaigns for existing deployments.
- **Mandate MFA for privileged users:** administrators are high-value targets; products should make MFA opt-out rather than opt-in and regularly prompt administrators to enroll until MFA is enabled.
- **Authorization profiles and safe defaults:** publish a recommended authorization profile and warn customers about increased risk when they deviate from it.
- **Forward-looking security over backwards compatibility:** prioritize security over backwards compatibility and remove insecure features even if doing so causes breaking changes; announce and deprecate unsafe features and protocols.
- **Shrink hardening guides:** reduce hardening guide size over time by integrating its contents into default configurations.
- **Consider security settings' user experience:** every new setting adds cognitive burden; ideally a setting should not exist, and when configuration is necessary the default should be broadly secure against common threats.
- **Provide loosening guides:** instead of hardening guides that list how to secure products, explain in plain language which changes customers might make and the resulting security risks; security tradeoffs should be determined by customers' senior executives.

The Secure by Design Pledge page describes a voluntary pledge focused on enterprise software products and services, including on-premises software, cloud services and software as a service; physical IoT and consumer products are not scoped, though companies may demonstrate progress there. Manufacturers pledge a good-faith effort toward seven goals over the following year, with core criteria, context and example approaches for each, and are expected to document measurable progress or share challenges. The seven goals are: multi-factor authentication; default passwords; reducing entire classes of vulnerability; security patches; vulnerability disclosure policy; CVEs; and evidence of intrusions. The pledge page states that it is voluntary and not legally binding and that CISA does not enforce nor verify adherence. CISA also acknowledges manufacturers that already meet or exceed goals and encourages public description of those practices.

CISA and FBI's Product Security Bad Practices Version 2, published January 2025, is separate voluntary, non-binding guidance for software manufacturers. It lists 13 bad practices in three categories: product properties, security features, and organizational processes and policies. Several product and security-feature items address the same defaults as this card, including default passwords, missing MFA including phishing-resistant MFA in the baseline version, not enabling MFA by default for administrator accounts, and insufficient logging. The guidance notes exceptions: the memory-safety roadmap expectation does not apply to products with an announced end-of-support date before January 1, 2030, and the MFA-by-default expectation does not apply to products with an announced end-of-support date before January 1, 2028; OT products where MFA use may introduce safety risks should use other authentication measures and publish a threat model.

CISA guidance and the pledge do not impose specific local release-check names, approval roles or review cadences. The schema in this card models local product governance: products with a delivery model, current and superseded default-control decisions, time-bound exceptions, release checks, exception reviews and hashed evidence. The partial unique index enforces one current decision per product and control. A current control whose default state is not `ENABLED_BY_DEFAULT`, or whose `requires_extra_cost` flag is 1, is treated as a risky default requiring an active unexpired exception at the time of a `PASS` release check. The release check trigger enforces that rule, and append-only review and evidence tables preserve the audit trail.

## 1. Schema — Products, Default Control Decisions, Exceptions, Release Checks, Reviews and Evidence

```sql
-- migrations/0022_cisa_secure_by_default_governance.sql
CREATE TABLE IF NOT EXISTS products (
  id             TEXT PRIMARY KEY,
  product_ref    TEXT NOT NULL UNIQUE CHECK (length(trim(product_ref)) > 0),
  name           TEXT NOT NULL CHECK (length(trim(name)) > 0),
  delivery_model TEXT NOT NULL CHECK (
    delivery_model IN ('ON_PREM','CLOUD','SAAS','OT','EMBEDDED','OTHER')
  ),
  owner          TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  recorded_at    INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS default_control_decisions (
  id                  TEXT PRIMARY KEY,
  product_id          TEXT NOT NULL REFERENCES products(id),
  control_key         TEXT NOT NULL CHECK (
    control_key IN (
      'MFA_ADMIN',
      'MFA_USER',
      'DEFAULT_PASSWORD',
      'SSO',
      'LOGGING',
      'LEGACY_PROTOCOL',
      'AUTO_UPDATE',
      'VULNERABILITY_DISCLOSURE',
      'PATCH_DELIVERY'
    )
  ),
  default_state       TEXT NOT NULL CHECK (
    default_state IN (
      'ENABLED_BY_DEFAULT',
      'DISABLED_BY_DEFAULT',
      'USER_OPT_IN',
      'NOT_AVAILABLE'
    )
  ),
  requires_extra_cost INTEGER NOT NULL CHECK (requires_extra_cost IN (0,1)),
  rationale           TEXT NOT NULL CHECK (length(trim(rationale)) > 0),
  decided_by          TEXT NOT NULL CHECK (length(trim(decided_by)) > 0),
  decided_at          INTEGER NOT NULL,
  superseded_at       INTEGER,
  CHECK (superseded_at IS NULL OR superseded_at >= decided_at)
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_default_control_current
  ON default_control_decisions(product_id, control_key)
  WHERE superseded_at IS NULL;

CREATE TABLE IF NOT EXISTS default_exceptions (
  id                   TEXT PRIMARY KEY,
  product_id           TEXT NOT NULL REFERENCES products(id),
  control_id           TEXT NOT NULL REFERENCES default_control_decisions(id),
  scope                TEXT NOT NULL CHECK (length(trim(scope)) > 0),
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

CREATE UNIQUE INDEX IF NOT EXISTS idx_default_exception_active
  ON default_exceptions(control_id)
  WHERE revoked_at IS NULL;

CREATE TABLE IF NOT EXISTS release_checks (
  id              TEXT PRIMARY KEY,
  product_id      TEXT NOT NULL REFERENCES products(id),
  release_version TEXT NOT NULL CHECK (length(trim(release_version)) > 0),
  check_type      TEXT NOT NULL CHECK (
    check_type IN ('FRESH_INSTALL','UPGRADE','RECOVERY','TENANT_CREATION')
  ),
  checked_at      INTEGER NOT NULL,
  checked_by      TEXT NOT NULL CHECK (length(trim(checked_by)) > 0),
  result          TEXT NOT NULL CHECK (result IN ('PASS','FAIL')),
  notes           TEXT NOT NULL CHECK (length(trim(notes)) > 0)
);

CREATE TABLE IF NOT EXISTS default_exception_reviews (
  id           TEXT PRIMARY KEY,
  exception_id TEXT NOT NULL REFERENCES default_exceptions(id),
  reviewed_at  INTEGER NOT NULL,
  reviewer     TEXT NOT NULL CHECK (length(trim(reviewer)) > 0),
  outcome      TEXT NOT NULL CHECK (
    outcome IN ('CONTINUE','NARROW','REVOKE','CLOSE')
  ),
  notes        TEXT NOT NULL CHECK (length(trim(notes)) > 0)
);

CREATE TABLE IF NOT EXISTS default_control_evidence (
  id           TEXT PRIMARY KEY,
  product_id   TEXT NOT NULL REFERENCES products(id),
  control_id   TEXT NOT NULL REFERENCES default_control_decisions(id),
  artifact_ref TEXT NOT NULL CHECK (length(trim(artifact_ref)) > 0),
  sha256       TEXT NOT NULL CHECK (
    length(sha256) = 64 AND sha256 NOT GLOB '*[^0-9a-f]*'
  ),
  collected_at INTEGER NOT NULL,
  collected_by TEXT NOT NULL CHECK (length(trim(collected_by)) > 0)
);

CREATE TRIGGER IF NOT EXISTS trg_default_control_supersede_only
BEFORE UPDATE ON default_control_decisions
BEGIN
  SELECT CASE
    WHEN OLD.superseded_at IS NOT NULL
      THEN RAISE(ABORT, 'superseded control decision is immutable')
    WHEN NEW.id != OLD.id OR NEW.product_id != OLD.product_id
      OR NEW.control_key != OLD.control_key
      OR NEW.default_state != OLD.default_state
      OR NEW.requires_extra_cost != OLD.requires_extra_cost
      OR NEW.rationale != OLD.rationale
      OR NEW.decided_by != OLD.decided_by
      OR NEW.decided_at != OLD.decided_at
      THEN RAISE(ABORT, 'default control decision fields are immutable')
    WHEN NEW.superseded_at IS NULL
      THEN RAISE(ABORT, 'only a superseding update is allowed')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_default_control_no_delete
BEFORE DELETE ON default_control_decisions
BEGIN
  SELECT RAISE(ABORT, 'default control decisions are retained');
END;

CREATE TRIGGER IF NOT EXISTS trg_default_exception_scope
BEFORE INSERT ON default_exceptions
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1
      FROM default_control_decisions d
      WHERE d.id = NEW.control_id
        AND d.product_id = NEW.product_id
        AND d.superseded_at IS NULL
    )
    THEN RAISE(ABORT, 'exception requires a current control decision for the same product')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_default_exception_no_delete
BEFORE DELETE ON default_exceptions
BEGIN
  SELECT RAISE(ABORT, 'default exceptions are retained');
END;

CREATE TRIGGER IF NOT EXISTS trg_release_check_insert_guard
BEFORE INSERT ON release_checks
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1 FROM products p
      WHERE p.id = NEW.product_id AND p.recorded_at <= NEW.checked_at
    )
    THEN RAISE(ABORT, 'release check must reference a product and not precede its record')
    WHEN NEW.result = 'PASS' AND NOT EXISTS (
      SELECT 1 FROM default_control_decisions d
      WHERE d.product_id = NEW.product_id AND d.superseded_at IS NULL
    )
    THEN RAISE(ABORT, 'release PASS requires at least one current default control decision')
    WHEN NEW.result = 'PASS' AND EXISTS (
      SELECT 1
      FROM default_control_decisions d
      WHERE d.product_id = NEW.product_id
        AND d.superseded_at IS NULL
        AND (d.default_state != 'ENABLED_BY_DEFAULT' OR d.requires_extra_cost = 1)
        AND NOT EXISTS (
          SELECT 1
          FROM default_exceptions e
          WHERE e.control_id = d.id
            AND e.product_id = NEW.product_id
            AND e.revoked_at IS NULL
            AND e.approved_at <= NEW.checked_at
            AND e.expires_at > NEW.checked_at
        )
    )
    THEN RAISE(ABORT, 'release PASS blocked: risky default requires an active unexpired exception')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_release_check_no_update
BEFORE UPDATE ON release_checks
BEGIN
  SELECT RAISE(ABORT, 'release checks are append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_release_check_no_delete
BEFORE DELETE ON release_checks
BEGIN
  SELECT RAISE(ABORT, 'release checks are append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_exception_review_insert_guard
BEFORE INSERT ON default_exception_reviews
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1 FROM default_exceptions e
      WHERE e.id = NEW.exception_id AND e.approved_at <= NEW.reviewed_at
    )
    THEN RAISE(ABORT, 'review must reference an exception and not precede its approval')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_exception_review_no_update
BEFORE UPDATE ON default_exception_reviews
BEGIN
  SELECT RAISE(ABORT, 'default_exception_reviews is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_exception_review_no_delete
BEFORE DELETE ON default_exception_reviews
BEGIN
  SELECT RAISE(ABORT, 'default_exception_reviews is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_control_evidence_insert_guard
BEFORE INSERT ON default_control_evidence
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1 FROM products p
      WHERE p.id = NEW.product_id AND p.recorded_at <= NEW.collected_at
    )
    THEN RAISE(ABORT, 'evidence must reference a product and not precede its record')
    WHEN NOT EXISTS (
      SELECT 1 FROM default_control_decisions d
      WHERE d.id = NEW.control_id AND d.product_id = NEW.product_id
    )
    THEN RAISE(ABORT, 'evidence control must belong to the same product')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_control_evidence_no_update
BEFORE UPDATE ON default_control_evidence
BEGIN
  SELECT RAISE(ABORT, 'default_control_evidence is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_control_evidence_no_delete
BEFORE DELETE ON default_control_evidence
BEGIN
  SELECT RAISE(ABORT, 'default_control_evidence is append-only');
END;

CREATE INDEX IF NOT EXISTS idx_default_exceptions_product
  ON default_exceptions(product_id, expires_at);
CREATE INDEX IF NOT EXISTS idx_release_checks_product
  ON release_checks(product_id, check_type, checked_at);
CREATE INDEX IF NOT EXISTS idx_exception_reviews_exception
  ON default_exception_reviews(exception_id, reviewed_at);
CREATE INDEX IF NOT EXISTS idx_control_evidence_control
  ON default_control_evidence(control_id, collected_at);
```

Products are unique by product reference and carry a delivery model and owner. Default control decisions allow any number of historical rows per product and control, but the partial unique index permits only one row with `superseded_at IS NULL`. The update trigger permits only the superseding update that sets `superseded_at`, freezes every other field and blocks deletion, so a decision is replaced by appending a new row in a batch. Exceptions require a current decision for the same product and allow only one unrevoked exception per control; they require positive scope, rationale, compensating control, approver, approval time and an expiry later than approval. A `PASS` release check is rejected if the product has no current control decision or if any current control is not `ENABLED_BY_DEFAULT` or requires extra cost without an unrevoked exception approved at or before the check time and expiring after it. Release checks, exception reviews and control evidence are append-only; evidence requires a 64-character lowercase hexadecimal SHA-256 digest.

## 2. TypeScript — Product, Decision, Exception, Release Check, Review and Evidence Helpers

```typescript
export {};

type DeliveryModel = 'ON_PREM' | 'CLOUD' | 'SAAS' | 'OT' | 'EMBEDDED' | 'OTHER';
type ControlKey =
  | 'MFA_ADMIN'
  | 'MFA_USER'
  | 'DEFAULT_PASSWORD'
  | 'SSO'
  | 'LOGGING'
  | 'LEGACY_PROTOCOL'
  | 'AUTO_UPDATE'
  | 'VULNERABILITY_DISCLOSURE'
  | 'PATCH_DELIVERY';
type DefaultState =
  | 'ENABLED_BY_DEFAULT'
  | 'DISABLED_BY_DEFAULT'
  | 'USER_OPT_IN'
  | 'NOT_AVAILABLE';
type CheckType = 'FRESH_INSTALL' | 'UPGRADE' | 'RECOVERY' | 'TENANT_CREATION';
type ReviewOutcome = 'CONTINUE' | 'NARROW' | 'REVOKE' | 'CLOSE';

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

export async function registerProduct(
  env: Env,
  input: {
    productRef: string;
    name: string;
    deliveryModel: DeliveryModel;
    owner: string;
    recordedAt?: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO products
       (id, product_ref, name, delivery_model, owner, recorded_at)
     VALUES (?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    requireText(input.productRef, 'productRef'),
    requireText(input.name, 'name'),
    input.deliveryModel,
    requireText(input.owner, 'owner'),
    input.recordedAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function recordDefaultControlDecision(
  env: Env,
  input: {
    productId: string;
    controlKey: ControlKey;
    defaultState: DefaultState;
    requiresExtraCost: boolean;
    rationale: string;
    decidedBy: string;
    decidedAt?: number;
  },
): Promise<string> {
  const productId = requireText(input.productId, 'productId');
  const decidedAt = input.decidedAt ?? epochSeconds();
  const id = crypto.randomUUID();
  await env.DB.batch([
    env.DB.prepare(
      `UPDATE default_control_decisions
          SET superseded_at = ?
        WHERE product_id = ? AND control_key = ? AND superseded_at IS NULL`,
    ).bind(decidedAt, productId, input.controlKey),
    env.DB.prepare(
      `INSERT INTO default_control_decisions
         (id, product_id, control_key, default_state, requires_extra_cost,
          rationale, decided_by, decided_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
    ).bind(
      id,
      productId,
      input.controlKey,
      input.defaultState,
      input.requiresExtraCost ? 1 : 0,
      requireText(input.rationale, 'rationale'),
      requireText(input.decidedBy, 'decidedBy'),
      decidedAt,
    ),
  ]);
  return id;
}

export async function approveDefaultException(
  env: Env,
  input: {
    controlId: string;
    scope: string;
    rationale: string;
    compensatingControl: string;
    approvedBy: string;
    approvedAt?: number;
    expiresAt: number;
  },
): Promise<string> {
  const controlId = requireText(input.controlId, 'controlId');
  const approvedAt = input.approvedAt ?? epochSeconds();
  if (input.expiresAt <= approvedAt) {
    throw new Error('expiresAt must be later than approvedAt');
  }
  const control = await env.DB.prepare(
    `SELECT product_id, superseded_at
       FROM default_control_decisions
      WHERE id = ?`,
  ).bind(controlId).first<{ product_id: string; superseded_at: number | null }>();
  if (!control) {
    throw new Error('default control decision not found');
  }
  if (control.superseded_at !== null) {
    throw new Error('cannot attach an exception to a superseded decision');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO default_exceptions
       (id, product_id, control_id, scope, rationale, compensating_control,
        approved_by, approved_at, expires_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    control.product_id,
    controlId,
    requireText(input.scope, 'scope'),
    requireText(input.rationale, 'rationale'),
    requireText(input.compensatingControl, 'compensatingControl'),
    requireText(input.approvedBy, 'approvedBy'),
    approvedAt,
    input.expiresAt,
  ).run();
  return id;
}

export async function revokeDefaultException(
  env: Env,
  input: { exceptionId: string; revokedBy: string; revokedAt?: number },
): Promise<void> {
  const result = await env.DB.prepare(
    `UPDATE default_exceptions
        SET revoked_at = ?, revoked_by = ?
      WHERE id = ? AND revoked_at IS NULL`,
  ).bind(
    input.revokedAt ?? epochSeconds(),
    requireText(input.revokedBy, 'revokedBy'),
    requireText(input.exceptionId, 'exceptionId'),
  ).run();
  if (result.meta.changes === 0) {
    throw new Error('active default exception not found');
  }
}

export async function recordReleaseCheck(
  env: Env,
  input: {
    productId: string;
    releaseVersion: string;
    checkType: CheckType;
    checkedAt?: number;
    checkedBy: string;
    result: 'PASS' | 'FAIL';
    notes: string;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO release_checks
       (id, product_id, release_version, check_type, checked_at,
        checked_by, result, notes)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    requireText(input.productId, 'productId'),
    requireText(input.releaseVersion, 'releaseVersion'),
    input.checkType,
    input.checkedAt ?? epochSeconds(),
    requireText(input.checkedBy, 'checkedBy'),
    input.result,
    requireText(input.notes, 'notes'),
  ).run();
  return id;
}

export async function recordDefaultExceptionReview(
  env: Env,
  input: {
    exceptionId: string;
    reviewedAt?: number;
    reviewer: string;
    outcome: ReviewOutcome;
    notes: string;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO default_exception_reviews
       (id, exception_id, reviewed_at, reviewer, outcome, notes)
     VALUES (?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    requireText(input.exceptionId, 'exceptionId'),
    input.reviewedAt ?? epochSeconds(),
    requireText(input.reviewer, 'reviewer'),
    input.outcome,
    requireText(input.notes, 'notes'),
  ).run();
  return id;
}

export async function recordDefaultControlEvidence(
  env: Env,
  input: {
    productId: string;
    controlId: string;
    artifactRef: string;
    sha256: string;
    collectedAt?: number;
    collectedBy: string;
  },
): Promise<string> {
  const digest = input.sha256.trim().toLowerCase();
  if (!/^[0-9a-f]{64}$/.test(digest)) {
    throw new Error('sha256 must be 64 hexadecimal characters');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO default_control_evidence
       (id, product_id, control_id, artifact_ref, sha256, collected_at, collected_by)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    requireText(input.productId, 'productId'),
    requireText(input.controlId, 'controlId'),
    requireText(input.artifactRef, 'artifactRef'),
    digest,
    input.collectedAt ?? epochSeconds(),
    requireText(input.collectedBy, 'collectedBy'),
  ).run();
  return id;
}
```

The helpers enforce required text fields and keep the database triggers authoritative. Recording a default-control decision supersedes the current row for that product and control and inserts the new row in one batch; history is preserved and superseded rows cannot be edited. Approving an exception reads the current decision's product, rejects missing or superseded decisions, checks expiry ordering and lets the partial unique index enforce one unrevoked exception per control. Recording a release check delegates the pass guard to the trigger so a `PASS` fails at the database when a risky default lacks a currently valid exception. Reviews and evidence are inserted without update paths and validate the SHA-256 digest in the helper as well as in the table check constraint.

## 3. Verification

```sql
SELECT
  p.id AS product_id,
  p.product_ref,
  d.control_key,
  d.default_state,
  d.requires_extra_cost,
  CASE
    WHEN d.default_state != 'ENABLED_BY_DEFAULT' OR d.requires_extra_cost = 1
    THEN 1 ELSE 0
  END AS needs_exception,
  e.id AS active_exception_id,
  e.expires_at
FROM products p
LEFT JOIN default_control_decisions d
  ON d.product_id = p.id AND d.superseded_at IS NULL
LEFT JOIN default_exceptions e
  ON e.control_id = d.id AND e.revoked_at IS NULL
ORDER BY p.product_ref, d.control_key;
```

```sql
SELECT
  d.id,
  p.product_ref,
  d.control_key,
  d.default_state,
  d.requires_extra_cost
FROM default_control_decisions d
JOIN products p ON p.id = d.product_id
WHERE d.superseded_at IS NULL
  AND (d.default_state != 'ENABLED_BY_DEFAULT' OR d.requires_extra_cost = 1)
  AND NOT EXISTS (
    SELECT 1
    FROM default_exceptions e
    WHERE e.control_id = d.id
      AND e.revoked_at IS NULL
      AND e.approved_at <= CAST(strftime('%s','now') AS INTEGER)
      AND e.expires_at > CAST(strftime('%s','now') AS INTEGER)
  )
ORDER BY p.product_ref, d.control_key;
```

```sql
SELECT
  e.id,
  p.product_ref,
  d.control_key,
  e.scope,
  e.approved_by,
  e.expires_at,
  CAST((e.expires_at - CAST(strftime('%s','now') AS INTEGER)) / 86400 AS INTEGER) AS days_remaining
FROM default_exceptions e
JOIN default_control_decisions d ON d.id = e.control_id
JOIN products p ON p.id = e.product_id
WHERE e.revoked_at IS NULL
  AND e.expires_at <= CAST(strftime('%s','now') AS INTEGER) + 90 * 86400
ORDER BY e.expires_at;
```

```sql
SELECT
  rc.id,
  p.product_ref,
  rc.release_version,
  rc.check_type,
  rc.checked_at,
  rc.result,
  rc.checked_by,
  rc.notes
FROM release_checks rc
JOIN products p ON p.id = rc.product_id
WHERE rc.result = 'FAIL'
   OR rc.checked_at = (
     SELECT MAX(x.checked_at)
     FROM release_checks x
     WHERE x.product_id = rc.product_id AND x.check_type = rc.check_type
   )
ORDER BY p.product_ref, rc.check_type, rc.checked_at DESC;
```

```sql
SELECT
  e.id AS exception_id,
  p.product_ref,
  d.control_key,
  e.expires_at,
  COUNT(r.id) AS reviews,
  MAX(r.reviewed_at) AS last_reviewed_at,
  (
    SELECT r2.outcome
    FROM default_exception_reviews r2
    WHERE r2.exception_id = e.id
    ORDER BY r2.reviewed_at DESC, r2.id DESC
    LIMIT 1
  ) AS last_outcome
FROM default_exceptions e
JOIN default_control_decisions d ON d.id = e.control_id
JOIN products p ON p.id = e.product_id
LEFT JOIN default_exception_reviews r ON r.exception_id = e.id
GROUP BY e.id
ORDER BY e.expires_at;
```

```sql
SELECT
  p.product_ref,
  d.control_key,
  d.default_state,
  COUNT(ev.id) AS evidence_count,
  MAX(ev.collected_at) AS last_evidence_at
FROM default_control_decisions d
JOIN products p ON p.id = d.product_id
LEFT JOIN default_control_evidence ev ON ev.control_id = d.id
WHERE d.superseded_at IS NULL
GROUP BY d.id
HAVING COUNT(ev.id) = 0
ORDER BY p.product_ref, d.control_key;
```

## Anti-patterns

- Advertising secure defaults while requiring a premium license, add-on or paid tier for MFA, logging, SSO or other baseline security controls.
- Enabling a control only in documentation or a hardening guide while shipping an insecure default configuration.
- Preserving unsafe legacy protocols or features solely for backwards compatibility instead of announcing deprecation and removing them.
- Using hidden opt-outs, dark patterns or silent configuration changes that weaken defaults without notifying customers.
- Shifting routine hardening work to every customer through long hardening guides instead of providing defaults and clear loosening guides.
- Treating a self-attested pledge or a published secure-by-design statement as CISA certification or as verified adherence, when CISA states it does not enforce or verify the pledge.
- Marking a release check `PASS` while a current risky default lacks an active unexpired exception, or attaching an exception to a superseded control decision.

## Gotchas

- The pledge is voluntary, not legally binding, scoped to enterprise software products and services, and excludes physical IoT and consumer products unless a company chooses to include them.
- The secure-by-default definition requires controls to be available and enabled without added charge; `requires_extra_cost = 1` is treated as a risky default even when the control is technically enabled.
- CISA and FBI's Product Security Bad Practices guidance notes that MFA-by-default does not apply to IT products with announced end-of-support before January 1, 2028, and that OT products where MFA creates safety risk should use alternative authentication and publish a threat model; local records should note such scope decisions explicitly.
- The partial unique index allows one current decision per product and control; supersede and insert the replacement in one batch so a failure does not leave the product with no current decision.
- The partial unique index allows one unrevoked exception per control; revoke an expired exception before issuing its renewal, or the new exception insert fails.
- Release checks evaluate exception validity at the check timestamp: an exception approved after the check or expiring at or before the check does not satisfy the guard for that check.
- The release `PASS` guard requires at least one current control decision for the product; products with no recorded decisions cannot record a passing release check.
- Evidence digests must be 64 lowercase hexadecimal characters; uppercase input is normalized by the helper but direct inserts must comply with the table check.

## Related

- [CISA federal government incident response playbook](cisa-federal-incident-response-playbook.md)
- [CISA federal government vulnerability response playbook](cisa-federal-vulnerability-response-playbook.md)
- [CISA secure by design bad-practice exception register](cisa-secure-by-design-bad-practice-exception-register.md)
- [CISA memory safe languages roadmap](cisa-memory-safe-languages-roadmap.md)
- [CISA cross-sector cybersecurity performance goals](cisa-cross-sector-cybersecurity-performance-goals.md)
- [CIS Controls v8.1 overview](cis-controls-v8-1-overview.md)
- [NIST CSF 2.0 implementation on Workers](nist-csf-2-0-implementation-workers.md)

## Sources

- CISA Secure by Design: https://www.cisa.gov/securebydesign
- CISA Secure-by-Design joint guidance: https://www.cisa.gov/resources-tools/resources/secure-by-design
- CISA Secure by Design Pledge: https://www.cisa.gov/securebydesign/pledge
- CISA Secure by Design Pledge download: https://www.cisa.gov/resources-tools/resources/cisa-secure-design-pledge
- CISA Product Security Bad Practices: https://www.cisa.gov/resources-tools/resources/product-security-bad-practices
- CISA and FBI updated Product Security Bad Practices announcement: https://www.cisa.gov/news-events/alerts/2025/01/17/cisa-and-fbi-release-updated-guidance-product-security-bad-practices
- CISA Secure by Demand Guide: https://www.cisa.gov/resources-tools/resources/secure-demand-guide
- NIST Secure Software Development Framework: https://csrc.nist.gov/Projects/ssdf
