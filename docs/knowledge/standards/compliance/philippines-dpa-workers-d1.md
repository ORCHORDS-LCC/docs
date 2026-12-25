# Philippines Data Privacy Act Compliance on Cloudflare Workers and D1

- **Date:** 2026-08-22
- **Author:** example.com
- **Status:** production

## Status correction

Earlier revisions of this card stated that non-compliance exposes the platform to "fines up to
PHP 5 million per violation", that the NPC's 2023 IRR update tightened consent standards and
required a Privacy Management Programme under NPC Circular 16-01, that a DPO is required for
entities handling data of 250 individuals or any sensitive personal information, that the
rights router handled all five rights, that the DPA applies to entities that "employ Philippine
nationals", that sensitive personal information (SPI) includes biometrics and financial
records with "explicit written consent" as the only basis, and that affected data subjects
must be notified "without undue delay". Corrected on 2026-12-25 against RA 10173, its IRR, and
NPC circulars and advisories:

- **Penalties (DPA ss.25–36):** penalties are graduated and specific. Section 25(a) imposes
  1–3 years and a fine of PHP 500,000–2,000,000 for unauthorised processing of personal
  information; s.25(b) 3–6 years and PHP 500,000–4,000,000 for SPI; s.28 imposes 2–7 years and
  PHP 500,000–2,000,000 for processing SPI for unauthorised purposes; s.33 3–6 years and
  PHP 1,000,000–5,000,000 for a combination or series of acts; s.34 extends liability to
  responsible officers of juridical persons; s.35 applies the maximum penalty where at least
  100 persons are harmed. There is no blanket "PHP 5 million per violation".
- **IRR and PMP/PIA:** the IRR of RA 10173 was promulgated on 24 August 2016 (effective 15 days
  after publication) and the NPC publishes an "as amended" consolidated text. The earlier
  claim that a 2023 IRR update tightened consent standards is withdrawn. Privacy management
  programme (PMP) and privacy impact assessment (PIA) duties come from NPC Circular 2023-06
  (1 December 2023, effective 30 March 2024, 12-month transitory period), which repealed NPC
  Circular 16-01: s.4(E) requires a PMP and s.5 requires a PIA for every processing system
  involving personal data. The PIA need not be submitted to the NPC but must be available on
  request. NPC Circular 2026-01 (24 November 2026) updates the PIA guidelines, effective 15
  calendar days after newspaper publication with a 120-day transitory period, modifying
  ss.4(D), 5 and the second sentence of s.7 of Circular 2023-06 and superseding NPC Advisory
  2017-03.
