# South Africa POPIA Compliance on Cloudflare Workers and D1

- **Date:** 2026-08-22
- **Author:** example.com
- **Status:** production

## Status correction

Corrected on 2026-12-25 against the Protection of Personal Information Act 4 of 2013 (POPIA), Information Regulator guidance, and Cloudflare documentation.

Earlier revisions said D1 field encryption was platform-level AES-GCM, cited s.24(2) for a right to deletion, suggested a Cloudflare Smart Placement hint could confine processing to a South African PoP, described the R10 million fine without its infringement-notice route, and said failing to register an Information Officer is a separate offence. Corrected positions:

- POPIA has eight conditions for lawful processing (ss.8–25). Section 11(1)(a)–(f) lists the six processing grounds: consent; contract; legal obligation; protection of the data subject's legitimate interest; public law duty of a public body; and legitimate interests of the responsible party or a third party. Section 11(3) allows objection and governs direct marketing.
- Section 23 grants access; s.24(1)(a) grants correction or deletion of personal information that is inaccurate, irrelevant, excessive, out of date, incomplete, misleading or obtained unlawfully; s.24(1)(b) requires destruction or deletion of a record no longer authorised to retain; s.24(3) requires notification to third parties; s.24(4) requires notification to the data subject.
- Section 19 requires appropriate, reasonable technical and organisational measures; s.21(1) requires a written contract with operators; s.21(2) requires an operator to notify the responsible party immediately where there are reasonable grounds to believe personal information has been accessed or acquired by an unauthorised person. D1 encrypts all objects at rest with AES-256 (GCM preferred mode) and in transit with TLS at the platform level; the application-layer AES-GCM code below is field encryption on top of that.
- Section 22 requires notification to the Regulator and the affected data subject as soon as reasonably possible after discovery, with no risk threshold. Delay of data-subject notification is allowed only where a public body or the Regulator determines that a criminal investigation would be impeded (s.22(3)). Since 1 April 2025 all s.22 notifications are submitted through the Information Regulator eServices portal; there is no public notification API.
- Section 72 permits transfer only where the recipient is subject to an adequate law, binding corporate rules or a binding agreement substantially similar to POPIA (s.72(a)); the data subject consents (s.72(b)); necessary for a contract with the data subject (s.72(c)); or for the data subject's benefit and consent is not reasonably practicable (s.72(d)). D1 supports location hints only for ENAM, WNAM, WEUR, EEUR, APAC and OC (not `afr`), and jurisdictions only for `eu`, `fedramp` and `us`; hints are not guarantees. Cloudflare has PoPs in Cape Town, Durban and Johannesburg, but Smart Placement places a Worker near upstream backends and does not confine D1 data to a country.
- Section 55(2) says Information Officers may take up duties only after registration with the Regulator. The Regulator's POPIA FAQ states that it is not an offence for an organisation not to have a registered Information Officer, and that in the absence of a designated Information Officer the head of the organisation is liable for POPIA matters.
- Administrative fines are imposed through an infringement notice under s.109, not exceeding R10 million (s.109(2)(c)), with 30 days to pay, arrange instalments or elect trial in court (s.109(2)(d)); failure to comply with an enforcement notice is an offence under s.103(1) (s.107(a): fine or imprisonment of up to 10 years, or both).

## Symptom / Use-case

Example has South African users whose personal information is protected by the Protection of Personal Information Act 4 of 2013 (POPIA), in force since 1 July 2020 (existing processing had a one-year grace period ending 30 June 2021). The platform must implement lawful processing grounds, security safeguards, breach notification, data subject rights, and cross-border transfer conditions. The Information Regulator can impose an administrative fine of up to R10 million by infringement notice (s.109(2)(c)), and non-compliance with an enforcement notice is an offence under s.103(1) (penalty s.107(a)).

## Context

