# gdpr-cookie-consent-implementation

**Issue:** Implementing GDPR-compliant cookie consent management platforms and banners
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against Directive 2002/58/EC (ePrivacy Directive) Article 5(3) and Article 13, Regulation (EU) 2016/679 (GDPR) Articles 4(11), 5(1)(e), 6, 7 and 8, EDPB Guidelines 05/2020 on consent, EDPB Guidelines 2/2023 on the technical scope of Article 5(3) of the ePrivacy Directive, and the EDPB Cookie Banner Taskforce report.

Earlier revisions called analytics, marketing and personalisation cookies a flat "consent required" list without citing Article 5(3), said consent expires "typically 12 months", required retaining consent records "3 years minimum", and claimed legitimate interest for analytics is rejected by most DPAs instead of stating that non-essential storage and access require ePrivacy consent. Corrected positions:

- **Two legal layers**: Article 5(3) of the ePrivacy Directive (as transposed by each Member State) requires prior consent before storing information on, or gaining access to information already stored in, a user's terminal equipment, unless the storage or access is strictly necessary for the provision of an information society service explicitly requested by the subscriber or user. Consent must meet the GDPR Article 4(11) standard, and the processing after consent still needs a GDPR lawful basis (often consent, but another Article 6 basis may apply where appropriate).
- **Technology-neutral scope**: Article 5(3) is not limited to HTTP cookies. EDPB Guidelines 2/2023 apply it to local storage, pixels, tracking URLs, SDK identifiers, fingerprinting and other techniques that store or gain access to information on terminal equipment; the same consent rules apply to non-cookie tracking.
- **Strictly necessary is narrow**: only storage or access strictly necessary to provide the service explicitly requested by the user is exempt (for example a session cookie needed for login, a CSRF token, or a load-balancing mechanism where necessary). Analytics, marketing, advertising, social plug-ins, preference personalisation and A/B testing are not automatically strictly necessary; some Member States provide limited national exemptions (for example audience measurement), so check the applicable national law and document the basis.
- **No legitimate-interest substitute for Article 5(3)**: prior consent is the condition for non-essential storage or access under ePrivacy; a GDPR legitimate-interest claim does not replace the Article 5(3) consent requirement. After valid consent, the processing still requires a lawful basis under Article 6.
- **Valid consent**: freely given, specific, informed and unambiguous; no pre-ticked boxes, silence, inactivity or scrolling; clear and plain language; granular purpose/category choices; controller identity, purposes, data types, right to withdraw and withdrawal method disclosed before consent (EDPB Guidelines 05/2020). Where consent is the basis, a child's consent for information society services follows GDPR Article 8 (default 16, Member States may lower to not below 13).
- **Refuse as easy as accept**: the EDPB Cookie Banner Taskforce report identifies missing reject buttons, misleading button colours/contrast, pre-ticked boxes, layers that make rejection harder, and misleading claims about legitimate interest as common infringements. Offer accept and reject at the first layer with equal prominence and one-click access to granular settings.
- **Withdrawal**: as easy as giving consent (GDPR Article 7(3)); a persistent settings/withdrawal link must be reachable without having to accept again; withdrawal stops processing for that purpose without affecting prior lawfulness.
- **No fixed 12-month expiry**: neither the ePrivacy Directive nor the GDPR sets a universal 12-month cookie consent lifetime. Re-ask when purposes, tools or policies change materially, when a consent expires under applicable national guidance, or at an interval set by the relevant regulator; store the applicable re-ask date per regime instead of hard-coding 12 months.
- **Consent evidence retention**: Article 7(1) requires demonstrable consent and Article 5(1)(e) requires storage limitation. There is no "3 years minimum" rule; keep the consent proof and event log only as long as needed to demonstrate compliance and meet the limitation period, then delete or anonymize it.
- **Cookie walls and pay-or-consent**: conditioning access on consent to non-essential cookies undermines "freely given" consent under EDPB Guidelines 05/2020 (cookie-wall analysis); assess any alternative access model carefully and do not treat it as automatically compliant.
- **Technical enforcement**: block non-essential scripts before consent is recorded, load tags conditionally from a first-party consent gate, keep an inventory of cookies/trackers with provider, category, purpose, party, expiry and necessity justification, and re-scan after every release or new third-party script. A banner that records consent but fires analytics before consent fails Article 5(3).
- **Records**: store subject key (pseudonymous if possible), banner and policy versions, granular choices, TC string if TCF is used, timestamps, and withdrawal events; do not store raw IP addresses unless necessary and documented, and apply retention to proof.
- **Code and links**: replaced the brief JavaScript snippet and vendor list with a cookie inventory, consent record, event log and scan schema, TypeScript enforcement functions, relative links to existing compliance cards and official sources.

