# gdpr-breach-notification-72h

**Issue:** Meeting the 72-hour supervisory authority notification deadline after discovering a personal data breach (GDPR Art. 33)
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 33 and 34 and EDPB Guidelines 9/2022 on personal data breach notification (version 2.0, adopted 28 March 2023), which replaces WP250 rev.01.

Earlier revisions used a "medium or high risk" threshold for supervisory authority notification, described "awareness" as the moment any employee with authority knew, omitted the reasons-for-delay requirement, omitted phased submission without undue further delay, omitted the processor's duty to notify the controller, treated "risk mitigated by password hashing" as a general reason not to inform individuals, and assumed a lead supervisory authority always applies. Corrected positions:

- **Trigger (§ 33(1))**: the controller must notify the competent supervisory authority without undue delay and, where feasible, not later than 72 hours after becoming aware of a personal data breach, unless the breach is unlikely to result in a risk to the rights and freedoms of natural persons. There is no separate "medium risk" threshold: a breach likely to result in any risk is notifiable; only "unlikely to result in a risk" removes the duty.
- **Late notification (§ 33(1))**: where notification is not made within 72 hours, it must be accompanied by the reasons for the delay. Missing the deadline is not cured by silence.
- **Awareness (EDPB Guidelines 9/2022)**: a controller is regarded as having become aware when it has a reasonable degree of certainty that a security incident has occurred that has led to personal data being compromised. A short investigation to establish whether a breach occurred is permitted, but it must begin as soon as possible; the 72 hours run from awareness, not from the first technical alert.
- **Phased notification (§ 33(4))**: where, and in so far as, it is not possible to provide all the information at the same time, the information may be provided in phases without undue further delay.
- **Content (§ 33(3)(a)–(d))**: describe the nature of the breach including, where possible, the categories and approximate number of data subjects and of personal data records; give the name and contact details of the DPO or another contact point; describe the likely consequences; and describe the measures taken or proposed to address the breach, including measures to mitigate its possible adverse effects where appropriate.
- **Processor duty (§ 33(2))**: a processor must notify the controller without undue delay after becoming aware of a personal data breach.
- **Communication to individuals (§ 34(1)–(2))**: where the breach is likely to result in a high risk to the rights and freedoms of natural persons, the controller must communicate it to the data subject without undue delay, in clear and plain language, with the information and measures in Article 33(3)(b), (c) and (d).
- **Exceptions from individual communication (§ 34(3)(a)–(c))**: no communication is required where the controller applied appropriate technical and organisational measures to the affected data, in particular measures that render the data unintelligible to unauthorised persons such as encryption; where the controller took subsequent measures ensuring the high risk is no longer likely to materialise; or where it would involve disproportionate effort, in which case a public communication or similar equally effective measure is required. Password hashing is not automatically an Article 34(3)(a) measure; assess whether the hashed data can still be reversed or linked and document the result.
- **Supervisory authority's power (§ 34(4))**: if the controller has not communicated the breach, the supervisory authority may require it to do so or decide that an Article 34(3) condition is met.
- **Documentation (§ 33(5))**: the controller must document every personal data breach, whether or not it is notified, comprising the facts, its effects and the remedial action taken.
- **Cross-border notifications**: the one-stop-shop under Article 56 depends on a main establishment in the EU. EDPB Guidelines 9/2022 state that a controller not established in the EEA must notify every supervisory authority of the Member State(s) where affected individuals reside; the presence of a representative does not trigger the one-stop-shop.
- **Code and sources**: replaced the fixed hourly playbook with awareness, risk, deadline and phased-notification tracking tables; added individual-communication exceptions, processor notice and documentation records; cited the EDPB guidelines and official GDPR text.

## Symptom / Use-case

A credential-stuffing or misconfigured-bucket incident is confirmed at 09:15 on a Tuesday. The security team knows something happened on Monday evening, waits for a full forensic report, and files with the supervisory authority four days later without explaining the delay. The breach affects users in three Member States and the company has no EU establishment. It also does not document a low-risk incident because "no notification was needed". The team needs a defensible awareness timestamp, a 72-hour clock, phased submissions, individual-communication analysis, a processor notice and a breach register that satisfies Article 33(5).

## Context

Requirements in force on 26 December 2026:

