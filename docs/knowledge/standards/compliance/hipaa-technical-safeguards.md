# hipaa-technical-safeguards

**Issue:** Engineering teams building systems that touch electronic protected health information (ePHI) routinely treat HIPAA Security Rule technical safeguards as a checkbox ("we encrypt everything") and miss the actual structure of 45 CFR 164.312. The regulation defines five standards — Access Control, Audit Controls, Integrity, Person or Entity Authentication, and Transmission Security — each with "required" and "addressable" specifications, and "addressable" does not mean optional: it means implement the specification or document, via risk analysis, an equivalent alternative. The sibling safeguard families (administrative, physical, audit controls) have dedicated runbooks here, but the technical safeguards — the ones engineers actually build — did not, and January 2025's proposed HIPAA Security Rule overhaul (which would make encryption and MFA strictly mandatory and remove the addressable tier) makes under-implementing them now a growing liability.

**Date:** 2026-08-15
**Repo:** example-org/example-repo
**Author:** ORCHORDS
**Status:** published

## Status correction

Corrected on 2026-12-26 against 45 CFR Parts 160 and 164, in particular 45 CFR 164.306, 164.308, 164.312 and 164.316, HHS OCR guidance, and the current rulemaking status as of 26 December 2026.

Earlier revisions described the five standards as if every one had both required and addressable implementation specifications, treated MFA and AES-256/TLS 1.2+ as current legal mandates, asserted a six-year floor for every audit log line, described audit-log review as an explicit frequency requirement, and stated that the January 2025 Security Rule proposal was a growing liability without noting that it remained a proposal. Corrected positions:

- **The five standards and their actual specification structure**: 164.312(a) Access Control has required Unique User Identification and Emergency Access Procedure and addressable Automatic Logoff and Encryption/Decryption; 164.312(b) Audit Controls is a standard with no separately lettered implementation specifications; 164.312(c) Integrity is a standard with an addressable mechanism to authenticate ePHI (c)(2); 164.312(d) Person or Entity Authentication is a standard without separately lettered specifications; 164.312(e) Transmission Security is a standard with addressable Integrity Controls (e)(2)(i) and Encryption (e)(2)(ii). All five standards apply; addressable implementation specifications require the 164.306(d)(3) assessment, implementation if reasonable and appropriate, or documented rationale plus an equivalent alternative where reasonable.
- **"Addressable" is not optional and is not a waiver**: 164.306(d)(3) requires assessing whether each addressable specification is a reasonable and appropriate safeguard in the entity's environment, implementing it if so, and if not, documenting why it is not reasonable and appropriate and implementing an equivalent alternative measure if reasonable and appropriate. The proposed 2025 rule would remove the distinction, but as of 26 December 2026 the current text still uses Required/Addressable.
- **MFA is not named in the current rule**: 164.312(d) requires procedures to verify that the person or entity seeking access to ePHI is the one claimed. Multi-factor authentication, phishing-resistant factors and step-up authentication for bulk export are strong risk-based implementations of that standard, but the rule does not use the phrase "MFA" today. The January 2025 proposed Security Rule (90 FR 898) included a mandatory MFA proposal with limited exceptions; it was not final as of 26 December 2026.
- **Encryption standards are risk-based, not quoted algorithms**: 164.312(a)(2)(iv) and 164.312(e)(2)(ii) are addressable encryption specifications; the rule does not name AES-256 or TLS 1.2/1.3. HHS guidance identifies encryption and destruction technologies that can render PHI unusable, unreadable or indecipherable for the breach notification "unsecured PHI" definition (164.402), and current TLS, managed keys and encryption at rest are defensible controls to document against the risk analysis. Do not attribute a specific cipher suite to the CFR text.
- **Automatic logoff is addressable and no 15-minute rule exists**: 164.312(a)(2)(iii) requires electronic procedures terminating a session after a predetermined time of inactivity if reasonable and appropriate, or a documented alternative. Fifteen minutes is a common benchmark, not a regulatory number; mobile usability can be addressed with compensating controls recorded in the risk analysis.
- **Audit controls require recording and examination**: 164.312(b) requires hardware, software and/or procedural mechanisms that record and examine activity in information systems that contain or use ePHI. The size, shape and retention of audit records are risk-based; 164.308(a)(1)(ii)(D) separately requires regular review of information system activity such as audit logs, access reports and incident tracking. Neither provision sets a specific review interval or event list.
- **Retention nuance**: 164.316(b)(2)(i) requires retaining documentation required by Subpart C for six years from creation or the date last in effect, whichever is later; 164.316(b)(1)(ii) requires records of required actions, activities or assessments. That is not a blanket statutory rule that every application log must be kept six years; audit records should be retained according to a documented schedule that satisfies required documentation, ePHI/legal holds, state law and investigation needs.
- **Integrity and transmission controls**: 164.312(c)(1) requires policies protecting ePHI from improper alteration or destruction, with an addressable mechanism to corroborate that ePHI has not been altered or destroyed (c)(2). 164.312(e)(1) requires technical security measures guarding ePHI in transmission, with addressable integrity controls and encryption (e)(2)(i)-(ii). Checksums, signed records, TLS, HSTS and modern cipher suites are reasonable implementations; a checksum record is only useful if the expected digest is stored and compared independently.
- **The January 2025 proposed Security Rule remained proposed**: 90 FR 898 (6 January 2025), RIN 0945-AA22, proposed eliminating most addressable designations, requiring encryption and MFA with limited exceptions, asset inventory/network segmentation and 72-hour restoration. As of 26 December 2026 no final Security Rule had been published; the November 2026 final rule at 91 FR 74848 amended the HIPAA Privacy Rule (effective 19 January 2027, compliance 19 July 2027), not Subpart C. Do not cite the proposal as current law.
- **Code and evidence**: replaced the prose checklist with a D1 schema for addressable-specification decisions, PHI access events, break-glass grants and integrity checks; TypeScript authorization, break-glass and SHA-256 verification helpers; Verification SQL, relative Related links and official sources.

