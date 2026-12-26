# CISA Secure by Design bad-practice exception register

**Issue:** A team may endorse secure-by-design principles while continuing risky product defaults through undocumented exceptions, making the policy impossible to audit or retire.

**Date:** 2026-08-17
**Author:** ORCHORDS
**Status:** documented

## Status correction

Corrected on 2026-12-26 against CISA and FBI's Product Security Bad Practices Version 2 (January 2025) PDF and resource page, the January 17, 2025 release alert, CISA's Secure by Design pages, the CISA Known Exploited Vulnerabilities Catalog, Binding Operational Directive 22-01 and the NIST Secure Software Development Framework.

Earlier revisions cited only the January 2025 announcement and the Secure by Design landing page and summarized the guidance in generic categories. The publication is Version 2 (January 2025) from CISA and the FBI, and it lists 13 numbered bad practices in three categories: Product Properties 1 through 8, Security Features 9 and 10, and Organizational Processes and Policies 11 through 13. The old card did not identify the 13 practices, the specific thresholds such as critical vulnerabilities at CVSS 9.0 or greater and high-impact vulnerabilities at CVSS 7.0 or higher, the 30-day timeline for patching a Known Exploited Vulnerability after a component patch is available, the six-month cloud and SaaS log retention expectation at no additional charge, or the stated exceptions for products with announced end-of-support dates and OT safety cases. It described the guidance as "voluntary for most manufacturers"; the publication states that it is non-binding and imposes no requirement, while a contract, procurement term or applicable rule can still make a practice binding on a particular organization. The old card's exception fields and review rules were a local exception-register design; CISA does not mandate that register or require CISA approval of exceptions. The card now encodes the local register in `bad_practice_catalog`, `products`, `bad_practice_exceptions`, `practice_reviews`, `scan_runs`, `scan_findings` and `scan_evidence`, with a partial unique index for one active exception per product, practice and component; a trigger requiring an accepted finding to reference an active matching exception at disposition time; append-only reviews and hashed evidence; TypeScript helpers; and six Verification SQL queries.

- **Guidance status and scope:** Product Security Bad Practices Version 2 was published in January 2025 by CISA and the FBI. The guidance is voluntary, non-binding and imposes no requirement. It is intended for software manufacturers that develop software products and services including on-premises software, cloud services, software as a service, and software running on OT products or embedded systems. The list is focused and does not include every possible inadvisable practice; absence from the list does not mean the authoring organizations endorse a practice.
- **Product Properties 1 through 8:** memory-unsafe new product lines or existing products without a published memory safety roadmap; SQL injection through raw query strings; OS command injection through raw command strings; default passwords; release of a component containing a Known Exploited Vulnerability at release or failure to patch a subsequent exploitable KEV within 30 days of component patch availability; release of open source components with critical vulnerabilities or failure to patch or mitigate subsequent exploitable vulnerabilities; known insecure or deprecated cryptographic algorithms or missing encryption in transit or at rest; hardcoded credentials or secrets in source code.
- **Security Features 9 and 10:** IT products that do not support MFA including phishing-resistant MFA in the baseline, or that do not enable MFA by default for administrator accounts; insufficient logging to gather evidence of intrusion types. The MFA-by-default bad practice does not apply to products with an announced end-of-support date before January 1, 2028; OT products where MFA may introduce safety risks should use alternative authentication measures and publish a threat model. Cloud and SaaS products should retain logs for at least six months at no additional charge.
- **Organizational Processes and Policies 11 through 13:** failure to issue CVEs in a timely manner with a CWE field for at least all critical or high-impact vulnerabilities; absence of a published vulnerability disclosure policy covering the product; for on-premises products, failure to clearly communicate the support period at the time of sale and provide security updates through the support period.
- **Record model and guards:** replaced the generic controls with a 13-row catalog constrained by category, products with lifecycle and end-of-support date, time-bound exceptions with scope, threat scenario, customer impact, compensating controls, exit plan, approver and expiry, one unrevoked exception per product, practice and component, scan runs with immutable completed states, scan findings with dispositions, append-only practice reviews and append-only scan evidence carrying a SHA-256 digest and referencing exactly one finding or exception.
- **Code and evidence:** replaced the narrative controls with TypeScript helpers for catalog seeding, products, exceptions, reviews, scans, findings, disposition changes and evidence plus six Verification SQL queries.

## Symptom / Use-case

A team adopts CISA's secure-by-design principles while continuing risky product defaults and known bad practices through verbal exceptions, spreadsheet trackers or stale tickets. Nobody can prove which bad practice affects which product or component, whether an exception is active and unexpired, whether a scan finding disposition is backed by a matching exception, or whether compensating controls were ever reviewed. The organization needs an exception register that:

- Holds the 13 Product Security Bad Practices in a catalog with the correct category and practice number.
- Registers products with delivery model, lifecycle status and announced end-of-support date.
- Records time-bound exceptions per product, practice and component with threat scenario, customer impact, compensating controls, exit plan, approver, approval time and expiry.
- Allows only one unrevoked exception for the same product, practice and component.
- Tracks scan runs and findings, with dispositions for open, accepted exception, remediated and false positive.
- Accepts a finding under an exception only when the exception matches the scan's product, practice and component and is approved and unexpired at the disposition time.
- Keeps practice reviews and scan evidence append-only; evidence records a SHA-256 digest and references exactly one finding or exception.
- Provides Verification SQL for catalog completeness, exception states and expiry, findings by practice and disposition, accepted findings with stale exceptions, review coverage and scan evidence coverage.

## Context

CISA and the FBI published Product Security Bad Practices Version 2 in January 2025. The document's change record shows Version 1.0 in October 2024 and Version 2.0 in January 2025, incorporating public comments and adding three bad practices on insecure or outdated cryptographic functions, hardcoded credentials, and product support periods. The document is marked TLP:CLEAR and states that the guidance is non-binding and imposes no requirement to avoid the bad practices. It is designed for software manufacturers who develop software products and services including on-premises software, cloud services and software as a service, and it also applies to software products that run on operational technology products or embedded systems. The bad practices are divided into three categories: product properties describing observable security-related qualities of a product, security features describing security functionality a product supports, and organizational processes and policies describing actions manufacturers take to ensure transparency in their security approach.

