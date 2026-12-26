# GDPR Lawful Basis — Workers D1 Consent Event Log & Consent Gate Middleware

- **Date**: 2026-08-22
- **Author**: example.com
- **Status**: active

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 4(11), 5(1)(e), 5(2), 6, 7, 8, 12, 13(1)(c)–(d), 24, 25 and 32; Directive 2002/58/EC (ePrivacy Directive) Article 5(3); EDPB Guidelines 05/2020 on consent, Guidelines 2/2023 on the technical scope of Article 5(3), Guidelines 1/2024 version 2.0 on Article 6(1)(f) (adopted 10 November 2026) and WP29 Opinion 06/2014 (WP217); and Cloudflare D1 and KV documentation.

Earlier revisions stated as a flat rule that consent is required for analytics, targeted advertising and cookies without distinguishing the ePrivacy Article 5(3) consent layer from the GDPR Article 6 lawful basis, said legitimate interest is available after a short three-part note, listed CSAM detection categorically as a legal obligation, treated an operating-system push prompt as GDPR consent, claimed that users under 16 always require parental consent and told the product to "fall back to contract/LI-only bases" for that cohort, asserted a 12-month consent refresh benchmark, recommended returning responses before a `waitUntil` D1 consent write completed, claimed a fixed 150 ms D1 replication lag, called an IP prefix plus asterisks a hash, trusted a client-supplied `X-Device-Id` header as the consent subject identifier, and cited a non-existent EDPB "Guidelines 06/2020 on legitimate interest (adopted 2024)". Corrected positions:

- **Two legal layers**: Article 5(3) of the ePrivacy Directive (as transposed nationally) requires prior consent before storing information on, or gaining access to information already stored on, a user's terminal equipment unless strictly necessary for an information society service explicitly requested by the user; EDPB Guidelines 2/2023 apply this to cookies, local storage, pixels, SDK identifiers, tracking URLs and similar techniques. The processing after that consent also needs a GDPR Article 6 lawful basis; consent under Article 6(1)(a) must meet Article 4(11) and Article 7. Analytics, targeted advertising and optional personalisation that read or write terminal-equipment data therefore need the ePrivacy consent gate, not merely a GDPR basis label.
- **Lawful basis is per purpose**: Article 6 lists six bases; a single product usually has several purposes with different bases. Consent is one basis, not the default for every optional feature. Legitimate interest under Article 6(1)(f) requires a documented three-part assessment (lawful, clearly articulated and real interest; necessity; balancing with reasonable expectations and safeguards) under EDPB Guidelines 1/2024 v2.0 and WP217; it is not a fallback for purposes that need ePrivacy consent or that are better based on contract or legal obligation. Contract under Article 6(1)(b) covers only data strictly necessary to deliver the requested service and does not justify unrelated analytics or advertising.
- **Security logging and CSAM detection**: security logging and fraud prevention can be legitimate interest or a legal obligation depending on the applicable Union or Member State law; decide case by case and record the basis. CSAM detection and reporting is not universally a legal obligation under GDPR for every service; where a specific law imposes a reporting duty, record that law under Article 6(1)(c), and where another basis is used record the Article 6 basis and Article 9/10 safeguards and legal advice.
- **Push notifications**: an operating-system notification permission is a platform permission, not GDPR consent. Sending marketing push requires an Article 6 basis (often consent) and ePrivacy rules for electronic communications; the OS prompt does not replace the in-app consent record or withdrawal path.
- **Children**: Article 8 applies where consent under Article 6(1)(a) is relied on for an information society service offered directly to a child. The default age is 16; Member States may lower it to not below 13. Where a user is below the applicable national age and consent is the basis, parental authorisation is required with reasonable verification efforts. Where the service instead relies on contract or another basis, Article 8 does not apply, but the controller still documents the basis, performs child-specific risk and DPIA screening and applies heightened protection; do not switch basis solely to avoid obtaining parental consent. Do not treat a self-declared age checkbox as reliable for a child-directed service.
- **No universal 12-month consent expiry**: neither the GDPR nor the ePrivacy Directive sets a 12-month consent lifetime. EDPB Guidelines 05/2020 recommend refreshing consent at appropriate intervals and when purposes or practices change; store the policy version and re-ask when the purpose, scope, controller, recipients or applicable guidance changes. Do not encode a fixed expiry column as a legal rule.
- **Consent write must commit before access is granted**: do not return a granted decision while the D1 write runs only in `ctx.waitUntil`. Await the D1 insert and state update before allowing processing on a consent basis; use `waitUntil` only for non-critical post-commit work such as metrics. D1 is primary for writes; if D1 read replication with the Sessions API is enabled, use `withSession('first-primary')` for withdrawal- and consent-critical reads so reads are sequential with the latest primary state. Do not rely on a claimed fixed replication lag.
- **KV is not authoritative**: Cloudflare KV is eventually consistent; changes may take up to 60 seconds or more to appear in other locations, and negative lookups are cached too. Do not serve allow decisions from KV for consent gates. Use D1 (or a per-subject Durable Object where strict serialisation is needed) as the decision source; if KV is kept for non-security metadata, never let a stale KV value override D1.
- **Subject identity**: a raw client-supplied `X-Device-Id` header can be spoofed. For authenticated requests derive the consent subject from the server-side session; for anonymous guests issue a server-signed token bound to a random pseudonymous subject reference and verify its HMAC before reading or writing consent, or bind to an attested device identifier. Do not store raw IP addresses or a truncated IP prefix in consent events; if abuse defence needs an IP-derived value, use a keyed HMAC with a short retention and keep it outside the consent record.
- **Code and links**: replaced the flat basis matrix, unversioned event table and unchecked cache path with a lawful-purpose registry, append-only consent events, current consent state and LIA register; TypeScript for server-side subject tokens, atomic event/state writes, a D1-authoritative gate and a LIA review check; relative links; and official sources.