## Symptom / Use-case

An engineering team is preparing for a HIPAA security review. Its wiki says "we use MFA and AES-256, and logs are kept six years because HIPAA requires it". The team cannot show which Required/Addressable specifications it assessed, why its mobile app uses a longer idle timeout, how break-glass access is granted and reviewed, or whether ePHI integrity is verified. The auditor asks for the risk-based decisions and evidence, not the slogans.

The platform needs an addressable-specification register that records the decision, rationale, equivalent measure and review date; access events with allowed/denied outcomes and authentication method; a time-limited break-glass grant with post-use review; and an integrity-check record that recomputes a digest and stores the comparison.

## Context

Key requirements in force on 26 December 2026:

- **45 CFR 164.306(a), (d)**: ensure confidentiality, integrity and availability of ePHI; protect against reasonably anticipated threats; protect against non-permitted uses/disclosures; ensure workforce compliance; assess and document addressable specifications.
- **45 CFR 164.312(a)**: Access Control — required Unique User Identification and Emergency Access Procedure; addressable Automatic Logoff and Encryption/Decryption.
- **45 CFR 164.312(b)**: Audit Controls — mechanisms that record and examine activity in information systems containing or using ePHI.
- **45 CFR 164.312(c)**: Integrity — policies protecting ePHI from improper alteration or destruction; addressable authentication mechanism.
- **45 CFR 164.312(d)**: Person or Entity Authentication — verify the person or entity seeking access is the one claimed.
- **45 CFR 164.312(e)**: Transmission Security — guard ePHI in transit; addressable integrity controls and encryption.
- **45 CFR 164.308(a)(1)(ii)(A)-(D)**: required risk analysis, risk management, sanction policy and information system activity review.
- **45 CFR 164.316**: policies and procedures, documentation, availability, periodic updates and six-year retention for required documentation.
- **Current rulemaking**: Security Rule proposal 90 FR 898 (6 January 2025) not final as of 26 December 2026; Privacy Rule final rule 91 FR 74848 (19 November 2026) effective 19 January 2027/compliance 19 July 2027.