The 13 bad practices and the publication's recommended actions are:

1. **Memory-unsafe languages and missing roadmaps (Product Properties 1).** Developing new product lines for critical infrastructure or national critical functions in memory-unsafe languages such as C or C++ where readily available memory-safe alternatives could be used, or having existing products without a published memory safety roadmap, is listed as dangerous. Recommended action: build products to systematically prevent memory safety vulnerabilities, develop new product lines in memory safe languages, and publish a memory safety roadmap by the end of 2025 outlining a prioritized approach to eliminating memory safety vulnerabilities in priority code components. The roadmap publication expectation does not apply to products with an announced end-of-support date prior to January 1, 2030. CWE-119.
2. **SQL injection (Product Properties 2).** Including user-provided input directly in the raw contents of a SQL database query string is listed as dangerous. Recommended action: systematically prevent SQL injection, such as by consistently enforcing parametrized queries, prepared statements, or an object-relational mapping library that automatically generates parametrized queries. CWE-89.
3. **OS command injection (Product Properties 3).** Including user-provided input directly in the raw contents of an operating system command string is listed as dangerous. Recommended action: keep command inputs clearly delineated from command contents, use built-in library functions instead of running a command when available, and use restrictive allowlists for sanitizing input. The guidance notes this is not intended to cover software that intentionally lets users execute commands, such as a terminal program exposing a shell. CWE-78.
4. **Default passwords (Product Properties 4).** Releasing a product with default passwords, defined as universally-shared passwords present by default across a product with no requirement to change them on initialization, is listed as dangerous. Recommended action: use random instance-unique initial passwords, require the installer to create a strong password at the start of installation, provide time-limited setup passwords that disable themselves after setup and require a secure password or more secure authentication such as phishing-resistant MFA, require physical access for initial setup with instance-unique credentials, or run transition campaigns for existing deployments. CWE-1392 and CWE-1393.
5. **Known Exploited Vulnerabilities (Product Properties 5).** Releasing a product that includes a component containing an exploitable vulnerability in CISA's Known Exploited Vulnerabilities Catalog is listed as dangerous, as is failing to patch a new KEV affecting the product in a timely manner. Recommended action: patch all known exploited vulnerabilities in components before release; when a new KEV is published, issue a patch at no cost to users no later than 30 days from the date a patch for the component containing the KEV is made available, and clearly warn users of the risk of not installing it. For KEVs published within 30 days before a planned release, issue a patch within 30 days from the date the component patch becomes available. If the manufacturer deems the KEV not exploitable in the product, it should publicly publish written documentation acknowledging the KEV and explaining why it is not exploitable, ideally in a machine-processable format through Vulnerability Exploitability eXchange. Binding Operational Directive 22-01 is cited.
6. **Critical vulnerabilities in open source components (Product Properties 6).** Releasing a product that includes open source components with critical vulnerabilities, defined as CVSS 9.0 or greater, is listed as dangerous, as is failing to issue a patch or mitigation at no cost in a timely manner when exploitable vulnerabilities are subsequently disclosed. Recommended actions include maintaining a machine-readable software bill of materials describing first- and third-party dependencies, establishing a process for evaluating and selecting open source software, scanning components and dependencies when selected and updated, selecting well-maintained projects and contributing where appropriate, downloading artifacts from package repositories adhering to security best practices, monitoring for CVEs and end-of-life notices, caching dependencies in build systems, planning for major version update costs, and publicly documenting why a vulnerability is not exploitable when that is the claim.
7. **Insecure or missing cryptography (Product Properties 7).** Information technology products that use known insecure or deprecated cryptographic algorithms or lack encryption for transit or storage of sensitive information are listed as dangerous. Recommended action: use modern cryptographic algorithms for sensitive data in transit and at rest; avoid known insecure or deprecated algorithms such as TLS 1.0 and 1.1, MD5, SHA-1 and DES; begin supporting standardized post-quantum cryptographic algorithms consistent with NIST guidance; and use modern TLS on websites.
8. **Hardcoded credentials (Product Properties 8).** Presence of hardcoded credentials or secrets in source code is listed as dangerous. Recommended action: keep secrets out of source code, such as by using a secret manager that CI/CD pipelines and applications can use to retrieve secrets, and integrate secrets or credential scanning into development processes.
9. **Missing or non-default MFA (Security Features 9).** For IT products used in service of critical infrastructure or national critical functions, not supporting MFA including phishing-resistant MFA in the baseline version is listed as dangerous, as is not enabling MFA by default for administrator accounts. The MFA-by-default expectation does not apply to products with an announced end-of-support date prior to January 1, 2028. For OT products where MFA use may introduce safety risks, manufacturers should employ authentication measures that mitigate credential abuse and publish a threat model; where MFA use is safe, such as vendor or maintenance accounts, remotely accessible user and engineering workstations, and remotely accessible HMIs, the product should support MFA. Other phishing-resistant forms of authentication such as passkeys meet the definition. Recommended action: support MFA including phishing-resistant MFA natively or through a standards-based external identity provider in the baseline version, require MFA for administrators, and allow administrators to require MFA for users.
10. **Insufficient logging (Security Features 10).** Products that do not provide current and historical artifacts and capabilities in the baseline version sufficient to gather evidence of intrusion types commonly affecting the product or product class are listed as dangerous. At minimum this includes configuration changes or reading configuration settings; identity such as sign-in and token creation and network flows, if applicable; and data access or creation of business-relevant data. Recommended action: make logs available in an industry-standard machine-readable format in the baseline version, and for cloud service providers and SaaS products retain logs for at least 6 months at no additional charge and make them available to customers.
11. **Missing timely CVEs and CWE fields (Organizational Processes and Policies 11).** Not issuing CVEs in a timely manner for at least all critical or high-impact vulnerabilities, whether discovered internally or by a third party, is listed as dangerous, as is not including the CWE field in every CVE record. Critical vulnerabilities are defined as CVSS 9.0 or greater and high-impact vulnerabilities as CVSS 7.0 or higher. Recommended action: publish complete CVEs including the appropriate CWE field in a timely manner for all critical or high-impact vulnerabilities.
12. **Missing vulnerability disclosure policy (Organizational Processes and Policies 12).** Not having a published vulnerability disclosure policy that includes the product in scope is listed as dangerous. Recommended actions: publish a policy that authorizes testing by members of the public, commits to not recommending or pursuing legal action against anyone engaging in good-faith efforts to follow the policy, provides a clear channel to report vulnerabilities, and allows public disclosure in line with coordinated vulnerability disclosure best practices and international standards; remediate all valid reported vulnerabilities in a timely and risk-prioritized manner.
13. **Unclear on-premises support period (Organizational Processes and Policies 13).** For on-premises products, not clearly communicating the period of support is listed as dangerous. Recommended action: clearly communicate the support period at the time of sale and provide security updates through the entire support period.

