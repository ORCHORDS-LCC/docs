# GDPR Data Processor Agreement Audit with D1 Evidence Store

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 4(8), 5(2), 24, 28, 32 and 44–49, EDPB Guidelines 07/2020 on the concepts of controller and processor in the GDPR (final version, 7 July 2021), ICO guidance on contracts and liabilities between controllers and processors, and Cloudflare D1 and R2 documentation.

Earlier revisions attributed a controller audit duty to Article 28(3)(h), described the Article 28(3)(a)–(h) processor obligations as the "controller's obligations", conflated the Article 28 DPA with the Chapter V transfer mechanism in one `legal_basis` column, stated without qualification that Cloudflare and every third-party API are processors or subprocessors, mixed `toISOString()` values with SQLite `datetime('now')` strings in lexicographic comparisons, automatically suspended a processor on a critical finding and reset the review clock to 365 days on a pass, treated a 30-day remediation window as though it were statutory, cited a non-existent ICO guidance title, and linked to non-existent pages with bare references. Corrected positions:

- **Article 28(3)(h) is a processor obligation**: the contract must require the processor to make available all information necessary to demonstrate compliance with Article 28 and allow for and contribute to audits, including inspections, by the controller or an auditor mandated by the controller. The controller's corresponding duty is to use only processors providing sufficient guarantees under Article 28(1), assess those guarantees before processing and on an ongoing basis, and demonstrate accountability under Article 5(2) and Article 24. An audit right is not the same as a statutory audit every year; frequency is risk-based.
- **Article 28(3) contract contents**: the contract or other legal act must set out the subject matter and duration of processing, the nature and purpose, the type of personal data, the categories of data subjects, and the controller's obligations and rights, and must bind the processor to Article 28(3)(a)–(h): documented instructions including third-country transfers, confidentiality, Article 32 security, subprocessor authorisation and flow-down, assistance with data subject rights, assistance with Articles 32–36, deletion or return at the end of the service, and information plus audit cooperation. Article 28(9) requires written form including electronic form; Article 28(2) and (4) govern subprocessor authorisation, flow-down and processor liability; Article 28(10) treats a processor that determines its own purposes and means as a controller for that processing.
- **DPA is separate from transfer mechanism**: an Article 28 DPA does not authorise a transfer outside the EEA. Record the Chapter V mechanism separately (adequacy decision under Article 45, 2021 SCCs or other Article 46 safeguards, binding corporate rules under Article 47, or a narrow Article 49 derogation). A processor with no third-country transfer has no transfer mechanism; a non-EEA processor or subprocessor needs one. Do not encode "Art.28 + SCCs" as a single legal basis.
- **Roles are functional**: the controller, processor and subcontroller status of Cloudflare and of third-party APIs depends on the service and the actual processing, not on a product label or contract title. Cloudflare provides a DPA covering its role for customer content and offers product-specific terms for other services; a controller must verify the scope. A vendor engaged directly by the controller is generally the controller's processor; a vendor engaged by that processor is a subprocessor subject to Article 28(2) and (4). A vendor that uses the data for its own purposes may be a controller for that processing (Article 28(10); EDPB Guidelines 07/2020).
- **Subprocessor register**: Article 28(2) requires prior specific or general written authorisation; where general authorisation is given, the processor must inform the controller of intended changes adding or replacing subprocessors so the controller can object. The contract may add a notice period, but 30 days is a contractual choice, not a GDPR statutory deadline. A static JSON list in code is not a register; use a table with authorisation type, notice date, country and separate transfer mechanism.
- **Remediation and review are risk-based**: a 30-day remediation target is an internal policy choice, not a statutory rule. A critical finding does not automatically change a processor's legal status; the controller should document a decision to restrict, suspend, terminate or accept with mitigation, and record the decision maker and reasons. A failed or conditional assessment must not reset `next_review_at` to a full year; the next review should track the remediation due date or risk decision.
- **Dates and storage**: store Unix epoch seconds or one canonical UTC format everywhere. Comparing JavaScript `toISOString()` values (`2026-12-26T12:00:00.000Z`) with SQLite `datetime('now')` values (`2026-12-26 12:00:00`) is unreliable because the separators and suffixes differ. The schema below uses integer Unix seconds and `unixepoch('now')` or bound epoch values.
- **Evidence export**: keep the DPAs, completed annexes, assessment records, findings and remediation verification in a controlled repository (versioned R2 objects referenced by D1 metadata) with access control and retention. Do not store binary documents in D1; an export for a supervisory authority or customer must be minimised to the evidence requested and its disclosure logged.
- **Code and links**: replaced the single processor table and incomplete audit snippet with processor, DPA version, assessment, finding and subprocessor tables; TypeScript for registration, assessment recording, due-review queries and audit evidence export; relative links to existing compliance cards; and official sources.