## Symptom / Use-case

A marketing team deploys a tag manager on Cloudflare Pages. The banner has a green "Accept all" button and a grey "Manage" link with a pre-ticked analytics switch; analytics tags fire on page load before consent; the policy says cookies expire in 12 months and consent records are kept for three years. A regulator's cookie sweep finds tracking pixels set before consent, no reject button on the first layer, and no way to withdraw. The team needs a category inventory with strict-necessity justifications, a first-layer accept/reject choice, granular records with versions, a withdrawal endpoint, blocking middleware for non-essential scripts, and periodic scans.

## Context

Key requirements in force on 26 December 2026:

- **Instrument**: Directive 2002/58/EC (ePrivacy Directive) Article 5(3), as transposed nationally, read with GDPR Articles 4(11), 5(1)(e), 6, 7, 8 and 32; EDPB Guidelines 05/2020, EDPB Guidelines 2/2023 and the EDPB Cookie Banner Taskforce report.
- **Rule**: non-essential storage or access on terminal equipment requires prior consent after clear and comprehensive information; the narrow exemption is strict necessity for an information society service explicitly requested by the user.
- **Consent**: GDPR Article 4(11) standard; granular, informed, unambiguous, freely given; accept and reject equally easy; no pre-ticked boxes or cookie walls.
- **Withdrawal**: at any time and as easy as giving consent; persistent settings access; no retroactive effect on prior processing.
- **Records**: inventory, consent version, granular choices, timestamps, withdrawal events, evidence of blocking before consent; retention limited by Article 5(1)(e).
- **Security and monitoring**: consent data is personal data; protect it under Article 32; scan for new cookies/trackers after deployments.

---

## 1. Cookie Inventory and Consent Requirement Classification

```typescript
// src/gdpr/cookie-consent.ts
export type CookieCategory = 'strictly_necessary' | 'preferences' | 'analytics' | 'marketing';
export type PartyType = 'first_party' | 'third_party';

export interface CookieRecord {
  id: string;
  cookieName: string;
  provider: string;
  category: CookieCategory;
  purpose: string;
  party: PartyType;
  necessityJustification: string;
  maxExpiryDays: number;
  active: boolean;
}

export interface CookieDefect {
  field: string;
  message: string;
}

export function validateCookieRecord(record: CookieRecord): CookieDefect[] {
  const defects: CookieDefect[] = [];
  if (!record.cookieName.trim()) defects.push({ field: 'cookieName', message: 'Cookie or tracker name is required' });
  if (!record.provider.trim()) defects.push({ field: 'provider', message: 'Provider is required' });
  if (record.purpose.trim().length < 10) defects.push({ field: 'purpose', message: 'Describe the concrete purpose' });
  if (record.category === 'strictly_necessary' && record.necessityJustification.trim().length < 20) {
    defects.push({ field: 'necessityJustification', message: 'Strict necessity requires a documented justification' });
  }
  if (record.maxExpiryDays <= 0) defects.push({ field: 'maxExpiryDays', message: 'Expiry must be positive' });
  return defects;
}

export function consentRequired(record: CookieRecord): boolean {
  // ePrivacy Art. 5(3): only strict necessity for a service explicitly requested is exempt.
  return record.category !== 'strictly_necessary';
}

export interface ConsentChoices {
  granted: CookieCategory[];
  denied: CookieCategory[];
  bannerVersion: string;
  policyVersion: string;
  withdrawnAt?: string;
}

export function mayActivate(category: CookieCategory, consent: ConsentChoices | null): boolean {
  if (category === 'strictly_necessary') return true;
  if (!consent || consent.withdrawnAt) return false;
  return consent.granted.includes(category) && !consent.denied.includes(category);
}

export function needsReconsent(consent: ConsentChoices, currentPolicyVersion: string): boolean {
  return Boolean(consent.withdrawnAt) || consent.policyVersion !== currentPolicyVersion;
}
```