## 1. Schema — Addressable Decisions, Access Events, Break-Glass and Integrity Checks

```sql
-- migrations/0001_hipaa_technical.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS addressable_spec_decisions (
  id                 TEXT PRIMARY KEY,
  spec_code          TEXT NOT NULL CHECK (spec_code IN (
                       '164.312(a)(2)(iii)',
                       '164.312(a)(2)(iv)',
                       '164.312(c)(2)',
                       '164.312(e)(2)(i)',
                       '164.312(e)(2)(ii)'
                     )),
  decision           TEXT NOT NULL CHECK (decision IN ('implemented', 'documented_alternative')),
  rationale          TEXT NOT NULL CHECK (length(trim(rationale)) > 0),
  equivalent_measure TEXT,
  risk_analysis_ref  TEXT NOT NULL CHECK (length(trim(risk_analysis_ref)) > 0),
  reviewed_by        TEXT NOT NULL CHECK (length(trim(reviewed_by)) > 0),
  reviewed_at        INTEGER NOT NULL CHECK (reviewed_at > 0),
  next_review_at     INTEGER NOT NULL CHECK (next_review_at > reviewed_at),
  created_at         INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (decision != 'documented_alternative'
         OR length(trim(COALESCE(equivalent_measure, ''))) > 0)
);
CREATE INDEX IF NOT EXISTS idx_addressable_spec_next
  ON addressable_spec_decisions(next_review_at);

CREATE TABLE IF NOT EXISTS phi_access_events (
  id             TEXT PRIMARY KEY,
  actor_ref      TEXT NOT NULL CHECK (length(trim(actor_ref)) > 0),
  role_code      TEXT NOT NULL CHECK (length(trim(role_code)) > 0),
  resource_ref   TEXT NOT NULL CHECK (length(trim(resource_ref)) > 0),
  action         TEXT NOT NULL CHECK (action IN ('read', 'create', 'update', 'delete', 'export')),
  decision       TEXT NOT NULL CHECK (decision IN ('allowed', 'denied')),
  auth_method    TEXT NOT NULL CHECK (auth_method IN ('sso', 'mfa', 'break_glass', 'service')),
  correlation_id TEXT NOT NULL CHECK (length(trim(correlation_id)) > 0),
  occurred_at    INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_phi_access_resource
  ON phi_access_events(resource_ref, occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_phi_access_denied
  ON phi_access_events(decision, occurred_at DESC);

CREATE TABLE IF NOT EXISTS break_glass_grants (
  id               TEXT PRIMARY KEY,
  actor_ref        TEXT NOT NULL CHECK (length(trim(actor_ref)) > 0),
  resource_ref     TEXT NOT NULL CHECK (length(trim(resource_ref)) > 0),
  reason           TEXT NOT NULL CHECK (length(trim(reason)) > 0),
  started_at       INTEGER NOT NULL CHECK (started_at > 0),
  expires_at       INTEGER NOT NULL CHECK (expires_at > started_at),
  closed_at        INTEGER,
  reviewed_at      INTEGER,
  reviewed_by      TEXT,
  created_at       INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (expires_at - started_at <= 3600),
  CHECK (reviewed_at IS NULL OR length(trim(COALESCE(reviewed_by, ''))) > 0)
);
CREATE INDEX IF NOT EXISTS idx_break_glass_open
  ON break_glass_grants(expires_at);

CREATE TABLE IF NOT EXISTS integrity_checks (
  id             TEXT PRIMARY KEY,
  resource_ref   TEXT NOT NULL CHECK (length(trim(resource_ref)) > 0),
  algorithm      TEXT NOT NULL CHECK (algorithm = 'SHA-256'),
  expected_hex   TEXT NOT NULL CHECK (length(expected_hex) = 64),
  actual_hex     TEXT NOT NULL CHECK (length(actual_hex) = 64),
  verified       INTEGER NOT NULL CHECK (verified IN (0, 1)),
  checked_at     INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK ((verified = 1 AND expected_hex = actual_hex)
      OR (verified = 0 AND expected_hex != actual_hex))
);
CREATE INDEX IF NOT EXISTS idx_integrity_checks_resource
  ON integrity_checks(resource_ref, checked_at DESC);
```

