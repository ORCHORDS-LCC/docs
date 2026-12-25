# Argentina Personal Data Protection Law 25.326 — Cloudflare Workers + D1 Compliance

Date: 2026-08-23 / Author: example.com / Status: production

---

## Status correction

Earlier revisions of this card stated that the Art. 5 consent exceptions included vital
interests, public interest and legitimate interest "as interpreted by AAIP Disposición
11-E/2006", that sensitive data requires "explicit written consent", that every database
holding data of Argentine residents must be registered, that access is free once per year
with a 5-business-day response deadline, that Art. 12 requires AAIP to authorise transfers
to non-adequate countries, and that Art. 31 provides a 5-year registration ban and statutory
mild/serious/very serious sanction tiers. Corrected on 2026-12-25 against Law 25,326,
Decree 1558/2001 and AAIP texts:

- **Consent (Art. 5):** consent must be free, express and informed, given in writing or by
  equivalent means. The only statutory exceptions are (a) data from unrestricted public
  sources, (b) state functions or a legal obligation, (c) limited lists (name, national ID,
  tax or social-security ID, occupation, date of birth, address), (d) a contractual,
  scientific or professional relationship where necessary for its purpose, and (e) financial
  entities under Law 21,526 (Art. 5(2)). Vital interests, public interest and legitimate
  interest are not statutory exceptions. Disposición DNPDP 11/2006 is a data-security
  resolution, not consent guidance.
- **Sensitive data (Arts. 2 and 7):** racial or ethnic origin, political opinions, religious,
  philosophical or moral convictions, union membership, health, and sexual life. Sensitive
  data may be collected only where reasons of general interest are authorised by law or for
  non-identifiable statistical or scientific purposes (Art. 7(2)); forming files that reveal
  sensitive data is prohibited except for the narrow Art. 7(3) exceptions. Criminal-record
  data is restricted to competent public authorities (Art. 7(4)). Explicit written consent
  is not a general gateway for sensitive data, and biometric and genetic data are not
  enumerated as sensitive.
- **Registration (Art. 21):** public files and private files "destined to provide reports"
  must be registered; Decree 1558/2001 Art. 1 defines the latter as files that exceed
  exclusively personal use or whose purpose is cession or transfer of personal data. The
  registry is the RNBD, administered by the DNPDP within AAIP; AAIP is the enforcement
  authority.
- **Data subject rights:** access must be answered within **10 calendar days** of formal
  intimation (Art. 14(2)) and is free at intervals of not less than **six months** unless
  legitimate interest is shown (Art. 14(3)). Rectification, update and suppression must be
  carried out within **5 business days** of the claim (Art. 16(2)), with notification to
  assignees within 5 business days (Art. 16(4)); suppression may be refused where it would
  harm third-party rights or a legal retention duty applies (Art. 16(5)), and data must be
  blocked and annotated during verification (Art. 16(6)). There is no general objection
  right; Art. 27(3) lets a data subject request at any time the removal or blocking of their
  name from advertising data banks, without a fixed statutory deadline.
- **International transfers (Art. 12):** transfers to countries or international organisations
  without adequate protection are prohibited; statutory exceptions are (a) international
  judicial cooperation, (b) medical data exchange for treatment or epidemiological research,
  (c) banking or stock-exchange transfers, (d) international treaties, and (e) intelligence
  cooperation against organised crime, terrorism and drug trafficking (Art. 12(2)). Decree
  1558/2001 Art. 12 adds explicit consent and public-register exceptions, and provides that
  adequate protection may derive from law, self-regulation or contractual clauses. AAIP model
  clauses are set out in Disposición 60-E/2016 (as amended by Resolution 34/2019), Resolution
  198/2023 (RIPD clauses) and Resolution 188/2026 (Convention 108 clauses); other clauses must
  be submitted to AAIP for approval within 30 calendar days of signature.
- **AAIP adequate-country list:** EU and EEA member states, United Kingdom, Switzerland,
  Guernsey, Jersey, Isle of Man, Faroe Islands, Andorra, New Zealand, Uruguay, Canada (private
  sector only) and Israel (automated processing only). Japan and South Korea are not listed.