## Symptom / Use-case

A consumer app runs on Workers with D1. The old implementation kept a `PURPOSE_BASIS` object in code, returned consent decisions from a KV cache with a five-minute TTL, wrote the consent event with `ctx.waitUntil` after sending the response, and derived the subject from an unauthenticated device header. It classified all analytics as consent, all security logging as legitimate interest, and showed a "reject all" button in the UI while the API accepted a grant without checking the purpose version. After a user withdraws consent, a different colo still serves a cached allow for minutes, and a withdrawal request has no stable subject identifier to locate the event. A supervisory authority asks for the legal basis of each purpose, the evidence for legitimate interest, the consent version, and proof that withdrawal stops processing. The team needs a per-purpose basis registry, server-authoritative consent events and state, a D1 gate with no stale allow path, and a documented LIA check for legitimate-interest purposes.

## Context

Key requirements in force on 26 December 2026:

- **ePrivacy Article 5(3)**: prior consent for non-essential storage or access on terminal equipment; narrow strict-necessity exemption; technology-neutral; national transposition and limited national exemptions apply.
- **GDPR Article 6**: at least one lawful basis per purpose; Article 6(1)(a) consent, (b) contract, (c) legal obligation, (d) vital interests, (e) public task, (f) legitimate interest; public authorities cannot use (f) for their tasks.
- **Valid consent**: Articles 4(11), 7(1)–(4) and 8; freely given, specific, informed, unambiguous, demonstrable, as easy to withdraw as to give, no pre-ticked boxes, no bundled consent, no detriment; child age rules as above.
- **Transparency**: Articles 13(1)(c)–(d) and 14(1)(c) and 14(2)(b): state the legal basis and the legitimate interests pursued; Article 30 RoPA records purposes and bases.
- **Storage and security**: Article 5(1)(e) and 5(2), Article 25 and Article 32; consent evidence and LIA records need retention schedules and access control.

## 1. Purpose Registry, Consent Event/State and LIA Schema