The schema constrains `break_glass_grants` to at most one hour per grant as a designed short-lived emergency path; that is an engineering policy, not a quoted HIPAA duration. Change the constraint only with a documented risk decision and review process. `integrity_checks` requires the comparison result to match the digests, so a caller cannot record `verified = 1` with mismatched hashes.

## 2. TypeScript — Addressable Decisions, Authorization and Integrity Checks

```typescript
// src/hipaa/technical.ts
export interface Env {
  DB: D1Database;
}

const ROLE_ACTIONS: Record<string, ReadonlySet<string>> = {
  clinician: new Set(['read', 'create', 'update']),
  billing: new Set(['read']),
  auditor: new Set(['read']),
  admin: new Set(['read', 'create', 'update', 'delete', 'export']),
};

function requireText(value: string, field: string, maxLength = 500): string {
  const trimmed = value.trim();
  if (!trimmed || trimmed.length > maxLength) {
    throw new Error(`${field} must be between 1 and ${maxLength} characters`);
  }
  return trimmed;
}

export async function recordAddressableDecision(
  env: Env,
  input: {
    specCode: '164.312(a)(2)(iii)' | '164.312(a)(2)(iv)' | '164.312(c)(2)' | '164.312(e)(2)(i)' | '164.312(e)(2)(ii)';
    decision: 'implemented' | 'documented_alternative';
    rationale: string;
    equivalentMeasure: string | null;
    riskAnalysisRef: string;
    reviewedBy: string;
    reviewedAt: number;
    nextReviewAt: number;
  },
): Promise<string> {
  if (!Number.isInteger(input.reviewedAt) || input.reviewedAt <= 0) {
    throw new Error('reviewedAt must be a Unix timestamp');
  }
  if (!Number.isInteger(input.nextReviewAt) || input.nextReviewAt <= input.reviewedAt) {
    throw new Error('nextReviewAt must be after reviewedAt');
  }
  if (input.decision === 'documented_alternative' && !input.equivalentMeasure?.trim()) {
    throw new Error('documented alternatives require an equivalent measure');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO addressable_spec_decisions
       (id, spec_code, decision, rationale, equivalent_measure,
        risk_analysis_ref, reviewed_by, reviewed_at, next_review_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      input.specCode,
      input.decision,
      requireText(input.rationale, 'rationale', 2000),
      input.equivalentMeasure ? input.equivalentMeasure.trim().slice(0, 1000) : null,
      requireText(input.riskAnalysisRef, 'riskAnalysisRef'),
      requireText(input.reviewedBy, 'reviewedBy'),
      input.reviewedAt,
      input.nextReviewAt,
    )
    .run();
  return id;
}

export async function authorizePhiAccess(
  env: Env,
  input: {
    actorRef: string;
    roleCode: string;
    resourceRef: string;
    action: 'read' | 'create' | 'update' | 'delete' | 'export';
    authMethod: 'sso' | 'mfa' | 'break_glass' | 'service';
    correlationId: string;
    breakGlassGrantId?: string;
  },
  now = Math.floor(Date.now() / 1000),
): Promise<boolean> {
  let allowed = ROLE_ACTIONS[input.roleCode]?.has(input.action) === true;
  if (input.authMethod === 'break_glass') {
    if (!input.breakGlassGrantId) {
      allowed = false;
    } else {
      const grant = await env.DB.prepare(
        `SELECT id FROM break_glass_grants
          WHERE id = ? AND actor_ref = ? AND resource_ref = ?
            AND started_at <= ? AND expires_at > ? AND closed_at IS NULL`,
      )
        .bind(input.breakGlassGrantId, input.actorRef, input.resourceRef, now, now)
        .first<{ id: string }>();
      allowed = allowed && grant !== null;
    }
  }
  await env.DB.prepare(
    `INSERT INTO phi_access_events
       (id, actor_ref, role_code, resource_ref, action, decision,
        auth_method, correlation_id, occurred_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      crypto.randomUUID(),
      requireText(input.actorRef, 'actorRef'),
      requireText(input.roleCode, 'roleCode', 100),
      requireText(input.resourceRef, 'resourceRef'),
      input.action,
      allowed ? 'allowed' : 'denied',
      input.authMethod,
      requireText(input.correlationId, 'correlationId', 120),
      now,
    )
    .run();
  return allowed;
}