## Symptom / Use-case

A platform runs Workers with D1 and uses a payment provider, an email provider and an AI API. The original processor register stored "Art.28 + SCCs" in one column, had no separate record for the signed DPA version or completed annexes, and automatically reset the next review date to one year after a conditional audit pass. A customer sends a due-diligence questionnaire asking which Article 28(3) obligations are contractually binding, which subprocessors were authorised and how changes are notified, which transfer mechanism covers each country, and what evidence exists that remediation was completed. The privacy team cannot reconstruct the answer from the table. The platform needs a versioned processor and DPA register, clause-level assessment findings, a subprocessor register, a reproducible evidence export and consistent date handling.

## Context

Key requirements in force on 26 December 2026:

- **Roles**: controller determines purposes and means; processor processes on behalf of the controller; subprocessor is engaged by a processor for specific processing on the controller's behalf; functional assessment per EDPB Guidelines 07/2020.
- **Contract (§ 28(3))**: subject matter, duration, nature, purpose, data types, categories of data subjects, controller obligations and rights, plus processor obligations (a)–(h); written form including electronic (§ 28(9)).
- **Subprocessors (§ 28(2), (4))**: prior specific or general written authorisation; notice of intended changes under general authorisation; equivalent obligations flowed down; processor remains liable to the controller.
- **Transfers (Chapter V)**: separate mechanism per third-country recipient; do not encode in the DPA status field.
- **Accountability (§ 5(2), § 24, § 28(1))**: assess and monitor the processor's guarantees on an ongoing basis; keep evidence of assessments, findings and remediation.
- **Audit (§ 28(3)(h))**: processor provides necessary information and allows and contributes to audits and inspections by the controller or a controller-mandated auditor.

## 1. Processor, DPA Version, Assessment, Finding and Subprocessor Schema