POPIA is South Africa's comprehensive data protection law administered by the Information Regulator. It establishes eight conditions for lawful processing of personal information (PI): accountability, processing limitation, purpose specification, further processing limitation, information quality, openness, security safeguards, and data subject participation. For an anonymous social platform, the critical conditions are processing limitation (one of the s.11(1)(a)–(f) grounds), security safeguards (s.19 technical and organisational measures, s.21 operator contracts and s.22 breach notification), and data subject participation (access under s.23, correction and deletion under s.24). Cross-border transfers of PI to Cloudflare's data centres outside South Africa must satisfy a s.72 condition, for example an adequate law, binding corporate rules or a binding agreement substantially similar to POPIA, or consent.

## Condition 1 – Processing Limitation and Lawful Basis

Section 11(1)(a)–(f) requires at least one lawful processing ground. For Example, user-generated posts use consent (s.11(1)(a)); abuse detection uses the legitimate interests of the responsible party (s.11(1)(f)), subject to the balancing required by that ground. The lawful basis is recorded in D1 at collection time.

```typescript
// worker/popia-consent.ts
export type PopiaBasis =
  | "consent"               // s.11(1)(a)
  | "contract"              // s.11(1)(b)
  | "legal_obligation"      // s.11(1)(c)
  | "data_subject_interest" // s.11(1)(d)
  | "public_law_duty"       // s.11(1)(e)
  | "legitimate_interest";  // s.11(1)(f)

export interface ProcessingRecord {
  subjectRef: string;      // pseudonymous ID, not name
  purpose: string;
  basis: PopiaBasis;
  collectedAt: number;
  retentionDays: number;
}

export async function recordProcessingBasis(
  db: D1Database,
  record: ProcessingRecord,
): Promise<void> {
  await db
    .prepare(
      `INSERT INTO popia_processing_records
         (subject_ref, purpose, basis, collected_at, retention_days)
       VALUES (?, ?, ?, ?, ?)`,
    )
    .bind(
      record.subjectRef,
      record.purpose,
      record.basis,
      record.collectedAt,
      record.retentionDays,
    )
    .run();
}

export async function getProcessingRecords(
  db: D1Database,
  subjectRef: string,
): Promise<ProcessingRecord[]> {
  const { results } = await db
    .prepare(
      `SELECT subject_ref, purpose, basis, collected_at, retention_days
         FROM popia_processing_records
        WHERE subject_ref = ?`,
    )
    .bind(subjectRef)
    .all<ProcessingRecord>();
  return results;
}
```

## Condition 7 – Security Safeguards and Breach Notification

Section 19 requires appropriate, reasonable technical and organisational measures to prevent loss, damage or unauthorised access. Section 21(1) requires a written contract binding an operator to the same security obligations, and s.21(2) requires an operator to notify the responsible party immediately where there are reasonable grounds to believe PI has been accessed or acquired by an unauthorised person. D1 encrypts all stored objects at rest with AES-256 (GCM preferred mode) and in transit with TLS; the application-layer AES-GCM field encryption below is layered on top of D1's storage encryption.

```typescript
// worker/popia-crypto.ts
const ALGORITHM = { name: "AES-GCM", length: 256 };

export async function importEncKey(rawBase64: string): Promise<CryptoKey> {
  const raw = Uint8Array.from(atob(rawBase64), (c) => c.charCodeAt(0));
  return crypto.subtle.importKey("raw", raw, ALGORITHM, false, [
    "encrypt",
    "decrypt",
  ]);
}

export async function encryptField(
  key: CryptoKey,
  plaintext: string,
): Promise<string> {
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const ct = await crypto.subtle.encrypt(
    { name: "AES-GCM", iv },
    key,
    new TextEncoder().encode(plaintext),
  );
  // Store iv:ciphertext as base64 separated by "."
  const encode = (b: ArrayBuffer) =>
    btoa(String.fromCharCode(...new Uint8Array(b)));
  return `${encode(iv.buffer)}.${encode(ct)}`;
}

export async function decryptField(
  key: CryptoKey,
  encoded: string,
): Promise<string> {
  const [ivB64, ctB64] = encoded.split(".");
  const decode = (b64: string) =>
    Uint8Array.from(atob(b64), (c) => c.charCodeAt(0));
  const plainBuf = await crypto.subtle.decrypt(
    { name: "AES-GCM", iv: decode(ivB64) },
    key,
    decode(ctB64),
  );
  return new TextDecoder().decode(plainBuf);
}
```

