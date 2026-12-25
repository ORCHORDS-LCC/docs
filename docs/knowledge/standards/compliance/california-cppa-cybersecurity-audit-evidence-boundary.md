# California CPPA Cybersecurity-Audit Evidence Boundary

**Issue:** Businesses preparing for California privacy cybersecurity-audit requirements need reproducible scope, evidence, and executive attestation rather than a generic annual penetration-test report.

**Date:** 2026-08-18
**Author:** ORCHORDS
**Status:** draft

## Status correction

Corrected on 2026-12-25 against the CCPA cybersecurity-audit regulations (Cal. Code Regs. tit. 11, §§ 7120–7124) as effective 29 October 2026 and the final 2025 CCPA updates package, the California Consumer Privacy Act as effective 1 January 2026, and CalPrivacy's cybersecurity, risk and ADMT pages.

The earlier stub listed four general controls and two gotchas without stating who must obtain an audit, when the first audit report is due, who may serve as auditor, the 18 components and 10 report contents, the annual certification, or the five-year retention rule. Corrected positions:

- **Applicability (§ 7120(b))**: a business whose processing presents significant risk to consumers' security must complete a cybersecurity audit if, in the preceding calendar year, it (1) met the Civil Code § 1798.140(d)(1)(C) threshold (deriving 50% or more of annual revenue from selling or sharing personal information), or (2) met the § 1798.140(d)(1)(A) revenue threshold and either processed the personal information of 250,000 or more consumers or households, or processed sensitive personal information of 50,000 or more consumers.
- **First report timing (§ 7121(a))**: report due 1 April 2028 if 2026 annual gross revenue was more than $100,000,000 as of 1 January 2027 and the audit covers 1 January 2027–1 January 2028; due 1 April 2029 if 2027 revenue was between $50,000,000 and $100,000,000 as of 1 January 2028 and the audit covers 1 January 2028–1 January 2029; due 1 April 2030 if 2028 revenue was below $50,000,000 and the audit covers 1 January 2029–1 January 2030. After 1 April 2030, if on 1 January of a year the business meets § 7120 for the preceding year, the audit covers the next 12 months and the report is due by 1 April of the following year (§ 7121(b)).
- **Auditor and independence (§ 7122)**: use a qualified, objective, independent professional using procedures and standards accepted in the auditing profession, such as those provided or adopted by the AICPA, PCAOB, ISACA or ISO. The auditor may be internal or external, but must exercise objective and impartial judgment, be free from influence, and not develop procedures, prepare the business's documents, recommend changes beyond articulating findings, or implement or maintain the program. An internal auditor's highest-ranking auditor must report directly to an executive who does not have direct responsibility for the cybersecurity program, and that executive controls the auditor's evaluation and compensation.
- **Evidence boundary (§ 7122(b)–(d))**: the business must make all requested information in its possession, custody or control available to the auditor, make good-faith efforts to disclose all relevant facts, and not misrepresent facts. No audit finding may rely primarily on management assertions or attestations; findings must rely primarily on specific evidence such as documents reviewed, sampling and testing performed, and interviews conducted.
- **Report contents (§ 7123(e))**: the audit report must describe the information system; identify the policies, procedures and practices assessed, the criteria used, and the specific evidence examined, explaining why they justify the findings; identify applicable components and describe implementation, enforcement and effectiveness; identify and describe in detail the status of gaps or weaknesses that increase risk; document the remediation plan and timeframe; identify corrections or amendments to prior reports; include titles of up to three qualified individuals responsible for the cybersecurity program; include the auditor's name, affiliation and qualifications; include a signed and dated highest-ranking-auditor statement confirming independent review, objective and impartial judgment, and no primary reliance on management assertions; and include samples or descriptions of consumer breach notices under Civil Code § 1798.82(a) and required California agency notices.
- **Scope components (§ 7123(c))**: the audit must assess the 18 listed components, if applicable: authentication; encryption; account management and access controls; inventory and management of personal information and the information system; secure configuration; vulnerability scans, penetration testing and vulnerability disclosure/reporting; audit-log management; network monitoring and defenses; antivirus and antimalware; segmentation; limitation and control of ports, services and protocols; cybersecurity awareness; cybersecurity education and training; secure development and coding; oversight of service providers, contractors and third parties; retention schedules and disposal; incident response management; and business-continuity and disaster-recovery plans. The auditor may assess additional components.
- **Certification (§ 7124)**: each required year, submit a written certification to CalPrivacy no later than 1 April following the year for which the audit was completed, through cppa.ca.gov. It must be completed by an executive directly responsible for cybersecurity-audit compliance, with sufficient knowledge and authority, and include the business's name and point of contact, a statement that the audit was completed, the period covered by month and year, the electronically signed penalty-of-perjury attestation, and the submitter's name, title and date. The regulation requires the certification, not filing the report itself.
- **Retention and reuse**: the business and auditor must retain all documents relevant to each audit for at least five years after completion (§ 7122(g)); the report is provided to an executive with direct responsibility for the cybersecurity program (§ 7122(f)). A business may use an audit, assessment or evaluation prepared for another purpose if it meets every Article 9 requirement on its own or through supplementation (§ 7123(f)). A SOC 2 report or penetration test is evidence, not automatically the required audit.
- **Sources and links**: expanded the controls into an applicability, independence, component, evidence, finding, report and certification model with D1 tables and verification queries; replaced the single regulations link with the current regulatory text, CalPrivacy cyber/risk/ADMT page, risk-assessment guidance and current statute.