```sql
-- migrations/0001_gdpr_cookie_consent.sql
CREATE TABLE IF NOT EXISTS gdpr_cookie_inventory (
  id TEXT PRIMARY KEY,
  cookie_name TEXT NOT NULL,
  provider TEXT NOT NULL,
  category TEXT NOT NULL CHECK (category IN ('strictly_necessary', 'preferences', 'analytics', 'marketing')),
  purpose TEXT NOT NULL,
  party TEXT NOT NULL CHECK (party IN ('first_party', 'third_party')),
  necessity_justification TEXT NOT NULL DEFAULT '',
  max_expiry_days INTEGER NOT NULL CHECK (max_expiry_days > 0),
  consent_required INTEGER NOT NULL DEFAULT 1 CHECK (consent_required IN (0, 1)),
  active INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0, 1)),
  discovered_at TEXT NOT NULL DEFAULT (datetime('now')),
  last_seen_at TEXT NOT NULL DEFAULT (datetime('now')),
  UNIQUE (cookie_name, provider)
);

CREATE INDEX IF NOT EXISTS idx_gdpr_cookie_inventory_category ON gdpr_cookie_inventory(category);
CREATE INDEX IF NOT EXISTS idx_gdpr_cookie_inventory_active ON gdpr_cookie_inventory(active);
```

## 2. Consent Capture, Policy Versioning and Withdrawal

