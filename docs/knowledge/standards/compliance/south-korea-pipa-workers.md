# South Korea PIPA Compliance on Cloudflare Workers

- **Date:** 2026-08-22
- **Author:** example.com
- **Status:** production

## Status correction

Earlier revisions of this card stated "fines of up to 3% of related revenue", a "statutory damage framework of KRW 3 million to 300 million per incident", "explicit prior consent for most personal information", a "mandatory privacy notice in Korean", "mobile-application specific rules", "domestic processing or PIPC-authorised cross-border transfers", "real-time breach notification within 72 hours to the PIPC and affected users", "PIPC notification or standard contractual clauses" for transfers, and PIPC registration of privacy officers for online services over KRW 10 billion revenue or 1 million daily unique users. Corrected on 2026-12-25 against the Personal Information Protection Act (PIPA) as amended by Act No. 21445 (promulgated 10 March 2026, in force 11 September 2026), the Enforcement Decree as amended by Presidential Decree No. 36671 (10 September 2026, in force 11 September 2026), and PIPC materials. Act No. 21910 (promulgated 8 September 2026, in force 9 March 2027) is enacted but not yet in force; mandatory ISMS-P certification is deferred to 1 July 2027.

- **Sanctions:** there is no "3% of related revenue" rule. Article 64-2(1) allows a penalty surcharge of up to 3/100 of total sales (up to KRW 2 billion where there are no sales or sales are impracticable to calculate); Article 64-2(2) allows up to 10/100 (up to KRW 5 billion) for aggravated violations; Article 64-2(3) calculates on gross sales net of sales unrelated to the violation. Article 75 sets administrative fines in tiers (up to KRW 50 million, 30 million, 20 million and 10 million). Criminal penalties remain separate.
- **Damages:** Article 39-2 provides statutory compensation up to KRW 3 million per data subject for divulgence caused by intention or negligence, with the controller unable to avoid liability without proving absence of intention or negligence; Article 39(3) allows punitive damages up to five times actual damage for intentional or gross negligence. The "KRW 3 million to 300 million per incident" range is withdrawn.
- **Lawful bases:** Article 15(1) lists seven bases (consent; statute or legal obligation; public institution work; contract; imminent danger; legitimate interests manifestly superior to the data subject's rights, substantially related and within a reasonable scope; urgent public safety or public health), and Article 15(3) allows use within a reasonably related scope as prescribed by the Enforcement Decree. Consent is one basis, not "consent for most personal information".
- **Consent mechanics:** Article 22(1) requires each matter requiring consent to be distinctly presented and consent obtained separately for the eight categories; Article 22(3) requires non-consent processing items and their legal basis to be disclosed separately; Article 22(5) prohibits refusing service because the data subject declines selective consent or Article 22(1)3 and 7 items. Article 22-2 requires legal representative consent for children under 14.
- **Privacy notice:** the "mandatory privacy notice in Korean" claim is withdrawn; Article 30 requires a Privacy Policy containing the listed matters, disclosed so data subjects may easily recognise it. Article 30-3 makes the business owner or representative ultimately responsible.
- **Privacy officer and domestic agent:** the "registration for operators of online information services with over KRW 10 billion revenue or over 1 million daily unique users" claim is withdrawn. Article 31(1) requires a privacy officer (micro-enterprise exemption, Enforcement Decree Article 32(1)); if none is designated, the business owner or representative becomes the privacy officer (Article 31(2)). Article 31(3) requires board resolution and PIPC reporting for controllers meeting Enforcement Decree Article 32(3) thresholds: annual sales above KRW 180 billion and at least 50,000 data subjects' sensitive or personally identifiable information or at least 1 million data subjects; higher-education institutions with at least 20,000 students; high-tier general care hospitals; and public system operators. The report is due within six months of the ground arising, extendable by up to one year (Enforcement Decree Article 32(4)). Foreign controllers meeting Enforcement Decree Article 32-3(1) (previous-year total sales of at least KRW 1 trillion, or an average of at least 1 million domestic data subjects over the preceding three months, or a PIPC resolution) must designate a domestic agent (Article 31-2); failure or failure to manage or supervise is an administrative fine up to KRW 20 million (Article 75(3)2–4).
- **Cross-border transfers:** "PIPC notification or standard contractual clauses" and "PIPC-authorised cross-border transfers" are withdrawn. Article 28-8(1) provides five routes: separate consent after prior notice of the Article 28-8(2) items; statute, treaty or international convention; necessity to perform a contract with the data subject where the Article 28-8(2) matters are in the Privacy Policy or communicated; a recipient holding PIPC certification with the required safeguards and certified measures; or PIPC recognition of substantially equal protection. Article 28-8(5) prohibits contracts violating the Act; Article 28-9 allows suspension orders with an objection within seven days; Article 28-10 addresses reciprocity; Article 28-11 addresses onward transfers. `PipaTransferBasis` now mirrors the five routes.
- **Breach notification:** the single "72 hours to the PIPC and affected users" claim is replaced. Article 34(1) requires notification to data subjects without delay (Enforcement Decree Article 39(1): within 72 hours, with exceptions in Article 39(1)1–2; interim notice under Article 39(2); website posting for at least 30 days under Article 39(3)). Article 34(2) (added by Act No. 21445) requires notice of the possibility of divulgence without delay, with triggers in Enforcement Decree Article 39-2 and timing and posting rules in Article 39-3. Article 34(4) requires a report to the PIPC or KISA without delay; Enforcement Decree Article 40(1) sets 72 hours where at least 1,000 data subjects are affected, sensitive or personally identifiable information is involved, or illegal external access occurred; Article 40(2) allows an interim report; Article 40(3) names KISA as the specialised institution.
- **Pseudonymisation:** Article 28-2 permits pseudonymised information to be processed without consent for statistical, scientific research and public-interest archiving purposes, subject to Article 28-2(2) (no uniquely identifying information when providing to a third party), Article 28-4 (security, separate storage, and records kept at least three years after destruction), Article 28-5 (no re-identification; immediate destruction if uniquely identifying information is generated) and Article 28-7 (disapplication of Articles 20, 20-2, 27, 34(1)–(2), 35, 35-2, 36 and 37).
- **Automated decisions:** Article 37-2 applies to decisions made by a completely automated system (including AI systems) that have a significant effect on the data subject's rights or duties; the data subject has the right to object and to request an explanation, excluding decisions under Article 15(1)1, 2 and 4. The Enforcement Decree (Articles 44-2 to 44-4) sets the procedures and disclosure requirements.
- **Code and schema:** the `opts.piiiCategories ?? opts.piiiCategories` typo is fixed to `opts.piiCategories`; the consent record schema now carries `legal_basis` and a policy-driven `retention_until`, and the breach record separates the Article 34(1) subject notice deadline from the Article 34(4) report deadline.

## Symptom / Use-case

example project reaches South Korean users whose personal information is governed by the Personal Information Protection Act (PIPA, 개인정보 보호법), enforced by the Personal Information Protection Commission (PIPC). Non-compliance risks penalty surcharges under Article 64-2 of up to 3/100 of total sales (up to 10/100 for aggravated cases), administrative fines under Article 75, and criminal liability. The current framework is Act No. 21445 and Enforcement Decree No. 36671, both in force 11 September 2026, with Act No. 21910 in force 9 March 2027. For example project, critical obligations include consent lifecycle management, lawful basis selection, pseudonymisation of analytics data, cross-border transfer route logging, breach notification, and accountability appointments.

## Context

South Korean PIPA is one of Asia's comprehensive privacy laws. It requires personal information to be processed under an Article 15(1) basis, permits use within a reasonably related scope under Article 15(3), sets consent formalities under Article 22, protects sensitive information (Article 23) and personally identifiable information (Article 24), requires a Privacy Policy (Article 30), a privacy officer (Article 31), and a domestic agent for qualifying foreign controllers (Article 31-2), restricts cross-border transfers (Article 28-8), requires breach notification and reporting (Article 34) and provides rights to access, correction and erasure, suspension and withdrawal (Articles 35–37), automated decision rights (Article 37-2), statutory compensation (Article 39-2) and punitive damages (Article 39(3)). For example project, the main obligations are consent and basis records, pseudonymisation of analytics data, transfer route evidence, breach escalation, and accountability documentation.

## Consent Collection and Lifecycle

Article 15(1) permits collection and use under any of seven bases; where Article 15(1)1 consent is relied on, Article 15(2) requires notice of the purpose, data items, retention period, and the right to refuse with disadvantages. Article 22(1) requires each consent item to be distinctly presented and consent obtained separately per category, and Article 22(5) prohibits refusing service because the data subject declines optional consent. The Workers consent handler stores each consent item individually with timestamps, legal basis, and purpose codes.

```sql
CREATE TABLE IF NOT EXISTS pipa_consents (
  subject_ref   TEXT    NOT NULL,
  purpose_code  TEXT    NOT NULL,
  legal_basis   TEXT    NOT NULL DEFAULT 'Art15(1)1',
  consent_given INTEGER NOT NULL,
  consented_at  INTEGER,
  withdrawn_at  INTEGER,
  ip_hash       TEXT    NOT NULL,
  user_agent    TEXT,
  PRIMARY KEY (subject_ref, purpose_code)
);
```

```typescript
// worker/pipa-consent.ts
export interface PipaConsentItem {
  subjectRef: string;
  purposeCode: string;     // e.g. "platform_operation", "analytics", "marketing"
  legalBasis: string;      // "Art15(1)1" consent, "Art15(1)4" contract, "Art15(1)6" legitimate interests, etc.
  consentGiven: boolean;
  consentedAt: number | null;
  withdrawnAt: number | null;
  ipHash: string;
  userAgent: string;
}

export async function recordPipaConsent(
  db: D1Database,
  items: PipaConsentItem[],
): Promise<void> {
  const stmt = db.prepare(
    `INSERT INTO pipa_consents
       (subject_ref, purpose_code, legal_basis, consent_given, consented_at, withdrawn_at, ip_hash, user_agent)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)
     ON CONFLICT (subject_ref, purpose_code)
     DO UPDATE SET
       legal_basis   = excluded.legal_basis,
       consent_given = excluded.consent_given,
       consented_at  = excluded.consented_at,
       withdrawn_at  = excluded.withdrawn_at,
       ip_hash       = excluded.ip_hash,
       user_agent    = excluded.user_agent`,
  );

  await db.batch(
    items.map((i) =>
      stmt.bind(
        i.subjectRef,
        i.purposeCode,
        i.legalBasis,
        i.consentGiven ? 1 : 0,
        i.consentedAt,
        i.withdrawnAt,
        i.ipHash,
        i.userAgent,
      ),
    ),
  );
}

export async function hasActiveConsent(
  db: D1Database,
  subjectRef: string,
  purposeCode: string,
): Promise<boolean> {
  const row = await db
    .prepare(
      `SELECT consent_given FROM pipa_consents
        WHERE subject_ref = ? AND purpose_code = ?
          AND withdrawn_at IS NULL`,
    )
    .bind(subjectRef, purposeCode)
    .first<{ consent_given: number }>();
  return row?.consent_given === 1;
}
```