## Symptom / Use-case

A business has crossed a cybersecurity-audit trigger or is preparing for its first audit. It has a recent SOC 2 Type II report and an annual penetration test, but no documented scope covering California personal information and sensitive personal information across its information system, no evidence provenance or sampling rationale, no independent auditor reporting line, and no remediation plan with owners and target dates. Legal asks which first-report deadline applies and whether the existing reports can be reused; the security team asks what the report and certification must contain and how long to keep evidence.

## Context

Key 2026 requirements in force on 25 December 2026:

- **Who**: a CCPA business whose processing presents significant risk under § 7120(b).
- **What**: an annual cybersecurity audit assessing the business's cybersecurity program and applicable components, with an audit report containing the § 7123(e) contents.
- **Deadlines**: first report by 1 April 2028, 2029 or 2030 depending on 2026–2028 revenue and the 50/100 million revenue bands; after 1 April 2030, an annual audit cycle triggered on 1 January if the business meets § 7120 for the preceding year, report due the following 1 April.
- **Independence**: qualified, objective, independent auditor; internal or external; internal reporting line to an executive outside the cybersecurity program; no designing, implementing, recommending beyond findings, or preparing management documents; evidence-based findings, not primarily management assertions.
- **Certification**: annual executive certification submitted via cppa.ca.gov by 1 April, with the penalty-of-perjury attestation.
- **Retention**: five years after completion for the business and auditor.
- **2027**: the annual audit cycle continues; the CalPrivacy OOPS rulemaking proposal published 4 December 2026 does not change Article 9 and is not final.

This is engineering and evidence guidance, not legal advice. Confirm applicability, accounting dates and filing mechanics with counsel and CalPrivacy instructions.

---

## 1. Applicability and First-Report Scheduling

