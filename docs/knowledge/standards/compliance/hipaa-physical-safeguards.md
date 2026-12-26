# hipaa-physical-safeguards

**Issue:** Implementing HIPAA Security Rule physical safeguards (45 CFR 164.310)
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against 45 CFR Parts 160 and 164, in particular 45 CFR 164.306, 164.310, 164.312 and 164.316, HHS OCR guidance, and the current rulemaking status as of 26 December 2026.

Earlier revisions called the physical safeguards "four required standards" without distinguishing their Required and Addressable implementation specifications, stated that cloud customers simply inherit physical controls from the cloud provider, presented FileVault/BitLocker, MDM enrollment and NIST SP 800-88 sanitization certificates as mandatory legal requirements, required "cable locks, office door locks, clear desk" as if the rule specified them, and repeated a "written procedures" audit claim without the underlying standard. Corrected positions:

- **Four standards with mixed implementation specifications**: 45 CFR 164.310(a) Facility Access Controls has addressable specifications for contingency operations, facility security plan, access control and validation procedures, and maintenance records; 164.310(b) Workstation Use and 164.310(c) Workstation Security are standards without separately lettered implementation specifications; 164.310(d)(1) is the Device and Media Controls standard, with required specifications in 164.310(d)(2) for Disposal and Media Re-use and addressable specifications for Accountability and Data Backup and Storage. Standards are required; addressable specifications require the 164.306(d)(3) assessment, implementation where reasonable and appropriate, or a documented rationale plus an equivalent alternative where reasonable.
- **Cloud physical security is not automatically "inherited"**: 164.310 applies to a covered entity or business associate with respect to the facilities and systems it operates. Where ePHI is hosted by a cloud provider that acts as a business associate, the provider is responsible for physical safeguards in its own data centers under its Security Rule obligations and the BAA, while the covered entity remains responsible for selecting and monitoring the vendor, evaluating the shared-responsibility allocation, and applying physical safeguards to its own offices, workstations, devices and media. There is no regulatory "inheritance" rule that eliminates the customer's risk analysis, contract or endpoint obligations.
- **The rule does not name FileVault, BitLocker, MDM or NIST SP 800-88**: encryption of ePHI at rest is an addressable implementation specification in 164.312(a)(2)(iv), not a physical safeguard requirement. Device encryption and mobile-device management are reasonable risk-based controls for workstations and portable devices, and OCR/NIST guidance recommends media sanitization practices, but 164.310(d)(2)(i) requires policies and procedures addressing final disposition of ePHI and/or hardware/media; it does not itself mandate a particular product or sanitization standard. A certificate of destruction is useful evidence, not a quoted regulatory requirement.
- **Workstation use and security are required outcomes**: 164.310(b) requires policies specifying the proper functions, manner of performance and physical surroundings of workstation classes that can access ePHI; 164.310(c) requires physical safeguards for all workstations that access ePHI to restrict access to authorized users. Cable locks, privacy screens, clean-desk rules, locked doors and screen lock behavior are implementation examples within a risk-based workstation policy, not statutory wording. Remote and work-from-home arrangements need documented policies and risk controls.
- **Device and media controls cover the full lifecycle**: 164.310(d)(1) requires policies governing receipt and removal of hardware and electronic media containing ePHI into and out of a facility and movement within it. Disposal (d)(2)(i) and media re-use (d)(2)(ii) are required; accountability records for movements and responsible persons (d)(2)(iii) and creating a retrievable exact copy before moving equipment (d)(2)(iv) are addressable. Track media and devices, sanitize or destroy before disposal/re-use, and document the disposition method and verification.
- **No "MDM mandatory" or "BYOD prohibited" rule**: the rule does not mandate MDM enrollment or ban personal devices. If BYOD or remote work can access ePHI, include those endpoints in the risk analysis and apply proportionate physical and technical controls, such as device encryption, screen lock, remote wipe, segmentation or a documented restriction.
- **Facility access controls cover the physical environment**: 164.310(a) requires policies and procedures to limit physical access to electronic information systems and the facilities housing them while allowing properly authorized access. The addressable specifications address contingency operations for disaster recovery/emergency mode, facility security plans, role-based access validation including visitor control and control of access to software programs for testing and revision, and maintenance records. Document who enters sensitive areas, why, and how access is revoked.
- **Portable media and printers are risk-scoped**: removable drives, backup tapes, loaner laptops, mobile phones and shared printers that handle ePHI should be included in the device/media and workstation analysis. The rule does not literally ban thumb drives or shared printers; a documented prohibition or encryption/tracking control is a risk-based decision.
- **Documentation and retention**: written policies and procedures and required records (for example, maintenance records where maintained as documentation) are subject to 164.316(a), (b), including availability, periodic updates and six-year retention of documentation required by Subpart C. Physical safeguards do not have a separate fixed audit-review interval.
- **Current rulemaking**: the January 2025 Security Rule proposal (90 FR 898) remained proposed as of 26 December 2026 and did not become the November 2026 Privacy Rule final rule (91 FR 74848, effective 19 January 2027, compliance 19 July 2027).
- **Code and evidence**: replaced the prose checklist with a D1 schema for facility access events, workstation inventory, media disposal records and physical maintenance records; TypeScript validation and disposition helpers; Verification SQL, relative Related links and official sources.