export async function openBreakGlass(
  env: Env,
  input: {
    actorRef: string;
    resourceRef: string;
    reason: string;
    startedAt: number;
    expiresAt: number;
  },
): Promise<string> {
  if (!Number.isInteger(input.startedAt) || input.startedAt <= 0) {
    throw new Error('startedAt must be a Unix timestamp');
  }
  if (!Number.isInteger(input.expiresAt) || input.expiresAt <= input.startedAt) {
    throw new Error('expiresAt must be after startedAt');
  }
  if (input.expiresAt - input.startedAt > 3600) {
    throw new Error('break-glass grant exceeds one hour');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO break_glass_grants
       (id, actor_ref, resource_ref, reason, started_at, expires_at)
     VALUES (?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      requireText(input.actorRef, 'actorRef'),
      requireText(input.resourceRef, 'resourceRef'),
      requireText(input.reason, 'reason', 1000),
      input.startedAt,
      input.expiresAt,
    )
    .run();
  return id;
}

export async function sha256Hex(input: string | ArrayBuffer): Promise<string> {
  const bytes = typeof input === 'string' ? new TextEncoder().encode(input) : input;
  const digest = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(digest), (byte) => byte.toString(16).padStart(2, '0')).join('');
}

export async function recordIntegrityCheck(
  env: Env,
  resourceRef: string,
  payload: string,
  expectedHex: string,
): Promise<{ checked: boolean; actualHex: string }> {
  const expected = expectedHex.trim().toLowerCase();
  if (!/^[0-9a-f]{64}$/.test(expected)) {
    throw new Error('expectedHex must be a 64-character SHA-256 hex digest');
  }
  const actualHex = await sha256Hex(payload);
  const verified = actualHex === expected;
  await env.DB.prepare(
    `INSERT INTO integrity_checks
       (id, resource_ref, algorithm, expected_hex, actual_hex, verified)
     VALUES (?, ?, 'SHA-256', ?, ?, ?)`,
  )
    .bind(crypto.randomUUID(), requireText(resourceRef, 'resourceRef'), expected, actualHex, verified ? 1 : 0)
    .run();
  return { checked: verified, actualHex };
}
```

`authorizePhiAccess` logs denied and allowed attempts with the authentication method so an auditor can see whether break-glass access used a valid grant. It does not log the record content. Close a break-glass grant when the emergency ends and record a post-use review; the Verification query flags grants past expiry without a review.

## 3. Verification

```sql
-- 1. Addressable decisions due for reassessment, with missing alternatives.
SELECT spec_code, decision, risk_analysis_ref,
       datetime(reviewed_at, 'unixepoch') AS reviewed_utc,
       datetime(next_review_at, 'unixepoch') AS next_review_utc
  FROM addressable_spec_decisions
 WHERE next_review_at <= unixepoch('now')
 ORDER BY next_review_at ASC;