```typescript
// src/california/cybersecurity-audit.ts
export interface AuditTriggerFacts {
  meetsRevenueThreshold: boolean;              // Civ. Code § 1798.140(d)(1)(A) threshold for the preceding year
  derivesFiftyPercentFromSaleOrSharing: boolean; // Civ. Code § 1798.140(d)(1)(C)
  consumersOrHouseholdsProcessed: number;
  sensitiveConsumersProcessed: number;
}

export function cybersecurityAuditRequired(facts: AuditTriggerFacts): boolean {
  if (facts.derivesFiftyPercentFromSaleOrSharing) return true;
  return (
    facts.meetsRevenueThreshold &&
    (facts.consumersOrHouseholdsProcessed >= 250_000 ||
      facts.sensitiveConsumersProcessed >= 50_000)
  );
}

export interface FirstAuditSchedule {
  revenueYear: 2026 | 2027 | 2028;
  asOfDate: '2027-01-01' | '2028-01-01' | '2029-01-01';
  grossRevenueUsd: number;
  reportDueOn: '2028-04-01' | '2029-04-01' | '2030-04-01';
  periodStart: '2027-01-01' | '2028-01-01' | '2029-01-01';
  periodEnd: '2028-01-01' | '2029-01-01' | '2030-01-01';
}

export function firstAuditSchedule(
  facts:
    | { revenueYear: 2026; grossRevenueUsd: number }
    | { revenueYear: 2027; grossRevenueUsd: number }
    | { revenueYear: 2028; grossRevenueUsd: number },
): FirstAuditSchedule | null {
  if (facts.revenueYear === 2026 && facts.grossRevenueUsd > 100_000_000) {
    return {
      revenueYear: 2026,
      asOfDate: '2027-01-01',
      grossRevenueUsd: facts.grossRevenueUsd,
      reportDueOn: '2028-04-01',
      periodStart: '2027-01-01',
      periodEnd: '2028-01-01',
    };
  }
  if (
    facts.revenueYear === 2027 &&
    facts.grossRevenueUsd >= 50_000_000 &&
    facts.grossRevenueUsd <= 100_000_000
  ) {
    return {
      revenueYear: 2027,
      asOfDate: '2028-01-01',
      grossRevenueUsd: facts.grossRevenueUsd,
      reportDueOn: '2029-04-01',
      periodStart: '2028-01-01',
      periodEnd: '2029-01-01',
    };
  }
  if (facts.revenueYear === 2028 && facts.grossRevenueUsd < 50_000_000) {
    return {
      revenueYear: 2028,
      asOfDate: '2029-01-01',
      grossRevenueUsd: facts.grossRevenueUsd,
      reportDueOn: '2030-04-01',
      periodStart: '2029-01-01',
      periodEnd: '2030-01-01',
    };
  }
  return null;
}

export function post2030ReportDue(januaryFirstYear: number): {
  periodStart: string;
  periodEnd: string;
  reportDueOn: string;
} {
  const start = `${januaryFirstYear}-01-01`;
  const end = `${januaryFirstYear + 1}-01-01`;
  return {
    periodStart: start,
    periodEnd: end,
    reportDueOn: `${januaryFirstYear + 1}-04-01`,
  };
}
```