## Symptom / Use-case

A healthcare SaaS has employees and contractors working from offices and homes, a small server closet, loaner laptops, encrypted backups and a cloud provider running its production database. The security questionnaire asks for "physical safeguards" and the team only has a provider's SOC 2 report. Nobody has a facility access log, a workstation class list, a device/media disposal record or maintenance records for the server closet. The team needs a scope that distinguishes the provider's data centers from its own facilities and endpoints, and evidence of the required policies and addressable decisions.

The platform needs a schema-backed physical-safeguard register covering facility access, workstation classification, device and media disposition, and maintenance, with a documented rationale for any addressable specification not implemented.

## Context

Key requirements in force on 26 December 2026:

- **45 CFR 164.306(a), (d)**: general confidentiality, integrity and availability requirements; Required/Addressable implementation specification assessment.
- **45 CFR 164.310(a)**: Facility Access Controls — contingency operations, facility security plan, access control and validation, maintenance records (all addressable specifications).
- **45 CFR 164.310(b), (c)**: Workstation Use and Workstation Security standards.
- **45 CFR 164.310(d)**: Device and Media Controls — Disposal and Media Re-use required; Accountability and Data Backup and Storage addressable.
- **45 CFR 164.312(a)(2)(iv), (e)(2)(ii)**: encryption/decryption at rest and transmission encryption are addressable technical specifications; do not attribute them to 164.310.
- **45 CFR 164.316(a), (b)**: written policies and procedures, documentation, availability, updates and six-year retention for documentation required by Subpart C.
- **45 CFR 164.308(a)(1), (a)(7)**: risk analysis/risk management and contingency planning, including backups and disaster recovery.
- **Cloud provider relationship**: a cloud provider that creates, receives, maintains or transmits ePHI on behalf of a covered entity is generally a business associate under 45 CFR 160.103 and 164.502(e); the BAA and risk analysis allocate operational responsibilities, but regulatory accountability is not "inherited".
- **Current rulemaking**: Security Rule proposal 90 FR 898 (6 January 2025) not final as of 26 December 2026; Privacy Rule final rule 91 FR 74848 (19 November 2026), effective 19 January 2027 with compliance 19 July 2027.

## 1. Schema — Facility Access, Workstations, Media and Maintenance