```typescript
// src/gdpr/cookie-store.ts
import { consentRequired, needsReconsent, validateCookieRecord, type CookieCategory, type CookieRecord } from './cookie-consent';

export async function upsertCookieRecord(record: CookieRecord, db: D1Database): Promise<void> {
  const defects = validateCookieRecord(record);
  if (defects.length > 0) throw new Error(`Cookie inventory invalid: ${defects[0].field}`);
  await db.prepare(`
    INSERT INTO gdpr_cookie_inventory
      (id, cookie_name, provider, category, purpose, party, necessity_justification,
       max_expiry_days, consent_required, active, last_seen_at)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, datetime('now'))
    ON CONFLICT(cookie_name, provider) DO UPDATE SET
      category = excluded.category,
      purpose = excluded.purpose,
      party = excluded.party,
      necessity_justification = excluded.necessity_justification,
      max_expiry_days = excluded.max_expiry_days,
      consent_required = excluded.consent_required,
      active = excluded.active,
      last_seen_at = datetime('now')
  `).bind(
    record.id,
    record.cookieName.trim(),
    record.provider.trim(),
    record.category,
    record.purpose.trim(),
    record.party,
    record.necessityJustification.trim(),
    record.maxExpiryDays,
    consentRequired(record) ? 1 : 0,
    record.active ? 1 : 0,
  ).run();
}

export interface ConsentInput {
  subjectKey: string;
  bannerVersion: string;
  policyVersion: string;
  granted: CookieCategory[];
  denied: CookieCategory[];
  tcString?: string;
  channel: 'web' | 'app' | 'api';
}

export async function recordCookieConsent(
  input: ConsentInput,
  db: D1Database,
): Promise<{ id: string }> {
  if (!input.bannerVersion.trim() || !input.policyVersion.trim()) {
    throw new Error('Record the banner and policy versions shown');
  }
  const overlap = input.granted.filter((category) => input.denied.includes(category));
  if (overlap.length > 0) throw new Error('A category cannot be both granted and denied');
  if (input.granted.includes('strictly_necessary')) {
    throw new Error('Strictly necessary storage is not a consent category');
  }

  const id = crypto.randomUUID();
  const now = new Date().toISOString();
  await db.batch([
    db.prepare(`
      INSERT INTO gdpr_cookie_consent
        (id, subject_key, banner_version, policy_version, granted_categories_json,
         denied_categories_json, tc_string, channel, given_at)
      VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9)
    `).bind(
      id,
      input.subjectKey,
      input.bannerVersion.trim(),
      input.policyVersion.trim(),
      JSON.stringify(input.granted),
      JSON.stringify(input.denied),
      input.tcString ?? '',
      input.channel,
      now,
    ),
    db.prepare(`
      INSERT INTO gdpr_cookie_consent_event
        (id, consent_id, event_type, subject_key, categories_json, policy_version, created_at)
      VALUES (?1, ?2, 'granted', ?3, ?4, ?5, ?6)
    `).bind(
      crypto.randomUUID(),
      id,
      input.subjectKey,
      JSON.stringify(input.granted),
      input.policyVersion.trim(),
      now,
    ),
  ]);
  return { id };
}

export async function withdrawCookieConsent(
  consentId: string,
  subjectKey: string,
  categories: CookieCategory[],
  db: D1Database,
): Promise<void> {
  const now = new Date().toISOString();
  const { results } = await db.prepare(`
    SELECT id FROM gdpr_cookie_consent
    WHERE id = ?1 AND subject_key = ?2 AND withdrawn_at IS NULL
  `).bind(consentId, subjectKey).all<{ id: string }>();
  if (results.length === 0) throw new Error('Active consent record not found');

  await db.batch([
    db.prepare(`
      UPDATE gdpr_cookie_consent
      SET withdrawn_at = ?1
      WHERE id = ?2
    `).bind(now, consentId),
    db.prepare(`
      INSERT INTO gdpr_cookie_consent_event
        (id, consent_id, event_type, subject_key, categories_json, policy_version, created_at)
      SELECT ?1, id, 'withdrawn', subject_key, ?2, policy_version, ?3
      FROM gdpr_cookie_consent WHERE id = ?4
    `).bind(crypto.randomUUID(), JSON.stringify(categories), now, consentId),
  ]);
}

export function isReconsentRequired(
  consent: { policyVersion: string; withdrawnAt?: string },
  currentPolicyVersion: string,
): boolean {
  return needsReconsent(
    { granted: [], denied: [], bannerVersion: '', policyVersion: consent.policyVersion, withdrawnAt: consent.withdrawnAt },
    currentPolicyVersion,
  );
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_cookie_consent (
  id TEXT PRIMARY KEY,
  subject_key TEXT NOT NULL,
  banner_version TEXT NOT NULL,
  policy_version TEXT NOT NULL,
  granted_categories_json TEXT NOT NULL DEFAULT '[]',
  denied_categories_json TEXT NOT NULL DEFAULT '[]',
  tc_string TEXT NOT NULL DEFAULT '',
  channel TEXT NOT NULL CHECK (channel IN ('web', 'app', 'api')),
  given_at TEXT NOT NULL,
  withdrawn_at TEXT
);

CREATE TABLE IF NOT EXISTS gdpr_cookie_consent_event (
  id TEXT PRIMARY KEY,
  consent_id TEXT NOT NULL REFERENCES gdpr_cookie_consent(id),
  event_type TEXT NOT NULL CHECK (event_type IN ('granted', 'updated', 'withdrawn', 'reconsent')),
  subject_key TEXT NOT NULL,
  categories_json TEXT NOT NULL DEFAULT '[]',
  policy_version TEXT NOT NULL,
  created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_gdpr_cookie_consent_subject ON gdpr_cookie_consent(subject_key);
CREATE INDEX IF NOT EXISTS idx_gdpr_cookie_consent_event_consent ON gdpr_cookie_consent_event(consent_id);
```

## 3. Enforcement Before Scripts Load and Scanner Evidence