- **Sanctions (Art. 31):** apercibimiento (warning), suspensión, multa of ARS 1,000 to ARS
  100,000, clausura or cancelación. There is no 5-year registration ban and the law does not
  create mild/serious/very serious tiers; Resolución AAIP 126/2024 classifies infractions and
  grading for Laws 25,326 and 26,951, and Resolución AAIP 244/2022 caps multiple fines for the
  same conduct at ARS 3M, 10M or 15M depending on the scale.
- **Reform status:** as of December 2026 no reform has been enacted; the 2023 draft lost
  parliamentary status and new bills (including 1751-D-2026 and 3397-D-2026) remain in
  committee without an opinion.

---

## Symptom / Use-case

example project processes personal data of Argentine users. Argentina's Ley de Protección de Datos Personales N° 25.326 (LPDP, 2000) is enforced by the AAIP (Agencia de Acceso a la Información Pública, formerly DNPDP). Argentina holds **EU adequacy** status, meaning SCCs are not required for EU→AR transfers, and Argentine law itself restricts outbound transfers to countries without equivalent protection. A companion article (`argentina-pdpa-data-localization-workers.md`) covers data localisation only; this article covers the full LPDP compliance posture including consent, data subject rights, sensitive data, database registration, and cross-border transfer obligations.

---

## Context

Key LPDP pillars for a pseudonymous social platform:

- **Consent** (Art. 5): must be free, express, and informed, given in writing or by equivalent means. The statutory exceptions are limited to the five cases in Art. 5(2): unrestricted public sources, state functions or legal obligation, limited contact/identity lists, a necessary contractual/scientific/professional relationship, and financial entities under Law 21,526.
- **Sensitive data** (Art. 2 & 7): racial or ethnic origin, political opinions, religious/philosophical/moral convictions, union membership, health, sexual life. Processable only where general-interest reasons are authorised by law or for non-identifiable statistical/scientific purposes (Art. 7(2)); forming files that reveal sensitive data is prohibited save the narrow Art. 7(3) exceptions. Criminal-record data is restricted to competent public authorities (Art. 7(4)).
- **Database registration** (Art. 21): public files and private files destined to provide reports — including private files that exceed exclusively personal use or are meant for cession or transfer — must be registered with the RNBD administered by the DNPDP within AAIP. Data held may not go beyond what was declared (Art. 21(3)).
- **Data subject rights** (Art. 14-16): access within 10 calendar days of formal intimation, free at intervals of not less than six months unless legitimate interest is shown; rectification, update or suppression within 5 business days of the claim, with notification to assignees within 5 business days. Art. 27(3) provides an advertising-database removal/blocking request at any time with no fixed deadline.
- **Cross-border transfers** (Art. 12): prohibited to countries or international organisations without "adequate" protection unless an Art. 12(2) exception applies or Decree 1558/2001 Art. 12 is satisfied (explicit consent, public-register exception, or adequacy derived from law, self-regulation or contractual clauses — AAIP model clauses or clauses approved by AAIP within 30 days of signature).
- **Sanctions** (Art. 31): warning, suspension, fine of ARS 1,000–100,000, closure or cancellation; Resolución AAIP 126/2024 grades infractions, and Resolución AAIP 244/2022 caps multiple fines for the same conduct at ARS 3M/10M/15M.

---

## 1 — Database Registration Stub

```typescript
// src/ar/database-registry.ts
// Art. 21 LPDP + Decree 1558/2001 Art. 1: public files and private files "destined to provide
// reports" (files exceeding exclusively personal use or meant for cession/transfer of personal
// data) must be registered with the RNBD, administered by the DNPDP within AAIP.
// Registration is done via AAIP's online portal: https://www.argentina.gob.ar/aaip/datospersonales/tramites
// This module produces the registration manifest to submit.

export interface RegistrationManifest {
  database_name: string;
  controller: string;
  cuit: string;                    // Argentine tax ID of the controller
  purpose: string;
  categories: string[];
  recipients: string[];
  cross_border: boolean;
  contact_email: string;
}

export function buildRegistrationManifest(): RegistrationManifest {
  return {
    database_name: 'example project_PLATFORM_USERS',
    controller: 'example project Platform S.A.S.',
    cuit: process.env.AR_CUIT ?? '',
    purpose: 'Operation of an anonymous social discussion platform',
    categories: ['pseudonymous_handle', 'hashed_email', 'post_content', 'ip_country'],
    recipients: ['Cloudflare Inc. (infrastructure)'],
    cross_border: true,
    contact_email: 'privacidad@example project.example.com',
  };
}
```

