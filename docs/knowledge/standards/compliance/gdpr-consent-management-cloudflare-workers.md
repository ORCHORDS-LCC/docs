# GDPR Consent Management on Cloudflare Workers — TCF 2.0 at the Edge

**Project:** example project (example.com) — 21+ anonymous social platform
**Author:** example.com
**Scope:** EU/US users, Cloudflare Workers, KV consent store, mobile UX
**Last reviewed:** 2025-08

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 4(11), 5(1)(e), 6, 7, 8, 12–14 and 17, Directive 2002/58/EC (ePrivacy Directive) Article 5(3), EDPB Guidelines 05/2020 on consent, IAB Europe Transparency and Consent Framework Policies for TCF v2.2 and the TCF v2.2 FAQ, and Cloudflare Workers, D1 and KV documentation.

Earlier revisions described the framework as TCF 2.0, mixed TCF 2.1 and 2.2 purpose labels, claimed a 13-month consent expiry from GDPR Recital 32 and put that TTL on the only consent record, said Swiss nFADP requires consent and that US states uniformly use opt-out models, required a KV namespace ID placeholder, and directed that consent audit rows never be deleted. Corrected positions:

- **TCF 2.2 is current, and TCF is voluntary**: TCF v2.2 uses TCF Policy version 4 (TCF v2.1 used policy version 3; v2.0 used 2). A CMP participating in the framework must apply to IAB Europe; using TCF is not itself required by the GDPR or the ePrivacy Directive and does not by itself satisfy their consent, transparency or cookie rules.
- **TCF 2.1 strings are invalid**: TC strings created under TCF v2.1 after 20 November 2023 are considered invalid, and a CMP must not re-encode a v2.1 string into v2.2 without re-surfacing its UI. Reject or re-consent on policy version 3 or lower.
- **Purpose labels changed in TCF 2.2**: purpose 1 is "Store and/or access information on a device"; purpose 3 is "Create profiles for personalised advertising"; purpose 9 is "Understand audiences through statistics or combinations of data from different sources" (the "apply market research to generate audience insights" label belonged to TCF 2.1); purpose 10 is "Develop and improve services"; purpose 11, "Use limited data to select content", is new in v2.2.
- **There is no 13-month GDPR expiry**: Recital 32 does not set a 13-month consent lifetime. EDPB Guidelines 05/2020 recommends refreshing consent at appropriate intervals, and the TCF v2.2 Policies removed the universal 13-month reminder requirement, requiring publishers to remind users according to the rules of their local regulator(s); the IAB FAQ's best-practice table ranges from 6 to 24 months by country. Store the applicable reminder date per regime instead of a hard-coded 13 months.
- **Consent evidence must not be deleted by a TTL**: Article 7(1) requires the controller to demonstrate consent, and Article 5(1)(e) requires storage limitation, not automatic destruction of the only proof. Use D1 as the authoritative append-only consent log; KV is a short-lived read cache only, with its own TTL, never the only copy of consent evidence.
- **Country regimes are narrowed**: the EEA (EU plus Iceland, Liechtenstein and Norway) and the UK have consent-based cookie and marketing rules under the GDPR/UK GDPR and ePrivacy/PECR. Several US state comprehensive privacy laws (for example California, Colorado, Connecticut and Virginia) use an opt-out model for sale, sharing or targeted advertising, with opt-in for sensitive data and known children; they do not require the same banner as the EEA. Switzerland's nFADP is its own law and is not asserted here to require a TCF-style opt-in banner. Other countries need local analysis rather than being treated as "none".
- **`request.cf.country` is edge metadata, not a legal conclusion**: Cloudflare exposes `request.cf.country` for HTTP requests served at its edge; it is absent in local development, so fail safe to the strictest regime when it is missing, and do not treat IP geolocation as a substitute for a user's actual establishment or consent record.
- **Withdrawal and audit retention**: withdrawal must be as easy as giving consent (Article 7(3)); keep the grant, update and withdrawal events as evidence for as long as the processing continues and the limitation period runs, then delete or anonymize them; support erasure requests by removing or pseudonymizing personal data while keeping only what a legal obligation requires.
- **Placeholders removed**: the old KV namespace ID binding placeholder and the hard-coded example domain consent-gate URL are removed; the Worker uses the `CONSENT_DB` D1 binding for authoritative state and `CONSENT_CACHE` KV only as a cache. The corrected code stores an opaque subject key, validates the TCF policy version, records the purposes and vendors, enforces per-purpose consent at the edge, and serves mobile API calls with an `X-TC-String` header.