```sql
-- migrations/0010_lawful_basis.sql
CREATE TABLE IF NOT EXISTS processing_purposes (
  purpose_id             TEXT PRIMARY KEY,
  label                  TEXT NOT NULL,
  lawful_basis           TEXT NOT NULL CHECK (lawful_basis IN (
                           'consent', 'contract', 'legal_obligation',
                           'vital_interests', 'public_task', 'legitimate_interest'
                         )),
  eprivacy_consent_required INTEGER NOT NULL CHECK (eprivacy_consent_required IN (0, 1)),
  basis_evidence_ref     TEXT,
  policy_version         TEXT NOT NULL,
  active                 INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0, 1)),
  updated_at             INTEGER NOT NULL,
  CHECK (
    lawful_basis = 'consent'
    OR eprivacy_consent_required = 1
    OR basis_evidence_ref IS NOT NULL
  )
);

CREATE TABLE IF NOT EXISTS consent_events (
  id             TEXT PRIMARY KEY,
  subject_ref    TEXT NOT NULL,
  purpose_id     TEXT NOT NULL,
  action         TEXT NOT NULL CHECK (action IN ('grant', 'withdraw', 'deny', 'refresh')),
  policy_version TEXT NOT NULL,
  source         TEXT NOT NULL CHECK (source IN ('web', 'ios', 'android', 'api')),
  recorded_at    INTEGER NOT NULL,
  evidence_ref   TEXT
);
CREATE INDEX IF NOT EXISTS idx_consent_events_subject
  ON consent_events(subject_ref, purpose_id, recorded_at DESC);

CREATE TABLE IF NOT EXISTS consent_state (
  subject_ref    TEXT NOT NULL,
  purpose_id     TEXT NOT NULL,
  status         TEXT NOT NULL CHECK (status IN ('granted', 'withdrawn', 'denied')),
  policy_version TEXT NOT NULL,
  last_event_id  TEXT NOT NULL,
  updated_at     INTEGER NOT NULL,
  PRIMARY KEY (subject_ref, purpose_id)
);

CREATE TABLE IF NOT EXISTS lia_register (
  purpose_id     TEXT PRIMARY KEY,
  version_label  TEXT NOT NULL,
  outcome        TEXT NOT NULL CHECK (outcome IN ('approved', 'rejected')),
  approved_by    TEXT NOT NULL,
  approved_at    INTEGER NOT NULL,
  next_review_at INTEGER NOT NULL,
  document_ref   TEXT NOT NULL,
  updated_at     INTEGER NOT NULL
);
```

`processing_purposes` is configuration, not a legal opinion. Every legitimate-interest purpose must point to an approved, current `lia_register` row; every other non-consent purpose must point to the RoPA, contract or legal-obligation record in `basis_evidence_ref`. `consent_state` is the current state for fast reads and is updated in the same D1 batch as the append-only event, so the event log remains the audit source if the state row is rebuilt.

## 2. Subject Token and Atomic Consent Write