---

## 2 — Consent Capture with LPDP Art. 5 Requirements

```typescript
// src/ar/consent.ts
// Consent must be: libre (free), expresa (express), informada (informed), in writing or by
// equivalent means (Art. 5(1)). Art. 5(2) lists the only exceptions to consent.
// Sensitive data is NOT processable on consent alone: Art. 7(2) requires general-interest
// reasons authorised by law or non-identifiable statistical/scientific purposes; Art. 7(3)
// prohibits forming files revealing sensitive data except its narrow exceptions.

export interface LPDPConsentRecord {
  account_id: string;
  purpose: string;
  is_sensitive: boolean;
  consent_text_shown: string;  // verbatim text the user consented to
  consent_ts: number;
  ip_country_at_consent: string;
  withdrawn_ts?: number;
}

export async function recordConsent(
  db: D1Database,
  record: LPDPConsentRecord,
): Promise<void> {
  const id = crypto.randomUUID();
  await db.prepare(
    `INSERT INTO ar_consent_records
     (id, account_id, purpose, is_sensitive, consent_text_hash, consent_ts, ip_country)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    record.account_id,
    record.purpose,
    record.is_sensitive ? 1 : 0,
    await sha256(record.consent_text_shown),
    record.consent_ts,
    record.ip_country_at_consent,
  ).run();
}

async function sha256(text: string): Promise<string> {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return Array.from(new Uint8Array(buf)).map((b) => b.toString(16).padStart(2, '0')).join('');
}

export async function withdrawConsent(
  db: D1Database,
  accountId: string,
  purpose: string,
): Promise<void> {
  await db.prepare(
    `UPDATE ar_consent_records SET withdrawn_ts = ?
     WHERE account_id = ? AND purpose = ? AND withdrawn_ts IS NULL`,
  ).bind(Math.floor(Date.now() / 1000), accountId, purpose).run();
}
```

---

## 3 — Data Subject Rights: Access (Art. 14)

```typescript
// src/ar/art14-access.ts
// Art. 14(2): the controller must answer an access request within 10 calendar days of
// formal (fehaciente) intimation.
// Art. 14(3): access is free at intervals of not less than six months unless the data
// subject shows a legitimate interest for a shorter interval.

const SIX_MONTHS = 182 * 24 * 3600;

export async function fulfillAccess(
  db: D1Database,
  accountId: string,
): Promise<Record<string, unknown>> {
  const lastRequest = await db.prepare(
    `SELECT requested_at FROM ar_dsr_log
     WHERE account_id = ? AND right_type = 'access'
     ORDER BY requested_at DESC LIMIT 1`,
  ).bind(accountId).first<{ requested_at: number }>();

  const now = Math.floor(Date.now() / 1000);
  if (lastRequest && now - lastRequest.requested_at < SIX_MONTHS) {
    return {
      error: 'six_month_limit_reached',
      next_eligible_at: new Date((lastRequest.requested_at + SIX_MONTHS) * 1000).toISOString(),
    };
  }

  const [profile, consents, posts] = await Promise.all([
    db.prepare(`SELECT pseudonym, email_hash, created_at FROM accounts WHERE id = ?`)
      .bind(accountId).first(),
    db.prepare(`SELECT purpose, is_sensitive, consent_ts FROM ar_consent_records WHERE account_id = ?`)
      .bind(accountId).all(),
    db.prepare(`SELECT post_id, body_hash, created_at FROM posts WHERE account_id = ?`)
      .bind(accountId).all(),
  ]);

  await db.prepare(
    `INSERT INTO ar_dsr_log (account_id, right_type, requested_at) VALUES (?, 'access', ?)`,
  ).bind(accountId, now).run();

  return {
    law: 'Argentina LPDP 25.326 Art.14',
    response_deadline_calendar_days: 10,
    generated_at: new Date().toISOString(),
    profile,
    consents: consents.results,
    posts: posts.results,
  };
}
```

---

## 4 — Rectification and Deletion (Art. 15 & 16)

```typescript
// src/ar/art15-16-rectification-deletion.ts
// Art. 16(2): rectification, update or suppression must be carried out within 5 business
// days of the claim. Art. 16(4): the controller must notify assignees within 5 business days
// of the rectification or suppression. Art. 16(5): suppression may be refused if it would
// harm third-party rights or a legal retention obligation applies. Art. 16(6): during
// verification the data must be blocked and annotated.