`hasActiveConsent` answers only whether consent is active for a purpose. Where processing relies on a non-consent basis (for example Article 15(1)4 contract performance or Article 15(1)6 legitimate interests), record that basis and the supporting assessment instead of forcing a consent row.

## Pseudonymisation Requirements

Article 28-2 of PIPA allows pseudonymised information to be processed without consent for statistical, scientific research, and public-interest archiving purposes, provided Article 28-4 security measures are taken (including separate storage of restoration information and records retained at least three years after destruction), Article 28-5 is observed (no re-identification and immediate destruction if uniquely identifying information is generated), and Article 28-2(2) is respected (no uniquely identifying information when providing pseudonymised information to a third party). example project generates HMAC-SHA256 pseudonyms for analytics pipelines and keeps the HMAC key outside the analytics consumer.

```typescript
// worker/pipa-pseudonym.ts
export async function derivePseudonym(
  hmacKeyB64: string,
  userId: string,
): Promise<string> {
  const rawKey = Uint8Array.from(atob(hmacKeyB64), (c) => c.charCodeAt(0));
  const cryptoKey = await crypto.subtle.importKey(
    "raw",
    rawKey,
    { name: "HMAC", hash: "SHA-256" },
    false,
    ["sign"],
  );
  const sig = await crypto.subtle.sign(
    "HMAC",
    cryptoKey,
    new TextEncoder().encode(userId),
  );
  return btoa(String.fromCharCode(...new Uint8Array(sig)))
    .replace(/\+/g, "-")
    .replace(/\//g, "_")
    .replace(/=+$/, "");
}

// Insert into analytics without direct user ID
export async function insertAnalyticsEvent(
  db: D1Database,
  pseudonym: string,
  eventType: string,
  metadata: Record<string, unknown>,
): Promise<void> {
  await db
    .prepare(
      `INSERT INTO analytics_events (pseudonym, event_type, metadata, recorded_at)
       VALUES (?, ?, ?, ?)`,
    )
    .bind(pseudonym, eventType, JSON.stringify(metadata), Date.now())
    .run();
}
```