```typescript
// src/consent/tokens.ts
const encoder = new TextEncoder();

function toBase64Url(bytes: Uint8Array): string {
  let binary = '';
  for (let i = 0; i < bytes.length; i += 1) binary += String.fromCharCode(bytes[i]);
  return btoa(binary).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

function fromBase64Url(value: string): Uint8Array {
  const padded = value.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((value.length + 3) % 4);
  const binary = atob(padded);
  const bytes = new Uint8Array(binary.length);
  for (let i = 0; i < binary.length; i += 1) bytes[i] = binary.charCodeAt(i);
  return bytes;
}

async function importHmacKey(secret: string): Promise<CryptoKey> {
  return crypto.subtle.importKey(
    'raw',
    encoder.encode(secret),
    { name: 'HMAC', hash: 'SHA-256' },
    false,
    ['sign', 'verify'],
  );
}

export async function issueSubjectToken(subjectRef: string, secret: string): Promise<string> {
  const key = await importHmacKey(secret);
  const signature = await crypto.subtle.sign('HMAC', key, encoder.encode(subjectRef));
  return `${toBase64Url(encoder.encode(subjectRef))}.${toBase64Url(new Uint8Array(signature))}`;
}

export async function verifySubjectToken(token: string, secret: string): Promise<string | null> {
  const parts = token.split('.');
  if (parts.length !== 2) return null;
  try {
    const subjectBytes = fromBase64Url(parts[0]);
    const signatureBytes = fromBase64Url(parts[1]);
    const subjectRef = new TextDecoder().decode(subjectBytes);
    if (!/^[a-zA-Z0-9_-]{16,128}$/.test(subjectRef)) return null;
    const key = await importHmacKey(secret);
    const valid = await crypto.subtle.verify('HMAC', key, signatureBytes, subjectBytes);
    return valid ? subjectRef : null;
  } catch {
    return null;
  }
}

export async function resolveSubjectRef(request: Request, secret: string): Promise<string | null> {
  // Authenticated routes should map the server-side account session to its
  // pseudonymous subject_ref here. Never trust a raw device header.
  const token = request.headers.get('X-Consent-Token');
  if (!token) return null;
  return verifySubjectToken(token, secret);
}
```

```typescript
// src/consent/consent.ts
export interface Env {
  DB: D1Database;
  SUBJECT_TOKEN_SECRET: string;
}

export interface PurposeRow {
  purpose_id: string;
  lawful_basis: string;
  eprivacy_consent_required: number;
  basis_evidence_ref: string | null;
  policy_version: string;
  active: number;
}

export interface GateResult {
  allowed: boolean;
  basis?: string;
  reason?: string;
  policyVersion?: string;
}

export async function recordConsentDecision(
  env: Env,
  subjectRef: string,
  purposeId: string,
  action: 'grant' | 'withdraw' | 'deny' | 'refresh',
  source: 'web' | 'ios' | 'android' | 'api',
  evidenceRef: string | null = null,
  now = Math.floor(Date.now() / 1000),
): Promise<{ eventId: string; status: string; policyVersion: string }> {
  const purpose = await env.DB.prepare(
    `SELECT purpose_id, lawful_basis, eprivacy_consent_required,
            basis_evidence_ref, policy_version, active
       FROM processing_purposes WHERE purpose_id = ?`,
  ).bind(purposeId).first<PurposeRow>();

  if (!purpose || purpose.active !== 1) {
    throw new Error('unknown or inactive purpose');
  }
  const consentPurpose = purpose.lawful_basis === 'consent' || purpose.eprivacy_consent_required === 1;
  if (!consentPurpose) {
    throw new Error('purpose does not accept consent decisions');
  }

  const eventId = crypto.randomUUID();
  const status = action === 'grant' ? 'granted'
    : action === 'deny' ? 'denied'
    : action === 'withdraw' ? 'withdrawn'
    : null;

  if (status === null) {
    // 'refresh' records that the user re-affirmed the current policy version
    // without changing an existing granted state; it requires an existing grant.
    const existing = await env.DB.prepare(
      `SELECT status FROM consent_state WHERE subject_ref = ? AND purpose_id = ?`,
    ).bind(subjectRef, purposeId).first<{ status: string }>();
    if (!existing || existing.status !== 'granted') {
      throw new Error('refresh requires an existing granted consent');
    }
  }

  const statements: D1PreparedStatement[] = [
    env.DB.prepare(
      `INSERT INTO consent_events
         (id, subject_ref, purpose_id, action, policy_version, source, recorded_at, evidence_ref)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
    ).bind(eventId, subjectRef, purposeId, action, purpose.policy_version, source, now, evidenceRef),
  ];

  if (status !== null) {
    statements.push(
      env.DB.prepare(
        `INSERT INTO consent_state
           (subject_ref, purpose_id, status, policy_version, last_event_id, updated_at)
         VALUES (?, ?, ?, ?, ?, ?)
         ON CONFLICT(subject_ref, purpose_id) DO UPDATE SET
           status = excluded.status,
           policy_version = excluded.policy_version,
           last_event_id = excluded.last_event_id,
           updated_at = excluded.updated_at
         WHERE excluded.updated_at >= consent_state.updated_at`,
      ).bind(subjectRef, purposeId, status, purpose.policy_version, eventId, now),
    );
  } else {
    statements.push(
      env.DB.prepare(
        `UPDATE consent_state
            SET policy_version = ?, last_event_id = ?, updated_at = ?
          WHERE subject_ref = ? AND purpose_id = ? AND status = 'granted'`,
      ).bind(purpose.policy_version, eventId, now, subjectRef, purposeId),
    );
  }

  // Await the commit before the caller returns a decision or grants access.
  await env.DB.batch(statements);
  return { eventId, status: status ?? 'granted', policyVersion: purpose.policy_version };
}