export async function rectifyData(
  db: D1Database,
  accountId: string,
  field: 'pseudonym' | 'email_hash',
  newValue: string,
): Promise<void> {
  const stmts: Record<string, string> = {
    pseudonym:  `UPDATE accounts SET pseudonym  = ?, updated_at = ? WHERE id = ?`,
    email_hash: `UPDATE accounts SET email_hash = ?, updated_at = ? WHERE id = ?`,
  };
  await db.batch([
    db.prepare(stmts[field]).bind(newValue, Math.floor(Date.now() / 1000), accountId),
    db.prepare(
      `INSERT INTO ar_dsr_log (account_id, right_type, requested_at) VALUES (?, 'rectification', ?)`,
    ).bind(accountId, Math.floor(Date.now() / 1000)),
    // Art. 16(4): queue notice to assignees; must be sent within 5 business days.
    db.prepare(
      `INSERT INTO ar_assignee_notices (account_id, kind, created_at)
       VALUES (?, 'rectification', ?)`,
    ).bind(accountId, Math.floor(Date.now() / 1000)),
  ]);
}

export async function deleteAccount(
  db: D1Database,
  accountId: string,
): Promise<{ deleted: boolean; reason?: string }> {
  // Art. 16(5): suppression may be refused if it would harm third-party rights or a
  // legal retention obligation applies (e.g. court order); block/annotate meanwhile (Art. 16(6)).
  const hold = await db.prepare(
    `SELECT id FROM legal_holds WHERE account_id = ? LIMIT 1`,
  ).bind(accountId).first();

  if (hold) {
    await db.prepare(
      `UPDATE accounts SET blocked = 1, blocked_at = ? WHERE id = ?`,
    ).bind(Math.floor(Date.now() / 1000), accountId).run();
    await db.prepare(
      `INSERT INTO ar_dsr_log (account_id, right_type, requested_at, outcome)
       VALUES (?, 'deletion', ?, 'refused_legal_hold')`,
    ).bind(accountId, Math.floor(Date.now() / 1000)).run();
    return { deleted: false, reason: 'legal_hold_active' };
  }

  await db.batch([
    db.prepare(`DELETE FROM posts WHERE account_id = ?`).bind(accountId),
    db.prepare(`DELETE FROM ar_consent_records WHERE account_id = ?`).bind(accountId),
    db.prepare(`DELETE FROM accounts WHERE id = ?`).bind(accountId),
    db.prepare(
      `INSERT INTO ar_dsr_log (account_id, right_type, requested_at, outcome)
       VALUES (?, 'deletion', ?, 'completed')`,
    ).bind(accountId, Math.floor(Date.now() / 1000)),
    db.prepare(
      `INSERT INTO deletion_audit (account_id, law, ts) VALUES (?, 'AR-LPDP-25326', ?)`,
    ).bind(accountId, Math.floor(Date.now() / 1000)),
    // Art. 16(4): queue notice to assignees; must be sent within 5 business days.
    db.prepare(
      `INSERT INTO ar_assignee_notices (account_id, kind, created_at)
       VALUES (?, 'suppression', ?)`,
    ).bind(accountId, Math.floor(Date.now() / 1000)),
  ]);
  return { deleted: true };
}
```

---

## 5 — Cross-Border Transfer Enforcement (Art. 12)

```typescript
// src/ar/transfer-guard.ts
// Art. 12(1) LPDP: transfers to countries, international or supranational organisations
// without adequate protection are prohibited. Art. 12(2) exceptions are only:
//   (a) international judicial cooperation; (b) medical data exchange for treatment or
//   epidemiological research; (c) banking/stock-exchange transfers; (d) international
//   treaties; (e) intelligence cooperation against organised crime, terrorism and drug
//   trafficking.
// Decree 1558/2001 Art. 12 adds explicit consent and public-register exceptions, and lets
// adequacy derive from law, self-regulation or contractual clauses (AAIP model clauses —
// Disposición 60-E/2016, Resolution 198/2023, Resolution 188/2026 — or clauses submitted to
// AAIP for approval within 30 calendar days of signature).
// Argentina itself has EU adequacy, so EU→AR flows are covered by Decision 2003/490/EC.