```sql
CREATE TABLE IF NOT EXISTS ca_cyber_audit_scope (
  id TEXT PRIMARY KEY,
  audit_period_start TEXT NOT NULL,
  audit_period_end TEXT NOT NULL,
  report_due_on TEXT NOT NULL,
  trigger_basis TEXT NOT NULL CHECK (
    trigger_basis IN (
      'sale_share_50pct', 'revenue_plus_volume',
      'revenue_plus_spi', 'post_2030_cycle'
    )
  ),
  revenue_year INTEGER,
  revenue_threshold_met INTEGER NOT NULL CHECK (revenue_threshold_met IN (0, 1)),
  derives_50pct_sale_share INTEGER NOT NULL CHECK (derives_50pct_sale_share IN (0, 1)),
  consumers_households_processed INTEGER NOT NULL,
  sensitive_consumers_processed INTEGER NOT NULL,
  information_system_description TEXT NOT NULL,
  status TEXT NOT NULL CHECK (
    status IN ('planned', 'fieldwork', 'report_issued', 'certified')
  )
);

CREATE TABLE IF NOT EXISTS ca_cyber_audit_auditor (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  scope_id TEXT NOT NULL,
  auditor_name TEXT NOT NULL,
  affiliation TEXT NOT NULL,
  qualifications TEXT NOT NULL,
  is_internal INTEGER NOT NULL CHECK (is_internal IN (0, 1)),
  reports_to TEXT,
  exec_evaluates_compensation INTEGER CHECK (exec_evaluates_compensation IN (0, 1)),
  independent_attestation_signed INTEGER NOT NULL CHECK (independent_attestation_signed IN (0, 1)),
  attestation_signed_on TEXT,
  FOREIGN KEY (scope_id) REFERENCES ca_cyber_audit_scope(id)
);

CREATE TABLE IF NOT EXISTS ca_cyber_audit_component (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  scope_id TEXT NOT NULL,
  component_no INTEGER NOT NULL CHECK (component_no BETWEEN 1 AND 18),
  component_name TEXT NOT NULL,
  applicable INTEGER NOT NULL CHECK (applicable IN (0, 1)),
  applicability_rationale TEXT NOT NULL,
  implementation_description TEXT,
  effectiveness_assessment TEXT,
  gap_status TEXT,
  evidence_ref TEXT,
  UNIQUE (scope_id, component_no),
  FOREIGN KEY (scope_id) REFERENCES ca_cyber_audit_scope(id)
);

CREATE TABLE IF NOT EXISTS ca_cyber_audit_evidence (
  id TEXT PRIMARY KEY,
  scope_id TEXT NOT NULL,
  component_no INTEGER,
  evidence_type TEXT NOT NULL CHECK (
    evidence_type IN (
      'document', 'sample', 'test', 'interview',
      'system_export', 'consumer_notice', 'agency_notice'
    )
  ),
  source_system TEXT NOT NULL,
  collected_on TEXT NOT NULL,
  sampling_rationale TEXT,
  finding_summary TEXT,
  supports_finding INTEGER NOT NULL CHECK (supports_finding IN (0, 1)),
  FOREIGN KEY (scope_id) REFERENCES ca_cyber_audit_scope(id)
);

CREATE TABLE IF NOT EXISTS ca_cyber_audit_finding (
  id TEXT PRIMARY KEY,
  scope_id TEXT NOT NULL,
  component_no INTEGER,
  finding_type TEXT NOT NULL CHECK (
    finding_type IN ('gap', 'weakness', 'prior_report_correction', 'notice_sample')
  ),
  description TEXT NOT NULL,
  risk_increased INTEGER NOT NULL CHECK (risk_increased IN (0, 1)),
  remediation_plan TEXT,
  owner TEXT,
  target_date TEXT,
  status TEXT NOT NULL CHECK (status IN ('open', 'in_progress', 'closed')),
  closed_on TEXT,
  FOREIGN KEY (scope_id) REFERENCES ca_cyber_audit_scope(id)
);

CREATE TABLE IF NOT EXISTS ca_cyber_audit_report (
  id TEXT PRIMARY KEY,
  scope_id TEXT NOT NULL,
  report_version TEXT NOT NULL,
  issued_on TEXT NOT NULL,
  auditor_statement_signed_on TEXT NOT NULL,
  auditor_statement_no_primary_reliance INTEGER NOT NULL CHECK (
    auditor_statement_no_primary_reliance IN (0, 1)
  ),
  prior_report_corrections TEXT,
  program_owner_titles TEXT NOT NULL,
  report_uri TEXT NOT NULL,
  delivered_to_exec_on TEXT NOT NULL,
  retain_until TEXT NOT NULL,
  FOREIGN KEY (scope_id) REFERENCES ca_cyber_audit_scope(id)
);

CREATE TABLE IF NOT EXISTS ca_cyber_audit_certification (
  id TEXT PRIMARY KEY,
  scope_id TEXT NOT NULL,
  submitted_on TEXT NOT NULL,
  submission_channel TEXT NOT NULL,
  exec_name TEXT NOT NULL,
  exec_title TEXT NOT NULL,
  directly_responsible_for_audit_compliance INTEGER NOT NULL CHECK (
    directly_responsible_for_audit_compliance IN (0, 1)
  ),
  sufficient_knowledge INTEGER NOT NULL CHECK (sufficient_knowledge IN (0, 1)),
  authority_to_submit INTEGER NOT NULL CHECK (authority_to_submit IN (0, 1)),
  attested_under_penalty_of_perjury INTEGER NOT NULL CHECK (
    attested_under_penalty_of_perjury IN (0, 1)
  ),
  period_month_year TEXT NOT NULL,
  contact_name TEXT NOT NULL,
  contact_phone TEXT NOT NULL,
  contact_email TEXT NOT NULL,
  FOREIGN KEY (scope_id) REFERENCES ca_cyber_audit_scope(id)
);
```

## 2. Independence and Evidence Boundary