```sql
-- migrations/0001_processor_registry.sql
CREATE TABLE IF NOT EXISTS processors (
  id             TEXT PRIMARY KEY,
  name           TEXT NOT NULL,
  role           TEXT NOT NULL CHECK (role IN ('processor', 'subprocessor')),
  parent_id      TEXT REFERENCES processors(id),
  service_ref    TEXT NOT NULL,
  status         TEXT NOT NULL DEFAULT 'active' CHECK (status IN (
                   'active', 'suspended', 'terminated'
                 )),
  status_reason  TEXT,
  status_set_at  INTEGER,
  created_at     INTEGER NOT NULL,
  updated_at     INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_processors_status ON processors(status);
CREATE INDEX IF NOT EXISTS idx_processors_parent ON processors(parent_id);

CREATE TABLE IF NOT EXISTS processor_dpa_versions (
  id                    TEXT PRIMARY KEY,
  processor_id          TEXT NOT NULL REFERENCES processors(id),
  version_label         TEXT NOT NULL,
  signed_at             INTEGER NOT NULL,
  effective_at          INTEGER NOT NULL,
  written_form          TEXT NOT NULL CHECK (written_form IN ('written', 'electronic')),
  document_ref          TEXT NOT NULL,
  annex_complete        INTEGER NOT NULL CHECK (annex_complete IN (0, 1)),
  subject_matter        TEXT NOT NULL,
  processing_duration   TEXT NOT NULL,
  processing_nature     TEXT NOT NULL,
  processing_purpose    TEXT NOT NULL,
  personal_data_types   TEXT NOT NULL,
  data_subject_types    TEXT NOT NULL,
  controller_rights     TEXT NOT NULL,
  transfer_mechanism    TEXT NOT NULL CHECK (transfer_mechanism IN (
                          'none_eea', 'adequacy', 'sccs', 'bcr', 'derogation'
                        )),
  transfer_mechanism_ref TEXT,
  review_interval_days  INTEGER NOT NULL CHECK (review_interval_days > 0),
  next_review_at        INTEGER NOT NULL,
  status                TEXT NOT NULL DEFAULT 'active' CHECK (status IN (
                          'active', 'superseded', 'expired'
                        )),
  created_at            INTEGER NOT NULL,
  UNIQUE (processor_id, version_label)
);
CREATE INDEX IF NOT EXISTS idx_dpa_next_review
  ON processor_dpa_versions(status, next_review_at);

CREATE TABLE IF NOT EXISTS processor_assessments (
  id                TEXT PRIMARY KEY,
  processor_id      TEXT NOT NULL REFERENCES processors(id),
  dpa_version_id    TEXT NOT NULL REFERENCES processor_dpa_versions(id),
  assessment_type   TEXT NOT NULL CHECK (assessment_type IN (
                      'questionnaire', 'document_review', 'on_site', 'third_party_cert', 'customer_audit'
                    )),
  auditor           TEXT NOT NULL,
  conducted_at      INTEGER NOT NULL,
  outcome           TEXT NOT NULL CHECK (outcome IN ('pass', 'conditional_pass', 'fail')),
  scope_notes       TEXT NOT NULL,
  evidence_ref      TEXT,
  next_review_at    INTEGER NOT NULL,
  closed_at         INTEGER,
  created_at        INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_assessment_processor
  ON processor_assessments(processor_id, conducted_at DESC);

CREATE TABLE IF NOT EXISTS processor_findings (
  id                  TEXT PRIMARY KEY,
  assessment_id       TEXT NOT NULL REFERENCES processor_assessments(id),
  clause_ref          TEXT NOT NULL,
  severity            TEXT NOT NULL CHECK (severity IN ('critical', 'major', 'minor', 'observation')),
  description         TEXT NOT NULL,
  remediation_required INTEGER NOT NULL CHECK (remediation_required IN (0, 1)),
  remediation_due_at  INTEGER,
  remediation_status  TEXT NOT NULL DEFAULT 'open' CHECK (remediation_status IN (
                        'open', 'submitted', 'verified', 'closed', 'waived'
                      )),
  verified_at         INTEGER,
  verified_by         TEXT,
  evidence_ref        TEXT,
  created_at          INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_findings_assessment
  ON processor_findings(assessment_id, severity);

CREATE TABLE IF NOT EXISTS processor_subprocessors (
  id                   TEXT PRIMARY KEY,
  processor_id         TEXT NOT NULL REFERENCES processors(id),
  subprocessor_name    TEXT NOT NULL,
  country_code         TEXT NOT NULL,
  authorisation_type   TEXT NOT NULL CHECK (authorisation_type IN ('specific', 'general')),
  authorised_at        INTEGER NOT NULL,
  notice_given_at      INTEGER,
  transfer_mechanism   TEXT NOT NULL CHECK (transfer_mechanism IN (
                         'eea', 'adequacy', 'sccs', 'bcr', 'derogation'
                       )),
  active               INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0, 1)),
  changed_at           INTEGER NOT NULL,
  UNIQUE (processor_id, subprocessor_name, country_code)
);
CREATE INDEX IF NOT EXISTS idx_subprocessors_processor
  ON processor_subprocessors(processor_id, active);
```

`document_ref` points to an immutable, versioned object in R2 or another controlled evidence store; D1 holds searchable metadata only. Use `written_form = 'electronic'` for a signed electronic DPA, which Article 28(9) permits. When a DPA is replaced, mark the prior row `superseded` rather than deleting it so the assessment trail remains reproducible.

## 2. Registration, Assessment and Evidence Export