-- 2. Addressable specifications with no decision row.
WITH expected(spec_code) AS (
  VALUES ('164.312(a)(2)(iii)'),
         ('164.312(a)(2)(iv)'),
         ('164.312(c)(2)'),
         ('164.312(e)(2)(i)'),
         ('164.312(e)(2)(ii)')
)
SELECT expected.spec_code AS missing_spec_code
  FROM expected
  LEFT JOIN addressable_spec_decisions AS decisions
    ON decisions.spec_code = expected.spec_code
 WHERE decisions.id IS NULL
 ORDER BY expected.spec_code;

-- 3. Denied PHI access events in the last 30 days.
SELECT actor_ref, role_code, resource_ref, action, auth_method,
       datetime(occurred_at, 'unixepoch') AS occurred_utc, correlation_id
  FROM phi_access_events
 WHERE decision = 'denied'
   AND occurred_at >= unixepoch('now') - 2592000
 ORDER BY occurred_at DESC
 LIMIT 100;

-- 4. Expired or unreviewed break-glass grants.
SELECT actor_ref, resource_ref, reason,
       datetime(started_at, 'unixepoch') AS started_utc,
       datetime(expires_at, 'unixepoch') AS expires_utc,
       datetime(reviewed_at, 'unixepoch') AS reviewed_utc
  FROM break_glass_grants
 WHERE reviewed_at IS NULL
   AND expires_at <= unixepoch('now')
 ORDER BY expires_at ASC;

-- 5. Failed integrity checks.
SELECT resource_ref, expected_hex, actual_hex,
       datetime(checked_at, 'unixepoch') AS checked_utc
  FROM integrity_checks
 WHERE verified = 0
 ORDER BY checked_at DESC
 LIMIT 100;

-- 6. PHI access volume by authentication method and action (last 30 days).
SELECT auth_method, action, decision, COUNT(*) AS events
  FROM phi_access_events
 WHERE occurred_at >= unixepoch('now') - 2592000
 GROUP BY auth_method, action, decision
 ORDER BY auth_method, action, decision;
