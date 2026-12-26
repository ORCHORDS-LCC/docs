# gdpr-article-30-ropa-automation

**Issue:** GDPR Article 30 requires every controller and processor to maintain a records of processing activities (RoPA) that is complete and current, but hand-maintained spreadsheets rot within months as teams add new data stores, vendors, and features. Supervisory authorities treat the RoPA as the first artifact requested in any inquiry — the Irish DPC explicitly frames it as proof that a controller actually knows what it processes — and gaps between the documented register and real infrastructure read as Art. 5(2) accountability failures, not paperwork oversights. This article covers what the register must contain and how to generate and keep it current from schema metadata, infrastructure-as-code, and sub-processor feeds.

**Date:** 2026-08-15
**Repo:** example-org/example-repo
**Author:** ORCHORDS
**Status:** published

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Article 30, the EDPB-endorsed WP29 guidance, and the EU legislative texts current on 26 December 2026 (Omnibus IV, PE-CONS 49/26, and the Digital Omnibus proposal, COM(2025) 837).

Earlier revisions listed most Article 30 content but omitted the controller, joint controller, representative and DPO contact details required by Article 30(1)(a), the "where possible" qualifier on erasure time limits and security measures, the writing requirement in Article 30(3), and the processor's own contact and controller details under Article 30(2)(a). They misdescribed the small-organisation exemption as requiring both occasional and low-risk processing, and stated that Parliament adopted Digital Omnibus amendments in June 2026. Corrected positions:

- **Controller record contents (§ 30(1)(a)–(g))**: (a) name and contact details of the controller and, where applicable, the joint controller, the controller's representative and the data protection officer; (b) purposes of the processing; (c) categories of data subjects and categories of personal data; (d) categories of recipients, including recipients in third countries or international organisations; (e) where applicable, transfers to a third country or international organisation, identifying the country or organisation and, for Article 49(1) second-subparagraph transfers, documenting suitable safeguards; (f) where possible, envisaged time limits for erasure of the different categories of data; and (g) where possible, a general description of the technical and organisational security measures under Article 32(1).
- **Processor record contents (§ 30(2)(a)–(d))**: name and contact details of the processor and of each controller on whose behalf it acts (plus representative and DPO where applicable); categories of processing carried out on behalf of each controller; third-country transfers and safeguards; and where possible a general description of technical and organisational security measures. "Sub-processors" are not a separate Article 30(2) field.
- **Writing and availability (§ 30(3)–(4))**: records must be in writing, including electronic form, and must be made available to the supervisory authority on request. A machine-readable register in version control satisfies both points if it can be produced promptly.
- **Small-organisation exemption (§ 30(5))**: the obligations do not apply to an enterprise or organisation employing fewer than 250 persons **unless** the processing it carries out is likely to result in a risk to the rights and freedoms of data subjects, the processing is not occasional, **or** the processing includes special categories of data under Article 9(1) or personal data on criminal convictions and offences under Article 10. The conditions are disjunctive, so a SaaS operator with authentication logs or marketing data normally cannot rely on the exemption.
- **Omnibus IV changes Article 30(5) but is not yet in force**: Regulation PE-CONS 49/26 (Omnibus IV, procedure 2025/0130(COD)) was adopted by Parliament on 24 November 2026 and by the Council on 11 December 2026. It replaces Article 30(5) with an exemption for enterprises or organisations employing fewer than 1,000 persons, except for a specific processing activity likely to result in a high risk under Article 35 (in particular Article 35(3)) and, in any event, where the activity is a core activity requiring a DPO under Article 37(1)(b) or (c); the obligations then apply only to that specific activity. Public authorities and bodies are excluded from the derogation (recital 10). The regulation enters into force on the twentieth day after publication in the Official Journal. Publication had not been confirmed as of 25 December 2026, so the current Article 30(5) threshold of 250 employees applies until that date.
- **Digital Omnibus status is corrected**: the Digital Omnibus Regulation (COM(2025) 837, 19 November 2025) remains a proposal. The Council agreed its negotiating mandate on 21 October 2026, but the European Parliament's joint ITRE–LIBE committees had not voted as of 25 December 2026 and trilogues have not opened. No Digital Omnibus amendment to Article 30 is in force.
- **Code and sources**: added controller, processor, field-check, subprocessor, drift and sign-off D1 tables with TypeScript validators; corrected the exemption logic; replaced bare and non-existing references with official URLs and existing compliance cards.