// AAIP adequate-country list (Disposición DNPDP 60/2016 as amended by Resolution AAIP 34/2019):
// EU/EEA member states, UK, Switzerland, Guernsey, Jersey, Isle of Man, Faroe Islands,
// Andorra, New Zealand, Uruguay, Canada (private sector only), Israel (automated processing
// only). Japan and South Korea are NOT listed.
const AAIP_ADEQUATE_COUNTRIES = new Set([
  'AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE',
  'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE',
  'IS', 'LI', 'NO',
  'GB', 'CH', 'GG', 'JE', 'IM', 'FO', 'AD', 'NZ', 'UY', 'CA', 'IL',
]);

export interface TransferContext {
  destinationIso2: string;
  hasModelClauses: boolean;   // AAIP model clauses or clauses approved by AAIP within 30 days
  hasExplicitConsent: boolean; // Decree 1558/2001 Art. 12 exception
  hasArt12Exception: boolean;  // Art. 12(2)(a)-(e)
}

export function assertTransferLawful(ctx: TransferContext): void {
  if (AAIP_ADEQUATE_COUNTRIES.has(ctx.destinationIso2)) return;
  if (ctx.hasArt12Exception) return;
  if (ctx.hasExplicitConsent) return;
  if (ctx.hasModelClauses) return;
  throw new Error(
    `AR LPDP Art. 12 — transfer to ${ctx.destinationIso2} requires adequacy, an Art. 12(2) exception, explicit consent under Decree 1558/2001 Art. 12, or AAIP model clauses/approval.`,
  );
}

export async function logCrossBorderTransfer(
  db: D1Database,
  accountId: string,
  destination: string,
  basis: 'adequacy' | 'art12_exception' | 'explicit_consent' | 'contractual_clauses',
): Promise<void> {
  await db.prepare(
    `INSERT INTO ar_cross_border_log (account_id, destination, basis, ts)
     VALUES (?, ?, ?, ?)`,
  ).bind(accountId, destination, basis, Math.floor(Date.now() / 1000)).run();
}
```

---

## 6 — Advertising-Database Removal Requests (Art. 27 par. 3)

```typescript
// src/ar/advertising-removal.ts
// Art. 27(3): a data subject may request at any time the removal or blocking of their name
// from advertising data banks. Law 25,326 sets no statutory deadline for responding; do not
// present an internal SLA as a statutory deadline. The right applies to advertising data
// banks, not to every processing purpose.

export async function recordAdvertisingRemoval(
  db: D1Database,
  accountId: string,
): Promise<void> {
  await db.prepare(
    `INSERT INTO ar_advertising_removals (account_id, requested_at)
     VALUES (?, ?)`,
  ).bind(accountId, Math.floor(Date.now() / 1000)).run();
}