```sql
-- migrations/0001_hipaa_physical.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS facility_access_events (
  id             TEXT PRIMARY KEY,
  facility_ref   TEXT NOT NULL CHECK (length(trim(facility_ref)) > 0),
  zone_code      TEXT NOT NULL CHECK (length(trim(zone_code)) > 0),
  person_ref     TEXT NOT NULL CHECK (length(trim(person_ref)) > 0),
  direction      TEXT NOT NULL CHECK (direction IN ('entry', 'exit', 'visit', 'denied')),
  purpose        TEXT NOT NULL CHECK (length(trim(purpose)) > 0),
  escorted_by    TEXT,
  occurred_at    INTEGER NOT NULL CHECK (occurred_at > 0),
  created_at     INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_facility_access_zone_time
  ON facility_access_events(facility_ref, zone_code, occurred_at DESC);

CREATE TABLE IF NOT EXISTS workstation_inventory (
  id                   TEXT PRIMARY KEY,
  asset_ref            TEXT NOT NULL UNIQUE CHECK (length(trim(asset_ref)) > 0),
  workstation_class    TEXT NOT NULL CHECK (workstation_class IN ('fixed', 'mobile', 'shared', 'server_console')),
  location_ref         TEXT NOT NULL CHECK (length(trim(location_ref)) > 0),
  ephi_access          INTEGER NOT NULL CHECK (ephi_access IN (0, 1)),
  physical_controls    TEXT NOT NULL CHECK (length(trim(physical_controls)) > 0),
  encrypted_at_rest    INTEGER NOT NULL CHECK (encrypted_at_rest IN (0, 1)),
  encryption_decision  TEXT NOT NULL CHECK (length(trim(encryption_decision)) > 0),
  last_reviewed_at     INTEGER NOT NULL CHECK (last_reviewed_at > 0),
  created_at           INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_workstation_inventory_ephi
  ON workstation_inventory(ephi_access, workstation_class);

CREATE TABLE IF NOT EXISTS media_disposal_records (
  id              TEXT PRIMARY KEY,
  asset_ref       TEXT NOT NULL CHECK (length(trim(asset_ref)) > 0),
  media_type      TEXT NOT NULL CHECK (media_type IN ('disk', 'tape', 'phone', 'usb', 'paper', 'other')),
  disposition     TEXT NOT NULL CHECK (disposition IN ('destroyed', 'sanitized_reused', 'returned', 'archived')),
  method_summary  TEXT NOT NULL CHECK (length(trim(method_summary)) > 0),
  verification    TEXT NOT NULL CHECK (length(trim(verification)) > 0),
  disposed_at     INTEGER NOT NULL CHECK (disposed_at > 0),
  witnessed_by    TEXT,
  created_at      INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_media_disposal_time
  ON media_disposal_records(disposed_at DESC);

CREATE TABLE IF NOT EXISTS physical_maintenance_records (
  id              TEXT PRIMARY KEY,
  facility_ref    TEXT NOT NULL CHECK (length(trim(facility_ref)) > 0),
  component_ref   TEXT NOT NULL CHECK (length(trim(component_ref)) > 0),
  work_summary    TEXT NOT NULL CHECK (length(trim(work_summary)) > 0),
  performed_at    INTEGER NOT NULL CHECK (performed_at > 0),
  performed_by    TEXT NOT NULL CHECK (length(trim(performed_by)) > 0),
  created_at      INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_physical_maintenance_facility
  ON physical_maintenance_records(facility_ref, performed_at DESC);
```

`workstation_inventory.encryption_decision` records the addressable-specification rationale because encryption at rest is a technical safeguard under 164.312(a)(2)(iv), not a separate physical-safeguard mandate. `media_disposal_records.method_summary` records the chosen disposal or sanitization method (for example, physical destruction, cryptographic erase or vendor sanitization consistent with the risk analysis) and `verification` records the evidence, rather than claiming a single mandated product.

## 2. TypeScript — Facility, Workstation, Media and Maintenance Records

```typescript
// src/hipaa/physical.ts
export interface Env {
  DB: D1Database;
}

function requireText(value: string, field: string, maxLength = 500): string {
  const trimmed = value.trim();
  if (!trimmed || trimmed.length > maxLength) {
    throw new Error(`${field} must be between 1 and ${maxLength} characters`);
  }
  return trimmed;
}

function requireTimestamp(value: number, field: string): number {
  if (!Number.isInteger(value) || value <= 0) {
    throw new Error(`${field} must be a positive Unix timestamp`);
  }
  return value;
}

export async function recordFacilityAccess(
  env: Env,
  input: {
    facilityRef: string;
    zoneCode: string;
    personRef: string;
    direction: 'entry' | 'exit' | 'visit' | 'denied';
    purpose: string;
    escortedBy: string | null;
    occurredAt: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO facility_access_events
       (id, facility_ref, zone_code, person_ref, direction, purpose,
        escorted_by, occurred_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      requireText(input.facilityRef, 'facilityRef'),
      requireText(input.zoneCode, 'zoneCode', 100),
      requireText(input.personRef, 'personRef'),
      input.direction,
      requireText(input.purpose, 'purpose'),
      input.escortedBy ? input.escortedBy.trim() : null,
      requireTimestamp(input.occurredAt, 'occurredAt'),
    )
    .run();
  return id;
}

export async function registerWorkstation(
  env: Env,
  input: {
    assetRef: string;
    workstationClass: 'fixed' | 'mobile' | 'shared' | 'server_console';
    locationRef: string;
    ephiAccess: boolean;
    physicalControls: string;
    encryptedAtRest: boolean;
    encryptionDecision: string;
    lastReviewedAt: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO workstation_inventory
       (id, asset_ref, workstation_class, location_ref, ephi_access,
        physical_controls, encrypted_at_rest, encryption_decision, last_reviewed_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      requireText(input.assetRef, 'assetRef'),
      input.workstationClass,
      requireText(input.locationRef, 'locationRef', 300),
      input.ephiAccess ? 1 : 0,
      requireText(input.physicalControls, 'physicalControls', 1000),
      input.encryptedAtRest ? 1 : 0,
      requireText(input.encryptionDecision, 'encryptionDecision', 1000),
      requireTimestamp(input.lastReviewedAt, 'lastReviewedAt'),
    )
    .run();
  return id;
}

export async function recordMediaDisposal(
  env: Env,
  input: {
    assetRef: string;
    mediaType: 'disk' | 'tape' | 'phone' | 'usb' | 'paper' | 'other';
    disposition: 'destroyed' | 'sanitized_reused' | 'returned' | 'archived';
    methodSummary: string;
    verification: string;
    disposedAt: number;
    witnessedBy: string | null;
  },
): Promise<string> {
  if (input.disposition === 'destroyed' && !input.verification.trim()) {
    throw new Error('destruction requires verification evidence');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO media_disposal_records
       (id, asset_ref, media_type, disposition, method_summary,
        verification, disposed_at, witnessed_by)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      requireText(input.assetRef, 'assetRef'),
      input.mediaType,
      input.disposition,
      requireText(input.methodSummary, 'methodSummary', 1000),
      requireText(input.verification, 'verification', 1000),
      requireTimestamp(input.disposedAt, 'disposedAt'),
      input.witnessedBy ? input.witnessedBy.trim() : null,
    )
    .run();
  return id;
}
```