- **Instrument**: Regulation (EU) 2016/679 (GDPR), Articles 33 and 34. The Digital Omnibus Regulation (COM(2025) 837), which would change Article 33 deadlines and thresholds, remains a proposal awaiting a European Parliament position and does not apply.
- **Clock**: not later than 72 hours after awareness where feasible; reasons for delay if later; phased information without undue further delay (§ 33(1), (4)).
- **Risk thresholds**: Article 33 notification unless the breach is unlikely to result in a risk; Article 34 individual communication where the breach is likely to result in a high risk, subject to the Article 34(3) exceptions.
- **Content**: Article 33(3)(a)–(d) for the authority; Article 33(3)(b), (c) and (d) for individuals (§ 34(2)).
- **Evidence**: document all breaches, including non-notifiable ones, with facts, effects and remedial action (§ 33(5)).
- **Guidance**: EDPB Guidelines 9/2022, version 2.0, and EDPB Guidelines 01/2021 on examples regarding personal data breach notification.

---

## 1. Awareness, Triage and Deadlines

```typescript
// src/gdpr/breach.ts
export type RiskLevel = 'unlikely' | 'likely' | 'high';

export interface BreachRecord {
  id: string;
  discoveredAt: string;              // first technical alert
  awareAt: string;                   // reasonable certainty that data was compromised
  riskToRights: RiskLevel;
  saNotifiedAt?: string;
  delayReason?: string;
  establishedInEea: boolean;
  affectsMultipleMemberStates: boolean;
  processorNoticeReceivedAt?: string;
}

export function saNotificationDueBy(awareAt: string): string {
  const due = new Date(awareAt);
  due.setUTCHours(due.getUTCHours() + 72);
  return due.toISOString();
}

// Art. 33(1): notify unless the breach is unlikely to result in a risk.
export function saNotificationRequired(risk: RiskLevel): boolean {
  return risk !== 'unlikely';
}

export function isLateWithoutReason(breach: BreachRecord): boolean {
  if (!breach.saNotifiedAt) return false;
  const late = new Date(breach.saNotifiedAt) > new Date(saNotificationDueBy(breach.awareAt));
  return late && !breach.delayReason?.trim();
}

// Art. 34: individual communication where high risk; Art. 34(3) exceptions apply.
export function individualCommunicationRequired(
  risk: RiskLevel,
  unintelligibleAfterMeasures: boolean,
  subsequentMeasuresRemoveRisk: boolean,
  disproportionateEffort: boolean,
): boolean {
  if (risk !== 'high') return false;
  return !(unintelligibleAfterMeasures || subsequentMeasuresRemoveRisk || disproportionateEffort);
}

export interface NotificationContent {
  nature: string;
  dpoOrContact: string;
  likelyConsequences: string;
  measures: string;
}

export function validateNotificationContent(content: NotificationContent): string[] {
  const missing: string[] = [];
  if (!content.nature.trim()) missing.push('nature');
  if (!content.dpoOrContact.trim()) missing.push('dpoOrContact');
  if (!content.likelyConsequences.trim()) missing.push('likelyConsequences');
  if (!content.measures.trim()) missing.push('measures');
  return missing;
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_breach (
  id TEXT PRIMARY KEY,
  discovered_at TEXT NOT NULL,
  aware_at TEXT NOT NULL,
  nature TEXT NOT NULL,
  categories_affected TEXT NOT NULL,
  data_subjects_approx INTEGER,
  records_approx INTEGER,
  risk_to_rights TEXT NOT NULL CHECK (risk_to_rights IN ('unlikely', 'likely', 'high')),
  affects_multiple_member_states INTEGER NOT NULL DEFAULT 0 CHECK (affects_multiple_member_states IN (0, 1)),
  established_in_eea INTEGER NOT NULL DEFAULT 0 CHECK (established_in_eea IN (0, 1)),
  sa_notification_required INTEGER NOT NULL CHECK (sa_notification_required IN (0, 1)),
  processor_notified_at TEXT,
  delay_reason TEXT,
  status TEXT NOT NULL CHECK (status IN ('open', 'contained', 'closed'))
);

CREATE TABLE IF NOT EXISTS gdpr_breach_notification (
  id TEXT PRIMARY KEY,
  breach_id TEXT NOT NULL,
  phase INTEGER NOT NULL CHECK (phase >= 1),
  supervisory_authority TEXT NOT NULL,
  submitted_at TEXT NOT NULL,
  nature_description TEXT NOT NULL,
  dpo_or_contact TEXT NOT NULL,
  likely_consequences TEXT NOT NULL,
  measures_taken TEXT NOT NULL,
  is_final INTEGER NOT NULL DEFAULT 0 CHECK (is_final IN (0, 1)),
  FOREIGN KEY (breach_id) REFERENCES gdpr_breach(id)
);

CREATE TABLE IF NOT EXISTS gdpr_breach_individual_notice (
  id TEXT PRIMARY KEY,
  breach_id TEXT NOT NULL,
  sent_at TEXT,
  channel TEXT,
  exception_basis TEXT NOT NULL DEFAULT 'none' CHECK (
    exception_basis IN ('none', 'unintelligible_encryption', 'subsequent_measures', 'disproportionate_effort_public_notice')
  ),
  public_notice_url TEXT,
  FOREIGN KEY (breach_id) REFERENCES gdpr_breach(id)
);

CREATE TABLE IF NOT EXISTS gdpr_breach_documentation (
  id TEXT PRIMARY KEY,
  breach_id TEXT NOT NULL UNIQUE,
  facts TEXT NOT NULL,
  effects TEXT NOT NULL,
  remedial_actions TEXT NOT NULL,
  recorded_at TEXT NOT NULL,
  FOREIGN KEY (breach_id) REFERENCES gdpr_breach(id)
);
```