For local governance, the guidance is voluntary and non-binding, so the exception register is a local risk-management control rather than a CISA requirement. A contract, regulation or procurement term may separately make a practice binding, and the register should record that basis. The schema in this card stores the 13-practice catalog constrained so only product properties can use practice numbers 1 through 8, security features 9 through 10, and organizational process practices 11 through 13. Products record delivery model, lifecycle status and optional end-of-support date. Exceptions require scope, threat scenario, customer impact, compensating controls, exit plan, approver, approval time and expiry, and only one unrevoked exception is allowed per product, practice and component. Scan runs record scanner, start, completion and terminal status; findings record disposition and can be accepted under an exception only when the exception matches the scan's product, practice and component and is approved and unexpired at disposition time. Practice reviews and scan evidence are append-only, and evidence records a SHA-256 digest and exactly one of a finding or exception. CISA does not review, approve or verify this register, and an entry is not permission to normalize a bad practice.

## 1. Schema — Bad-Practice Catalog, Products, Exceptions, Reviews, Scans, Findings and Evidence

```sql
-- migrations/0023_cisa_bad_practice_exception_register.sql
CREATE TABLE IF NOT EXISTS bad_practice_catalog (
  practice_id      INTEGER PRIMARY KEY CHECK (practice_id BETWEEN 1 AND 13),
  category         TEXT NOT NULL CHECK (
    category IN ('PRODUCT_PROPERTIES','SECURITY_FEATURES','ORGANIZATIONAL_PROCESSES')
  ),
  title            TEXT NOT NULL CHECK (length(trim(title)) > 0),
  guidance_version TEXT NOT NULL CHECK (length(trim(guidance_version)) > 0),
  CHECK (
    (category = 'PRODUCT_PROPERTIES' AND practice_id BETWEEN 1 AND 8)
    OR (category = 'SECURITY_FEATURES' AND practice_id BETWEEN 9 AND 10)
    OR (category = 'ORGANIZATIONAL_PROCESSES' AND practice_id BETWEEN 11 AND 13)
  )
);

CREATE TABLE IF NOT EXISTS products (
  id                TEXT PRIMARY KEY,
  product_ref       TEXT NOT NULL UNIQUE CHECK (length(trim(product_ref)) > 0),
  name              TEXT NOT NULL CHECK (length(trim(name)) > 0),
  delivery_model    TEXT NOT NULL CHECK (
    delivery_model IN ('ON_PREM','CLOUD','SAAS','OT','EMBEDDED','OTHER')
  ),
  lifecycle_status  TEXT NOT NULL CHECK (
    lifecycle_status IN ('ACTIVE','END_OF_SUPPORT_ANNOUNCED','END_OF_SUPPORT')
  ),
  end_of_support_on TEXT CHECK (
    end_of_support_on IS NULL
    OR end_of_support_on GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'
  ),
  owner             TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  recorded_at       INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS bad_practice_exceptions (
  id                    TEXT PRIMARY KEY,
  product_id            TEXT NOT NULL REFERENCES products(id),
  practice_id           INTEGER NOT NULL REFERENCES bad_practice_catalog(practice_id),
  component_ref         TEXT NOT NULL CHECK (length(trim(component_ref)) > 0),
  scope                 TEXT NOT NULL CHECK (length(trim(scope)) > 0),
  threat_scenario       TEXT NOT NULL CHECK (length(trim(threat_scenario)) > 0),
  customer_impact       TEXT NOT NULL CHECK (length(trim(customer_impact)) > 0),
  compensating_controls TEXT NOT NULL CHECK (length(trim(compensating_controls)) > 0),
  exit_plan             TEXT NOT NULL CHECK (length(trim(exit_plan)) > 0),
  approved_by           TEXT NOT NULL CHECK (length(trim(approved_by)) > 0),
  approved_at           INTEGER NOT NULL,
  expires_at            INTEGER NOT NULL,
  revoked_at            INTEGER,
  revoked_by            TEXT,
  CHECK (expires_at > approved_at),
  CHECK (
    (revoked_at IS NULL AND revoked_by IS NULL)
    OR (revoked_at IS NOT NULL AND revoked_by IS NOT NULL
        AND length(trim(revoked_by)) > 0 AND revoked_at >= approved_at)
  )
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_bad_practice_exception_active
  ON bad_practice_exceptions(product_id, practice_id, component_ref)
  WHERE revoked_at IS NULL;

CREATE TABLE IF NOT EXISTS practice_reviews (
  id           TEXT PRIMARY KEY,
  exception_id TEXT NOT NULL REFERENCES bad_practice_exceptions(id),
  reviewed_at  INTEGER NOT NULL,
  reviewer     TEXT NOT NULL CHECK (length(trim(reviewer)) > 0),
  outcome      TEXT NOT NULL CHECK (
    outcome IN ('CONTINUE','NARROW','REVOKE','CLOSE')
  ),
  notes        TEXT NOT NULL CHECK (length(trim(notes)) > 0)
);

CREATE TABLE IF NOT EXISTS scan_runs (
  id           TEXT PRIMARY KEY,
  product_id   TEXT NOT NULL REFERENCES products(id),
  scanner      TEXT NOT NULL CHECK (length(trim(scanner)) > 0),
  started_at   INTEGER NOT NULL,
  completed_at INTEGER,
  status       TEXT NOT NULL CHECK (status IN ('RUNNING','COMPLETED','FAILED')),
  CHECK (
    (status = 'RUNNING' AND completed_at IS NULL)
    OR (status IN ('COMPLETED','FAILED') AND completed_at IS NOT NULL
        AND completed_at >= started_at)
  )
);

CREATE TABLE IF NOT EXISTS scan_findings (
  id             TEXT PRIMARY KEY,
  finding_ref    TEXT NOT NULL UNIQUE CHECK (length(trim(finding_ref)) > 0),
  scan_id        TEXT NOT NULL REFERENCES scan_runs(id),
  practice_id    INTEGER NOT NULL REFERENCES bad_practice_catalog(practice_id),
  component_ref  TEXT NOT NULL CHECK (length(trim(component_ref)) > 0),
  summary        TEXT NOT NULL CHECK (length(trim(summary)) > 0),
  detected_at    INTEGER NOT NULL,
  disposition    TEXT NOT NULL CHECK (
    disposition IN ('OPEN','ACCEPTED_EXCEPTION','REMEDIATED','FALSE_POSITIVE')
  ),
  exception_id   TEXT REFERENCES bad_practice_exceptions(id),
  disposition_at INTEGER NOT NULL,
  resolved_at    INTEGER,
  resolved_by    TEXT,
  CHECK (disposition_at >= detected_at),
  CHECK (
    (disposition = 'ACCEPTED_EXCEPTION' AND exception_id IS NOT NULL)
    OR (disposition != 'ACCEPTED_EXCEPTION' AND exception_id IS NULL)
  ),
  CHECK (
    (disposition IN ('OPEN','ACCEPTED_EXCEPTION')
      AND resolved_at IS NULL AND resolved_by IS NULL)
    OR (disposition IN ('REMEDIATED','FALSE_POSITIVE')
      AND resolved_at IS NOT NULL AND resolved_at = disposition_at
      AND resolved_by IS NOT NULL AND length(trim(resolved_by)) > 0)
  )
);

CREATE TABLE IF NOT EXISTS scan_evidence (
  id           TEXT PRIMARY KEY,
  finding_id   TEXT REFERENCES scan_findings(id),
  exception_id TEXT REFERENCES bad_practice_exceptions(id),
  artifact_ref TEXT NOT NULL CHECK (length(trim(artifact_ref)) > 0),
  sha256       TEXT NOT NULL CHECK (
    length(sha256) = 64 AND sha256 NOT GLOB '*[^0-9a-f]*'
  ),
  collected_at INTEGER NOT NULL,
  collected_by TEXT NOT NULL CHECK (length(trim(collected_by)) > 0),
  CHECK (
    (finding_id IS NOT NULL AND exception_id IS NULL)
    OR (finding_id IS NULL AND exception_id IS NOT NULL)
  )
);

CREATE TRIGGER IF NOT EXISTS trg_bad_practice_exception_timing
BEFORE INSERT ON bad_practice_exceptions
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1 FROM products p
      WHERE p.id = NEW.product_id AND p.recorded_at <= NEW.approved_at
    )
    THEN RAISE(ABORT, 'exception must reference a product and not precede its record')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_bad_practice_exception_no_delete
BEFORE DELETE ON bad_practice_exceptions
BEGIN
  SELECT RAISE(ABORT, 'bad practice exceptions are retained');
END;

CREATE TRIGGER IF NOT EXISTS trg_practice_review_insert_guard
BEFORE INSERT ON practice_reviews
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1 FROM bad_practice_exceptions e
      WHERE e.id = NEW.exception_id AND e.approved_at <= NEW.reviewed_at
    )
    THEN RAISE(ABORT, 'review must reference an exception and not precede its approval')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_practice_review_no_update
BEFORE UPDATE ON practice_reviews
BEGIN
  SELECT RAISE(ABORT, 'practice_reviews is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_practice_review_no_delete
BEFORE DELETE ON practice_reviews
BEGIN
  SELECT RAISE(ABORT, 'practice_reviews is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_scan_run_insert_guard
BEFORE INSERT ON scan_runs
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1 FROM products p
      WHERE p.id = NEW.product_id AND p.recorded_at <= NEW.started_at
    )
    THEN RAISE(ABORT, 'scan must reference a product and not precede its record')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_scan_run_update_guard
BEFORE UPDATE ON scan_runs
BEGIN
  SELECT CASE
    WHEN OLD.status IN ('COMPLETED','FAILED')
      THEN RAISE(ABORT, 'finished scan run is immutable')
    WHEN NEW.id != OLD.id OR NEW.product_id != OLD.product_id
      OR NEW.scanner != OLD.scanner OR NEW.started_at != OLD.started_at
      THEN RAISE(ABORT, 'scan run identity fields are immutable')
    WHEN NEW.status = 'RUNNING'
      THEN RAISE(ABORT, 'finished scan run requires terminal status')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_scan_run_no_delete
BEFORE DELETE ON scan_runs
BEGIN
  SELECT RAISE(ABORT, 'scan runs are retained');
END;

CREATE TRIGGER IF NOT EXISTS trg_scan_finding_insert_guard
BEFORE INSERT ON scan_findings
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1
      FROM scan_runs sr
      JOIN products p ON p.id = sr.product_id
      WHERE sr.id = NEW.scan_id
        AND sr.started_at <= NEW.detected_at
        AND p.recorded_at <= NEW.detected_at
    )
    THEN RAISE(ABORT, 'finding must reference a scan and not precede scan start')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_scan_finding_accept_insert_guard
BEFORE INSERT ON scan_findings
WHEN NEW.disposition = 'ACCEPTED_EXCEPTION'
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1
      FROM bad_practice_exceptions e
      JOIN scan_runs sr ON sr.id = NEW.scan_id
      WHERE e.id = NEW.exception_id
        AND e.product_id = sr.product_id
        AND e.practice_id = NEW.practice_id
        AND e.component_ref = NEW.component_ref
        AND e.approved_at <= NEW.disposition_at
        AND e.expires_at > NEW.disposition_at
        AND e.revoked_at IS NULL
    )
    THEN RAISE(ABORT, 'ACCEPTED_EXCEPTION requires an active matching exception at disposition time')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_scan_finding_update_guard
BEFORE UPDATE ON scan_findings
BEGIN
  SELECT CASE
    WHEN OLD.disposition IN ('REMEDIATED','FALSE_POSITIVE')
      THEN RAISE(ABORT, 'resolved scan finding is immutable')
    WHEN NEW.id != OLD.id OR NEW.finding_ref != OLD.finding_ref
      OR NEW.scan_id != OLD.scan_id OR NEW.practice_id != OLD.practice_id
      OR NEW.component_ref != OLD.component_ref OR NEW.summary != OLD.summary
      OR NEW.detected_at != OLD.detected_at
      THEN RAISE(ABORT, 'scan finding identity fields are immutable')
    WHEN NEW.disposition = 'ACCEPTED_EXCEPTION' AND NOT EXISTS (
      SELECT 1
      FROM bad_practice_exceptions e
      JOIN scan_runs sr ON sr.id = NEW.scan_id
      WHERE e.id = NEW.exception_id
        AND e.product_id = sr.product_id
        AND e.practice_id = NEW.practice_id
        AND e.component_ref = NEW.component_ref
        AND e.approved_at <= NEW.disposition_at
        AND e.expires_at > NEW.disposition_at
        AND e.revoked_at IS NULL
    )
    THEN RAISE(ABORT, 'ACCEPTED_EXCEPTION requires an active matching exception at disposition time')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_scan_finding_no_delete
BEFORE DELETE ON scan_findings
BEGIN
  SELECT RAISE(ABORT, 'scan findings are retained');
END;

CREATE TRIGGER IF NOT EXISTS trg_scan_evidence_insert_guard
BEFORE INSERT ON scan_evidence
BEGIN
  SELECT CASE
    WHEN NEW.finding_id IS NOT NULL AND NOT EXISTS (
      SELECT 1 FROM scan_findings f
      WHERE f.id = NEW.finding_id AND f.detected_at <= NEW.collected_at
    )
    THEN RAISE(ABORT, 'evidence must reference a finding and not precede detection')
    WHEN NEW.exception_id IS NOT NULL AND NOT EXISTS (
      SELECT 1 FROM bad_practice_exceptions e
      WHERE e.id = NEW.exception_id AND e.approved_at <= NEW.collected_at
    )
    THEN RAISE(ABORT, 'evidence must reference an exception and not precede approval')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_scan_evidence_no_update
BEFORE UPDATE ON scan_evidence
BEGIN
  SELECT RAISE(ABORT, 'scan_evidence is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_scan_evidence_no_delete
BEFORE DELETE ON scan_evidence
BEGIN
  SELECT RAISE(ABORT, 'scan_evidence is append-only');
END;

CREATE INDEX IF NOT EXISTS idx_bad_practice_reviews_exception
  ON practice_reviews(exception_id, reviewed_at);
CREATE INDEX IF NOT EXISTS idx_scan_runs_product
  ON scan_runs(product_id, started_at);
CREATE INDEX IF NOT EXISTS idx_scan_findings_scan
  ON scan_findings(scan_id, disposition);
CREATE INDEX IF NOT EXISTS idx_scan_findings_practice
  ON scan_findings(practice_id, disposition);
CREATE INDEX IF NOT EXISTS idx_scan_evidence_finding
  ON scan_evidence(finding_id, collected_at);
CREATE INDEX IF NOT EXISTS idx_scan_evidence_exception
  ON scan_evidence(exception_id, collected_at);
```

