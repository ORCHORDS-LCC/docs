# Costa Rica PRODHAB Data Protection — Cloudflare Workers & D1

Date: 2026-08-23 / Author: example.com / Status: production

---

## Status correction

Corrected on 2026-12-25 against Ley 8968 (7 July 2011, published in La Gaceta 170 of 5 September 2011), its Reglamento (Decreto Ejecutivo 37554-JP) and PRODHAB guidance.

Earlier revisions said every database holding personal data must register under Art. 17, that transfers need PRODHAB authorisation or Binding Corporate Rules under Art. 21 with a published adequacy list and a hardcoded country set, that security measures sit in Art. 12, that rights are GDPR-style ARCO with a 10-business-day access period and 5-day cancellation period, that PRODHAB inspects under Art. 27, that Law 8968 applies to Costa Rican inhabitants wherever the processor sits, that registration expires and needs renewal, that notices must be in Spanish by law, and that fines reach ₡23 million (~USD 43k). Corrected positions:

- Arts. 7–8: the rights are access, rectification, suppression and consenting to transfer. The responsible party must comply free of charge and resolve within **5 business days** from receipt (Art. 7). The Reglamento adds revocation of consent within 5 business days and confirmation of cessation within 3 business days. There is no separate statutory "objection" right or a 10-day/5-day split in Art. 7.
- Consent (Art. 5(1)–(2)): prior, express, precise and unequivocal; express consent **in writing** (physical or electronic), revocable in the same form without retroactive effect, subject to the Art. 5(2) exceptions.
- The security duty is **Art. 10**; Art. 12 is the voluntary protocol ("protocolos de actuación") registered with PRODHAB; Art. 11 is the duty of confidentiality.
- Registration is **Art. 21** and covers only databases managed for distribution, diffusion or commercialisation. Non-registration where Art. 21 applies is gravísima (Art. 31(e)). The annual canon is **USD $200** (Art. 33); it is not a registration-renewal fee.
- Transfers: Art. 14 allows a transfer only when the data subject has expressly and validly authorised it and the transfer does not violate the law; transferring personal data to third-country databases without the data subject's consent is gravísima (Art. 31(f)). There is no adequacy list, no PRODHAB authorisation regime and no BCR framework. The `CR_ADEQUATE_COUNTRIES` set and the Art. 21 authorisation claim are removed.
- Sanctions (Art. 28): leves up to 5 salarios base; graves 5–20; gravísimas 15–30 plus suspension of the file's operation for 1–6 months (salarios base of the cargo de auxiliar judicial I under the national budget). The ₡23 million/USD 43k figure is removed.
- Scope: Art. 1 protects any person regardless of nationality, residence or domicile, and Art. 2 applies to personal data in automated or manual databases of public or private bodies. The claim that the law applies to Costa Rican inhabitants wherever the processor sits is not in the statute.
- Investigation: Art. 16 gives PRODHAB its registry and information powers; Art. 25 lets it order information and carry out in-situ inspections in a complaint; Art. 27 is the sanctioning procedure. The earlier "on-site inspections (Article 27)" citation was wrong.
- No statutory Spanish-only notice requirement is set out in Law 8968; a Spanish-language notice remains a sensible product choice under the Art. 5(3) information duty.

---

## Symptom / Use-case

Your SaaS product accepts sign-ups from Costa Rica. Legal counsel flags that Costa Rica has a dedicated data-protection regulator (PRODHAB) and Ley 8968 imposes consent, security and transfer rules. You need to know what changes to make in a Cloudflare Workers + D1 stack to reach a defensible compliance posture.

---

## Context

**Law 8968** ("Ley de Protección de la Persona Frente al Tratamiento de sus Datos Personales"), enacted 7 July 2011, is Costa Rica's primary data-protection statute. The **Agencia de Protección de Datos de los Habitantes (PRODHAB)**, an órgano de desconcentración máxima attached to the Ministerio de Justicia y Paz, enforces it (Arts. 15–16). Key obligations:

| Principle | Requirement |
|---|---|
| Consent | Prior, express, written consent (physical or electronic), revocable in the same form (Art. 5(1)–(2)) |
| Purpose limitation | Data collected for a declared purpose only and not excessive (Art. 5) |
| Data quality | Accurate, up to date, adequate and pertinent (Art. 5) |
| Security | Technical and organisational measures proportional to sensitivity (Art. 10) |
| Cross-border transfers | Only with the data subject's express and valid authorisation (Art. 14); transfer to third-country databases without consent is gravísima (Art. 31(f)) |
| Database registration | Only databases managed for distribution, diffusion or commercialisation must register with PRODHAB (Art. 21), with an annual USD $200 canon (Art. 33) |
| Rights | Access, rectification, suppression and consent to transfer, resolved free of charge within 5 business days (Art. 7) |