Record two separate timestamps: `discovered_at` (the first alert or report) and `aware_at` (when the controller reached a reasonable degree of certainty). The second starts the 72-hour clock. Do not overwrite either timestamp after the fact.

## 2. Authority Notification Content and Phased Filing

File the initial notification with the facts available: nature of the breach, categories and approximate numbers where possible, the DPO or contact point, likely consequences and measures taken or proposed. If information is missing, submit in phases without undue further delay (§ 33(4)) and mark the final submission `is_final = 1`. Never present an incomplete notification as final.

If filing occurs later than 72 hours after `aware_at`, add the reasons for the delay in the notification and in `gdpr_breach.delay_reason`. "Waiting for the forensic report" may explain a delay but does not remove the deadline; the initial notification should not wait for a full report.

Determine the recipients: a controller with a main establishment in the EU notifies its lead supervisory authority under Article 56; a controller not established in the EEA notifies each supervisory authority of the Member State(s) where affected individuals reside (EDPB Guidelines 9/2022). Record the authority in the notification row.

## 3. Individual Communication and Exceptions

Where the breach is likely to result in a high risk, communicate to affected individuals without undue delay in clear and plain language, with the likely consequences and measures, unless one of the Article 34(3) conditions applies. If you rely on a condition, record it in `exception_basis` with the evidence:

- **Unintelligible data (`unintelligible_encryption`)**: appropriate technical and organisational measures were applied and the data are unintelligible to unauthorised persons; encryption with uncompromised keys is the example. Hashing may or may not qualify depending on the algorithm, salting and whether the hashes can be reversed or linked; record the assessment rather than asserting the label.
- **Subsequent measures (`subsequent_measures`)**: steps taken after the breach ensure the high risk is no longer likely to materialise.
- **Disproportionate effort (`disproportionate_effort_public_notice`)**: a public communication or similar equally effective measure is made and its URL or reference is recorded.

If the controller does not communicate, the supervisory authority may require it to do so (§ 34(4)); retain the assessment that led to the non-communication.

## 4. Documentation and the Breach Register

Article 33(5) requires a record of all breaches, including those not notified: facts, effects and remedial action taken. Store it in `gdpr_breach_documentation` and link to assessments and owner decisions. A processor must notify its controller without undue delay (§ 33(2)); record the processor notice timestamp in `processor_notified_at` and keep the processor's report with the incident record.

Keep the breach register separate from general incident management so the authority can verify compliance with Article 33. Retain records only as long as necessary for accountability, then delete or anonymize them.

## Anti-patterns

- **Waiting for a complete investigation before notifying**: submit the initial notification within 72 hours and supplement in phases.
- **Using a "medium risk" gate**: the only threshold for authority notification is whether the breach is "unlikely to result in a risk".
- **Silence after a late filing**: a late notification without reasons for delay breaches Article 33(1).
- **Assuming a lead supervisory authority**: without an EU main establishment, notify every affected Member State's authority.
- **Treating password hashing as an automatic Article 34(3)(a) exception**: assess and document whether the data are truly unintelligible.
- **Recording only notifiable breaches**: Article 33(5) covers every breach.
- **Folding the breach record into a ticket that is closed and deleted**: the statutory documentation must survive the incident.
- **Forgetting the processor's notice duty**: a processor must tell the controller without undue delay.

## Gotchas

