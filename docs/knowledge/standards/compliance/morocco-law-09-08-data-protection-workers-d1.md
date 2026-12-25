# Morocco Law 09-08 Data Protection — Cloudflare Workers & D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-25 against Law 09-08 (Dahir No. 1-09-15 of 18 February 2009, Bulletin Officiel No. 5714 of 5 March 2009), the CNDP notification procedure updated 24 July 2025, Délibération No. 236-2015 of 18 December 2015, the CNDP site, the Council of Europe Convention 108 accession notice, and the European Commission adequacy list.

Earlier revisions said Morocco was the "first African country to obtain adequacy recognition from the EU Council of Europe (Convention 108)"; that Law 09-08 had a narrower basis list without legitimate interests; that Article 10 set a 30-day access deadline; that Article 43 required CNDP authorisation for every transfer to a non-adequate country; that the CNDP recognised a hardcoded list that included Croatia, Andorra, Bosnia and Herzegovina, Georgia, Moldova, Montenegro, North Macedonia, Serbia, Turkey, Ukraine, Armenia, Azerbaijan, Australia, New Zealand, Japan, Argentina, Uruguay and Israel; that sensitive data, biometrics and criminal records all needed prior authorisation; that research and statistics used a simplified authorisation and video surveillance a specific authorisation; that Articles 52-69 set penalties; that processing means located in Morocco or targeting Moroccan residents sufficed; and that the right-of-access deadline was 30 days. Corrected positions:

- **No EU adequacy; Convention 108 accession (2019)**: Morocco is not on the European Commission's list of adequacy decisions (fetched 2026-12-25), which covers Andorra, Argentina, Brazil, Canada (commercial), Faroe Islands, Guernsey, Israel, Isle of Man, Japan, Jersey, New Zealand, the Republic of Korea, Switzerland, the United Kingdom, the United States (DPF), Uruguay and the European Patent Organisation. Morocco acceded to Council of Europe Convention 108 and its additional Protocol on 28 May 2019, in force on 1 September 2019, as the 55th state party and 6th in Africa; accession is not an adequacy finding.
- **Scope (Art. 2)**: the Law applies to controllers established in Morocco and to non-established controllers whose processing means are located in Morocco; a non-established controller must designate a representative in Morocco (Art. 2(3)). Targeting Moroccan residents alone is not the test.
- **Lawful bases (Art. 4)**: consent is the primary basis, with five exceptions: a legal obligation, performance of a contract, protection of vital interests, a public task or public authority, and legitimate interests. The old claim that Law 09-08 has a narrower list without legitimate interests is withdrawn.
- **Sensitive data (Art. 1(3))**: racial or ethnic origin, political opinions, religious or philosophical beliefs, trade-union membership, and health data including genetic data. Biometrics are not listed as sensitive; criminal-offence data is a separate prior-authorisation category under Art. 12.
- **Declarations and authorisations (Arts. 12-19, 21-24)**: prior authorisation is required for sensitive data, processing for another purpose, genetic data (except where processed by health professionals), criminal-offence data (except by legal auxiliaries), the national identity number, and interconnection of files; prior declaration applies otherwise. The CNDP issues a receipt within 24 hours and processing may begin on receipt (Art. 13); changes and deletions must be notified without delay (Art. 15). Under the July 2025 CNDP procedure, biomedical research requires prior authorisation (form F-112 with protocol and ethics opinion), while video surveillance is a declaration (form F-214) under Délibération No. 350-2013, with authorisation only if outside that framework.
- **Rights (Arts. 7-11)**: access must be provided at reasonable intervals, "sans délais" (without delay) and free (Art. 7); the controller may ask the CNDP to set response deadlines for legitimate requests and may object to manifestly abusive requests, bearing the burden of proof. Rectification, erasure or locking must occur within ten clear days ("délai franc de dix jours", Art. 8(a)); refusal or silence allows a complaint to the CNDP, and third parties must be notified (Art. 8(b)). Art. 9 covers objection; Art. 10 prohibits direct marketing without consent (it is not an access deadline); Art. 11 covers automated decisions.
- **Transfers (Arts. 43-44)**: transfer is allowed only where the destination ensures sufficient protection. The CNDP list is Délibération No. 236-2015 of 18 December 2015 (amending No. 465-2013), covering 32 countries: Germany, Austria, Belgium, Bulgaria, Canada, Cyprus, Denmark, Spain, Estonia, Finland, France, Greece, Hungary, Ireland, Iceland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Norway, the Netherlands, Poland, Portugal, the Czech Republic, Romania, the United Kingdom, Slovakia, Slovenia, Sweden and Switzerland. Art. 2 of the Deliberation allows amendment by a later deliberation, so verify the list before relying on it. Art. 44 permits transfer on express consent, on one of the listed necessities (life, public interest, legal claims, contract or pre-contract measures, contract in the data subject's interest, international judicial assistance, medical prevention/diagnosis/treatment), under a bilateral or multilateral agreement to which Morocco is party, or with the CNDP's express reasoned authorisation. The old hardcoded set and the Article 43-only gate are withdrawn.
- **Breach notification**: Law 09-08 contains no statutory breach-notification provision or deadline; the earlier "notify CNDP promptly in practice" statement is withdrawn as unsupported.
- **Penalties (Arts. 51-67)**: fines range from MAD 10,000 to 300,000 and/or imprisonment from three months to two years depending on the offence (Art. 57 sets six months to two years and MAD 50,000-300,000 for processing sensitive data without express consent); legal persons face double fines plus confiscation or closure of the establishment (Art. 64), and repeat offences double the penalty within the statutory period (Art. 65). The article range is not Arts. 52-69.
- **National register (Arts. 45-50)**: the national register is kept by the CNDP; the Law does not impose a separate controller-maintained register. The old schema comment treating "Article 15" as a processing-register requirement is corrected to record the CNDP reference and Article 15 change notifications.

---

## Symptom / Use-case

Your application serves users in Morocco or processes personal data with processing means located in Morocco. Your legal team has flagged **Law 09-08** (Dahir No. 1-09-15 of 18 February 2009) and its enforcement body, the **Commission Nationale de contrôle de la protection des Données à caractère Personnel (CNDP)**. You need to understand the filing requirements, consent model, individual-rights clocks and cross-border rules, then implement them in a Cloudflare Workers + D1 stack.

---

## Context

Morocco's Law 09-08 on the Protection of Individuals with regard to the Processing of Personal Data was inspired by the EU Data Protection Directive 95/46/EC. Morocco is a party to Council of Europe Convention 108 and its additional Protocol (acceded 28 May 2019, in force 1 September 2019), but it does not have an EU adequacy decision.

| Obligation | Detail |
|---|---|
| Scope | Controllers established in Morocco; non-established controllers using processing means in Morocco must designate a representative (Art. 2) |
| Declaration / Authorisation | Prior declaration for ordinary processing; prior authorisation for the Art. 12 categories; receipt within 24 hours (Art. 13); notify changes without delay (Art. 15) |
| Lawful bases | Consent, legal obligation, contract, vital interests, public task or public authority, legitimate interest (Art. 4) |
| Sensitive data | Racial/ethnic origin, political opinions, religious/philosophical beliefs, union membership, health including genetic data (Art. 1(3)); prior authorisation (Art. 12) |
| Data quality | Accurate, adequate, relevant, not excessive for the declared purpose |
| Security | Technical and organisational measures (Arts. 23-24) |
| Cross-border transfers | Destination with sufficient protection (Art. 43; CNDP list in Délibération No. 236-2015) or an Art. 44 derogation |
| Individual rights | Access "sans délais" (Art. 7); rectification, erasure or locking within 10 clear days (Art. 8); objection (Art. 9); direct marketing (Art. 10); automated decisions (Art. 11) |
| Breach notification | No statutory breach-notification provision or deadline in Law 09-08 |
| Penalties | Fines MAD 10,000-300,000 and/or imprisonment 3 months-2 years; legal-person fines doubled (Art. 64) and repeat offences doubled (Art. 65) |

---

## CNDP Declaration vs. Authorisation

| Processing type | Filing needed |
|---|---|
| Ordinary processing (non-sensitive) | Prior declaration (Arts. 13-19) |
| Sensitive data; genetic data (except health professionals); criminal-offence data (except legal auxiliaries); national identity number; file interconnections; processing for another purpose | Prior authorisation (Arts. 12, 21-22) |
| Biomedical research | Prior authorisation (CNDP procedure of 24 July 2025, form F-112, with protocol and ethics opinion) |
| Video surveillance | Declaration (form F-214) under Délibération No. 350-2013; authorisation where outside that framework |

Store your CNDP filing reference and the receipt date. Under Art. 5(1)(d), the privacy notice must state the characteristics of the CNDP declaration receipt or authorisation.

```toml
# wrangler.toml
[vars]
MA_CNDP_DECLARATION_ID = "MA-REC-2026-000001"
MA_PROCESSING_REGISTER_VERSION = "1.0"
```

---

## D1 Schema — Processing Register and Consent Log

```sql
-- Internal records supporting the CNDP filing; Arts. 45-50 concern the CNDP's
-- national register, not a controller-maintained register.
CREATE TABLE IF NOT EXISTS ma_processing_register (
  id                   INTEGER PRIMARY KEY AUTOINCREMENT,
  processing_name      TEXT    NOT NULL,
  filing_type          TEXT    NOT NULL,   -- 'declaration' | 'authorisation'
  cndp_reference       TEXT    NOT NULL,   -- receipt or authorisation number
  cndp_receipt_at      TEXT    NOT NULL,   -- CNDP receipt issues within 24 hours (Art. 13)
  legal_basis          TEXT    NOT NULL,   -- 'consent' | 'contract' | 'legal_obligation' | 'vital_interests' | 'public_task' | 'legitimate_interests'
  data_categories      TEXT    NOT NULL,   -- JSON array
  purposes             TEXT    NOT NULL,   -- JSON array
  recipients           TEXT,              -- JSON array (internal/external)
  retention_days       INTEGER,
  cross_border         INTEGER DEFAULT 0,  -- 1 if data transferred outside Morocco
  cross_border_country TEXT,
  created_at           TEXT    NOT NULL,
  updated_at           TEXT    NOT NULL
);

CREATE TABLE IF NOT EXISTS ma_consent_log (
  id               INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id          TEXT    NOT NULL,
  purpose          TEXT    NOT NULL,
  language         TEXT    NOT NULL DEFAULT 'fr', -- 'fr' | 'ar'
  consent_given    INTEGER NOT NULL,  -- 1 = yes, 0 = no
  notice_version   TEXT    NOT NULL,
  ip_country       TEXT,
  recorded_at      TEXT    NOT NULL,
  withdrawn_at     TEXT
);

CREATE TABLE IF NOT EXISTS ma_rights_requests (
  reference             TEXT PRIMARY KEY,
  user_id               TEXT NOT NULL,
  right_type            TEXT NOT NULL,  -- 'access' | 'rectification' | 'erasure' | 'locking' | 'objection'
  status                TEXT NOT NULL DEFAULT 'pending',
  submitted_at          TEXT NOT NULL,
  statutory_deadline_at TEXT,           -- 10 clear days for Art. 8 rights; NULL for access/objection
  resolved_at           TEXT
);

CREATE TABLE IF NOT EXISTS ma_transfer_log (
  id                 INTEGER PRIMARY KEY AUTOINCREMENT,
  destination_country TEXT NOT NULL,
  processing_name    TEXT NOT NULL,
  basis              TEXT NOT NULL,     -- 'art43_cndp_list' | 'art44_*'
  authorisation_ref  TEXT,
  transferred_at     TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS ma_transfer_block_log (
  id                 INTEGER PRIMARY KEY AUTOINCREMENT,
  destination_country TEXT NOT NULL,
  processing_name    TEXT NOT NULL,
  blocked_at         TEXT NOT NULL,
  law_reference      TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_ma_consent_user   ON ma_consent_log(user_id);
CREATE INDEX IF NOT EXISTS idx_ma_transfer_country ON ma_transfer_log(destination_country);
```

---

## Consent Recording Worker

```typescript
// workers/ma-consent.ts
export interface MoroccoConsentPayload {
  userId: string;
  purpose: string;
  language: "fr" | "ar";
  noticeVersion: string;
}

export async function recordMoroccoConsent(
  env: Env,
  payload: MoroccoConsentPayload,
  request: Request
): Promise<void> {
  const ipCountry = request.headers.get("CF-IPCountry") ?? "XX";

  await env.DB.prepare(`
    INSERT INTO ma_consent_log
      (user_id, purpose, language, consent_given, notice_version, ip_country, recorded_at)
    VALUES (?, ?, ?, 1, ?, ?, ?)
  `).bind(
    payload.userId,
    payload.purpose,
    payload.language,
    payload.noticeVersion,
    ipCountry,
    new Date().toISOString()
  ).run();
}

export async function withdrawMoroccoConsent(
  env: Env,
  userId: string,
  purpose: string
): Promise<void> {
  await env.DB.prepare(`
    UPDATE ma_consent_log
    SET    withdrawn_at = ?
    WHERE  user_id      = ?
    AND    purpose      = ?
    AND    withdrawn_at IS NULL
  `).bind(new Date().toISOString(), userId, purpose).run();
}

export async function hasActiveConsent(
  env: Env,
  userId: string,
  purpose: string
): Promise<boolean> {
  const row = await env.DB.prepare(`
    SELECT id FROM ma_consent_log
    WHERE  user_id     = ?
    AND    purpose     = ?
    AND    consent_given = 1
    AND    withdrawn_at  IS NULL
    ORDER  BY recorded_at DESC
    LIMIT  1
  `).bind(userId, purpose).first();
  return row !== null;
}
```

---

## Cross-Border Transfer Gate

Under Art. 43, a transfer is permitted where the destination ensures sufficient protection. The CNDP's list is Délibération No. 236-2015 of 18 December 2015 (32 countries; amendable only by a later deliberation). Otherwise an Art. 44 derogation is required: express consent, one of the listed necessities, a bilateral or multilateral agreement, or the CNDP's express reasoned authorisation. Morocco's Convention 108 accession and the absence of an EU adequacy decision do not change these outbound rules.

```typescript
// workers/ma-transfer-gate.ts

// Délibération No. 236-2015 of 18 December 2015 (amending No. 465-2013), Art. 1.
// Verify against https://www.cndp.ma before relying on the list; Art. 2 allows
// amendment by a new deliberation.
export const CNDP_ADEQUATE_COUNTRIES = new Set([
  "DE", "AT", "BE", "BG", "CA", "CY", "DK", "ES", "EE", "FI", "FR", "GR",
  "HU", "IE", "IS", "IT", "LV", "LI", "LT", "LU", "MT", "NO", "NL", "PL",
  "PT", "CZ", "RO", "GB", "SK", "SI", "SE", "CH",
]);

export type MAArt44Derogation =
  | "express_consent"
  | "vital_interests"
  | "public_interest"
  | "legal_claim"
  | "contract"
  | "contract_third_party_interest"
  | "international_judicial_assistance"
  | "medical"
  | "bilateral_agreement"
  | "cndp_authorisation";

export function moroccoTransferBasis(
  destinationCountry: string,
  derogation?: MAArt44Derogation,
  authorisationRef?: string
): string | null {
  if (CNDP_ADEQUATE_COUNTRIES.has(destinationCountry.toUpperCase())) {
    return "art43_cndp_list";
  }
  if (!derogation) return null;
  if (derogation === "cndp_authorisation" && !authorisationRef) return null;
  return `art44_${derogation}`;
}

export async function assertMoroccoTransferPermitted(
  env: Env,
  destinationCountry: string,
  processingName: string,
  options: { derogation?: MAArt44Derogation; authorisationRef?: string } = {}
): Promise<string> {
  const basis = moroccoTransferBasis(
    destinationCountry,
    options.derogation,
    options.authorisationRef
  );

  if (!basis) {
    await env.DB.prepare(`
      INSERT INTO ma_transfer_block_log
        (destination_country, processing_name, blocked_at, law_reference)
      VALUES (?, ?, ?, 'MA_LAW_09-08_ART43_44')
    `).bind(destinationCountry, processingName, new Date().toISOString()).run();

    throw new Error(
      `Cross-border transfer to ${destinationCountry} blocked: destination is not on the ` +
      `CNDP list (Délibération 236-2015) and no Law 09-08 Article 44 derogation is recorded.`
    );
  }

  await env.DB.prepare(`
    INSERT INTO ma_transfer_log
      (destination_country, processing_name, basis, authorisation_ref, transferred_at)
    VALUES (?, ?, ?, ?, ?)
  `).bind(
    destinationCountry.toUpperCase(),
    processingName,
    basis,
    options.authorisationRef ?? null,
    new Date().toISOString()
  ).run();

  return basis;
}
```

---

## Individual Rights Handler (Droits d'accès / Rectification / Suppression)

Access is provided at reasonable intervals, "sans délais" and free (Art. 7); the controller may ask the CNDP to set response deadlines for legitimate access requests and object to manifestly abusive ones. Rectification, erasure or locking must be completed within ten clear days (Art. 8(a)), and the CNDP complaint route opens on refusal or silence.

```typescript
// workers/ma-rights.ts
type MARightType = "access" | "rectification" | "erasure" | "locking" | "objection";

export async function handleMoroccoRight(
  env: Env,
  userId: string,
  right: MARightType,
  details?: Record<string, unknown>
): Promise<Response> {
  const ref = `MA-${right.toUpperCase()}-${Date.now()}`;

  // Art. 8(a): rectification, erasure and locking within ten clear days.
  // Art. 7 (access) and Art. 9 (objection) set no fixed number of days.
  const statutoryDeadline =
    right === "rectification" || right === "erasure" || right === "locking"
      ? new Date(Date.now() + 10 * 24 * 60 * 60 * 1000).toISOString()
      : null;

  await env.DB.prepare(`
    INSERT INTO ma_rights_requests
      (reference, user_id, right_type, status, submitted_at, statutory_deadline_at)
    VALUES (?, ?, ?, 'pending', ?, ?)
  `).bind(ref, userId, right, new Date().toISOString(), statutoryDeadline).run();

  if (right === "erasure" || right === "locking") {
    // Soft-delete personal data; retain reference for CNDP accountability
    await env.DB.prepare(`
      UPDATE ma_consent_log
      SET    withdrawn_at = ?
      WHERE  user_id = ? AND withdrawn_at IS NULL
    `).bind(new Date().toISOString(), userId).run();
  }

  return new Response(JSON.stringify({
    reference: ref,
    status: "pending",
    statutoryDeadlineIso: statutoryDeadline,
  }), { headers: { "Content-Type": "application/json" } });
}
```

---

## Anti-patterns

- **Skipping CNDP declaration or authorisation before launch.** Unlike GDPR where you maintain an internal register, Morocco requires an **external filing** with CNDP. Processing may begin on receipt of the declaration (Art. 13); operating without the required filing is an offence (Art. 52).
- **Omitting the CNDP reference from the privacy notice.** Art. 5(1)(d) requires the notice to state the characteristics of the CNDP declaration receipt or authorisation.
- **Assuming Law 09-08 has no legitimate-interest basis.** Art. 4 lists legitimate interests alongside consent, legal obligation, contract, vital interests and public task.
- **Relying on Convention 108 accession as an adequacy finding.** Neither the EU nor the CNDP treats Convention 108 membership as automatic adequacy; outbound transfers follow Arts. 43-44.
- **Treating every sensitive or criminal-record processing as authorisation-only without checking Art. 12.** Health professionals and legal auxiliaries have express exceptions, and biometrics are not listed as sensitive in Art. 1(3).

---

## Gotchas

- The CNDP adequacy list has 32 countries (Délibération No. 236-2015) and can be amended only by a new deliberation; it differs from the EU adequacy list and from the set of Convention 108 parties.
- Law 09-08 has **no statutory breach-notification deadline**. Keep an internal incident log and do not present a 72-hour filing as a legal obligation.
- Law 09-08 applies to controllers established in Morocco and to non-established controllers whose processing means are located in Morocco; a non-established controller using such means must designate a representative in Morocco (Art. 2).
- The right-of-access deadline is **"sans délais"**, not 30 days; the controller can ask the CNDP for a deadline on legitimate requests. Rectification, erasure and locking run on a **10-clear-day** clock (Art. 8(a)).
- Under the CNDP procedure updated 24 July 2025, biomedical research uses prior authorisation form F-112 (protocol and ethics opinion), and video surveillance is a declaration on form F-214 under Délibération No. 350-2013.
- Arts. 45-50 establish the CNDP's national register; controllers do not maintain a separate public register, but must notify changes and deletions without delay (Art. 15).

---

## Verification

```bash
# 1. Check variables present
wrangler secret list | grep MA_CNDP

# 2. Verify consent schema
wrangler d1 execute example-db --command \
  "SELECT COUNT(*) FROM ma_consent_log"

# 3. Test consent recording
curl -X POST https://app.example.com/consent/ma \
  -H "Content-Type: application/json" \
  -d '{"userId":"ma-test-001","purpose":"analytics","language":"fr","noticeVersion":"1.0"}'

# 4. Test transfer gate (US is not on the CNDP list; supply an Art. 44 derogation or expect a block)
curl -X POST https://app.example.com/transfer-check \
  -H "Content-Type: application/json" \
  -d '{"destination":"US","processing":"user-profiles"}' | jq .
```

---

## Related

- [GDPR Consent Management on Cloudflare Workers](gdpr-consent-management-cloudflare-workers.md)
- [Cross-Border Data Transfer Mechanisms](cross-border-data-transfer-mechanisms.md)
- [Nigeria NDPR Workers D1](nigeria-ndpr-workers-d1.md)
- [Egypt Personal Data Protection Law Workers](egypt-personal-data-protection-law-workers.md)
- [Data Retention and Automated Deletion on Workers](data-retention-automated-deletion-workers.md)

---

## Sources

- Law 09-08 on the Protection of Individuals with regard to the Processing of Personal Data (Dahir No. 1-09-15 of 18 February 2009, Bulletin Officiel No. 5714 of 5 March 2009), BDJ: https://bdj.mmsp.gov.ma/Fr/Document/8974-Dahir.aspx
- CNDP — Law 09-08 page: https://www.cndp.ma/loi-09-08/
- CNDP — Notification procedure for processing (updated 24 July 2025): https://www.cndp.ma/wp-content/uploads/2025/07/CNDP_Procedure-de-Notification-des-traitements_20250724.pdf
- CNDP — Délibération No. 236-2015 of 18 December 2015 (list of adequate countries): https://www.cndp.ma/wp-content/uploads/2023/01/deliberation-n-236-2015-18-12-2015.pdf
- CNDP — notification procedures page: https://www.cndp.ma/procedures-de-notification-process/
- CNDP — official site: https://www.cndp.ma/
- Council of Europe — Welcome to Morocco, 55th state party to Convention 108: https://www.coe.int/en/web/data-protection/-/welcome-to-morocco-55th-state-party-to-convention-108-
- European Commission — Adequacy decisions: https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