export async function consentGate(
  env: Env,
  subjectRef: string,
  purposeId: string,
  now = Math.floor(Date.now() / 1000),
): Promise<GateResult> {
  const purpose = await env.DB.prepare(
    `SELECT purpose_id, lawful_basis, eprivacy_consent_required,
            basis_evidence_ref, policy_version, active
       FROM processing_purposes WHERE purpose_id = ?`,
  ).bind(purposeId).first<PurposeRow>();

  if (!purpose || purpose.active !== 1) {
    return { allowed: false, reason: 'unknown-or-inactive-purpose' };
  }

  const state = await env.DB.prepare(
    `SELECT status, policy_version FROM consent_state
      WHERE subject_ref = ? AND purpose_id = ?`,
  ).bind(subjectRef, purposeId).first<{ status: string; policy_version: string }>();

  const hasCurrentConsent =
    state?.status === 'granted' && state.policy_version === purpose.policy_version;

  if (purpose.eprivacy_consent_required === 1) {
    return hasCurrentConsent
      ? { allowed: true, basis: 'eprivacy_consent', policyVersion: purpose.policy_version }
      : { allowed: false, reason: 'eprivacy-consent-required' };
  }

  if (purpose.lawful_basis === 'consent') {
    return hasCurrentConsent
      ? { allowed: true, basis: 'consent', policyVersion: purpose.policy_version }
      : { allowed: false, reason: 'consent-required' };
  }

  if (purpose.lawful_basis === 'legitimate_interest') {
    const lia = await env.DB.prepare(
      `SELECT outcome, next_review_at FROM lia_register WHERE purpose_id = ?`,
    ).bind(purposeId).first<{ outcome: string; next_review_at: number }>();
    if (!lia || lia.outcome !== 'approved') {
      return { allowed: false, reason: 'lia-not-approved' };
    }
    if (lia.next_review_at <= now) {
      return { allowed: false, reason: 'lia-review-overdue' };
    }
    return { allowed: true, basis: 'legitimate_interest', policyVersion: purpose.policy_version };
  }

  if (!purpose.basis_evidence_ref) {
    return { allowed: false, reason: 'basis-evidence-missing' };
  }
  return { allowed: true, basis: purpose.lawful_basis, policyVersion: purpose.policy_version };
}
```

## 3. HTTP Handler Boundary and Withdrawal Path

```typescript
// src/routes/consent.ts
import { consentGate, recordConsentDecision, type Env } from '../consent/consent';
import { resolveSubjectRef } from '../consent/tokens';

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);
    const subjectRef = await resolveSubjectRef(request, env.SUBJECT_TOKEN_SECRET);
    if (!subjectRef) return Response.json({ error: 'unauthorized' }, { status: 401 });

    if (request.method === 'POST' && url.pathname === '/api/consent') {
      const body = await request.json<{
        purposeId?: unknown;
        action?: unknown;
        source?: unknown;
        evidenceRef?: unknown;
      }>();
      const purposeId = typeof body.purposeId === 'string' ? body.purposeId : '';
      const action = body.action;
      const source = body.source;
      if (
        !purposeId ||
        !['grant', 'withdraw', 'deny', 'refresh'].includes(String(action)) ||
        !['web', 'ios', 'android', 'api'].includes(String(source))
      ) {
        return Response.json({ error: 'invalid request' }, { status: 400 });
      }

      const result = await recordConsentDecision(
        env,
        subjectRef,
        purposeId,
        action as 'grant' | 'withdraw' | 'deny' | 'refresh',
        source as 'web' | 'ios' | 'android' | 'api',
        typeof body.evidenceRef === 'string' ? body.evidenceRef : null,
      );
      return Response.json(result, { status: 201 });
    }

    if (request.method === 'GET' && url.pathname === '/api/consent/check') {
      const purposeId = url.searchParams.get('purposeId') ?? '';
      const result = await consentGate(env, subjectRef, purposeId);
      return Response.json(result, { status: result.allowed ? 200 : 403 });
    }

    return Response.json({ error: 'not found' }, { status: 404 });
  },
} satisfies ExportedHandler<Env>;
```

The handler is deliberately thin: it authenticates the subject server-side, awaits the D1 commit, and only then returns a decision. A withdrawal must also enqueue the cross-store cascade described in [GDPR Consent Withdrawal Cascade — D1 + Workers](gdpr-consent-withdrawal-cascade-d1-workers.md); the D1 state update here is the authoritative switch that makes the gate deny immediately, while derivative-table cleanup happens in separate retryable tasks.

## Anti-patterns

- One global `PURPOSE_BASIS` map in code with no evidence reference. Each purpose needs a documented basis, a policy version and a review owner; a code constant cannot prove a legitimate-interest balancing test.
- Using legitimate interest to bypass ePrivacy consent for analytics cookies or tracking pixels. Article 5(3) requires prior consent for non-essential storage or access regardless of the Article 6 basis.
- Storing consent only in KV or logging consent only to analytics. KV is eventually consistent and analytics is downstream; D1 or another strongly consistent store must hold the authoritative record.
- Calling `ctx.waitUntil` for the consent write and then returning 200 or allowing the feature. A failed or delayed write becomes a false grant.
- Treating a client-supplied header such as `X-Device-Id` as an authenticated pseudonymous identifier. Sign the token server-side or derive the subject from a session.
- Recording one `consented` boolean per user. Consent is per purpose, per policy version, with grant, withdrawal and denial events.
- Keeping a fixed expiry or a 12-month refresh benchmark as a legal requirement. Refresh is triggered by purpose, policy or legal change and documented review; flag stale consent for review rather than pretending it expires automatically.
- Reusing a legitimate-interest assessment for a different purpose or a new data category without updating the LIA and the Article 30 record.

## Gotchas

- The ePrivacy and GDPR checks are cumulative: a purpose can have a valid GDPR basis and still fail the gate because `eprivacy_consent_required = 1` has no current consent.
- `INSERT ... ON CONFLICT ... WHERE excluded.updated_at >= consent_state.updated_at` ignores older updates, but the event row is still inserted. If you support offline events with client clocks, use server receipt time and reconcile out-of-order client timestamps separately; do not let a client timestamp overwrite a newer server state.
- `refresh` is not a grant: it records that the user re-affirmed the current version while an existing granted state exists. If the state is withdrawn or denied, require an explicit `grant`.
- Changing `policy_version` invalidates cached grants for that purpose. Old state rows remain for evidence, and the gate returns `consent-required` until the user grants the current version.
- A LIA that is approved but past `next_review_at` blocks the gate until reviewed. The review date is a governance trigger, not a statutory expiry; the privacy team should schedule review before the date rather than discover it in production.
- Do not put raw IP addresses, user agents or full request logs in consent events. If fraud controls need IP data, store a separate HMAC value with its own retention and access controls.
- A withdrawal request also needs to be honoured for guest subjects who later create an account. Keep the pseudonymous subject reference stable across the transition or link the records under a documented mapping with access controls.

## Verification

```sql
-- 1. Review the basis setup for every active purpose.
SELECT p.purpose_id, p.lawful_basis, p.eprivacy_consent_required,
       p.basis_evidence_ref, p.policy_version,
       (SELECT l.outcome FROM lia_register l WHERE l.purpose_id = p.purpose_id) AS lia_outcome
  FROM processing_purposes p
 WHERE p.active = 1
 ORDER BY p.purpose_id;