The catalog enforces the 13 practice numbers and category ranges. Products carry a delivery model, lifecycle status and optional end-of-support date; exceptions require all governance fields and an expiry later than approval, and the partial unique index permits one unrevoked exception per product, practice and component. Exceptions cannot precede the product record and are never deleted. Practice reviews and scan evidence are append-only; reviews cannot precede exception approval, evidence must reference exactly one finding or exception and cannot precede the referenced record's detection or approval, and evidence records a 64-character lowercase hexadecimal SHA-256 digest. Scans cannot precede the product record, finished scans cannot change, and scan runs are retained. Findings cannot precede scan start, their identity fields are immutable, resolved findings are immutable, and an `ACCEPTED_EXCEPTION` finding requires an active exception matching the scan's product, practice and component that is approved at or before and expiring after the disposition timestamp. Resolved findings require a resolver and a resolution timestamp equal to the disposition timestamp.

## 2. TypeScript — Catalog, Product, Exception, Review, Scan, Finding, Disposition and Evidence Helpers

```typescript
export {};

type BadPracticeCategory =
  | 'PRODUCT_PROPERTIES'
  | 'SECURITY_FEATURES'
  | 'ORGANIZATIONAL_PROCESSES';
type DeliveryModel = 'ON_PREM' | 'CLOUD' | 'SAAS' | 'OT' | 'EMBEDDED' | 'OTHER';
type LifecycleStatus = 'ACTIVE' | 'END_OF_SUPPORT_ANNOUNCED' | 'END_OF_SUPPORT';
type ReviewOutcome = 'CONTINUE' | 'NARROW' | 'REVOKE' | 'CLOSE';
type FindingDisposition = 'OPEN' | 'ACCEPTED_EXCEPTION' | 'REMEDIATED' | 'FALSE_POSITIVE';

interface BadPracticeDefinition {
  practiceId: number;
  category: BadPracticeCategory;
  title: string;
  guidanceVersion: string;
}

const BAD_PRACTICES: ReadonlyArray<BadPracticeDefinition> = [
  {
    practiceId: 1,
    category: 'PRODUCT_PROPERTIES',
    title: 'New memory-unsafe product lines or no published memory safety roadmap',
    guidanceVersion: '2.0',
  },
  {
    practiceId: 2,
    category: 'PRODUCT_PROPERTIES',
    title: 'User input included directly in raw SQL query strings',
    guidanceVersion: '2.0',
  },
  {
    practiceId: 3,
    category: 'PRODUCT_PROPERTIES',
    title: 'User input included directly in raw operating system command strings',
    guidanceVersion: '2.0',
  },
  {
    practiceId: 4,
    category: 'PRODUCT_PROPERTIES',
    title: 'Product shipped with default passwords',
    guidanceVersion: '2.0',
  },
  {
    practiceId: 5,
    category: 'PRODUCT_PROPERTIES',
    title: 'Release includes a Known Exploited Vulnerability or misses KEV patch timeline',
    guidanceVersion: '2.0',
  },
  {
    practiceId: 6,
    category: 'PRODUCT_PROPERTIES',
    title: 'Release includes open source components with critical vulnerabilities',
    guidanceVersion: '2.0',
  },
  {
    practiceId: 7,
    category: 'PRODUCT_PROPERTIES',
    title: 'Known insecure or deprecated cryptography or missing encryption',
    guidanceVersion: '2.0',
  },
  {
    practiceId: 8,
    category: 'PRODUCT_PROPERTIES',
    title: 'Hardcoded credentials or secrets in source code',
    guidanceVersion: '2.0',
  },
  {
    practiceId: 9,
    category: 'SECURITY_FEATURES',
    title: 'Missing MFA including phishing-resistant MFA or MFA not default for admins',
    guidanceVersion: '2.0',
  },
  {
    practiceId: 10,
    category: 'SECURITY_FEATURES',
    title: 'Insufficient logging to gather evidence of intrusions',
    guidanceVersion: '2.0',
  },
  {
    practiceId: 11,
    category: 'ORGANIZATIONAL_PROCESSES',
    title: 'No timely CVE with CWE for critical or high-impact vulnerabilities',
    guidanceVersion: '2.0',
  },
  {
    practiceId: 12,
    category: 'ORGANIZATIONAL_PROCESSES',
    title: 'No published vulnerability disclosure policy covering the product',
    guidanceVersion: '2.0',
  },
  {
    practiceId: 13,
    category: 'ORGANIZATIONAL_PROCESSES',
    title: 'On-premises product support period not clearly communicated',
    guidanceVersion: '2.0',
  },
];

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

export async function ensureBadPracticeCatalog(env: Env): Promise<void> {
  const statements = BAD_PRACTICES.map((practice) =>
    env.DB.prepare(
      `INSERT OR IGNORE INTO bad_practice_catalog
         (practice_id, category, title, guidance_version)
       VALUES (?, ?, ?, ?)`,
    ).bind(
      practice.practiceId,
      practice.category,
      practice.title,
      practice.guidanceVersion,
    ),
  );
  await env.DB.batch(statements);
}

export async function registerProduct(
  env: Env,
  input: {
    productRef: string;
    name: string;
    deliveryModel: DeliveryModel;
    lifecycleStatus: LifecycleStatus;
    endOfSupportOn?: string | null;
    owner: string;
    recordedAt?: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO products
       (id, product_ref, name, delivery_model, lifecycle_status,
        end_of_support_on, owner, recorded_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    requireText(input.productRef, 'productRef'),
    requireText(input.name, 'name'),
    input.deliveryModel,
    input.lifecycleStatus,
    input.endOfSupportOn ? requireText(input.endOfSupportOn, 'endOfSupportOn') : null,
    requireText(input.owner, 'owner'),
    input.recordedAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function createBadPracticeException(
  env: Env,
  input: {
    productId: string;
    practiceId: number;
    componentRef: string;
    scope: string;
    threatScenario: string;
    customerImpact: string;
    compensatingControls: string;
    exitPlan: string;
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
    `INSERT INTO bad_practice_exceptions
       (id, product_id, practice_id, component_ref, scope, threat_scenario,
        customer_impact, compensating_controls, exit_plan, approved_by,
        approved_at, expires_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    requireText(input.productId, 'productId'),
    input.practiceId,
    requireText(input.componentRef, 'componentRef'),
    requireText(input.scope, 'scope'),
    requireText(input.threatScenario, 'threatScenario'),
    requireText(input.customerImpact, 'customerImpact'),
    requireText(input.compensatingControls, 'compensatingControls'),
    requireText(input.exitPlan, 'exitPlan'),
    requireText(input.approvedBy, 'approvedBy'),
    approvedAt,
    input.expiresAt,
  ).run();
  return id;
}