## Symptom / Use-case

A platform serves EU, UK and US users from Cloudflare Workers and stores consent only in a KV key with a 13-month TTL. A user withdraws consent, but the KV value lives on until its TTL expires; a subdomain Worker reads an old cached string; mobile API calls carry no consent string; TCF 2.1 strings are still accepted; and when a regulator asks for proof of what the user agreed to, the record has already been evicted. The team needs a TCF 2.2 policy-version check, authoritative D1 evidence that is never TTL-deleted, a KV cache that can be invalidated, a per-country prompt strategy, and a mobile consent header.

## Context

Requirements in force on 26 December 2026:

- **GDPR**: consent must be freely given, specific, informed and unambiguous (§ 4(11)); the controller must demonstrate consent (§ 7(1)); withdrawal must be as easy as giving (§ 7(3)); children's consent for information society services follows Article 8 (default 16, Member States may lower to not below 13); consent is one lawful basis among those in Article 6(1).
- **ePrivacy Directive**: Article 5(3) requires prior consent for storing or accessing information on a user's terminal equipment except for storage or access strictly necessary for a service requested by the user; this applies separately from GDPR consent.
- **TCF v2.2**: a registered CMP generates the TC String; policy version 4; TCF 2.1 strings created after 20 November 2023 are invalid; a CMP must disclose the number of vendors on the first layer and make withdrawing consent as easy as giving it.
- **Proof and retention**: D1 is the authoritative record; KV TTL is cache-only; re-ask timing follows applicable national guidance, not a universal 13 months.
- **Cross-border**: `request.cf.country` is available at the Cloudflare edge; handle its absence with a fail-safe regime.

---

## 1. TCF 2.2 String Decoding and Purpose Checks

```typescript
// src/gdpr/tcf-edge.ts
import { TCString } from '@iabtcf/core';

export const TCF_PURPOSES: Record<number, string> = {
  1: 'Store and/or access information on a device',
  2: 'Use limited data to select advertising',
  3: 'Create profiles for personalised advertising',
  4: 'Use profiles to select personalised advertising',
  5: 'Create profiles to personalise content',
  6: 'Use profiles to select personalised content',
  7: 'Measure advertising performance',
  8: 'Measure content performance',
  9: 'Understand audiences through statistics or combinations of data from different sources',
  10: 'Develop and improve services',
  11: 'Use limited data to select content',
};

export interface DecodedConsent {
  valid: boolean;
  policyVersion: number;
  purposeConsents: number[];
  reason: string;
}

export function inspectTcString(raw: string): DecodedConsent {
  try {
    const tc = TCString.decode(raw);
    const policyVersion = Number(tc.tcfPolicyVersion);
    if (policyVersion !== 4) {
      return { valid: false, policyVersion, purposeConsents: [], reason: 'not-tcf-v2.2' };
    }
    const purposeConsents = Object.keys(TCF_PURPOSES)
      .map(Number)
      .filter((purposeId) => tc.purposeConsents.has(purposeId));
    return { valid: true, policyVersion, purposeConsents, reason: 'ok' };
  } catch {
    return { valid: false, policyVersion: 0, purposeConsents: [], reason: 'decode-error' };
  }
}

export function coversPurposes(raw: string, required: number[]): boolean {
  const decoded = inspectTcString(raw);
  if (!decoded.valid) return false;
  return required.every((purposeId) => decoded.purposeConsents.includes(purposeId));
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_tcf_consent_record (
  id TEXT PRIMARY KEY,
  subject_key TEXT NOT NULL,
  tc_string TEXT NOT NULL,
  tcf_policy_version INTEGER NOT NULL CHECK (tcf_policy_version IN (2, 3, 4)),
  cmp_id INTEGER NOT NULL,
  gvl_version INTEGER NOT NULL,
  purposes_consent TEXT NOT NULL,
  vendors_consent TEXT NOT NULL,
  regime TEXT NOT NULL CHECK (regime IN ('eea', 'uk', 'us_opt_out', 'other')),
  recorded_at TEXT NOT NULL,
  last_confirmed_at TEXT NOT NULL,
  reask_due_on TEXT,
  withdrawn_at TEXT,
  retention_until TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS gdpr_tcf_consent_event (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  consent_id TEXT NOT NULL,
  event_type TEXT NOT NULL CHECK (
    event_type IN ('granted', 'updated', 'withdrawn', 'reask_shown', 'gpc_honored')
  ),
  occurred_at TEXT NOT NULL,
  detail TEXT NOT NULL,
  FOREIGN KEY (consent_id) REFERENCES gdpr_tcf_consent_record(id)
);

CREATE TABLE IF NOT EXISTS gdpr_tcf_country_rule (
  country_code TEXT PRIMARY KEY,
  regime TEXT NOT NULL CHECK (regime IN ('eea', 'uk', 'us_opt_out', 'other')),
  reask_months INTEGER CHECK (reask_months IS NULL OR reask_months > 0),
  source_url TEXT NOT NULL
);
```