## Symptom / Use-case

A SaaS company has a spreadsheet RoPA last edited eight months ago. Since then a new data warehouse table, an AI subprocessor, a crash-reporting SDK and a support tool were added, two vendors were replaced, and a product team changed retention from 24 months to 90 days. When a supervisory authority asks for the Article 30 record, the spreadsheet lists the right purposes but no DPO contact, no third-country transfer mechanism for two vendors, no time limits for three activities, no processor record for the customer-tenant pipeline, and no owner for any activity. Generation and drift controls are needed so the register reflects what the infrastructure actually does.

## Context

Requirements in force on 26 December 2026:

- **Who**: every controller (and its representative where applicable) maintains a record of processing activities under its responsibility; every processor (and its representative) maintains a record of all categories of processing activities carried out for a controller (§ 30(1)–(2)).
- **What to record**: the audience-facing rows above; keep records in writing, including electronic form (§ 30(3)), and make them available to the supervisory authority on request (§ 30(4)).
- **Exemption**: the current <250-person exemption in § 30(5) does not cover processing that is likely to result in a risk, is not occasional, or includes Article 9(1) or Article 10 data. Omnibus IV will lift the threshold to <1,000 persons with a narrower high-risk/core-activity exception when it enters into force.
- **Accountability (§ 5(2))**: the controller must be able to demonstrate compliance; a RoPA that cannot be traced to real systems, owners and vendor contracts is weak evidence.
- **Adjacent duties**: Article 35 DPIAs and Article 36 prior consultations rely on the Article 30 register; Article 30 does not require a DPIA and a DPIA does not replace the register.
- **Status of reform**: the Digital Omnibus is not law; Omnibus IV is adopted but not yet in force pending Official Journal publication.

---

## 1. Register Model and Field Validation