export async function revokeBadPracticeException(
  env: Env,
  input: { exceptionId: string; revokedBy: string; revokedAt?: number },
): Promise<void> {
  const result = await env.DB.prepare(
    `UPDATE bad_practice_exceptions
        SET revoked_at = ?, revoked_by = ?
      WHERE id = ? AND revoked_at IS NULL`,
  ).bind(
    input.revokedAt ?? epochSeconds(),
    requireText(input.revokedBy, 'revokedBy'),
    requireText(input.exceptionId, 'exceptionId'),
  ).run();
  if (result.meta.changes === 0) {
    throw new Error('active bad practice exception not found');
  }
}

export async function recordPracticeReview(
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
    `INSERT INTO practice_reviews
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

export async function startScanRun(
  env: Env,
  input: { productId: string; scanner: string; startedAt?: number },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO scan_runs
       (id, product_id, scanner, started_at, status)
     VALUES (?, ?, ?, ?, 'RUNNING')`,
  ).bind(
    id,
    requireText(input.productId, 'productId'),
    requireText(input.scanner, 'scanner'),
    input.startedAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function finishScanRun(
  env: Env,
  input: {
    scanId: string;
    status: 'COMPLETED' | 'FAILED';
    completedAt?: number;
  },
): Promise<void> {
  const result = await env.DB.prepare(
    `UPDATE scan_runs
        SET status = ?, completed_at = ?
      WHERE id = ? AND status = 'RUNNING'`,
  ).bind(
    input.status,
    input.completedAt ?? epochSeconds(),
    requireText(input.scanId, 'scanId'),
  ).run();
  if (result.meta.changes === 0) {
    throw new Error('running scan not found');
  }
}

export async function recordScanFinding(
  env: Env,
  input: {
    findingRef: string;
    scanId: string;
    practiceId: number;
    componentRef: string;
    summary: string;
    detectedAt?: number;
    disposition?: 'OPEN' | 'ACCEPTED_EXCEPTION';
    exceptionId?: string | null;
    dispositionAt?: number;
  },
): Promise<string> {
  const detectedAt = input.detectedAt ?? epochSeconds();
  const disposition = input.disposition ?? 'OPEN';
  const dispositionAt = input.dispositionAt ?? detectedAt;
  if (dispositionAt < detectedAt) {
    throw new Error('dispositionAt must not precede detectedAt');
  }
  if (disposition === 'ACCEPTED_EXCEPTION') {
    if (!input.exceptionId) {
      throw new Error('exceptionId is required for ACCEPTED_EXCEPTION');
    }
  } else if (input.exceptionId) {
    throw new Error('exceptionId is only allowed for ACCEPTED_EXCEPTION');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO scan_findings
       (id, finding_ref, scan_id, practice_id, component_ref, summary,
        detected_at, disposition, exception_id, disposition_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    requireText(input.findingRef, 'findingRef'),
    requireText(input.scanId, 'scanId'),
    input.practiceId,
    requireText(input.componentRef, 'componentRef'),
    requireText(input.summary, 'summary'),
    detectedAt,
    disposition,
    input.exceptionId ? requireText(input.exceptionId, 'exceptionId') : null,
    dispositionAt,
  ).run();
  return id;
}

export async function acceptFindingWithException(
  env: Env,
  input: { findingId: string; exceptionId: string; dispositionAt?: number },
): Promise<void> {
  const result = await env.DB.prepare(
    `UPDATE scan_findings
        SET disposition = 'ACCEPTED_EXCEPTION',
            exception_id = ?,
            disposition_at = ?,
            resolved_at = NULL,
            resolved_by = NULL
      WHERE id = ? AND disposition IN ('OPEN','ACCEPTED_EXCEPTION')`,
  ).bind(
    requireText(input.exceptionId, 'exceptionId'),
    input.dispositionAt ?? epochSeconds(),
    requireText(input.findingId, 'findingId'),
  ).run();
  if (result.meta.changes === 0) {
    throw new Error('open scan finding not found');
  }
}

export async function resolveScanFinding(
  env: Env,
  input: {
    findingId: string;
    disposition: 'REMEDIATED' | 'FALSE_POSITIVE';
    resolvedBy: string;
    resolvedAt?: number;
  },
): Promise<void> {
  const resolvedAt = input.resolvedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE scan_findings
        SET disposition = ?,
            exception_id = NULL,
            disposition_at = ?,
            resolved_at = ?,
            resolved_by = ?
      WHERE id = ? AND disposition IN ('OPEN','ACCEPTED_EXCEPTION')`,
  ).bind(
    input.disposition,
    resolvedAt,
    resolvedAt,
    requireText(input.resolvedBy, 'resolvedBy'),
    requireText(input.findingId, 'findingId'),
  ).run();
  if (result.meta.changes === 0) {
    throw new Error('open or accepted scan finding not found');
  }
}

export async function recordScanEvidence(
  env: Env,
  input: {
    findingId?: string | null;
    exceptionId?: string | null;
    artifactRef: string;
    sha256: string;
    collectedAt?: number;
    collectedBy: string;
  },
): Promise<string> {
  const findingId = input.findingId ? requireText(input.findingId, 'findingId') : null;
  const exceptionId = input.exceptionId ? requireText(input.exceptionId, 'exceptionId') : null;
  if ((findingId === null) === (exceptionId === null)) {
    throw new Error('evidence must reference exactly one of findingId or exceptionId');
  }
  const digest = input.sha256.trim().toLowerCase();
  if (!/^[0-9a-f]{64}$/.test(digest)) {
    throw new Error('sha256 must be 64 hexadecimal characters');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO scan_evidence
       (id, finding_id, exception_id, artifact_ref, sha256, collected_at, collected_by)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    findingId,
    exceptionId,
    requireText(input.artifactRef, 'artifactRef'),
    digest,
    input.collectedAt ?? epochSeconds(),
    requireText(input.collectedBy, 'collectedBy'),
  ).run();
  return id;
}
```

The helpers keep the catalog aligned with Version 2 by inserting the 13 definitions idempotently. Product helpers store lifecycle and end-of-support metadata. Exception helpers validate expiry ordering and revoke only unrevoked exceptions; the partial unique index remains authoritative for one active exception per product, practice and component. Review and scan helpers use database triggers for timing and terminal-state checks; finished scans cannot be updated again. Finding helpers validate disposition and exception pairing, keep identity fields unchanged on updates, and delegate the matching-exception check to the triggers so an accepted finding can only cite an active exception covering the scan's product, practice and component at the disposition timestamp. Resolution moves an open or accepted finding to `REMEDIATED` or `FALSE_POSITIVE` with a resolver and resolution timestamp, after which the trigger blocks further updates. Evidence helpers require exactly one finding or exception reference and validate the SHA-256 digest.

## 3. Verification

```sql
SELECT
  category,
  COUNT(*) AS practices,
  MIN(practice_id) AS first_practice,
  MAX(practice_id) AS last_practice
FROM bad_practice_catalog
GROUP BY category
ORDER BY first_practice;
```

```sql
SELECT
  e.id,
  p.product_ref,
  c.practice_id,
  c.category,
  e.component_ref,
  e.approved_by,
  e.expires_at,
  CASE
    WHEN e.revoked_at IS NOT NULL THEN 'REVOKED'
    WHEN e.expires_at <= CAST(strftime('%s','now') AS INTEGER) THEN 'EXPIRED'
    ELSE 'ACTIVE'
  END AS state,
  CAST((e.expires_at - CAST(strftime('%s','now') AS INTEGER)) / 86400 AS INTEGER) AS days_remaining
FROM bad_practice_exceptions e
JOIN products p ON p.id = e.product_id
JOIN bad_practice_catalog c ON c.practice_id = e.practice_id
ORDER BY e.expires_at;
```

```sql
SELECT
  c.category,
  c.practice_id,
  f.disposition,
  COUNT(*) AS findings,
  SUM(CASE WHEN f.exception_id IS NOT NULL THEN 1 ELSE 0 END) AS linked_exceptions
FROM scan_findings f
JOIN bad_practice_catalog c ON c.practice_id = f.practice_id
GROUP BY c.category, c.practice_id, f.disposition
ORDER BY c.practice_id, f.disposition;
```

```sql
SELECT
  f.id AS finding_id,
  f.finding_ref,
  p.product_ref,
  f.practice_id,
  f.component_ref,
  e.id AS exception_id,
  e.expires_at,
  e.revoked_at
FROM scan_findings f
JOIN scan_runs sr ON sr.id = f.scan_id
JOIN products p ON p.id = sr.product_id
JOIN bad_practice_exceptions e ON e.id = f.exception_id
WHERE f.disposition = 'ACCEPTED_EXCEPTION'
  AND (e.revoked_at IS NOT NULL OR e.expires_at <= CAST(strftime('%s','now') AS INTEGER))
ORDER BY p.product_ref, f.finding_ref;
```

```sql
SELECT
  e.id AS exception_id,
  p.product_ref,
  e.practice_id,
  e.component_ref,
  e.expires_at,
  COUNT(r.id) AS reviews,
  MAX(r.reviewed_at) AS last_reviewed_at
FROM bad_practice_exceptions e
JOIN products p ON p.id = e.product_id
LEFT JOIN practice_reviews r ON r.exception_id = e.id
WHERE e.revoked_at IS NULL
GROUP BY e.id
ORDER BY e.expires_at;
```

```sql
SELECT
  sr.id AS scan_id,
  p.product_ref,
  sr.status,
  sr.started_at,
  sr.completed_at,
  COUNT(DISTINCT f.id) AS findings,
  COUNT(DISTINCT ev.id) AS evidence_items
FROM scan_runs sr
JOIN products p ON p.id = sr.product_id
LEFT JOIN scan_findings f ON f.scan_id = sr.id
LEFT JOIN scan_evidence ev ON ev.finding_id = f.id
GROUP BY sr.id
ORDER BY p.product_ref, sr.started_at DESC;
```

## Anti-patterns

- Treating the exception register as permission to normalize a bad practice or as a substitute for eliminating the practice at its source or class.
- Accepting a generic "business need" as a threat scenario; exceptions should state affected scope, threat scenario, customer impact, compensating controls and an exit plan.
- Recording an exception against the wrong product, practice or component, or letting a scan finding claim `ACCEPTED_EXCEPTION` while the exception is expired, revoked, mismatched or not yet approved at disposition time.
- Describing the voluntary Product Security Bad Practices guidance as binding federal law or a CISA certification, or conversely ignoring a contract or rule that separately makes a practice binding.
- Reproducing credentials, secrets, exploit details or sensitive architecture in the register or evidence artifacts; evidence should reference artifacts and digests instead.
- Reporting only a falling exception count without denominators, affected products, exception age and closure rate.
- Leaving an expired or revoked exception unreviewed while its accepted findings remain open in the register.

## Gotchas

- The guidance is Version 2 (January 2025) and contains 13 practices; Version 1.0 was October 2024. Record the guidance version in the catalog and reassess entries when CISA updates the guidance or a referenced vulnerability becomes known exploited.
- Product Properties 1 through 8, Security Features 9 and 10, and Organizational Processes and Policies 11 through 13 map to fixed practice-number ranges enforced by the catalog constraint; do not renumber practices locally.
- The memory-safety roadmap expectation does not apply to products with an announced end-of-support date before January 1, 2030; the MFA-by-default expectation does not apply to products with an announced end-of-support date before January 1, 2028; OT products where MFA creates safety risk have a documented alternative authentication path. Store end-of-support dates accurately instead of using exceptions to represent guidance scope exclusions.
- KEV remediation expectations use no more than 30 days from the date a component patch is made available, not 30 days from KEV publication; where the vulnerability is not exploitable in the product, the guidance calls for public written documentation, ideally in machine-processable form through VEX.
- The logging expectation covers configuration changes or reading settings, identity such as sign-in and token creation, network flows where applicable, and data access or creation of business-relevant data; cloud and SaaS retention is at least six months at no additional charge.
- The `ACCEPTED_EXCEPTION` guard checks exception validity at the finding's disposition timestamp, not at query time; expired exceptions still appear in the stale-accepted-finding Verification query and should be reviewed, revoked or remediated.
- Evidence digests must be 64 lowercase hexadecimal characters; uppercase input is normalized by the helper, but direct inserts must satisfy the table check constraint.
- The partial unique index applies only to unrevoked exceptions; revoke an exception before issuing a replacement for the same product, practice and component, or the insert fails.
- CISA does not approve or verify the register; keep approvals internal and preserve the reasoning, dates and evidence trail.

## Related

- [CISA secure by default product governance](cisa-secure-by-default-governance.md)
- [CISA memory safe languages roadmap](cisa-memory-safe-languages-roadmap.md)
- [CISA federal government vulnerability response playbook](cisa-federal-vulnerability-response-playbook.md)
- [CISA federal government incident response playbook](cisa-federal-incident-response-playbook.md)
- [CISA cross-sector cybersecurity performance goals](cisa-cross-sector-cybersecurity-performance-goals.md)
- [CIS Controls v8.1 overview](cis-controls-v8-1-overview.md)
- [Vendor security assessment](vendor-security-assessment.md)

## Sources

- CISA Product Security Bad Practices: https://www.cisa.gov/resources-tools/resources/product-security-bad-practices
- CISA and FBI Product Security Bad Practices PDF: https://www.cisa.gov/sites/default/files/2025-01/joint-guidance-product-security-bad-practices-508c_0.pdf
- CISA and FBI updated Product Security Bad Practices announcement: https://www.cisa.gov/news-events/alerts/2025/01/17/cisa-and-fbi-release-updated-guidance-product-security-bad-practices
- CISA Secure by Design: https://www.cisa.gov/securebydesign
- CISA Secure-by-Design joint guidance: https://www.cisa.gov/resources-tools/resources/secure-by-design
- CISA Known Exploited Vulnerabilities Catalog: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- CISA Binding Operational Directive 22-01: https://www.cisa.gov/news-events/directives/bod-22-01-reducing-significant-risk-known-exploited-vulnerabilities
- NIST Secure Software Development Framework: https://csrc.nist.gov/Projects/ssdf