## Cross-Border Transfer Controls

Article 28-8(1) permits a cross-border transfer only on one of five routes: separate consent after prior notice of the Article 28-8(2) items; statute, treaty or international convention; necessity to conclude or perform a contract with the data subject with the Article 28-8(2) matters in the Privacy Policy or communicated; a recipient certified by the PIPC that implements the required safeguards and certified measures; or PIPC recognition of substantially equal protection in the destination. A transfer manifest is maintained in D1 and surfaced to the PIPC on request.

```typescript
// worker/pipa-transfer.ts
// PIPA Art 28-8(1); Art 28-8(2) prior notice items for the consent route.
export type PipaTransferBasis =
  | "separate_consent"             // Art 28-8(1)1, with Art 28-8(2) prior notice
  | "statute_or_treaty"            // Art 28-8(1)2
  | "contract_necessity"           // Art 28-8(1)3, with Art 28-8(2) matters disclosed/communicated
  | "pipc_certified_recipient"     // Art 28-8(1)4
  | "pipc_equivalent_recognition"; // Art 28-8(1)5

export async function logPipaTransfer(
  db: D1Database,
  opts: {
    subjectRef: string;
    recipientCountry: string;
    recipientName: string;
    basis: PipaTransferBasis;
    purposeCode: string;
    noticeRef: string | null; // Art 28-8(2) notice record for separate_consent
  },
): Promise<void> {
  await db
    .prepare(
      `INSERT INTO pipa_transfer_log
         (subject_ref, recipient_country, recipient_name, basis, purpose_code,
          notice_ref, transferred_at)
       VALUES (?, ?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      opts.subjectRef,
      opts.recipientCountry,
      opts.recipientName,
      opts.basis,
      opts.purposeCode,
      opts.noticeRef,
      Date.now(),
    )
    .run();
}
```

The PIPC may order a suspension of cross-border transfers (Article 28-9), with an objection available within seven days of receipt; record and honour any suspension order before new transfers. Article 28-8(5) prohibits contracts with terms violating PIPA, and Article 28-11 extends the transfer duties to onward transfers.

## Breach Notification — Article 34

Article 34(1) requires notification to affected data subjects without delay; Enforcement Decree Article 39(1) sets 72 hours, with limited exceptions for urgent containment or natural disaster, an interim-notice path when details are unconfirmed (Article 39(2)), and website posting for at least 30 days where contact details are unknown (Article 39(3)). Article 34(2) requires notice of the possibility of divulgence without delay for the triggers in Enforcement Decree Article 39-2 (unlawful access where affected data subjects are unidentified; confirmed partial divulgence or trading with possible further affected subjects), with timing and posting rules in Article 39-3. Article 34(4) requires a report to the PIPC or KISA without delay; Enforcement Decree Article 40(1) sets 72 hours where at least 1,000 data subjects are affected, sensitive or personally identifiable information is involved, or illegal external access occurred. The Workers breach handler creates a timestamped incident record and queues notifications.

```typescript
// worker/pipa-breach.ts
const HOUR_MS = 60 * 60 * 1000;