On discovery of a security compromise, s.22(1)–(6) requires the responsible party to notify the Regulator and the affected data subject as soon as reasonably possible (s.22(2)). Notification may be delayed only if a public body or the Regulator determines that a criminal investigation would be impeded (s.22(3)); written notification must be given by post, email, website notice or news media as directed (s.22(4)); it must contain sufficient information, including possible consequences, to allow the data subject to mitigate harm (s.22(5)); and the Regulator may direct further publicity (s.22(6)). There is no risk threshold in s.22 — record the incident, notify via the Information Regulator eServices portal, and keep the submission reference in D1.

## Condition 8 – Data Subject Participation (Rights API)

Section 23 grants data subjects the right to access their information. Section 24(1)(a) grants the right to correct or delete PI that is inaccurate, irrelevant, excessive, out of date, incomplete, misleading or obtained unlawfully, and s.24(1)(b) requires destruction or deletion of a record no longer authorised to be retained; s.24(3) requires notification to third parties and s.24(4) notification to the data subject. The Example rights API handles access, correction and deletion via a single Worker route.

```typescript
// worker/popia-rights.ts
export async function handlePopiaDsr(
  request: Request,
  db: D1Database,
  subjectRef: string,
): Promise<Response> {
  const { pathname } = new URL(request.url);

  if (request.method === "GET" && pathname === "/popia/access") {
    const { results } = await db
      .prepare(
        `SELECT post_id, created_at, content_hash
           FROM posts WHERE subject_ref = ? ORDER BY created_at DESC`,
      )
      .bind(subjectRef)
      .all();
    return Response.json({ data: results });
  }

  if (request.method === "PATCH" && pathname === "/popia/correct") {
    const { field, value } = await request.json<{ field: string; value: string }>();
    const ALLOWED_FIELDS = new Set(["display_name", "bio"]);
    if (!ALLOWED_FIELDS.has(field)) {
      return new Response("Field not correctable", { status: 422 });
    }
    await db
      .prepare(`UPDATE user_profiles SET ${field} = ? WHERE subject_ref = ?`)
      .bind(value, subjectRef)
      .run();
    return Response.json({ corrected: field });
  }

  if (request.method === "DELETE" && pathname === "/popia/delete") {
    await db.batch([
      db.prepare("DELETE FROM posts WHERE subject_ref = ?").bind(subjectRef),
      db.prepare("DELETE FROM user_profiles WHERE subject_ref = ?").bind(subjectRef),
      db.prepare("DELETE FROM popia_processing_records WHERE subject_ref = ?").bind(subjectRef),
    ]);
    return new Response(null, { status: 204 });
  }

  return new Response("Not Found", { status: 404 });
}
```

## Cross-Border Transfer Safeguards

Section 72 restricts transfers of PI outside South Africa unless one of its conditions is met: (a) the recipient is subject to a law, binding corporate rules or a binding agreement providing an adequate level of protection substantially similar to POPIA; (b) the data subject consents; (c) the transfer is necessary for the performance of a contract between the data subject and the responsible party or for pre-contractual measures; or (d) the transfer is for the benefit of the data subject, it is not reasonably practicable to obtain consent, and the data subject would likely consent.