```typescript
// src/processor-registry/registry.ts
export interface Env {
  PROCESSOR_DB: D1Database;
  EVIDENCE_BUCKET: R2Bucket;
}

export interface RegisterProcessorInput {
  name: string;
  role: 'processor' | 'subprocessor';
  parentId?: string | null;
  serviceRef: string;
  dpaVersion: string;
  signedAt: number;
  effectiveAt: number;
  writtenForm: 'written' | 'electronic';
  documentRef: string;
  annexComplete: boolean;
  subjectMatter: string;
  processingDuration: string;
  processingNature: string;
  processingPurpose: string;
  personalDataTypes: string;
  dataSubjectTypes: string;
  controllerRights: string;
  transferMechanism: 'none_eea' | 'adequacy' | 'sccs' | 'bcr' | 'derogation';
  transferMechanismRef?: string | null;
  reviewIntervalDays?: number;
}

const DEFAULT_REVIEW_DAYS = 365;

function requireText(value: string, field: string): string {
  const trimmed = value.trim();
  if (!trimmed) throw new Error(`missing ${field}`);
  return trimmed;
}

export async function registerProcessor(
  env: Env,
  input: RegisterProcessorInput,
  now = Math.floor(Date.now() / 1000),
): Promise<{ processorId: string; dpaVersionId: string }> {
  if (!Number.isSafeInteger(input.signedAt) || !Number.isSafeInteger(input.effectiveAt)) {
    throw new Error('dates must be Unix epoch seconds');
  }
  if (input.role === 'subprocessor' && !input.parentId) {
    throw new Error('subprocessor requires parentId');
  }
  if (input.transferMechanism !== 'none_eea' && !input.transferMechanismRef?.trim()) {
    throw new Error('transfer mechanism reference is required');
  }
  if (!input.annexComplete) {
    throw new Error('complete the DPA annexes before registering the DPA');
  }

  // Verify the referenced evidence object exists before recording a DPA version.
  const object = await env.EVIDENCE_BUCKET.head(input.documentRef);
  if (!object) throw new Error('DPA evidence object not found');

  const processorId = crypto.randomUUID();
  const dpaVersionId = crypto.randomUUID();
  const reviewDays = input.reviewIntervalDays ?? DEFAULT_REVIEW_DAYS;
  if (!Number.isInteger(reviewDays) || reviewDays <= 0) {
    throw new Error('reviewIntervalDays must be a positive integer');
  }
  const nextReviewAt = now + reviewDays * 24 * 60 * 60;

  await env.PROCESSOR_DB.batch([
    env.PROCESSOR_DB.prepare(
      `INSERT INTO processors
         (id, name, role, parent_id, service_ref, status, created_at, updated_at)
       VALUES (?, ?, ?, ?, ?, 'active', ?, ?)`,
    ).bind(
      processorId,
      requireText(input.name, 'name'),
      input.role,
      input.parentId ?? null,
      requireText(input.serviceRef, 'serviceRef'),
      now,
      now,
    ),
    env.PROCESSOR_DB.prepare(
      `INSERT INTO processor_dpa_versions
         (id, processor_id, version_label, signed_at, effective_at, written_form,
          document_ref, annex_complete, subject_matter, processing_duration,
          processing_nature, processing_purpose, personal_data_types,
          data_subject_types, controller_rights, transfer_mechanism,
          transfer_mechanism_ref, review_interval_days, next_review_at, status, created_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, 1, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'active', ?)`,
    ).bind(
      dpaVersionId,
      processorId,
      requireText(input.dpaVersion, 'dpaVersion'),
      input.signedAt,
      input.effectiveAt,
      input.writtenForm,
      requireText(input.documentRef, 'documentRef'),
      requireText(input.subjectMatter, 'subjectMatter'),
      requireText(input.processingDuration, 'processingDuration'),
      requireText(input.processingNature, 'processingNature'),
      requireText(input.processingPurpose, 'processingPurpose'),
      requireText(input.personalDataTypes, 'personalDataTypes'),
      requireText(input.dataSubjectTypes, 'dataSubjectTypes'),
      requireText(input.controllerRights, 'controllerRights'),
      input.transferMechanism,
      input.transferMechanismRef?.trim() || null,
      reviewDays,
      nextReviewAt,
      now,
    ),
  ]);

  return { processorId, dpaVersionId };
}

export interface AssessmentInput {
  processorId: string;
  dpaVersionId: string;
  assessmentType: 'questionnaire' | 'document_review' | 'on_site' | 'third_party_cert' | 'customer_audit';
  auditor: string;
  conductedAt: number;
  outcome: 'pass' | 'conditional_pass' | 'fail';
  scopeNotes: string;
  evidenceRef?: string | null;
  nextReviewAt?: number;
  findings: Array<{
    clauseRef: string;
    severity: 'critical' | 'major' | 'minor' | 'observation';
    description: string;
    remediationRequired: boolean;
    remediationDueAt?: number | null;
  }>;
}

export async function recordAssessment(
  env: Env,
  input: AssessmentInput,
  now = Math.floor(Date.now() / 1000),
): Promise<{ assessmentId: string; findingCount: number }> {
  if (!Number.isSafeInteger(input.conductedAt)) {
    throw new Error('conductedAt must be Unix epoch seconds');
  }

  const processor = await env.PROCESSOR_DB.prepare(
    `SELECT id FROM processors WHERE id = ? AND status != 'terminated'`,
  ).bind(input.processorId).first<{ id: string }>();
  if (!processor) throw new Error('unknown or terminated processor');

  const dpa = await env.PROCESSOR_DB.prepare(
    `SELECT id FROM processor_dpa_versions
      WHERE id = ? AND processor_id = ? AND status = 'active'`,
  ).bind(input.dpaVersionId, input.processorId).first<{ id: string }>();
  if (!dpa) throw new Error('active DPA version not found for processor');

  if (
    input.nextReviewAt !== undefined &&
    (!Number.isSafeInteger(input.nextReviewAt) || input.nextReviewAt <= now)
  ) {
    throw new Error('nextReviewAt must be a future Unix timestamp in seconds');
  }

  const hasMajorOrCritical = input.findings.some(
    (finding) => finding.severity === 'critical' || finding.severity === 'major',
  );
  if (input.outcome === 'pass' && hasMajorOrCritical) {
    throw new Error('pass outcome is inconsistent with major or critical findings');
  }
  if (hasMajorOrCritical) {
    for (const finding of input.findings) {
      if (
        (finding.severity === 'critical' || finding.severity === 'major') &&
        finding.remediationRequired &&
        !finding.remediationDueAt
      ) {
        throw new Error('remediationDueAt is required for remediation findings');
      }
    }
  }

  const assessmentId = crypto.randomUUID();
  const earliestRemediationDue = input.findings
    .map((finding) => finding.remediationDueAt)
    .filter((value): value is number => typeof value === 'number')
    .sort((a, b) => a - b)[0];
  const defaultReview =
    input.nextReviewAt ??
    (input.outcome === 'pass'
      ? now + 365 * 24 * 60 * 60
      : earliestRemediationDue ?? now + 30 * 24 * 60 * 60);
  const statements: D1PreparedStatement[] = [
    env.PROCESSOR_DB.prepare(
      `INSERT INTO processor_assessments
         (id, processor_id, dpa_version_id, assessment_type, auditor, conducted_at,
          outcome, scope_notes, evidence_ref, next_review_at, created_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    ).bind(
      assessmentId,
      input.processorId,
      input.dpaVersionId,
      input.assessmentType,
      requireText(input.auditor, 'auditor'),
      input.conductedAt,
      input.outcome,
      requireText(input.scopeNotes, 'scopeNotes'),
      input.evidenceRef?.trim() || null,
      defaultReview,
      now,
    ),
  ];

  for (const finding of input.findings) {
    statements.push(
      env.PROCESSOR_DB.prepare(
        `INSERT INTO processor_findings
           (id, assessment_id, clause_ref, severity, description,
            remediation_required, remediation_due_at, remediation_status, created_at)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
      ).bind(
        crypto.randomUUID(),
        assessmentId,
        requireText(finding.clauseRef, 'clauseRef'),
        finding.severity,
        requireText(finding.description, 'description'),
        finding.remediationRequired ? 1 : 0,
        finding.remediationDueAt ?? null,
        finding.remediationRequired ? 'open' : 'closed',
        now,
      ),
    );
  }

  // Conditional passes and fails track remediation or a risk decision, not a
  // fresh annual cycle. Do not auto-suspend: status changes require a recorded
  // controller decision.
  statements.push(
    env.PROCESSOR_DB.prepare(
      `UPDATE processor_dpa_versions
          SET next_review_at = ?
        WHERE id = ?`,
    ).bind(defaultReview, input.dpaVersionId),
  );

  await env.PROCESSOR_DB.batch(statements);

  return { assessmentId, findingCount: input.findings.length };
}

export async function recordProcessorDecision(
  env: Env,
  processorId: string,
  status: 'active' | 'suspended' | 'terminated',
  reason: string,
  decidedBy: string,
  now = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!reason.trim() || !decidedBy.trim()) {
    throw new Error('decision reason and decision maker are required');
  }
  await env.PROCESSOR_DB.prepare(
    `UPDATE processors
        SET status = ?, status_reason = ?, status_set_at = ?, updated_at = ?
      WHERE id = ?`,
  ).bind(status, reason.trim(), now, now, processorId).run();
}

export async function listDueReviews(
  env: Env,
  withinDays = 30,
  now = Math.floor(Date.now() / 1000),
): Promise<Array<{ processor_id: string; name: string; next_review_at: number; outcome: string | null }>> {
  const { results } = await env.PROCESSOR_DB.prepare(
    `SELECT p.id AS processor_id, p.name, d.next_review_at,
            (SELECT a.outcome
               FROM processor_assessments a
              WHERE a.processor_id = p.id
              ORDER BY a.conducted_at DESC
              LIMIT 1) AS outcome
       FROM processors p
       JOIN processor_dpa_versions d
         ON d.processor_id = p.id AND d.status = 'active'
      WHERE p.status = 'active'
        AND d.next_review_at <= ?
      ORDER BY d.next_review_at ASC`,
  ).bind(now + withinDays * 24 * 60 * 60).all<{
    processor_id: string;
    name: string;
    next_review_at: number;
    outcome: string | null;
  }>();
  return results;
}

export async function buildAuditEvidence(
  env: Env,
  processorId: string,
): Promise<Record<string, unknown>> {
  const processor = await env.PROCESSOR_DB.prepare(
    `SELECT * FROM processors WHERE id = ?`,
  ).bind(processorId).first();
  if (!processor) throw new Error('processor not found');

  const [dpaVersions, assessments, findings, subprocessors] = await Promise.all([
    env.PROCESSOR_DB.prepare(
      `SELECT * FROM processor_dpa_versions WHERE processor_id = ? ORDER BY signed_at DESC`,
    ).bind(processorId).all(),
    env.PROCESSOR_DB.prepare(
      `SELECT * FROM processor_assessments WHERE processor_id = ? ORDER BY conducted_at DESC`,
    ).bind(processorId).all(),
    env.PROCESSOR_DB.prepare(
      `SELECT f.*
         FROM processor_findings f
         JOIN processor_assessments a ON a.id = f.assessment_id
        WHERE a.processor_id = ?
        ORDER BY f.created_at DESC`,
    ).bind(processorId).all(),
    env.PROCESSOR_DB.prepare(
      `SELECT * FROM processor_subprocessors WHERE processor_id = ? ORDER BY changed_at DESC`,
    ).bind(processorId).all(),
  ]);

  return {
    exported_at: new Date().toISOString(),
    processor,
    dpa_versions: dpaVersions.results,
    assessments: assessments.results,
    findings: findings.results,
    subprocessors: subprocessors.results,
    summary: {
      dpa_versions: dpaVersions.results.length,
      assessments: assessments.results.length,
      open_remediation: (findings.results as Array<{ remediation_status: string }>)
        .filter((finding) => finding.remediation_status === 'open' || finding.remediation_status === 'submitted')
        .length,
    },
  };
}
```

## Anti-patterns

- Storing a processor's ISO 27001 or SOC 2 certificate as the only Article 28 due-diligence evidence. Certifications inform the assessment but do not cover the controller's specific processing, data types or instructions.
- Putting "Art.28 + SCCs + adequacy" in one field. A DPA is required for every processor; the transfer mechanism is a separate Chapter V record for each third-country recipient.
- Describing every API called from a Worker as a subprocessor. Determine which entity engaged it and whether it processes for the controller or for its own purposes.
- Automatically resetting the review date to one year after a conditional pass or critical finding. Track remediation and risk until verified.
- Storing signed DPAs only in email or a shared drive with no metadata; also do not store large binary documents in D1. Use versioned R2 objects and D1 references.
- Treating a general subprocessor authorisation as no-notice consent to add any subprocessor; Article 28(2) requires notice of intended changes so the controller can object.
- Exporting the full assessment history with auditor names and contact details without access control or minimisation.

## Gotchas

- `unixepoch('now')` returns integer seconds; if your code uses JavaScript milliseconds, standardise on one unit or comparisons will be off by a factor of 1000. The schema here uses seconds everywhere.
- Article 28(3)(h) requires the processor to allow for and contribute to audits and inspections; a clause that lets the processor veto the auditor or refuse scope is not compliant. Verify the clause text in the signed version, not only the vendor's template.
- A processor's subprocessor list change is a contract event. Record the authorisation type, notice date and any objection window, and never backdate an authorisation after the data was already transferred.
- A third-country subprocessor needs its own transfer mechanism or coverage under the processor's mechanism; check the contract chain and data flow, not only the top-level processor.
- `document_ref` pointing to a mutable object undermines the evidence trail. Enable object versioning or write content-addressed keys and retain the version actually signed.
- If a DPA is in electronic form, preserve the signature audit trail and the exact signed text; a link to a vendor page that changes later is weak evidence.
- Closure of remediation should be verified by someone other than the remediating party where separation of duties is possible; record verifier and date.

## Verification

```sql
-- 1. Active processors with overdue or upcoming reviews.
SELECT p.name, p.role, p.status, d.version_label, d.next_review_at,
       datetime(d.next_review_at, 'unixepoch') AS next_review_utc
  FROM processors p
  JOIN processor_dpa_versions d
    ON d.processor_id = p.id AND d.status = 'active'
 WHERE p.status = 'active'
   AND d.next_review_at <= unixepoch('now', '+30 days')
 ORDER BY d.next_review_at ASC;

-- 2. Open remediation findings across processors.
SELECT p.name, a.outcome, f.clause_ref, f.severity, f.remediation_status,
       datetime(f.remediation_due_at, 'unixepoch') AS due_utc
  FROM processor_findings f
  JOIN processor_assessments a ON a.id = f.assessment_id
  JOIN processors p ON p.id = a.processor_id
 WHERE f.remediation_required = 1
   AND f.remediation_status IN ('open', 'submitted')
 ORDER BY f.remediation_due_at ASC;

-- 3. Subprocessors by country and transfer mechanism.
SELECT p.name AS processor, s.subprocessor_name, s.country_code,
       s.authorisation_type, s.transfer_mechanism, s.active,
       datetime(s.authorised_at, 'unixepoch') AS authorised_utc
  FROM processor_subprocessors s
  JOIN processors p ON p.id = s.processor_id
 ORDER BY p.name, s.country_code;

-- 4. Verify each active processor has a current DPA version and recent assessment.
SELECT p.name, p.role,
       (SELECT COUNT(*) FROM processor_dpa_versions d
         WHERE d.processor_id = p.id AND d.status = 'active') AS active_dpas,
       (SELECT MAX(a.conducted_at) FROM processor_assessments a
         WHERE a.processor_id = p.id) AS last_assessment_at
  FROM processors p
 WHERE p.status = 'active';
```

## Related

- [GDPR DPA and Standard Contractual Clauses](gdpr-dpa-standard-contractual-clauses.md)
- [GDPR International Transfers after Schrems II](gdpr-international-transfers-schrems2.md)
- [Cross-Border Data Transfer Mechanisms](cross-border-data-transfer-mechanisms.md)
- [GDPR Article 30 RoPA Automation](gdpr-article-30-ropa-automation.md)
- [Vendor Security Assessment](vendor-security-assessment.md)
- [Audit Log Mandatory](audit-log-mandatory.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Article 17 Right to Erasure](gdpr-article-17-erasure.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- EDPB Guidelines 07/2020 on the concepts of controller and processor in the GDPR (final version, 7 July 2021): https://www.edpb.europa.eu/documents/guideline/guidelines-072020-on-the-concepts-of-controller-and-processor-in-the-gdpr_en
- European Commission, standard contractual clauses for international transfers: https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/standard-contractual-clauses-scc_en
- European Commission, adequacy decisions: https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en
- ICO, Contracts and liabilities between controllers and processors: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/contracts-and-liabilities-between-controllers-and-processors-multi
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare R2 documentation: https://developers.cloudflare.com/r2/