Access events record a `person_ref` from the identity system rather than a full name or badge number where possible. Media disposition records the method and verification evidence; for sanitized re-use, attach the sanitization report or ticket reference in records management rather than pasting device contents into D1.

## 3. Verification

```sql
-- 1. Facility access events in the last 7 days with denied or escorted visits.
SELECT facility_ref, zone_code, person_ref, direction,
       datetime(occurred_at, 'unixepoch') AS occurred_utc, escorted_by, purpose
  FROM facility_access_events
 WHERE occurred_at >= unixepoch('now') - 604800
   AND (direction IN ('denied', 'visit') OR escorted_by IS NOT NULL)
 ORDER BY occurred_at DESC
 LIMIT 100;

-- 2. ePHI workstations whose review is stale or whose encryption decision is missing.
SELECT asset_ref, workstation_class, location_ref,
       datetime(last_reviewed_at, 'unixepoch') AS reviewed_utc,
       encrypted_at_rest, encryption_decision
  FROM workstation_inventory
 WHERE ephi_access = 1
   AND (last_reviewed_at <= unixepoch('now') - 31536000
        OR length(trim(encryption_decision)) = 0)
 ORDER BY last_reviewed_at ASC;

-- 3. Media disposals without witness or verification in the last year.
SELECT asset_ref, media_type, disposition,
       datetime(disposed_at, 'unixepoch') AS disposed_utc,
       verification, witnessed_by
  FROM media_disposal_records
 WHERE disposed_at >= unixepoch('now') - 31536000
   AND (length(trim(verification)) = 0 OR witnessed_by IS NULL)
 ORDER BY disposed_at DESC;

-- 4. Media reuse counts by disposition and media type.
SELECT media_type, disposition, COUNT(*) AS records
  FROM media_disposal_records
 GROUP BY media_type, disposition
 ORDER BY media_type, disposition;

-- 5. Recent physical maintenance records for ePHI areas.
SELECT facility_ref, component_ref, work_summary,
       datetime(performed_at, 'unixepoch') AS performed_utc, performed_by
  FROM physical_maintenance_records
 ORDER BY performed_at DESC
 LIMIT 50;
```

## Anti-patterns