- **Awareness, not discovery**: the clock starts when there is a reasonable degree of certainty that personal data was compromised; a short investigation is allowed but must start immediately.
- **"Where feasible" is not a general extension**: the 72-hour deadline is expected; a longer delay requires reasons.
- **Phased notices are not placeholders forever**: submit missing information without undue further delay.
- **Article 34(3)(c) still requires a public communication**; "disproportionate effort" does not mean silence.
- **Processors have their own clock**: under Article 33(2) they must notify the controller without undue delay, and the controller remains responsible for the Article 33 filing.
- **Notification portals differ by country**: pre-register accounts and keep contact details current.
- **EIDAS/eID and other sector duties may run in parallel**: NIS2, DORA or financial-sector rules can impose separate reporting; track them separately.
- **The Digital Omnibus is not law**: the 72-hour rule applies as written.

## Verification

```sql
-- Notifiable breaches with no authority notification after 72 hours and no delay reason
SELECT id, aware_at, risk_to_rights
FROM gdpr_breach
WHERE sa_notification_required = 1
  AND NOT EXISTS (
    SELECT 1 FROM gdpr_breach_notification n WHERE n.breach_id = gdpr_breach.id
  )
  AND julianday('now') > julianday(aware_at, '+72 hours')
  AND (delay_reason IS NULL OR delay_reason = '');

-- Notifications filed more than 72 hours after awareness without a recorded reason
SELECT b.id, b.aware_at, n.submitted_at
FROM gdpr_breach b
JOIN gdpr_breach_notification n ON n.breach_id = b.id
WHERE julianday(n.submitted_at) > julianday(b.aware_at, '+72 hours')
  AND (b.delay_reason IS NULL OR b.delay_reason = '');

-- Notifications missing required Article 33(3) content
SELECT id, breach_id
FROM gdpr_breach_notification
WHERE nature_description = ''
   OR dpo_or_contact = ''
   OR likely_consequences = ''
   OR measures_taken = '';

-- High-risk breaches without individual communication or a recorded Article 34(3) exception
SELECT b.id, b.risk_to_rights
FROM gdpr_breach b
WHERE b.risk_to_rights = 'high'
  AND NOT EXISTS (
    SELECT 1 FROM gdpr_breach_individual_notice i
    WHERE i.breach_id = b.id
      AND (i.sent_at IS NOT NULL OR i.exception_basis <> 'none')
  );

-- Breaches missing the Article 33(5) documentation record
SELECT b.id
FROM gdpr_breach b
LEFT JOIN gdpr_breach_documentation d ON d.breach_id = b.id
WHERE d.id IS NULL;

-- Public-notice exception recorded without a URL or reference
SELECT id, breach_id
FROM gdpr_breach_individual_notice
WHERE exception_basis = 'disproportionate_effort_public_notice'
  AND (public_notice_url IS NULL OR public_notice_url = '');
```

```bash
# Show open breaches and their notification status
npx wrangler d1 execute DB --command \
  "SELECT b.id, b.aware_at, b.risk_to_rights, b.sa_notification_required, COUNT(n.id) AS filings FROM gdpr_breach b LEFT JOIN gdpr_breach_notification n ON n.breach_id = b.id GROUP BY b.id ORDER BY b.aware_at DESC"
```

## Related

- [GDPR Data Breach Notification](gdpr-data-breach-notification.md)
- [Workers Breach Notification System](workers-breach-notification-system.md)
- [Security Incident Response Plan](security-incident-response-plan.md)
- [Audit Log Mandatory](audit-log-mandatory.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Article 30 RoPA Automation](gdpr-article-30-ropa-automation.md)
- [GDPR Article 35 DPIA High-Risk Processing Workers](gdpr-article-35-dpia-high-risk-processing-workers.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- EDPB Guidelines 9/2022 on personal data breach notification under GDPR (version 2.0): https://www.edpb.europa.eu/documents/guidelines/guidelines-92022-on-personal-data-breach-notification-under-gdpr_en
- EDPB Guidelines 9/2022, version 2.0 (PDF): https://www.edpb.europa.eu/system/files/documents/2023-04/edpb_guidelines_202209_personal_data_breach_notification_v2.0_en.pdf
- EDPB topic page on personal data breaches: https://www.edpb.europa.eu/topics/security-data-breaches/personal-data-breaches_en
- EDPB endorsed WP29 guidelines: https://www.edpb.europa.eu/endorsed-wp29-guidelines_en
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