```typescript
// src/gdpr/ropa.ts
export interface ControllerRecord {
  id: string;
  entityName: string;
  entityContact: string;
  representativeContact?: string;
  dpoContact?: string;
  purposes: string[];
  dataSubjectCategories: string[];
  personalDataCategories: string[];
  recipientCategories: string[];
  transfers: { country: string; safeguard: string }[];
  erasureTimeLimit?: string;
  securityMeasures?: string;
}

export interface ProcessorRecord {
  id: string;
  processorContact: string;
  controllers: { name: string; contact: string }[];
  processingCategories: string[];
  transfers: { country: string; safeguard: string }[];
  securityMeasures?: string;
}

export interface RopaDefect { field: string; reason: string; }

export function validateControllerRecord(record: ControllerRecord): RopaDefect[] {
  const defects: RopaDefect[] = [];
  if (!record.entityContact.trim()) defects.push({ field: 'entityContact', reason: 'Art. 30(1)(a)' });
  if (record.purposes.length === 0) defects.push({ field: 'purposes', reason: 'Art. 30(1)(b)' });
  if (record.dataSubjectCategories.length === 0) {
    defects.push({ field: 'dataSubjectCategories', reason: 'Art. 30(1)(c)' });
  }
  if (record.personalDataCategories.length === 0) {
    defects.push({ field: 'personalDataCategories', reason: 'Art. 30(1)(c)' });
  }
  if (record.recipientCategories.length === 0) {
    defects.push({ field: 'recipientCategories', reason: 'Art. 30(1)(d)' });
  }
  for (const transfer of record.transfers) {
    if (!transfer.country.trim() || !transfer.safeguard.trim()) {
      defects.push({ field: 'transfers', reason: 'Art. 30(1)(e)' });
    }
  }
  return defects;
}

export function validateProcessorRecord(record: ProcessorRecord): RopaDefect[] {
  const defects: RopaDefect[] = [];
  if (!record.processorContact.trim()) defects.push({ field: 'processorContact', reason: 'Art. 30(2)(a)' });
  if (record.controllers.length === 0) defects.push({ field: 'controllers', reason: 'Art. 30(2)(a)' });
  if (record.processingCategories.length === 0) {
    defects.push({ field: 'processingCategories', reason: 'Art. 30(2)(b)' });
  }
  for (const transfer of record.transfers) {
    if (!transfer.country.trim() || !transfer.safeguard.trim()) {
      defects.push({ field: 'transfers', reason: 'Art. 30(2)(c)' });
    }
  }
  return defects;
}

export function recordRequired(
  employees: number,
  likelyRisk: boolean,
  notOccasional: boolean,
  article9Or10Data: boolean,
): boolean {
  if (employees >= 250) return true;
  // Current Art. 30(5): exempt below 250 staff unless any one condition applies.
  return likelyRisk || notOccasional || article9Or10Data;
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_ropa_controller_record (
  id TEXT PRIMARY KEY,
  entity_name TEXT NOT NULL,
  entity_contact TEXT NOT NULL,
  representative_contact TEXT,
  dpo_contact TEXT,
  purposes TEXT NOT NULL,
  data_subject_categories TEXT NOT NULL,
  personal_data_categories TEXT NOT NULL,
  recipient_categories TEXT NOT NULL,
  erasure_time_limit TEXT,
  security_measures TEXT,
  owner_team TEXT NOT NULL,
  last_reviewed_on TEXT NOT NULL,
  next_review_on TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS gdpr_ropa_processor_record (
  id TEXT PRIMARY KEY,
  processor_contact TEXT NOT NULL,
  controller_name TEXT NOT NULL,
  controller_contact TEXT NOT NULL,
  representative_contact TEXT,
  dpo_contact TEXT,
  processing_categories TEXT NOT NULL,
  outside_eea_transfer INTEGER NOT NULL DEFAULT 0 CHECK (outside_eea_transfer IN (0, 1)),
  transfer_country TEXT,
  transfer_safeguard TEXT,
  security_measures TEXT,
  owner_team TEXT NOT NULL,
  last_reviewed_on TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS gdpr_ropa_field_check (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  record_id TEXT NOT NULL,
  record_role TEXT NOT NULL CHECK (record_role IN ('controller', 'processor')),
  field_key TEXT NOT NULL CHECK (
    field_key IN ('contacts', 'purposes_or_processing', 'data_subjects', 'personal_data', 'recipients', 'transfers', 'erasure_limit', 'security_measures')
  ),
  citation TEXT NOT NULL,
  present INTEGER NOT NULL CHECK (present IN (0, 1)),
  checked_on TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS gdpr_ropa_subprocessor (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  controller_record_id TEXT NOT NULL,
  vendor_name TEXT NOT NULL,
  country TEXT NOT NULL,
  outside_eea INTEGER NOT NULL DEFAULT 0 CHECK (outside_eea IN (0, 1)),
  transfer_safeguard TEXT,
  dpa_signed_on TEXT,
  FOREIGN KEY (controller_record_id) REFERENCES gdpr_ropa_controller_record(id)
);

CREATE TABLE IF NOT EXISTS gdpr_ropa_drift (
  id TEXT PRIMARY KEY,
  artifact_ref TEXT NOT NULL,
  finding TEXT NOT NULL CHECK (finding IN ('orphan_store', 'orphan_vendor', 'missing_owner', 'stale_review')),
  detected_on TEXT NOT NULL,
  resolved_on TEXT,
  status TEXT NOT NULL CHECK (status IN ('open', 'resolved', 'escalated'))
);

CREATE TABLE IF NOT EXISTS gdpr_ropa_signoff (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  record_id TEXT NOT NULL,
  record_role TEXT NOT NULL CHECK (record_role IN ('controller', 'processor')),
  reviewer TEXT NOT NULL,
  outcome TEXT NOT NULL CHECK (outcome IN ('approved', 'changes_requested')),
  signed_on TEXT NOT NULL
);
```