- **Assuming the cloud provider's SOC 2 report is your physical safeguard program** — the provider's data center controls are its responsibility under the BAA and the Security Rule; your offices, workstations, devices, media and risk analysis remain yours, and the shared-responsibility allocation must be documented and reviewed.
- **Treating FileVault, BitLocker, MDM or NIST SP 800-88 as explicitly mandated by 164.310** — they can be reasonable controls, but the rule requires the 164.310 standards, and encryption is an addressable technical specification at 164.312(a)(2)(iv). Record the risk-based decision and equivalent alternative where applicable.
- **Ignoring BYOD, remote work or shared printers** — any device or shared output path that can access or print ePHI belongs in the physical/technical risk analysis; apply proportionate controls or document a restriction.
- **Disposing of disks, phones or backups without a record** — required Disposal and Media Re-use specifications need procedures and evidence: asset reference, method, date, verification and responsible person.
- **Tracking equipment movements with no accountability record** — Accountability is addressable, but without an asset register you cannot show whether a lost device or moved backup tape contained ePHI.
- **Keeping a facility access spreadsheet with names and no removal process** — use identity references where practical, restrict access, define retention and remove or anonymize records at the end of their lifecycle.
- **Writing policies with no review date** — 164.316(b)(2)(iii) requires periodic review and updates in response to environmental or operational changes; the January 2026 office move or new closet is a trigger to review the facility plan.
- **Using "addressable" as a silent skip** — assess each addressable specification (contingency operations, facility security plan, access validation, maintenance records, accountability, data backup before movement) and record the decision under 164.306(d)(3).
- **Putting a second copy of ePHI on unencrypted personal devices during remote work** — use encrypted workstations, screen locks and approved storage; the physical safeguard analysis should address loss and theft scenarios.
- **Confusing policy wording with mechanisms** — the rule expects implemented policies and procedures, not just a statement in a handbook; retain evidence of access reviews, maintenance, workstation inventories and disposal.

## Gotchas

- **Workstation Use vs Workstation Security**: 164.310(b) is about policies specifying proper functions, manner of performance and physical surroundings for each workstation class; 164.310(c) is about physical safeguards restricting access to authorized users. A workstation policy should cover both, together with the technical access controls in 164.312(a).
- **Device disposal applies to electronic media and hardware**: final disposition includes ePHI and the hardware/media on which it is stored. "Overwrite with zeros" may not be adequate for all media; choose a method consistent with your risk analysis, media type and vendor, and record verification.
- **Media re-use is separate from disposal**: removing ePHI before media is made available for re-use is a required specification; a record that says "reformatted" without verification is weak evidence.
- **Cloud provider as business associate**: where the provider stores or maintains ePHI, it is generally a business associate and needs a BAA; if a service is purely a transmission conduit, document why. Do not rely on marketing labels; map the actual data flows.
- **Facility access includes visitors and service technicians**: use escort and validation procedures for visitors, maintenance staff and cleaners who enter ePHI areas; maintenance records help show that physical security components were not bypassed.
- **The rule has no fixed physical-review cadence**: set a documented review frequency (for example, annual asset and facility review) and trigger review after moves, renovations, new ePHI locations, lost devices or security incidents.
- **Six-year documentation retention**: 164.316(b)(2)(i) applies to documentation required by Subpart C; align facility, workstation and access records schedules with that rule, state law, litigation holds and operational needs, and avoid keeping unnecessary personal data in logs.
- **2025 Security Rule proposal status**: the proposed 90 FR 898 rule would add more explicit requirements (including more mandatory controls and 72-hour restoration), but it remained proposed as of 26 December 2026. The 2026 final rule at 91 FR 74848 amended the Privacy Rule, not 164.310.
- **D1 is not physical security**: a hosted database removes server-room concerns from your office but does not eliminate workstation, endpoint, backup-media and personnel-access risks at your own locations.
- **Proposed changes are not current law**: build to the current 164.310 structure and track the Unified Agenda (RIN 0945-AA22) rather than assuming the final Security Rule.

## Related

- [HIPAA Compliance](hipaa-compliance.md)
- [HIPAA Administrative Safeguards](hipaa-administrative-safeguards.md)
- [HIPAA Technical Safeguards](hipaa-technical-safeguards.md)
- [HIPAA PHI Handling](hipaa-phi-handling.md)
- [HIPAA Audit Controls](hipaa-audit-controls.md)
- [HIPAA Breach Notification Workflow on Cloudflare Workers](hipaa-breach-notification-workers.md)
- [GLBA Safeguards Rule 2023](glba-safeguards-rule-2023-cloudflare-workers.md)

## Sources

- 45 CFR Part 164 Subpart C, Security Standards: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C
- 45 CFR Part 164 Subpart E, Privacy Rule: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-E
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Security Rule guidance: https://www.hhs.gov/hipaa/for-professionals/security/guidance/index.html
- HHS HIPAA Covered Entities and Business Associates: https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html
- Federal Register, HIPAA Privacy Rule final rule (91 FR 74848, 19 November 2026): https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23429.htm
- Federal Register, proposed HIPAA Security Rule update (90 FR 898, 6 January 2025): https://www.federalregister.gov/documents/2025/01/06/2024-30983/hipaa-security-rule-to-strengthen-the-cybersecurity-of-electronic-protected-health-information
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