-- 2. Legitimate-interest purposes with missing, rejected or overdue LIAs.
SELECT p.purpose_id, p.policy_version, l.outcome, l.next_review_at,
       datetime(l.next_review_at, 'unixepoch') AS next_review_utc
  FROM processing_purposes p
  LEFT JOIN lia_register l ON l.purpose_id = p.purpose_id
 WHERE p.active = 1
   AND p.lawful_basis = 'legitimate_interest'
   AND (l.purpose_id IS NULL OR l.outcome != 'approved' OR l.next_review_at <= unixepoch('now'));

-- 3. Current consent state that is versioned differently from the active purpose.
SELECT s.subject_ref, s.purpose_id, s.status, s.policy_version AS consent_version,
       p.policy_version AS current_version
  FROM consent_state s
  JOIN processing_purposes p ON p.purpose_id = s.purpose_id
 WHERE p.active = 1
   AND (p.lawful_basis = 'consent' OR p.eprivacy_consent_required = 1)
   AND s.policy_version != p.policy_version;

-- 4. Confirm the latest event and current state agree for a sample of subjects.
SELECT s.subject_ref, s.purpose_id, s.status, e.action, e.policy_version,
       e.recorded_at
  FROM consent_state s
  JOIN consent_events e ON e.id = s.last_event_id
 WHERE s.subject_ref IN (
   SELECT subject_ref FROM consent_state ORDER BY updated_at DESC LIMIT 20
 )
 ORDER BY s.updated_at DESC;