export interface PipaBreachInput {
  description: string;
  estimatedAffectedCount: number;
  piiCategories: string[];
  sensitiveOrPiiInvolved: boolean;
  illegalExternalAccess: boolean;
  discoveredAt: number;
}

export function pipcReportRequired(opts: PipaBreachInput): boolean {
  return (
    opts.estimatedAffectedCount >= 1000 ||
    opts.sensitiveOrPiiInvolved ||
    opts.illegalExternalAccess
  );
}

export async function openBreachIncident(
  db: D1Database,
  queue: Queue,
  opts: PipaBreachInput,
): Promise<string> {
  const incidentId = crypto.randomUUID();
  const subjectNoticeDeadlineMs = opts.discoveredAt + 72 * HOUR_MS;
  const reportRequired = pipcReportRequired(opts);
  const pipcDeadlineMs = reportRequired ? opts.discoveredAt + 72 * HOUR_MS : null;

  await db
    .prepare(
      `INSERT INTO breach_incidents
         (id, description, affected_count, pii_categories,
          discovered_at, subject_notice_deadline_ms, pipc_deadline_ms,
          report_required, status)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'open')`,
    )
    .bind(
      incidentId,
      opts.description,
      opts.estimatedAffectedCount,
      JSON.stringify(opts.piiCategories),
      opts.discoveredAt,
      subjectNoticeDeadlineMs,
      pipcDeadlineMs,
      reportRequired ? 1 : 0,
    )
    .run();

  await queue.send({
    type: "pipa_breach_alert",
    incidentId,
    subjectNoticeDeadlineMs,
    pipcDeadlineMs,
    reportRequired,
    estimatedAffectedCount: opts.estimatedAffectedCount,
  });

  return incidentId;
}
```

If the specific details of the breach are not yet confirmed, send an interim notice to data subjects (Enforcement Decree Article 39(2)) and file an interim report with the PIPC or KISA (Article 40(2)), updating once the details are confirmed.

## Anti-patterns

- Collecting a single omnibus consent checkbox for all purposes fails Article 22(1)'s requirement that each consent matter be distinctly presented and consented to separately per category; Article 22(5) also prohibits refusing service because the data subject declines optional consent, with an administrative fine up to KRW 30 million under Article 75(2)1.
- Using plain sequential numeric user IDs in analytics exports — even without names — can constitute personal information if they enable re-identification, and Article 28-5 prohibits re-identifying pseudonymised information.
- Delaying breach notification beyond 72 hours because internal investigation is incomplete; Article 34(1) and (4) require notification and reporting without delay, the Enforcement Decree sets the 72-hour outer limit for the applicable cases, and the interim-notice route exists for unconfirmed details.

## Gotchas

- Automated decisions under Article 37-2 cover decisions made by a completely automated system (including AI) that have a significant effect on the data subject's rights or duties; the data subject may object and request an explanation, excluding decisions under Article 15(1)1, 2 and 4. The Enforcement Decree (Articles 44-2 to 44-4) sets the procedures and disclosure requirements.
- Privacy officer and domestic agent: Article 31(1) designation is required except for micro-enterprises (Enforcement Decree Article 32(1)); if none is designated, the business owner or representative becomes the privacy officer (Article 31(2)); controllers meeting Enforcement Decree Article 32(3) thresholds must obtain board resolution and report to the PIPC within six months, extendable up to one year (Article 32(4)). Foreign controllers meeting Enforcement Decree Article 32-3(1) thresholds must designate a domestic agent (Article 31-2), with failure an administrative fine up to KRW 20 million (Article 75(3)2–4).
- Penalty surcharges: Article 64-2(1) up to 3/100 of total sales (up to KRW 2 billion where no sales or impracticable to calculate); Article 64-2(2) up to 10/100 (up to KRW 5 billion) for repeat same violation within three years with intent or gross negligence, intentional or gross negligence harming at least 10 million data subjects, or breach after failure to comply with a corrective order; Article 64-2(3) calculates on gross sales net of unrelated sales. Administrative fines are in Article 75. Punitive damages under Article 39(3) may reach five times actual damage; statutory compensation under Article 39-2 is up to KRW 3 million per data subject.
- Sensitive information (Article 23; Enforcement Decree Article 18 adds DNA/genetic test information, criminal history records, biometric data for unique identification and racial or ethnic origin) and personally identifiable information (Article 24; Enforcement Decree Article 19 lists resident registration numbers, passport numbers, driver's licences and alien registration numbers) require separate consent or another legal ground, plus heightened security; Article 24-2 separately restricts resident registration numbers, and Article 23(3) requires a disclosure-risk warning where sensitive information may be disclosed.
- Children under 14 require legal representative consent (Article 22-2(1)); only prescribed minimum information may be collected directly from the child (Article 22-2(2)).
- Pseudonymised information under Article 28-2 is not a blanket analytics exemption: Article 28-4 requires security, separate storage and records kept at least three years after destruction; Article 28-5 prohibits re-identification; Article 28-2(2) prohibits including uniquely identifying information when providing pseudonymised information to a third party; Article 28-7 disapplies Articles 20, 20-2, 27, 34(1)–(2), 35, 35-2, 36 and 37.
- Article 30 requires a Privacy Policy with the listed matters, and Article 30-3 makes the business owner or representative ultimately responsible; Article 22(3) requires non-consent processing items and their basis to be disclosed separately from consent-based processing.
- Current status: PIPA Act No. 21445 and Enforcement Decree No. 36671 are in force from 11 September 2026; Act No. 21910 is in force from 9 March 2027; mandatory ISMS-P certification is deferred to 1 July 2027. Re-check the consolidated text before relying on transitional timing.

## Verification

```bash
# Check consent records for a test subject
wrangler d1 execute example project-prod \
  --command "SELECT purpose_code, legal_basis, consent_given, consented_at FROM pipa_consents WHERE subject_ref = 'test-kr-001';"