```typescript
// src/gdpr/cookie-gate.ts
import { mayActivate, type ConsentChoices, type CookieCategory } from './cookie-consent';

export interface TagDefinition {
  name: string;
  category: CookieCategory;
  loader: () => Promise<void>;
}

export async function loadPermittedTags(
  tags: TagDefinition[],
  consent: ConsentChoices | null,
): Promise<{ loaded: string[]; blocked: string[] }> {
  const loaded: string[] = [];
  const blocked: string[] = [];
  for (const tag of tags) {
    if (mayActivate(tag.category, consent)) {
      await tag.loader();
      loaded.push(tag.name);
    } else {
      blocked.push(tag.name);
    }
  }
  return { loaded, blocked };
}

export interface ScanResultInput {
  scanOn: string;
  scanner: string;
  scriptsFound: number;
  unconsentedBeforeConsent: number;
  findings: string;
  evidenceRef: string;
}

export async function recordCookieScan(input: ScanResultInput, db: D1Database): Promise<void> {
  if (input.unconsentedBeforeConsent > 0 && !input.evidenceRef.trim()) {
    throw new Error('Record remediation evidence for pre-consent trackers');
  }
  await db.prepare(`
    INSERT INTO gdpr_cookie_scan
      (id, scan_on, scanner, scripts_found, unconsented_before_consent, findings, evidence_ref)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)
  `).bind(
    crypto.randomUUID(),
    input.scanOn,
    input.scanner,
    input.scriptsFound,
    input.unconsentedBeforeConsent,
    input.findings,
    input.evidenceRef.trim(),
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_cookie_scan (
  id TEXT PRIMARY KEY,
  scan_on TEXT NOT NULL,
  scanner TEXT NOT NULL,
  scripts_found INTEGER NOT NULL CHECK (scripts_found >= 0),
  unconsented_before_consent INTEGER NOT NULL CHECK (unconsented_before_consent >= 0),
  findings TEXT NOT NULL DEFAULT '',
  evidence_ref TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_gdpr_cookie_scan_on ON gdpr_cookie_scan(scan_on);
```

## Anti-patterns

- Firing analytics, pixels or A/B testing scripts on page load and only recording the banner choice afterwards; Article 5(3) requires prior consent before storage or access.
- Pre-ticked boxes, an accept-only first layer, a visually hidden or greyed reject link, or misleading button labels; the EDPB Cookie Banner Taskforce report treats these as infringements.
- Treating legitimate interest as a substitute for ePrivacy consent for non-essential cookies, or treating all analytics as strictly necessary.
- Claiming consent expires after a fixed 12 months or keeping consent records for an invented "3 years minimum" without a retention assessment.
- Using a cookie wall to force acceptance of non-essential cookies; EDPB Guidelines 05/2020 explain why that consent is not freely given.
- Storing raw IP addresses or full user profiles in consent logs without necessity, or deleting the only proof of consent immediately.
- Letting a banner cover only HTTP cookies while ignoring localStorage, tracking pixels, SDK identifiers or fingerprinting; Article 5(3) is technology-neutral.
- Not re-scanning after deploying new third-party tags, or not blocking tags when consent is withdrawn.

## Gotchas

- Article 5(3) applies to storing information on and gaining access to information already stored in terminal equipment; EDPB Guidelines 2/2023 apply it to local storage, tracking pixels/URLs, IP-only tracking scenarios and other technical operations.
- The strict-necessity exemption is narrow and interpreted per Member State transposition; document why each exempt cookie is necessary for the service explicitly requested by the user.
- Consent under ePrivacy uses the GDPR definition and validity conditions: freely given, specific, informed, unambiguous, granular, with clear information before consent; Article 7(3) withdrawal must be as easy as giving consent.
- Where consent is the GDPR basis, the child's age of consent for information society services follows Article 8 (default 16, national laws may lower to not below 13); do not apply one universal age.
- If an IAB TCF CMP is used, TCF is voluntary and policy version 4 (TCF v2.2) is current; TCF does not replace ePrivacy/GDPR validity requirements. See the Workers TCF card for decoder details.
- Withdrawal must be reachable through a persistent settings link and must stop processing for the withdrawn purpose; withdrawal does not retroactively invalidate prior lawful processing.
- Re-consent triggers include new purposes or vendors, material policy changes, applicable national re-ask guidance and expiry under that guidance; there is no universal 12-month rule.
- Consent evidence retention must be limited under Article 5(1)(e); keep the minimal proof and event history needed for accountability and limitation periods, then delete or anonymize.
- Server-side enforcement matters: a first-party consent gate should decide whether a tag may load, and `Content-Security-Policy` or tag-manager triggers should block non-essential scripts until the gate allows them.