Cloudflare has points of presence in Cape Town (CPT), Durban (DUR) and Johannesburg (JNB), but D1 has no Africa region: location hints are not supported for `afr`, and D1 databases run in one of the supported regions (ENAM, WNAM, WEUR, EEUR, APAC, OC) with read replicas in supported regions; `jurisdiction` is supported only for `eu`, `fedramp` and `us`, and hints are not guarantees. Workers Smart Placement moves execution near the backend (including D1), not within a country. Document the s.72 condition in the Cloudflare DPA or processor terms (or with the data subject's consent) and record the basis in `popia_transfer_log`.

```typescript
// worker/popia-transfer-log.ts
export type PopiaTransferSafeguard =
  | "adequate_law"        // s.72(a)
  | "binding_agreement"   // s.72(a)
  | "consent"             // s.72(b)
  | "contract"            // s.72(c)
  | "data_subject_benefit"; // s.72(d)

export async function logCrossBorderTransfer(
  db: D1Database,
  subjectRef: string,
  destinationCountry: string,
  safeguard: PopiaTransferSafeguard,
): Promise<void> {
  await db
    .prepare(
      `INSERT INTO popia_transfer_log
         (subject_ref, destination_country, safeguard, transferred_at)
       VALUES (?, ?, ?, ?)`,
    )
    .bind(subjectRef, destinationCountry, safeguard, Date.now())
    .run();
}
```

## Anti-patterns

- Storing clear-text email addresses or mobile numbers in D1 without field-level encryption fails the reasonableness standard in s.19.
- Omitting a lawful processing basis record makes it impossible to demonstrate compliance during an Information Regulator investigation; silence is not a defence.
- Using a blanket consent checkbox that does not specify each processing purpose violates Condition 3 (purpose specification) and renders the consent invalid under s.11(1)(a).
- Claiming that a regional hint or Smart Placement confines D1 data to South Africa: D1 has no Africa region and a transfer outside South Africa still needs a s.72 condition.

## Gotchas

- POPIA's definition of "personal information" is broad and includes IP addresses, device identifiers and online identifiers — even for an "anonymous" platform. Pseudonymous IDs that can be re-linked to an individual still count.
- The Information Officer is registered with the Regulator through the eServices portal and may take up duties only after registration (s.55(2)). The Regulator's FAQ states that not having a registered Information Officer is not an offence, but where no Information Officer is designated the head of the organisation is liable for POPIA matters.
- Breach notification under s.22 has no risk threshold and is submitted through the Information Regulator eServices portal (since 1 April 2025); there is no public API. Keep the portal reference with the incident record.

## Verification

```bash
# Confirm processing basis records exist for a test subject
wrangler d1 execute example-db \
  --command "SELECT * FROM popia_processing_records WHERE subject_ref = 'test-user-001';"

# Confirm transfer log entries include safeguard type
wrangler d1 execute example-db \
  --command "SELECT destination_country, safeguard FROM popia_transfer_log LIMIT 5;"

# Exercise the access right end-to-end
curl -si -H "Authorization: Bearer $TEST_TOKEN" \
  https://app.example.com/popia/access | jq .
```

## Related

- [GDPR data subject rights API](gdpr-data-subject-rights-api.md)
- [Cross-border data transfer mechanisms](cross-border-data-transfer-mechanisms.md)
- [Data retention and automated deletion on Workers](data-retention-automated-deletion-workers.md)

## Sources

- POPIA (Act 4 of 2013), official PDF: https://www.justice.gov.za/legislation/acts/2013-004.pdf
- POPIA, Gazetted text: https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013popi.pdf
- Information Regulator: https://inforegulator.org.za/
- Information Regulator — POPIA: https://inforegulator.org.za/popia/
- Information Regulator — eServices portal: https://eservices.inforegulator.org.za
- Information Regulator — Guidelines on completing a Security Compromise Notification under s.22: https://inforegulator.org.za/wp-content/uploads/2020/07/Guidelines-on-completing-a-Security-Compromise-Notification-ito-Section-22-POPIA.pdf
- Cloudflare — D1 data location: https://developers.cloudflare.com/d1/configuration/data-location/
- Cloudflare — D1 data security: https://developers.cloudflare.com/d1/reference/data-security/
- Cloudflare — Workers Smart Placement: https://developers.cloudflare.com/workers/configuration/placement/
- Cloudflare — network locations: https://www.cloudflare.com/network/