export async function advertisingAllowed(
  db: D1Database,
  accountId: string,
): Promise<boolean> {
  const removal = await db.prepare(
    `SELECT id FROM ar_advertising_removals WHERE account_id = ? LIMIT 1`,
  ).bind(accountId).first();
  return !removal;
}
```

---

## Anti-patterns

- **Omitting database registration**: files within Art. 21 and Decree 1558/2001 Art. 1 must be registered with the RNBD; holding data beyond what was declared is itself a violation (Art. 21(3)).
- **Treating consent as sufficient for sensitive data**: Art. 7(2) permits sensitive data only for general-interest reasons authorised by law or non-identifiable statistical/scientific purposes; Art. 7(3) prohibits forming files revealing sensitive data except its narrow exceptions. A pre-ticked checkbox is unlawful regardless.
- **Treating AAIP approval as the only transfer route**: Art. 12(2) exceptions and Decree 1558/2001 Art. 12 (explicit consent, public register) and AAIP model clauses also provide routes, but non-model clauses require AAIP approval within 30 calendar days of signature.
- **Ignoring the statutory clocks**: access is 10 calendar days from formal intimation; rectification/update/suppression is 5 business days from the claim, with assignee notice within 5 business days. There is no general 5-day deadline for access and no general objection right.

---

## Gotchas

- **Six-month access interval**: Art. 14(3) makes access free at intervals of not less than six months unless the data subject shows legitimate interest for a shorter interval.
- **Sensitive data includes union membership and racial/ethnic origin**: relevant if example project hosts labour-activism or political discussions. Criminal-record data is restricted to competent public authorities (Art. 7(4)) rather than listed as sensitive; genetic and biometric data are not enumerated (reform proposals would change this).
- **Controller ≠ processor distinction is present but less developed than GDPR**: LPDP focuses on the "responsable del archivo" (controller); processor obligations are managed by contract rather than a separate regulatory regime.
- **Reform status (December 2026)**: no reform has been enacted. The 2023 draft lost parliamentary status; bills including 1751-D-2026 and 3397-D-2026 remain in committee without an opinion — monitor AAIP announcements.

---

## Verification

```bash
# Check AR consent records exist
wrangler d1 execute example project_DB \
  --command "SELECT COUNT(*) FROM ar_consent_records;"

# Check pending advertising-removal requests (no statutory deadline, internal SLA only)
wrangler d1 execute example project_DB \
  --command "SELECT account_id, requested_at FROM ar_advertising_removals ORDER BY requested_at;"

# DSR log summary
wrangler d1 execute example project_DB \
  --command "SELECT right_type, outcome, COUNT(*) FROM ar_dsr_log GROUP BY right_type, outcome;"
```

---

## Related

- `argentina-pdpa-data-localization-workers.md` — Transfer and registration obligations under Law 25,326
- `brazil-lgpd-data-subject-rights-workers-d1.md` — DSR patterns applicable to LATAM context
- `chile-data-protection-bill-workers-d1.md` — Adjacent LATAM regime (Law 21.719)
- `cross-border-data-transfer-mechanisms.md` — SCC and adequacy decision overview

---

## Sources

- Ley 25.326 (Argentina Personal Data Protection Law, 2000), updated text: <https://servicios.infoleg.gob.ar/infolegInternet/anexos/60000-64999/64790/texact.htm>
- Decreto 1558/2001 (regulatory decree), updated text: <https://www.argentina.gob.ar/normativa/nacional/decreto-1558-2001-70368/actualizacion>
- AAIP — Agencia de Acceso a la Información Pública: <https://www.argentina.gob.ar/aaip>
- AAIP international transfers page: <https://www.argentina.gob.ar/transferencias-internacionales>
- Disposición DNPDP 60/2016 — AAIP model transfer clauses (as amended): <https://servicios.infoleg.gob.ar/infolegInternet/anexos/265000-269999/267922/texact.htm>
- Resolución AAIP 34/2019 — adequate-country list update: <https://www.argentina.gob.ar/normativa/nacional/norma-320275/texto>
- Resolución AAIP 198/2023 — RIPD model clauses: <https://servicios.infoleg.gob.ar/infolegInternet/anexos/390000-394999/391538/norma.htm>
- Resolución AAIP 188/2026 — Convention 108 model clauses: <https://www.argentina.gob.ar/normativa/nacional/norma-432523/texto>
- Resolución AAIP 126/2024 — classification and grading of infractions: <https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-126-2024-399750/texto>
- Resolución AAIP 47/2018 — recommended security measures: <https://www.argentina.gob.ar/normativa/nacional/norma-312662/texto>
- European Commission — Adequacy decision for Argentina (2003/490/EC): <https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32003D0490>