```

## Related

- [GDPR Consent Management](gdpr-consent-management.md)
- [GDPR Consent Withdrawal Cascade — D1 + Workers](gdpr-consent-withdrawal-cascade-d1-workers.md)
- [GDPR Legitimate Interest Assessment](gdpr-legitimate-interest-assessment.md)
- [GDPR Legitimate Interest Balancing Test on Cloudflare Workers](gdpr-legitimate-interest-balancing-test-workers.md)
- [GDPR Cookie Consent Implementation](gdpr-cookie-consent-implementation.md)
- [Cookie Consent on Cloudflare Pages Workers](cookie-consent-cloudflare-pages-workers.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)
- [Data Minimization — Workers D1 PII Redaction](data-minimization-workers-d1-pii-redaction.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Directive 2002/58/EC (ePrivacy Directive), consolidated text: https://eur-lex.europa.eu/eli/dir/2002/58/oj
- EDPB Guidelines 05/2020 on consent under Regulation 2016/679: https://www.edpb.europa.eu/documents/guideline/guidelines-052020-on-consent-under-regulation-2016679_en
- EDPB Guidelines 2/2023 on Technical Scope of Article 5(3) of the ePrivacy Directive: https://www.edpb.europa.eu/system/files/2023-11/edpb_guidelines_202302_technical_scope_art_53_eprivacydirective_en.pdf
- EDPB Guidelines 1/2024 on processing of personal data based on Article 6(1)(f) GDPR, version 2.0 (10 November 2026): https://www.edpb.europa.eu/system/files/2026-11/edpb_guidelines_202401_legitimateinterest_v2_en.pdf
- Article 29 Working Party Opinion 06/2014 on the notion of legitimate interests of the data controller (WP217): https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp217_en.pdf
- Cloudflare D1 Database API: https://developers.cloudflare.com/d1/worker-api/d1-database/
- Cloudflare Workers KV — How KV works: https://developers.cloudflare.com/kv/concepts/how-kv-works/