Store the raw TC String plus the decoded purposes and vendors; the string records the GVL version and policy version at the time of consent. Never convert a TCF 2.1 string to v2.2 without showing the UI again. Non-essential tags should run only when the purpose required for that tag is present in the accepted purpose list.

## 2. Edge Enforcement with Authoritative D1 State and a Cache

```typescript
// workers/consent-gate.ts
export interface Env {
  CONSENT_DB: D1Database;
  CONSENT_CACHE: KVNamespace;
  CONSENT_GATE_ORIGIN: string;
}

interface StoredConsent {
  id: string;
  tc_string: string;
  tcf_policy_version: number;
  purposes_consent: string;
  withdrawn_at: string | null;
  retention_until: string;
}

async function loadConsent(env: Env, subjectKey: string): Promise<StoredConsent | null> {
  const cached = await env.CONSENT_CACHE.get<StoredConsent>(`consent:${subjectKey}`, 'json');
  if (cached) return cached;
  const row = await env.CONSENT_DB.prepare(
    `SELECT id, tc_string, tcf_policy_version, purposes_consent, withdrawn_at, retention_until
     FROM gdpr_tcf_consent_record
     WHERE subject_key = ?1
     ORDER BY recorded_at DESC
     LIMIT 1`
  ).bind(subjectKey).first<StoredConsent>();
  if (row) {
    await env.CONSENT_CACHE.put(`consent:${subjectKey}`, JSON.stringify(row), { expirationTtl: 300 });
  }
  return row;
}

function getCookie(request: Request, name: string): string | null {
  const header = request.headers.get('cookie') ?? '';
  const match = header.match(new RegExp(`(?:^|;\\s*)${name}=([^;]*)`));
  return match ? decodeURIComponent(match[1]) : null;
}

export async function enforceConsent(
  request: Request,
  env: Env,
  requiredPurposes: number[],
  subjectKey: string | null,
): Promise<Response> {
  const raw = getCookie(request, 'euconsent-v2') ?? request.headers.get('X-TC-String');
  if (!raw) {
    return Response.redirect(new URL('/consent', env.CONSENT_GATE_ORIGIN).toString(), 302);
  }
  const stored = subjectKey ? await loadConsent(env, subjectKey) : null;
  if (stored?.withdrawn_at) {
    return Response.redirect(new URL('/consent', env.CONSENT_GATE_ORIGIN).toString(), 302);
  }
  const decoded = inspectTcString(raw);
  const allowed = decoded.valid && requiredPurposes.every((p) => decoded.purposeConsents.includes(p));
  if (!allowed) {
    return Response.redirect(new URL('/consent', env.CONSENT_GATE_ORIGIN).toString(), 302);
  }
  const headers = new Headers(request.headers);
  headers.set('X-Consent-Purposes', decoded.purposeConsents.join(','));
  headers.set('X-Consent-Policy-Version', String(decoded.policyVersion));
  return fetch(new Request(request, { headers }));
}
```