Sanctions are set in salarios base under Art. 28: up to 5 for leves, 5–20 for graves, and 15–30 plus suspension of file operation for 1–6 months for gravísimas.

---

## Database Registration (Art. 21 — Scoped, Not Universal)

Art. 21 requires registration with PRODHAB only for databases — public or private — managed for distribution, diffusion or commercialisation. Registration is not a general obligation for every database holding personal data, and it does not imply any transfer of the data. Registration carries an annual USD $200 canon (Art. 33). Keep the registration reference only for databases that fall within Art. 21.

```sql
-- Optional tracking for databases subject to Art. 21
CREATE TABLE IF NOT EXISTS cr_prodhab_registrations (
  database_name       TEXT PRIMARY KEY,
  registration_number TEXT NOT NULL,
  annual_canon_due    TEXT,
  registered_at       TEXT NOT NULL,
  scope_note          TEXT NOT NULL  -- why the database is managed for distribution/diffusion/commercialisation
);
```

**Practical tip:** register one database per logical purpose that is distributed or commercialised rather than one per D1 table. Databases that only support internal customer service do not become registrable merely because they contain personal data.

---

## Consent Management in Workers KV

Art. 5(4) makes processing or transferring personal data unlawful without the data subject's prior, free, express and conscious consent, recorded in writing or an equivalent form. For banks of data under Art. 21, store the registration ID alongside the consent record; otherwise the field stays null.

```typescript
// workers/consent.ts
interface CostaRicaConsent {
  userId: string;
  purposes: string[];         // e.g. ["analytics","marketing"]
  timestamp: string;          // ISO-8601
  ipCountry: string;          // from CF-IPCountry header
  consentVersion: string;     // must match current privacy-notice version
  consentText: string;        // exact notice shown; evidence of the written consent
  registeredDatabase: string | null; // Art. 21 registration number, when applicable
}

export async function recordCRConsent(
  env: Env,
  userId: string,
  purposes: string[],
  consentText: string,
  request: Request
): Promise<void> {
  const ipCountry = request.headers.get("CF-IPCountry") ?? "XX";

  const consent: CostaRicaConsent = {
    userId,
    purposes,
    timestamp: new Date().toISOString(),
    ipCountry,
    consentVersion: env.PRIVACY_NOTICE_VERSION,
    consentText,
    registeredDatabase: env.PRODHAB_DB_REGISTRATION_ID ?? null,
  };

  // 5-year product retention for consent evidence; Law 8968 does not set a
  // 5-year statutory retention period, so align this TTL with your retention policy.
  const ttl = 5 * 365 * 24 * 60 * 60;
  await env.CONSENT_KV.put(
    `cr:consent:${userId}`,
    JSON.stringify(consent),
    { expirationTtl: ttl }
  );
}

export async function hasCRConsent(
  env: Env,
  userId: string,
  purpose: string
): Promise<boolean> {
  const raw = await env.CONSENT_KV.get(`cr:consent:${userId}`);
  if (!raw) return false;
  const c = JSON.parse(raw) as CostaRicaConsent;
  return c.purposes.includes(purpose);
}
```

---

## D1 Schema — Personal Data Tracking

```sql
-- Track every personal-data attribute against its consent basis
CREATE TABLE IF NOT EXISTS cr_personal_data_inventory (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id       TEXT    NOT NULL,
  attribute     TEXT    NOT NULL,   -- e.g. "email","phone","dob"
  purpose       TEXT    NOT NULL,
  legal_basis   TEXT    NOT NULL DEFAULT 'consent',
  prodhab_db_id TEXT,               -- Art. 21 registration number, when applicable
  collected_at  TEXT    NOT NULL,
  expires_at    TEXT,               -- NULL = until consent withdrawn
  erased_at     TEXT
);

CREATE INDEX IF NOT EXISTS idx_cr_pdi_user ON cr_personal_data_inventory(user_id);
CREATE INDEX IF NOT EXISTS idx_cr_pdi_expires ON cr_personal_data_inventory(expires_at);

CREATE TABLE IF NOT EXISTS cr_rights_requests (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id      TEXT    NOT NULL,
  right_type   TEXT    NOT NULL CHECK (right_type IN ('access','rectification','suppression')),
  received_at  TEXT    NOT NULL,
  due_at       TEXT    NOT NULL,    -- 5 business days (Art. 7)
  resolved_at  TEXT,
  resolution   TEXT
);
```

---

## Rights Handler (Workers) — 5 Business Days

Art. 7 guarantees access, rectification and suppression of personal data, and consenting to the transfer of data. The responsible party must comply free of charge and resolve within **5 business days** of receiving the request. The Reglamento adds revocation of consent within 5 business days, notice to recipients within 5 business days so they execute the change, and a free confirmation of cessation within 3 business days.