The auditor can be internal or external, but must be qualified, objective and independent. For an internal auditor, the highest-ranking auditor reports directly to an executive who does not have direct responsibility for the cybersecurity program, and that executive conducts the performance evaluation and sets compensation. The auditor must not develop procedures, prepare the business's documents, recommend changes beyond articulating audit findings, or implement or maintain the program. The business must give the auditor all relevant information in its possession, custody or control, including information about service providers and contractors, and must not misrepresent facts.

Every finding must rest primarily on specific evidence: documents reviewed, samples tested, tests performed and interviews conducted. Management assertions and attestations can provide context, but cannot be the primary basis for a finding. The report goes to an executive with direct responsibility for the cybersecurity program; that recipient may differ from the executive who certifies completion under § 7124, who must be directly responsible for cybersecurity-audit compliance.

A SOC 2 report, ISO 27001 certification or annual penetration test can supply evidence, but is not automatically the California audit. Under § 7123(f), an audit, assessment or evaluation prepared for another purpose may be used only if it meets every Article 9 requirement on its own or through supplementation. Map the existing work to the 18 components, the report contents, auditor independence, evidence provenance and remediation plan before relying on it.

## 3. Scope and Report Contents

The audit assesses how the cybersecurity program protects personal information from unauthorized access, destruction, use, modification or disclosure, and protects against unauthorized activity causing loss of availability. It assesses the program's establishment, implementation and maintenance; the applicable components the auditor deems applicable to the business's information system; implementation and enforcement of compliance; and any additional components the auditor assesses.

The 18 components in § 7123(c) are:

1. Authentication, including multi-factor authentication (and phishing-resistant MFA for employees, independent contractors, other personnel, service providers and contractors) and strong unique passwords or passphrases where used.
2. Encryption of personal information at rest and in transit.
3. Account management and access controls, including least-privilege access, privileged-account limits, account-creation monitoring and physical-access restrictions.
4. Inventory and management of personal information and the business's information system, including data maps/flows, classification and tagging.
5. Secure configuration of hardware and software, including baselines, secure on-premises/cloud environments, masking, patch management and change management.
6. Internal and external vulnerability scans, penetration testing, and vulnerability disclosure and reporting.
7. Audit-log management, including centralized storage, retention and monitoring.
8. Network monitoring and defenses, including bot, intrusion and data-loss prevention capabilities.
9. Antivirus and antimalware protections.
10. Segmentation of the information system.
11. Limitation and control of ports, services and protocols.
12. Cybersecurity awareness, including current knowledge of threats and countermeasures.
13. Cybersecurity education and training for employees, independent contractors and other personnel with information-system access.
14. Secure development and coding practices, including code review and testing.
15. Oversight of service providers, contractors and third parties, including contract compliance under §§ 7051 and 7053.
16. Retention schedules and proper disposal by shredding, erasing or otherwise making personal information unreadable or undecipherable.
17. Incident response management, including a documented incident response plan, testing of capabilities, and review of security incidents.
18. Business-continuity and disaster-recovery plans, including data-recovery capabilities and backups.

The audit report must contain the ten § 7123(e) items: (1) information-system description, assessed policies/procedures/practices, criteria, specific evidence examined, and why the evidence justifies the findings; (2) applicable and additional components, implementation and enforcement, and effectiveness; (3) detailed status of gaps or weaknesses that increase risk; (4) remediation plan and timeframe; (5) corrections or amendments to prior reports; (6) titles of up to three qualified individuals responsible for the program; (7) auditor name, affiliation and qualifications; (8) signed and dated highest-ranking-auditor independence and no-primary-reliance statement; (9) samples or descriptions of Civil Code § 1798.82(a) consumer notifications; and (10) samples or descriptions of required California agency notifications, with dates, details and remediation.

## 4. Certifications, Report Delivery and Retention

Each year an audit is required, submit the § 7124 certification through cppa.ca.gov no later than 1 April following the audit year. The certifying executive must be directly responsible for cybersecurity-audit compliance, have sufficient knowledge to provide accurate information, and have authority to submit. The certification includes business name and point of contact (name, phone, email), a statement that the audit was completed, the period covered by month and year, the electronically signed attestation under penalty of perjury, and the submitter's name, business title and date. The attestation includes that the business has not attempted to influence the auditor's decisions or assessments. Keep the audit report, workpapers, evidence, findings and certification records for at least five years after completion; both the business and the auditor have retention obligations.