The consent collection Worker writes the record to D1 first, then invalidates or refreshes the KV cache key; on withdrawal it updates `withdrawn_at` in D1, deletes the cache key, appends a `withdrawn` event and stops forwarding the purpose. Because KV can be eventually consistent and is cached for up to 300 seconds, do not use KV as the only evidence and do not rely on a KV TTL to enforce withdrawal.

## 3. Country Regime, Re-Ask Timing and Mobile

```typescript
// src/gdpr/consent-regime.ts
export type Regime = 'eea' | 'uk' | 'us_opt_out' | 'other';

const EEA = new Set([
  'AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR',
  'HU', 'IE', 'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PL', 'PT', 'RO', 'SK',
  'SI', 'ES', 'SE', 'IS', 'LI', 'NO',
]);

export function consentRegime(countryCode: string | undefined): Regime {
  if (!countryCode) return 'eea'; // fail-safe when request.cf.country is absent
  if (EEA.has(countryCode)) return 'eea';
  if (countryCode === 'GB') return 'uk';
  if (countryCode === 'US') return 'us_opt_out';
  return 'other';
}

export function reaskDueOn(lastConfirmedAt: string, reaskMonths: number): string {
  const due = new Date(lastConfirmedAt);
  due.setUTCMonth(due.getUTCMonth() + reaskMonths);
  return due.toISOString();
}
```

| Regime | Prompt | Signals |
|---|---|---|
| `eea` | Consent-based CMP with granular purposes; ePrivacy consent for non-essential storage | TCF 2.2 optional; reject-all at first layer |
| `uk` | UK PECR/GDPR consent banner | Separate UK rules; do not assume the EU string covers UK |
| `us_opt_out` | Opt-out banner or preference link; honour Global Privacy Control where applicable | Opt-out for sale/sharing; opt-in for sensitive data and known children |
| `other` | Local counsel determines the prompt; do not default to "no banner" | Record the legal basis and source in `gdpr_tcf_country_rule` |

Re-ask timing belongs in `gdpr_tcf_country_rule.reask_months` with a source URL per country; TCF v2.2 itself defers to local regulator requirements, so do not hard-code 13 months. On mobile, native apps pass the TC String as `X-TC-String`; WebViews should load the CMP before any non-essential tag can fire, and a dismissed banner is not consent. Do not auto-close a consent modal as acceptance.

## 4. Audit, Withdrawal and Retention

Write every event to `gdpr_tcf_consent_event` — grant, update, withdrawal, re-ask shown and GPC honored — and keep the record for the retention period in `retention_until`. Withdrawal must be as easy as giving consent (Article 7(3)): a persistent "Privacy choices" control that reopens the CMP and a withdrawal-all action. On a withdrawal, stop the purpose, notify any downstream recipient that received the data for that purpose, and record the event. On an erasure request, pseudonymize the subject key and remove unnecessary fields rather than deleting evidence a legal obligation requires; otherwise delete the record at the end of the retention period.

## Anti-patterns

- **Storing consent only in KV with a TTL**: evidence disappears; use D1 as authoritative and KV as a short cache.
- **Accepting TCF 2.1 strings**: reject policy version 3 or lower and re-surface the UI instead of re-encoding.
- **Hard-coding 13 months as the GDPR rule**: set re-ask timing from the applicable national guidance and record the source.
- **Firing non-essential tags before consent**: the edge gate and the page script must both check the purposes; a JS-only gate fires too late.
- **Treating a US state as if it required the EEA banner**: use the opt-out model with sensitive-data and children exceptions.
- **Treating missing `request.cf.country` as "no rules"**: fail safe to the strictest regime.
- **Using IP or device fingerprinting instead of a consent record**: it is not proof of consent and creates new privacy risk.
- **Auto-closing a dismissed mobile consent modal as acceptance**: silence is not consent.

## Gotchas

- **TCF participation requires a registered CMP**: the CMP applies to IAB Europe for participation; the framework is not self-certifying and is not a legal shield.
- **The policy version is inside the string**: a string created before 20 November 2023 under TCF 2.1 may be old; check the version, and do not assume the latest GVL applies to it.
- **GVL changes do not automatically require a new banner**: use the latest GVL whenever the UI is shown, and decide whether the change justifies a re-display; record the GVL version at consent time.
- **Re-display rules differ by country**: the IAB FAQ's best-practice table ranges from 6 to 24 months depending on the regulator.
- **UK and EU strings are separate**: a UK visitor needs the UK regime; do not rely on a single `euconsent-v2` cookie without checking the regime.
- **GPC is not a GDPR consent**: it is an opt-out preference signal for US state laws; honor it where applicable without confusing it with Article 7 consent.
- **Withdrawal is not a cache eviction problem**: update D1 and the event log, delete the KV key, and stop downstream processing.
- **The 21+ anonymous platform still has minors**: do not assume "anonymous" avoids Article 8 where an information society service is offered directly to a child.