```

## Anti-patterns

- **Treating "addressable" as optional or skipping the assessment** — 164.306(d)(3) requires assessing each addressable specification and either implementing it or documenting why not with an equivalent alternative where reasonable.
- **Calling MFA, AES-256 or TLS 1.2 "HIPAA required" without qualification** — the current rule does not name them; use risk-based strong controls and cite the actual standards and HHS guidance. The January 2025 proposal would change the MFA/encryption position if finalized.
- **Logging PHI content or request bodies in access events** — log actor, role, resource reference, action, decision, auth method and correlation ID; keep clinical content out of audit logs.
- **Recording `verified = true` without comparing digests** — the integrity check must independently recompute and compare; the schema enforces agreement between digest fields and the `verified` flag.
- **Leaving break-glass access open indefinitely** — short-lived emergency grants with a reason, expiry and post-use review are the control; an unreviewed grant is a finding waiting to happen.
- **Shipping a shared service account with no unique user identity** — Unique User Identification is a required Access Control specification; service accounts still need individual ownership, rotation and logging.
- **Assuming audit logging equals audit review** — recording events satisfies only half of 164.312(b)'s record-and-examine language; 164.308(a)(1)(ii)(D) requires regular activity review with documented findings.
- **Using a legacy TLS/cipher configuration because the app "has encryption"** — transmission security is a risk-based standard; configure modern TLS, HSTS, certificate validation and secure key management, and record decisions.
- **Ignoring CSP inheritance limits** — Cloudflare's platform controls do not cover your application authorization, session timeout decision, audit review, integrity checks or key management.
- **Citing the 2025 proposal as final** — as of 26 December 2026 the Security Rule proposal (90 FR 898) was not final; the November 2026 final rule (91 FR 74848) amended the Privacy Rule, not Subpart C.

## Gotchas

- **Emergency Access Procedure is required, not addressable**: 164.312(a)(2)(ii) requires establish-and-implement procedures for obtaining necessary ePHI during an emergency. Combine a documented break-glass procedure, time-limited grant, alerting and post-use review; test it periodically.
- **Unique User Identification is required**: 164.312(a)(2)(i) requires assigning a unique name and/or number for identifying and tracking user identity. Shared generic logins or unowned service accounts undermine the access control and audit standards.
- **Encryption safe harbor is about breach notification, not a universal delete of obligations**: HHS guidance under the Breach Notification Rule identifies encryption/destruction that renders ePHI unusable, unreadable or indecipherable; a breach of properly encrypted PHI may fall outside "unsecured PHI" notice, but Security Rule risk analysis, access control, key management and incident assessment still apply, and loss of keys changes the analysis.
- **Documentation retention applies selectively**: 164.316(b)(2)(i) requires six-year retention of required Subpart C documentation; design audit-log retention separately and document it, considering state law, litigation holds, contractual requirements and ePHI retention.
- **MFA is a strong implementation of 164.312(d), not a magic word**: verify the authentication method in the access event (`sso`, `mfa`, `break_glass`, `service`) so you can prove that high-risk actions used step-up authentication and service calls used managed credentials.
- **Integrity hashes are not encryption**: a SHA-256 digest detects alteration only if the expected digest is stored separately from the data and the attacker cannot rewrite both; combine with backup integrity, access controls and signed/append-only records as appropriate.
- **TLS and transmission security cover more than browser traffic**: API calls to vendors, queue consumers, internal service bindings and webhooks that carry ePHI need secure transmission and receiver validation; the rule does not specify TLS 1.2, but current secure protocol and cipher configuration is the defensible baseline.
- **Proposed Security Rule status**: 90 FR 898 (6 January 2025, RIN 0945-AA22) proposes removing most addressable labels, requiring encryption/MFA with limited exceptions, asset inventory/network segmentation and 72-hour restoration; it remained proposed as of 26 December 2026. Track the Unified Agenda rather than assuming it is law.
- **Privacy Rule final rule is separate**: 91 FR 74848 (19 November 2026) is effective 19 January 2027 with compliance due 19 July 2027; it revises Privacy Rule provisions including 164.514 identity verification and access-related requirements, not 164.312.
- **Cloudflare D1 mutability**: D1 tables and backups are accessible to principals with database credentials; use least privilege, access logging, encryption of sensitive payloads, separate bindings, backups and documented retention. Object locks or append-only services support audit integrity but are not a full compliance program.

## Related

- [HIPAA Compliance](hipaa-compliance.md)
- [HIPAA Administrative Safeguards](hipaa-administrative-safeguards.md)
- [HIPAA Physical Safeguards](hipaa-physical-safeguards.md)
- [HIPAA Audit Controls](hipaa-audit-controls.md)
- [HIPAA PHI Handling](hipaa-phi-handling.md)
- [HIPAA Technical Safeguards for Web APIs](hipaa-technical-safeguards-web-api.md)
- [HIPAA PHI Access Logging with Workers + D1](workers-hipaa-phi-access-logging-d1.md)
- [HIPAA-Compliant Audit Logging in Cloudflare Workers with D1](workers-hipaa-audit-log-d1.md)
- [HIPAA Immutable PHI Access Log — D1 + Workers](hipaa-immutable-access-log-d1-workers.md)

## Sources

- 45 CFR Part 164 Subpart C, Security Standards: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C
- 45 CFR Part 164 Subpart D, Breach Notification: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Security Rule guidance: https://www.hhs.gov/hipaa/for-professionals/security/guidance/index.html
- HHS HIPAA Breach Notification Rule guidance: https://www.hhs.gov/hipaa/for-professionals/breach-notification/guidance/index.html
- Federal Register, HIPAA Privacy Rule final rule (91 FR 74848, 19 November 2026): https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23429.htm
- Federal Register, proposed HIPAA Security Rule update (90 FR 898, 6 January 2025): https://www.federalregister.gov/documents/2025/01/06/2024-30983/hipaa-security-rule-to-strengthen-the-cybersecurity-of-electronic-protected-health-information
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare Workers Web Crypto documentation: https://developers.cloudflare.com/workers/runtime-apis/web-crypto/