Treat the "where possible" items — erasure time limits and a general description of security measures — as expected fields that must either be filled or carry a documented reason. Store `purposes`, category and recipient fields as JSON arrays so the validator can detect empty sets; the database can also hold the rendered authority-facing view.

## 2. Small-Organisation Exemption and the Omnibus IV Transition

Apply the test activity by activity, not once for the organisation: an enterprise with 40 employees that runs a customer analytics platform still keeps records because its processing is not occasional and includes risk-relevant data; a 900-person company will need to test each activity against the future Article 30(5) high-risk and core-DPO-activity conditions once Omnibus IV is published and in force. Keep an exemption memo per activity that records the headcount, the date tested and which condition applies.

Do not remove records early for a 900-person organisation: as of 26 December 2026 the 250-employee rule remains in force until the Official Journal publication plus 20 days. Re-test on that date and record the outcome, including Article 37(1)(b)–(c) core-activity cases (large-scale regular and systematic monitoring; large-scale special-category or criminal data processing).

## 3. Generating the Register from the Stack

1. **Schema metadata scanning.** Extract tables and columns tagged as personal data from database information schemas, warehouse metadata or dbt models; map the classification tiers in `data-classification-policy.md` to the "categories of personal data" field.
2. **Infrastructure-as-code and the service catalog.** Require each service to declare a `processing_activity` annotation with purpose and lawful basis so the activity list is generated from deployment configuration. A new service without the annotation is a pipeline failure.
3. **Sub-processor and DPA feeds.** Join vendor records from the procurement/DPA registry to activities for the "recipients" and "transfers" fields; record the transfer safeguard and the country. Do not list a vendor that procurement cannot trace.
4. **Retention configuration.** Parse TTLs, object-storage lifecycle rules and log rotation settings into erasure time limits; flag any activity where the configured retention exceeds the documented period.
5. **Versioned artifact.** Render the records into an authority-facing template, commit it to version control and keep the generation timestamp; retain a revision for each material change so the register is reproducible.

## 4. Keeping the Register Current

- **CI change hook**: fail a pipeline when a new table, topic, bucket or vendor tagged as personal-data-bearing has no matching RoPA record.
- **Drift reports**: diff discovered inventory against the register on a schedule; open a `gdpr_ropa_drift` finding for each orphan store, orphan vendor, missing owner or stale review and escalate unresolved findings.
- **Named owner per activity**: every record carries an owning team; ownership changes on reorganisation are reviewed rather than silently lost.
- **Review with DPO sign-off**: review at least annually or on a major change, and record the sign-off in `gdpr_ropa_signoff` with the outcome.
- **Immutable revision history**: use git history or an append-only log to answer "what were we processing on a given date?".

## Anti-patterns

- **A spreadsheet as the only register**: no validation, no owners, no change history, and no reliable answer to an authority's request.
- **Copying a template entry**: descriptions such as "processing for business purposes" satisfy no Article 30(1)(b) or (c) requirement.
- **Assuming a 250-employee blanket exemption**: the exemption fails if processing is not occasional, is likely to result in risk, or includes Article 9(1) or Article 10 data.
- **Recording transfers without a safeguard**: a third-country recipient without an identified transfer mechanism is a gap.
- **Listing only production databases**: logs, backups, analytics replicas and warehouse tables are separate stores that need their own entries.
- **Recording only the controller register for a SaaS**: a processor must maintain its Article 30(2) register as well.
- **Deleting records as soon as Omnibus IV passes**: the new threshold applies only from entry into force after Official Journal publication.
- **Treating the RoPA as an annual document**: it must reflect current processing and be produced on request.

## Gotchas

- **Article 30(1)(a) includes the DPO**, where one is designated, and the controller's representative where Article 27 applies.
- **Article 30(2) does not list subcontractors as a field**: it requires categories of processing per controller, transfers and security measures.
- **Article 30(4) says "make available"** on request, not "notify" or "file".
- **"Where possible" is not an optional blank**: record why an erasure time limit cannot be specified if it is genuinely impossible.
- **The Digital Omnibus is not law**; the Council mandate of 21 October 2026 has no legislative effect, and the Parliament had not voted as of 25 December 2026.
- **Omnibus IV's exception covers high-risk activities and core DPO activities**, not every special-category processing; recital 12 notes that Article 9(2)(b) employment and social-protection processing is not high risk as such.
- **Public authorities cannot use the future exemption** (recital 10).
- **One activity can have several purposes and recipients**; do not collapse a multi-purpose activity into one row if erasure time limits or safeguards differ by purpose.