```typescript
// workers/arco-handler.ts
const CR_RESPONSE_DAYS = 5; // Law 8968 Art. 7: 5 business days from receipt

function addDays(iso: string, days: number): string {
  const d = new Date(iso);
  d.setUTCDate(d.getUTCDate() + days); // calendar-day approximation; use a CR business-day calendar in production
  return d.toISOString();
}

export async function handleRights(
  request: Request,
  env: Env
): Promise<Response> {
  const { userId, right } = await request.json<{
    userId: string;
    right: "access" | "rectification" | "suppression";
  }>();

  const receivedAt = new Date().toISOString();
  const dueAt = addDays(receivedAt, CR_RESPONSE_DAYS);

  await env.DB.prepare(
    `INSERT INTO cr_rights_requests (user_id, right_type, received_at, due_at)
     VALUES (?, ?, ?, ?)`
  ).bind(userId, right, receivedAt, dueAt).run();

  switch (right) {
    case "access":
      return handleAccess(userId, env);
    case "rectification":
      return handleRectification(userId, request, env);
    case "suppression":
      return handleSuppression(userId, env);
    default:
      return new Response("Unknown right", { status: 400 });
  }
}

async function handleSuppression(userId: string, env: Env): Promise<Response> {
  // Mark rows as erased; retain a tombstone for regulatory accountability
  await env.DB.prepare(`
    UPDATE cr_personal_data_inventory
    SET    erased_at = ?
    WHERE  user_id   = ?
    AND    erased_at IS NULL
  `).bind(new Date().toISOString(), userId).run();

  // Purge KV consent record
  await env.CONSENT_KV.delete(`cr:consent:${userId}`);

  // Log the erasure event
  await env.DB.prepare(`
    INSERT INTO audit_log (event_type, subject_id, performed_at, detail)
    VALUES ('CR_SUPPRESSION', ?, ?, 'Art. 7 suppression executed')
  `).bind(userId, new Date().toISOString()).run();

  return new Response(JSON.stringify({ status: "suppressed" }), {
    headers: { "Content-Type": "application/json" },
  });
}
```

---

## Cross-Border Transfer Gate (Art. 14, Art. 31(f))

There is no adequacy list, PRODHAB authorisation or BCR route in Law 8968. Art. 14 permits a transfer only when the data subject has expressly and validly authorised it and the transfer does not violate the law; Art. 31(f) classifies transferring personal data of Costa Ricans or foreign residents to third-country databases without their consent as a **gravísima** offence carrying 15–30 salarios base and suspension of file operation for 1–6 months. Gate transfers on documented consent evidence, not on country lists.

```typescript
// workers/transfer-gate.ts
export async function transferGuard(
  env: Env,
  userId: string,
  destinationCountry: string,
  dataCategories: string[],
  consentEvidence: string | null
): Promise<void> {
  if (!consentEvidence) {
    await env.DB.prepare(`
      INSERT INTO cr_transfer_attempts (user_id, destination, data_categories, blocked_at, reason)
      VALUES (?, ?, ?, ?, 'CR_LAW_8968_NO_CONSENT')
    `).bind(
      userId,
      destinationCountry,
      JSON.stringify(dataCategories),
      new Date().toISOString()
    ).run();

    throw new Error(
      `Transfer to ${destinationCountry} requires express and valid authorization from ` +
      `the data subject (Law 8968 Art. 14); transfer without consent is gravísima under Art. 31(f).`
    );
  }

  await env.DB.prepare(`
    INSERT INTO cr_transfer_log (user_id, destination_country, legal_basis, evidence, transferred_at)
    VALUES (?, ?, 'consent', ?, ?)
  `).bind(userId, destinationCountry, consentEvidence, new Date().toISOString()).run();
}
```

---

## Security Measures Required by Law 8968 Article 10

Art. 10 requires the responsible party and, where applicable, the processor to adopt the technical, organisational and security measures needed to safeguard personal data against alteration, loss, unauthorised processing, consultation or access. Art. 12 allows voluntary protocols ("protocolos de actuación") to be filed with PRODHAB and registered, but does not itself impose the security duty. For a Workers/D1 deployment:

```typescript
// workers/security-controls.ts

// 1. Encrypt sensitive fields before writing to D1
import { subtle } from "node:crypto";

export async function encryptField(
  plaintext: string,
  keyHex: string
): Promise<string> {
  const key = await subtle.importKey(
    "raw",
    Buffer.from(keyHex, "hex"),
    { name: "AES-GCM" },
    false,
    ["encrypt"]
  );
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const ciphertext = await subtle.encrypt(
    { name: "AES-GCM", iv },
    key,
    new TextEncoder().encode(plaintext)
  );
  return Buffer.from(iv).toString("hex") + ":" +
         Buffer.from(ciphertext).toString("hex");
}

// 2. Rate-limit rights endpoints to prevent enumeration
export function rightsRateLimiter(request: Request): boolean {
  // Use Cloudflare Rate Limiting rules in wrangler.toml instead of in-band logic
  // This is a placeholder for documentation purposes
  return true;
}
```

---

## Anti-patterns

- **Registering nothing when Art. 21 applies.** Databases managed for distribution, diffusion or commercialisation must be registered; non-registration is gravísima (Art. 31(e)). Equally, do not invent a registration duty for databases outside Art. 21.
- **Relying on legitimate interest for marketing.** Art. 5(4) makes processing and transfer unlawful without prior, free, express and conscious consent recorded in writing or equivalent form; there is no GDPR-style legitimate-interest basis.
- **Treating Costa Rican rights as GDPR DSARs.** The statutory rights are access, rectification, suppression and consent to transfer, resolved free of charge within **5 business days** (Art. 7) — not a 30-day GDPR deadline or a 10-day/5-day split.
- **Relying on adequacy or BCRs for transfers.** Law 8968 has no adequacy list or BCR mechanism; transfer requires the data subject's express and valid authorisation (Art. 14), and transfer to third-country databases without consent is gravísima (Art. 31(f)).

---

## Gotchas

- Registration under Art. 21 carries an annual **USD $200 canon** (Art. 33). It is not a registration "renewal" that expires; keep the registration current and pay the annual canon.
- PRODHAB's investigative powers are Art. 16 (registry, information requests, access to databases in specific cases) and Art. 25 (complaints, including in-situ inspections and interim measures). Art. 27 is the sanctioning procedure.
- Law 8968 protects any person regardless of nationality, residence or domicile (Art. 1) and applies to personal data in automated or manual databases of public or private bodies (Art. 2). The Reglamento (Decreto Ejecutivo 37554-JP, Art. 2) applies where processing produces effects in Costa Rica or Costa Rican law applies by contract or international law.
- Special categories mirror GDPR sensitive data; Art. 31(a) makes processing sensitive data by private parties a gravísima offence, and Art. 28(c) adds a 1–6 month suspension of file operation.
- Suppression does not apply where it would harm third-party rights or a legal retention obligation applies; keep a tombstone and record the legal-hold assessment.

---

## Verification

```bash
# 1. Verify D1 schema exists
wrangler d1 execute example-db --command "SELECT * FROM cr_personal_data_inventory LIMIT 1"

# 2. Run a suppression request and confirm the 5-business-day deadline is stored
curl -X POST https://app.example.com/arco \
  -H "Content-Type: application/json" \
  -d '{"userId":"test-cr-001","right":"suppression"}'
wrangler d1 execute example-db --command "SELECT right_type, received_at, due_at FROM cr_rights_requests ORDER BY id DESC LIMIT 1"

# 3. Verify transfer gate blocks a transfer without consent evidence
curl -s -X POST https://app.example.com/transfer-check \
  -d '{"userId":"test-cr-001","destination":"US","categories":["email"]}' | jq .
```

---

## Related

- [GDPR Consent Management Cloudflare Workers](gdpr-consent-management-cloudflare-workers.md)
- [Colombia Habeas Data Workers D1](colombia-habeas-data-workers-d1-compliance.md)
- [Peru LPDP Workers D1](peru-lpdp-workers-d1.md)
- [Cross-Border Data Transfer Mechanisms](cross-border-data-transfer-mechanisms.md)
- [Data Retention Automated Deletion Workers](data-retention-automated-deletion-workers.md)

---

## Sources

- Ley 8968 "Ley de Protección de la Persona Frente al Tratamiento de sus Datos Personales" (La Gaceta 170, 5 September 2011): https://www.tse.go.cr/pdf/normativa/leydeprotecciondelapersona.pdf
- Ley 8968, SCIJ consolidated text: https://www.pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?nValor1=1&nValor2=70975&param2=NRTC&strTipM=TC
- Ley 8968, SINALEVI record: https://sinalevi.go.cr/ResultadosNormativa/Informacion?param1=70975&param2=85989&param3=2&param4=
- Reglamento a la Ley 8968 (Decreto Ejecutivo 37554-JP): https://www.tse.go.cr/pdf/normativa/reglamentoleyproteccionpersona.pdf
- PRODHAB official portal: https://www.prodhab.go.cr/
- PRODHAB — Preguntas frecuentes: https://www.prodhab.go.cr/preguntasfrecuentes.aspx
- Cloudflare Workers D1 docs: https://developers.cloudflare.com/d1/