## Verification

```sql
-- Non-essential inventory rows marked as not requiring consent
SELECT id, cookie_name, provider, category
FROM gdpr_cookie_inventory
WHERE category != 'strictly_necessary' AND consent_required = 0;

-- Strictly necessary rows without a necessity justification
SELECT id, cookie_name, provider
FROM gdpr_cookie_inventory
WHERE category = 'strictly_necessary' AND trim(necessity_justification) = '';

-- Consent records missing banner or policy version
SELECT id, subject_key
FROM gdpr_cookie_consent
WHERE trim(banner_version) = '' OR trim(policy_version) = '';

-- Consent events whose consent record is missing
SELECT e.id, e.consent_id
FROM gdpr_cookie_consent_event e
WHERE NOT EXISTS (SELECT 1 FROM gdpr_cookie_consent c WHERE c.id = e.consent_id);

-- Withdrawn consent that still has a later grant event for the same subject
SELECT c.id, c.subject_key, c.withdrawn_at
FROM gdpr_cookie_consent c
WHERE c.withdrawn_at IS NOT NULL
  AND EXISTS (
    SELECT 1 FROM gdpr_cookie_consent_event e
    WHERE e.consent_id = c.id AND e.event_type = 'granted' AND e.created_at > c.withdrawn_at
  );

-- Latest scans that found scripts running before consent
SELECT scan_on, scanner, scripts_found, unconsented_before_consent, findings
FROM gdpr_cookie_scan
WHERE unconsented_before_consent > 0
ORDER BY scan_on DESC;

-- Active third-party marketing or analytics trackers without an inventory entry is checked by comparing scans with inventory
SELECT id, cookie_name, provider, category, max_expiry_days
FROM gdpr_cookie_inventory
WHERE active = 1 AND party = 'third_party' AND category IN ('analytics', 'marketing')
ORDER BY category, provider;
```

```bash
# List active non-essential cookies/trackers and their expiry
npx wrangler d1 execute CONSENT_DB --command \
  "SELECT category, provider, cookie_name, max_expiry_days FROM gdpr_cookie_inventory WHERE active = 1 AND category != 'strictly_necessary' ORDER BY category"
```

## Related

- [GDPR Consent Management](gdpr-consent-management.md)
- [GDPR Consent Management on Cloudflare Workers — TCF 2.0 at the Edge](gdpr-consent-management-cloudflare-workers.md)
- [GDPR Privacy Notice Template](gdpr-privacy-notice-template.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Consent Withdrawal Cascade — D1 + Workers](gdpr-consent-withdrawal-cascade-d1-workers.md)
- [Workers CCPA Opt-Out GPC Header](workers-ccpa-opt-out-gpc-header.md)
- [Cookie Consent on Cloudflare Pages Workers](cookie-consent-cloudflare-pages-workers.md)

## Sources

- Directive 2002/58/EC (ePrivacy Directive), consolidated text: https://eur-lex.europa.eu/eli/dir/2002/58/oj
- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- EDPB Guidelines 05/2020 on consent under Regulation 2016/679: https://www.edpb.europa.eu/documents/guideline/guidelines-052020-on-consent-under-regulation-2016679_en
- EDPB Guidelines 2/2023 on Technical Scope of Article 5(3) of the ePrivacy Directive: https://www.edpb.europa.eu/system/files/2023-11/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_en.pdf
- EDPB Cookie Banner Taskforce report: https://www.edpb.europa.eu/our-work-tools/our-documents/other/report-work-undertaken-cookie-banner-taskforce_en
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