## Verification

```sql
-- Controller records missing mandatory contact, purpose, category or recipient fields
SELECT id, entity_name, purposes
FROM gdpr_ropa_controller_record
WHERE entity_contact = ''
   OR purposes = '[]'
   OR data_subject_categories = '[]'
   OR personal_data_categories = '[]'
   OR recipient_categories = '[]';

-- Controller records with no stated erasure time limit or security description
SELECT id, entity_name
FROM gdpr_ropa_controller_record
WHERE erasure_time_limit IS NULL OR security_measures IS NULL;

-- Processor records with an outside-EEA transfer but no safeguard
SELECT id, controller_name, transfer_country
FROM gdpr_ropa_processor_record
WHERE outside_eea_transfer = 1
  AND (transfer_safeguard IS NULL OR transfer_safeguard = '');

-- Subprocessors used for a controller but missing a safeguard for outside-EEA transfers
SELECT id, controller_record_id, vendor_name, country
FROM gdpr_ropa_subprocessor
WHERE outside_eea = 1 AND (transfer_safeguard IS NULL OR transfer_safeguard = '');

-- Required field checks that failed or were never performed for a record
SELECT r.id, f.field_key, f.citation, f.present
FROM gdpr_ropa_controller_record r
LEFT JOIN gdpr_ropa_field_check f
  ON f.record_id = r.id AND f.record_role = 'controller'
WHERE f.id IS NULL OR f.present = 0;

-- Records whose review date has passed
SELECT id, entity_name, next_review_on
FROM gdpr_ropa_controller_record
WHERE julianday(next_review_on) < julianday('now');

-- Open drift older than 90 days
SELECT id, artifact_ref, finding, detected_on
FROM gdpr_ropa_drift
WHERE status = 'open'
  AND julianday(detected_on) < julianday('now', '-90 days');

-- Records with no recorded reviewer sign-off
SELECT r.id, r.entity_name
FROM gdpr_ropa_controller_record r
WHERE NOT EXISTS (
  SELECT 1 FROM gdpr_ropa_signoff s
  WHERE s.record_id = r.id AND s.record_role = 'controller' AND s.outcome = 'approved'
);
```

```bash
# Render the current controller register with owners and review dates
npx wrangler d1 execute DB --command \
  "SELECT id, entity_name, owner_team, last_reviewed_on, next_review_on FROM gdpr_ropa_controller_record ORDER BY next_review_on"
```

## Related

- [Data Classification Policy](data-classification-policy.md)
- [Vendor Security Assessment](vendor-security-assessment.md)
- [GDPR International Transfers Schrems II](gdpr-international-transfers-schrems2.md)
- [GDPR Article 35 DPIA High-Risk Processing Workers](gdpr-article-35-dpia-high-risk-processing-workers.md)
- [GDPR Data Processor Agreement Audit D1](gdpr-data-processor-agreement-audit-d1.md)
- [GDPR DPO Role Requirements](gdpr-dpo-role-requirements.md)
- [Digital Omnibus 2026 GDPR AI Act Reform](digital-omnibus-2026-gdpr-ai-act-reform.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Omnibus IV Regulation PE-CONS 49/26 (amending Article 30(5) GDPR), Council document: https://data.consilium.europa.eu/doc/document/PE-49-2026-REV-1/en/pdf
- Council of the EU press release, 11 December 2026: https://www.consilium.europa.eu/en/press/press-releases/2026/12/11/simplification-council-greenlights-new-laws-to-support-growing-businesses-and-fast-track-digitalisation/
- EDPB endorsed WP29 guidelines: https://www.edpb.europa.eu/endorsed-wp29-guidelines_en
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