## Anti-patterns

- **Treating a generic annual penetration test or SOC 2 report as the CCPA audit**: reuse is allowed only through § 7123(f) when every Article 9 requirement is met on its own or through supplementation.
- **Using management questionnaires or attestations as the primary basis for findings**: § 7122(d) requires primary reliance on specific evidence.
- **Hiring the team that implemented or maintains the controls to audit them**: the auditor must not design, implement, recommend beyond findings or maintain the program.
- **Reporting an internal auditor to the CISO or cybersecurity program owner**: the highest-ranking auditor must report to an executive outside direct cybersecurity-program responsibility, who evaluates and compensates the auditor.
- **Leaving a required year uncertified because the report is not filed publicly**: the certification is due 1 April through cppa.ca.gov; the report is retained and delivered internally.
- **Issuing a report with no gap detail, remediation owner or timeframe**: § 7123(e)(3)–(4) requires detailed gap status and the remediation plan with timeframe.
- **Starting audit fieldwork without an information-system description and sampling rationale**: report item (1) requires the system description, criteria, evidence examined and justification.

## Gotchas

- The 50%-of-revenue trigger in § 7120(b)(1) applies by itself; the revenue threshold in § 7120(b)(2) applies only with 250,000+ consumers/households' personal information or 50,000+ consumers' sensitive personal information processed in the preceding calendar year.
- The first-report deadline uses 2026, 2027 or 2028 annual gross revenue as measured on the January 1 following that revenue year, and each first audit period is a fixed 12-month span; after 1 April 2030, the trigger is annual on 1 January for the preceding year, with the report due the following 1 April.
- The audit report and the completion certification are different artifacts: the report must contain the § 7123(e) contents and go to an executive responsible for the cybersecurity program; the certification is an executive submission to cppa.ca.gov, due 1 April, with the penalty-of-perjury attestation.
- An "information system" includes resources that can provide access to personal information; do not scope out shared infrastructure, backups, archives or service-provider systems without documenting the rationale.
- There are 18 components, but § 7123(c) requires assessment only of those the auditor deems applicable to the business's information system; record applicability decisions and evidence for the rest, and allow the auditor to assess additional components.
- The report's consumer and agency notification items cover notices actually sent during the period; include a sample or description excluding personal information.
- Both the business and the auditor must retain all relevant documents for at least five years after completion.
- The 2025 cyber/risk/ADMT regulations were approved 23 September 2025 and became effective 1 January 2026 (compiled effective 29 October 2026); confirm the current text before relying on a deadline or form.

## Verification