## Verification

```sql
-- Active records still on TCF 2.1 or older policy versions
SELECT id, subject_key, tcf_policy_version, recorded_at
FROM gdpr_tcf_consent_record
WHERE tcf_policy_version < 4 AND withdrawn_at IS NULL;

-- Records whose re-ask date has passed with no re-ask event
SELECT c.id, c.reask_due_on
FROM gdpr_tcf_consent_record c
WHERE c.withdrawn_at IS NULL
  AND c.reask_due_on IS NOT NULL
  AND julianday(c.reask_due_on) < julianday('now')
  AND NOT EXISTS (
    SELECT 1 FROM gdpr_tcf_consent_event e
    WHERE e.consent_id = c.id AND e.event_type = 'reask_shown' AND e.occurred_at >= c.reask_due_on
  );

-- Withdrawn records with no withdrawal event
SELECT c.id, c.withdrawn_at
FROM gdpr_tcf_consent_record c
WHERE c.withdrawn_at IS NOT NULL
  AND NOT EXISTS (
    SELECT 1 FROM gdpr_tcf_consent_event e
    WHERE e.consent_id = c.id AND e.event_type = 'withdrawn'
  );

-- Records kept past their retention date
SELECT id, subject_key, retention_until
FROM gdpr_tcf_consent_record
WHERE julianday(retention_until) < julianday('now');

-- Country rules with no source URL or a non-positive re-ask period
SELECT country_code, regime, reask_months
FROM gdpr_tcf_country_rule
WHERE source_url = '' OR (reask_months IS NOT NULL AND reask_months <= 0);

-- Records whose purposes list is empty despite being granted
SELECT id, subject_key, purposes_consent
FROM gdpr_tcf_consent_record
WHERE withdrawn_at IS NULL AND purposes_consent = '';
```

```bash
# List active consents by regime and policy version
npx wrangler d1 execute DB --command \
  "SELECT regime, tcf_policy_version, COUNT(*) AS records FROM gdpr_tcf_consent_record WHERE withdrawn_at IS NULL GROUP BY regime, tcf_policy_version"
```

## Related

- [GDPR Consent Management](gdpr-consent-management.md)
- [GDPR Consent Withdrawal Cascade D1 Workers](gdpr-consent-withdrawal-cascade-d1-workers.md)
- [TCF 2.2 Consent String Parsing Enforcement](tcf-2-2-consent-string-parsing-enforcement.md)
- [GDPR Cookie Consent Implementation](gdpr-cookie-consent-implementation.md)
- [Workers Cookie Consent Banner](workers-cookie-consent-banner.md)
- [Cookie Consent Management Platform](cookie-consent-management-platform.md)
- [ePrivacy Directive Workers](eprivacy-directive-workers.md)
- [CCPA Opt-Out](ccpa-opt-out.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Directive 2002/58/EC (ePrivacy Directive), official consolidated text: https://eur-lex.europa.eu/eli/dir/2002/58/oj
- EDPB Guidelines 05/2020 on consent under Regulation 2016/679: https://www.edpb.europa.eu/documents/guideline/guidelines-052020-on-consent-under-regulation-2016679_en
- IAB Europe Transparency and Consent Framework Policies, TCF v2.2: https://iabeurope.eu/wp-content/uploads/230509-TCF-Policies-TransparencyConsentFramework_Policies_version_TCF-v2.2-2.pdf
- IAB Europe TCF v2.2 FAQ (including re-ask guidance): https://iabeurope.eu/tcf-faqs/
- Cloudflare Workers request and `cf` properties: https://developers.cloudflare.com/workers/runtime-apis/request/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare Workers KV documentation: https://developers.cloudflare.com/kv/
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