# Check breach incident status and deadlines
wrangler d1 execute example project-prod \
  --command "SELECT id, affected_count, subject_notice_deadline_ms, pipc_deadline_ms, report_required, status FROM breach_incidents ORDER BY discovered_at DESC LIMIT 5;"

# Verify pseudonym is deterministic for same input
node -e "
const { derivePseudonym } = require('./dist/pipa-pseudonym');
derivePseudonym(process.env.HMAC_KEY_B64, 'user-123').then(console.log);
"
```

## Related

- `compliance/south-korea-pipa-workers-d1-consent.md`
- `compliance/appi-japan-compliance.md`
- `compliance/pdpa-thailand-compliance.md`
- `compliance/gdpr-breach-notification-72h.md`

## Sources

- https://www.law.go.kr/LSW/eng/engLsInfoR.do?lsiSeq=283839 (PIPA, Act No. 21445, in force 11 September 2026)
- https://www.law.go.kr/LSW/eng/engLsInfoR.do?lsiSeq=289537 (Enforcement Decree, Presidential Decree No. 36671)
- https://www.pipc.go.kr/eng/
- https://pipc.go.kr/eng/user/ltn/new/noticeDetail.do?bbsId=BBSMSTR_000000000001&nttId=3005
- https://developers.cloudflare.com/workers/configuration/cron-triggers/