```sql
-- Scopes that do not record all 18 component assessments
SELECT s.id, COUNT(c.id) AS components_recorded
FROM ca_cyber_audit_scope s
LEFT JOIN ca_cyber_audit_component c ON c.scope_id = s.id
GROUP BY s.id
HAVING COUNT(c.id) < 18;

-- Internal auditors without an outside-branch reporting line or executive compensation control
SELECT a.scope_id, a.auditor_name
FROM ca_cyber_audit_auditor a
WHERE a.is_internal = 1
  AND (
    a.reports_to IS NULL
    OR a.exec_evaluates_compensation IS NULL
    OR a.exec_evaluates_compensation = 0
  );

-- Auditors without a signed independent-review attestation
SELECT scope_id, auditor_name, independent_attestation_signed, attestation_signed_on
FROM ca_cyber_audit_auditor
WHERE independent_attestation_signed = 0 OR attestation_signed_on IS NULL;

-- Gaps or weaknesses with no remediation plan, owner or target date
SELECT id, scope_id, component_no, description
FROM ca_cyber_audit_finding
WHERE finding_type IN ('gap', 'weakness')
  AND risk_increased = 1
  AND (remediation_plan IS NULL OR owner IS NULL OR target_date IS NULL);

-- Overdue findings that remain open
SELECT id, scope_id, owner, target_date, status
FROM ca_cyber_audit_finding
WHERE status <> 'closed' AND target_date < date('now');

-- Reports missing the auditor statement, executive delivery, or five-year retention
SELECT r.id, r.scope_id, r.issued_on, r.retain_until
FROM ca_cyber_audit_report r
WHERE r.auditor_statement_signed_on IS NULL
   OR r.auditor_statement_no_primary_reliance = 0
   OR r.delivered_to_exec_on IS NULL
   OR r.retain_until < date(r.issued_on, '+5 years');

-- Scopes with no evidence rows or no report yet while marked certified
SELECT s.id, s.status
FROM ca_cyber_audit_scope s
LEFT JOIN ca_cyber_audit_evidence e ON e.scope_id = s.id
LEFT JOIN ca_cyber_audit_report r ON r.scope_id = s.id
WHERE s.status = 'certified' AND (e.id IS NULL OR r.id IS NULL);

-- Certifications submitted after the 1 April due date or missing required attestation
SELECT c.id, c.scope_id, c.submitted_on, s.report_due_on
FROM ca_cyber_audit_certification c
JOIN ca_cyber_audit_scope s ON s.id = c.scope_id
WHERE c.submitted_on > s.report_due_on
   OR c.directly_responsible_for_audit_compliance = 0
   OR c.sufficient_knowledge = 0
   OR c.authority_to_submit = 0
   OR c.attested_under_penalty_of_perjury = 0;

-- Reports that rely on no evidence supporting any finding
SELECT DISTINCT e.scope_id
FROM ca_cyber_audit_evidence e
WHERE e.supports_finding = 0;
```

```bash
# Inspect scope, report and certification status for the current audit cycle
npx wrangler d1 execute DB --command \
  "SELECT id, audit_period_start, audit_period_end, report_due_on, status FROM ca_cyber_audit_scope ORDER BY report_due_on DESC"
```

## Related

- [CCPA Privacy Policy Requirements](ccpa-privacy-policy-requirements.md)
- [CCPA/CPRA Consumer Rights Operations](ccpa-cpra-consumer-rights-operations.md)
- [CCPA Data Broker Registration](ccpa-data-broker-registration.md)
- [California DROP Data-Broker Deletion Operations](california-drop-data-broker-deletion-operations.md)
- [California Opt-Out Preference Signal Processing Evidence](california-opt-out-preference-signal-processing-evidence.md)
- [Workers CCPA Opt-Out Handler](workers-ccpa-opt-out-handler.md)
- [US State Privacy Laws 2026 Multi-State Compliance](us-state-privacy-laws-2026-multi-state-compliance.md)
- [GDPR Article 17 Erasure](gdpr-article-17-erasure.md)

## Sources

- CCPA regulations effective 29 October 2026: https://privacy.ca.gov/wp-content/uploads/sites/357/2026/03/ccpa_regulations_eff_20260101-1.pdf
- 2025 CCPA updates, cyber, risk, ADMT and insurance regulations: https://cppa.ca.gov/regulations/pdf/ccpa_updates_cyber_risk_admt_appr_text.pdf
- CalPrivacy CCPA cyber, risk, ADMT and insurance regulations: https://privacy.ca.gov/laws-and-regulations/ccpa-cyber-risk-admt-insurance/
- CalPrivacy cybersecurity audit announcement, 23 September 2025: https://cppa.ca.gov/announcements/2025/20250923.html
- California Consumer Privacy Act statute effective 1 January 2026: https://cppa.ca.gov/pdf/20260101_ccpa_statute.pdf
- California Consumer Privacy Act statute effective 1 January 2027: https://cppa.ca.gov/regulations/pdf/20270101_ccpa_statute.pdf
- CalPrivacy risk assessments quick guide: https://privacy.ca.gov/businesses/quick-guides/risk-assessments/
- CalPrivacy risk assessment checklist: https://privacy.ca.gov/wp-content/uploads/sites/357/2026/12/Risk-assessment-checklist.pdf
- CalPrivacy CCPA regulations and rulemaking: https://cppa.ca.gov/regulations/