- **DPO and registration:** every PIC and PIP must designate a DPO (IRR Rule VI s.26(a); NPC
  Advisory 2017-01). Registration is separate and only applies to covered entities under NPC
  Circular 2022-04 s.5: 250 or more employees; SPI of 1,000 or more individuals; processing
  likely to pose a risk to data subjects' rights and freedoms; or a government agency or
  instrumentality. A DPS involving automated decision-making or profiling must always be
  registered (s.5(A)). Register the inaugural DPO/DPS via NPCRS
  (https://npcregistration.privacy.gov.ph/) within **20 days** of commencement or appointment;
  minor amendments and DPO changes within **10 days**; one DPO per entity (s.8). The 250-person
  figure is a registration threshold, not the DPO trigger. The earlier "register within 30
  days" claim is withdrawn.
- **Rights:** DPA s.16(a)–(f) provides the rights to be informed, furnished with information,
  access, rectification, erasure/blocking, and damages; s.18 provides data portability; the
  right to object is in IRR Rule VIII s.34(b). The NPC lists seven rights (informed, object,
  access, rectification, erasure/blocking, damages, portability). The previous list omitted
  the right to damages and said the router handled all five; the router now covers access,
  rectification, erasure, portability and objection, with the informed right delivered through
  the privacy notice and damages through a complaint or claim channel.
- **Extraterritorial scope:** DPA s.4, s.6 and IRR Rule II s.4 apply where the entity is found
  or established in the Philippines; the act relates to personal information of a Philippine
  citizen or resident; processing is done in the Philippines; or the entity has a link such as
  equipment located in the Philippines, an office/branch/agency, a contract entered in the
  Philippines, central management and control in the Philippines, parent or affiliate access,
  carrying on business, or collecting/holding personal information in the Philippines.
  "Employing Philippine nationals" is not a statutory test and is removed.
- **SPI (DPA s.3(l), s.13):** SPI is (1) race, ethnic origin, marital status, age, color, and
  religious, philosophical or political affiliations; (2) health, education, genetic or sexual
  life, or proceedings for an offence, disposal of proceedings or sentence; (3) government-
  issued identifiers including social security numbers, health records, licences and tax
  returns; or (4) data declared classified by executive order or act of Congress. Biometrics
  and financial records are not enumerated in s.3(l). Processing SPI is allowed only under
  s.13(a)–(f): prior purpose-specific consent, existing law, life/health, noncommercial public
  organisations (with prior consent), medical treatment, or legal claims/public authority.
  Consent is evidenced by written, electronic or recorded means (s.3(b)); s.13(a) does not
  require a particular written form.
- **Breach notification (IRR s.38; NPC Circular 16-03):** notification to the Commission and
  affected data subjects is required within **72 hours** of knowledge of or reasonable belief
  in a breach, and only when all three s.11 conditions are met: the breach involves SPI or
  information usable to enable identity fraud; there is reason to believe the information was
  acquired by an unauthorised person; and the acquisition is likely to give rise to a real risk
  of serious harm. The full breach report follows within 5 days unless the Commission allows
  longer; data subjects are notified individually in writing or by electronic means within
  72 hours unless the Commission approves postponement or an alternative. "Without undue
  delay" is withdrawn.
- **Withdrawal and objection:** under IRR Rule VIII s.34(b), when a data subject objects or
  withholds consent the PIC stops processing unless the data is needed under a subpoena, for
  obvious purposes (including contract/service or employment), or under a legal obligation.
  Erasure/blocking is available where consent is withdrawn or objection made and there is no
  other legal ground or overriding legitimate interest (s.34(e)(4)(d)). Withdrawal does not
  automatically trigger deletion of all data.

## Symptom / Use-case

example project reaches Filipino users whose personal information is protected by Republic Act
10173, the Data Privacy Act of 2012 (DPA), enforced by the National Privacy Commission (NPC).
Non-compliance exposes the platform and its responsible officers to graduated criminal
penalties under DPA ss.25–36, and to administrative sanctions. The NPC requires lawful
processing under s.12 (or s.13 for SPI), DPO designation, registration for covered entities
under NPC Circular 2022-04, a privacy management programme and PIA under NPC Circular 2023-06,
and breach notification under NPC Circular 16-03.

## Context

- **Scope (DPA s.4, s.6; IRR Rule II s.4):** applies to processing by entities found or
  established in the Philippines, processing relating to a Philippine citizen or resident,
  processing done in the Philippines, or entities with listed links to the Philippines (for
  example equipment, an office/branch/agency, a contract entered in the Philippines, central
  management and control, a parent/affiliate with access, carrying on business, or
  collecting/holding data in the Philippines). It is not limited to entities employing
  Philippine nationals.
- **Lawful processing (s.12):** consent; contract performance or steps at the subject's
  request; legal obligation; vital interests including life and health; public interest or
  public authority; or legitimate interests not overriding fundamental rights.
- **SPI (s.3(l)):** the four statutory categories above; processing grounds are s.13(a)–(f).
- **Rights (s.16, s.18; IRR Rule VIII s.34):** informed, object, access, rectification,
  erasure/blocking, damages, and portability.
- **DPO and registration:** DPO for all PICs/PIPs (IRR s.26(a)); registration only for covered
  entities (Circular 2022-04 s.5), through NPCRS within 20 days.
- **PMP and PIA:** Circular 2023-06 s.4(E) and s.5; PIA retained, not filed. Circular 2026-01
  updates the PIA methodology.
- **Breach:** Circular 16-03 s.11 three-limb test; 72 hours to the Commission and data
  subjects; full report within 5 days.
- **Penalties:** DPA ss.25–36; corporate officers may be liable (s.34); maximum penalties where
  at least 100 persons are harmed (s.35).

## Lawful Basis and Consent Mechanics

Section 12 of the DPA enumerates six lawful criteria for processing personal information;
consent (s.12(a)) is one common basis for social platforms. Consent must be evidenced by
written, electronic or recorded means (s.3(b)). The example project Worker records consent
with a structured evidence object, and separately records objections under IRR Rule VIII
s.34(b).

```typescript
// worker/ph-dpa-consent.ts
export type DpaLawfulBasis =
  | "consent"               // s.12(a)
  | "contract"              // s.12(b)
  | "legal_obligation"      // s.12(c)
  | "vital_interests"       // s.12(d)
  | "public_interest"       // s.12(e)
  | "legitimate_interests"; // s.12(f)

export interface DpaConsentEvidence {
  subjectRef: string;
  purposeCode: string;
  lawfulBasis: DpaLawfulBasis;
  consentText: string;        // exact wording shown to user
  consentTextHash: string;    // SHA-256 of consentText for tamper-evidence
  consentedAt: number;
  channel: "web" | "mobile" | "api" | "recorded";
  ipHash: string;
  withdrawnAt: number | null;
}

export async function recordDpaConsent(
  db: D1Database,
  evidence: DpaConsentEvidence,
): Promise<void> {
  await db
    .prepare(
      `INSERT INTO ph_dpa_consents
         (subject_ref, purpose_code, lawful_basis, consent_text, consent_text_hash,
          consented_at, channel, ip_hash, withdrawn_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
       ON CONFLICT (subject_ref, purpose_code)
       DO UPDATE SET
         lawful_basis       = excluded.lawful_basis,
         consent_text       = excluded.consent_text,
         consent_text_hash  = excluded.consent_text_hash,
         consented_at       = excluded.consented_at,
         channel            = excluded.channel,
         ip_hash            = excluded.ip_hash,
         withdrawn_at       = NULL`,
    )
    .bind(
      evidence.subjectRef,
      evidence.purposeCode,
      evidence.lawfulBasis,
      evidence.consentText,
      evidence.consentTextHash,
      evidence.consentedAt,
      evidence.channel,
      evidence.ipHash,
      evidence.withdrawnAt,
    )
    .run();
}

export async function withdrawConsent(
  db: D1Database,
  subjectRef: string,
  purposeCode: string,
): Promise<void> {
  await db
    .prepare(
      `UPDATE ph_dpa_consents
          SET withdrawn_at = ?
        WHERE subject_ref = ? AND purpose_code = ? AND withdrawn_at IS NULL`,
    )
    .bind(Date.now(), subjectRef, purposeCode)
    .run();
}
```

## Data Subject Rights Implementation

Sections 16 and 18 of the DPA, read with IRR Rule VIII s.34, provide the rights to be informed,
to object, to access, to rectification, to erasure/blocking, to damages, and to data
portability. The router below handles access, rectification, erasure, portability and
objection; the informed right is delivered by the privacy notice, and damages claims go
through the complaint or claim channel.

```typescript
// worker/ph-dpa-rights.ts
export async function handleDpaRightsRequest(
  request: Request,
  db: D1Database,
  subjectRef: string,
): Promise<Response | null> {
  const url = new URL(request.url);

  // Right to Access (s.16(c))
  if (request.method === "GET" && url.pathname === "/ph-dpa/access") {
    const [profile, posts, consents] = await Promise.all([
      db.prepare("SELECT * FROM user_profiles WHERE subject_ref = ?").bind(subjectRef).first(),
      db.prepare("SELECT post_id, created_at FROM posts WHERE subject_ref = ?").bind(subjectRef).all(),
      db.prepare("SELECT purpose_code, lawful_basis, consented_at FROM ph_dpa_consents WHERE subject_ref = ?")
        .bind(subjectRef).all(),
    ]);
    return Response.json({ profile, posts: posts.results, consents: consents.results });
  }

  // Right to Rectification (s.16(d))
  if (request.method === "PATCH" && url.pathname === "/ph-dpa/rectify") {
    const { field, value } = await request.json<{ field: string; value: string }>();
    const ALLOWED = new Set(["display_name", "bio"]);
    if (!ALLOWED.has(field)) return new Response("Not rectifiable", { status: 422 });
    await db.prepare(`UPDATE user_profiles SET ${field} = ? WHERE subject_ref = ?`)
      .bind(value, subjectRef).run();
    return Response.json({ rectified: field });
  }

  // Right to Erasure / Blocking (s.16(e))
  if (request.method === "DELETE" && url.pathname === "/ph-dpa/erase") {
    await db.batch([
      db.prepare("DELETE FROM posts WHERE subject_ref = ?").bind(subjectRef),
      db.prepare("DELETE FROM user_profiles WHERE subject_ref = ?").bind(subjectRef),
      db.prepare("UPDATE ph_dpa_consents SET withdrawn_at = ? WHERE subject_ref = ?")
        .bind(Date.now(), subjectRef),
    ]);
    return new Response(null, { status: 204 });
  }

  // Right to Data Portability (s.18)
  if (request.method === "GET" && url.pathname === "/ph-dpa/portability") {
    const posts = await db
      .prepare("SELECT post_id, content_hash, created_at FROM posts WHERE subject_ref = ?")
      .bind(subjectRef).all();
    const export_ = {
      format: "application/json",
      generatedAt: new Date().toISOString(),
      regulation: "RA 10173 s.18",
      data: posts.results,
    };
    return new Response(JSON.stringify(export_), {
      headers: { "Content-Type": "application/json" },
    });
  }

  // Right to Object (IRR Rule VIII s.34(b)) — record the objection; stop processing
  // unless a s.34(b) exception (subpoena, obvious purposes, legal obligation) applies.
  if (request.method === "POST" && url.pathname === "/ph-dpa/object") {
    const { purposeCode } = await request.json<{ purposeCode: string }>();
    await db
      .prepare(
        `INSERT INTO ph_dpa_objections (subject_ref, purpose_code, objected_at)
         VALUES (?, ?, ?)
         ON CONFLICT (subject_ref, purpose_code)
         DO UPDATE SET objected_at = excluded.objected_at`,
      )
      .bind(subjectRef, purposeCode, Date.now())
      .run();
    return Response.json({
      objected: purposeCode,
      note: "PIC must stop processing for this purpose unless IRR Rule VIII s.34(b) exception applies",
    });
  }

  return null; // Not a DPA rights path
}
```

## Sensitive Personal Information Controls

Section 13 of the DPA prohibits processing SPI except under s.13(a)–(f). The statutory SPI
categories are those in s.3(l); biometrics and financial records are not enumerated there.
example project must flag and gate SPI collection against the statutory categories and record
the applicable s.13 basis.

```typescript
// worker/ph-dpa-spi.ts
export const SPI_FIELDS = new Set([
  "race", "ethnic_origin", "marital_status", "age", "color",
  "religious_affiliation", "philosophical_affiliation", "political_affiliation",
  "health", "education", "genetic_data", "sexual_life",
  "offense_proceedings", "government_issued_id",
]) as ReadonlySet<string>;

export function containsSpi(data: Record<string, unknown>): boolean {
  return Object.keys(data).some((k) => SPI_FIELDS.has(k));
}

export type SpiBasis =
  | "consent"                // s.13(a) — prior, purpose-specific consent
  | "existing_law"           // s.13(b)
  | "life_health"            // s.13(c)
  | "public_org_members"     // s.13(d) — prior consent required
  | "medical_treatment"      // s.13(e)
  | "legal_claims_authority"; // s.13(f)

const SPI_BASES: ReadonlySet<string> = new Set([
  "consent", "existing_law", "life_health",
  "public_org_members", "medical_treatment", "legal_claims_authority",
]);

export async function assertSpiBasis(
  db: D1Database,
  subjectRef: string,
  purposeCode: string,
  basis: SpiBasis,
): Promise<void> {
  if (!SPI_BASES.has(basis)) {
    throw Object.assign(new Error("Not a DPA s.13 basis"), { status: 403 });
  }

  if (basis === "consent" || basis === "public_org_members") {
    const row = await db
      .prepare(
        `SELECT lawful_basis, withdrawn_at FROM ph_dpa_consents
          WHERE subject_ref = ? AND purpose_code = ?`,
      )
      .bind(subjectRef, purposeCode)
      .first<{ lawful_basis: string; withdrawn_at: number | null }>();

    if (!row || row.withdrawn_at !== null || row.lawful_basis !== "consent") {
      throw Object.assign(new Error("No valid SPI consent"), { status: 403 });
    }
  }
  // For non-consent s.13 grounds, the PIC must document the ground separately.
}
```

## Breach Notification – NPC 72-Hour Requirement

NPC Circular 16-03 s.11 requires notification when the breach involves SPI or identity-fraud
data, there is reason to believe an unauthorised person acquired it, and it is likely to give
rise to a real risk of serious harm. Notify the Commission and affected data subjects within
72 hours of knowledge or reasonable belief, and submit the full report within 5 days unless the
Commission allows longer.

```typescript
// worker/ph-dpa-breach.ts
export interface BreachFacts {
  description: string;
  affectedCount: number;
  spiOrIdentityFraudData: boolean;   // s.11 condition 1
  believedAcquiredByUnauthorised: boolean; // s.11 condition 2
  likelyRealRiskOfSeriousHarm: boolean;    // s.11 condition 3
  knowledgeAt: number;               // when PIC had knowledge or reasonable belief
}

export function isNotifiable(f: BreachFacts): boolean {
  return (
    f.spiOrIdentityFraudData &&
    f.believedAcquiredByUnauthorised &&
    f.likelyRealRiskOfSeriousHarm
  );
}

export async function registerBreachIncident(
  db: D1Database,
  queue: Queue,
  facts: BreachFacts,
): Promise<string> {
  const id = crypto.randomUUID();
  const notifiable = isNotifiable(facts);
  const npcDeadline = facts.knowledgeAt + 72 * 60 * 60 * 1000;
  const followupDeadline = facts.knowledgeAt + 5 * 24 * 60 * 60 * 1000;

  await db
    .prepare(
      `INSERT INTO breach_incidents
         (id, description, affected_count, spi_involved, notifiable,
          knowledge_at, npc_deadline_ms, followup_deadline_ms, status)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'open')`,
    )
    .bind(
      id, facts.description, facts.affectedCount,
      facts.spiOrIdentityFraudData ? 1 : 0,
      notifiable ? 1 : 0,
      facts.knowledgeAt, npcDeadline, followupDeadline,
    )
    .run();

  if (notifiable) {
    await queue.send({
      type: "ph_dpa_breach",
      incidentId: id,
      npcDeadline,
      subjectDeadline: npcDeadline,
      followupDeadline,
    });
  }
  return id;
}
```

## Anti-patterns

- **Bundling SPI into general platform consent, or treating consent as the only basis.** The
  DPA and NPC guidance require purpose-specific consent or another s.13 ground recorded for
  each SPI category; legitimate interest is not a s.13 basis.
- **Failing to register a covered entity or a changed DPO within the deadline.** Covered
  entities register the inaugural DPS/DPO via NPCRS within 20 days and minor changes or a new
  DPO within 10 days (Circular 2022-04 s.7). The DPO designation itself is required for every
  PIC/PIP (IRR s.26(a)).
- **Treating withdrawal as automatic immediate deletion.** IRR Rule VIII s.34(b) requires
  processing to stop unless a listed exception applies; erasure/blocking depends on
  s.34(e)(4)(d) (no other legal ground or overriding legitimate interest).
- **Calling every incident notifiable, or treating an SPI incident as automatically
  notifiable.** Circular 16-03 s.11 requires all three conditions, including likely real risk
  of serious harm.

## Gotchas

- **Extraterritorial scope:** DPA s.4, s.6 and IRR Rule II s.4 use citizenship/residence,
  processing in the Philippines, or listed links (equipment, office/branch/agency, contract
  entered in the Philippines, central management and control, parent/affiliate access,
  carrying on business, collecting/holding data in the Philippines). There is no "employs
  Philippine nationals" test.
- **PIC and PIP:** the NPC's definitions allocate liability between personal information
  controllers and processors. Running example project on Cloudflare Workers calls for a data
  processing agreement designating Cloudflare as PIP and addressing security measures.
- **Circular 2026-01:** issued 24 November 2026, modifying the PIA provisions of Circular
  2023-06; it takes effect 15 calendar days after newspaper publication with a 120-day
  transitory period.
- **Breach notice:** there can be no delay in notification where the breach involves at least
  100 data subjects or SPI disclosure will harm or adversely affect the subject; the 72-hour
  period still applies.

## Verification

```bash
# Check consent evidence records
wrangler d1 execute example project-prod \
  --command "SELECT purpose_code, lawful_basis, consent_text_hash FROM ph_dpa_consents WHERE subject_ref = 'test-ph-001';"

# Check objections recorded for the subject
wrangler d1 execute example project-prod \
  --command "SELECT purpose_code, objected_at FROM ph_dpa_objections WHERE subject_ref = 'test-ph-001';"

# Confirm breach incidents table exists and deadlines are populated
wrangler d1 execute example project-prod \
  --command "SELECT id, affected_count, notifiable, npc_deadline_ms, followup_deadline_ms FROM breach_incidents ORDER BY knowledge_at DESC LIMIT 3;"

# Exercise portability endpoint
curl -si -H "Authorization: Bearer $TEST_TOKEN" \
  https://example project.example.com/ph-dpa/portability | jq .format
```

## Related

- `compliance/gdpr-data-subject-rights-api.md`
- `compliance/gdpr-breach-notification-72h.md`
- `compliance/appi-japan-compliance.md`
- `philippines-dpa-2012-workers-d1-data-subject-rights.md`

## Sources

- Republic Act No. 10173 (Data Privacy Act of 2012), NPC:
  https://privacy.gov.ph/data-privacy-act/
- Republic Act No. 10173, Official Gazette:
  https://www.officialgazette.gov.ph/2012/08/15/republic-act-no-10173/
- IRR of RA 10173 (consolidated as amended):
  https://privacy.gov.ph/wp-content/uploads/2023/06/IRR_RA-10173-as-amended.pdf
- NPC Circular No. 16-03 (Personal Data Breach Management):
  https://privacy.gov.ph/wp-content/uploads/2022/01/sgd-npc-circular-16-03-personal-data-breach-management.pdf
- NPC Circular No. 2022-04 (Registration, DPO, Seal of Registration):
  https://privacy.gov.ph/wp-content/uploads/2023/05/Circular-2022-04-1.pdf
- NPC Circular No. 2023-06 (Security of Personal Data; repeals Circular 16-01):
  https://privacy.gov.ph/wp-content/uploads/2024/03/NPC-Circular-Repeal-16-01-Signed.pdf
- NPC Circular No. 2026-01 (Updated Guidelines on the Conduct of PIA):
  https://privacy.gov.ph/wp-content/uploads/2026/11/24-Nov-2026-Circular-Updated-Guidelines-on-the-Conduct-of-PIA-newspaper-pub.pdf
- NPC Advisory No. 2021-01 (Data Subject Rights, 29 January 2021):
  https://privacy.gov.ph/wp-content/uploads/2026/05/SGD-Advisory-DS-Rights-29-Jan-2021.pdf
- NPC Registration System (NPCRS):
  https://npcregistration.privacy.gov.ph/
- NPC, Register as PIC/PIP:
  https://privacy.gov.ph/pips-and-pics/register/
- NPC, Breach reporting:
  https://privacy.gov.ph/exercising-breach-reporting-procedures/
- NPC Circulars index:
  https://privacy.gov.ph/circulars/
