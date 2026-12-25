# Quebec Law 25 (Act 25) Privacy Compliance — Cloudflare Workers & D1

- **Date:** 2026-08-23
- **Author:** example.com
- **Status:** production

## Status correction

Earlier revisions of this card said Law 25's Phase 3 (September 2023) activated portability, that the CAI has levied fines up to CAD 25 million or 4% of worldwide turnover, that incidents are submitted through an automated CAI API (`CAI_API_ENDPOINT` / `CAI_TOKEN` under a "regtech agreement"), that a 72-hour incident notification deadline applies with a "due diligence" standard, that s.9.1 requires stripping cookie attributes in a Worker, that consent withdrawal triggers deletion within 30 days "per cessation obligation", that French-language consent notices come from "Law 25 §9", and that portability is shown in a DSR handler. Corrected on 2026-12-25 against the private-sector Act (CQLR c. P-39.1) as amended by Law 25 (S.Q. 2021, c. 25):

- Law 25 commencement (s.175) was staged: 22 September 2022 (person in charge s.3.1, confidentiality incidents ss.3.5–3.8), 22 September 2023 (general: governance, PIA s.3.3 and s.17, consent and notices, privacy by default s.9.1, automated decisions s.12.1, penalties), and 22 September 2024 (data portability, s.27 third paragraph).
- The person in charge is the person exercising the highest authority, who may delegate the function in writing; the title and contact information must be published on the enterprise's website or made available by another appropriate means (s.3.1). The Act does not require the person to be identified by name.
- Section 3.5 requires reasonable measures to reduce the risk of injury and prevent new incidents; where the incident presents a risk of serious injury, the enterprise must "promptly" notify the CAI and the affected persons. There is no 72-hour deadline and no "due diligence" standard in s.3.5. The risk factors are in s.3.7 and the incident register in s.3.8.
- There is no CAI API. An incident notice is submitted through the CAI's online form (https://formulaire.cai.gouv.qc.ca/) or the published PDF form; the reference is recorded manually.
- Section 9.1 applies to privacy settings of a technological product or service offered to the public that collects personal information, and its second paragraph expressly excludes browser cookie settings. The cookie-rewriting middleware in earlier revisions was therefore not a s.9.1 measure; s.8.1 requires informing the person before using functions that allow identify, locate or profile, and s.8.2 requires a confidentiality policy.
- Consent under s.14 must be clear, free and informed and given for specific purposes; it must be requested for each purpose in clear and simple language. French-language obligations come from the Charter of the French Language (CQLR c. C-11), not Law 25. Section 23 requires destruction or anonymisation once the purposes are achieved; no statutory 30-day period applies to consent withdrawal.
- Section 12.1 requires informing the person that a decision was based exclusively on automated processing no later than when informing them of the decision, and on request giving the personal information used, the reasons and principal factors/parameters and the right to correction, plus an opportunity to submit observations to a staff member in a position to review the decision.
- Administrative monetary penalties under s.90.1 (imposed by a designated person who is not a division member) have a maximum of CAD 50,000 for a natural person and CAD 10,000,000 or 2% of worldwide turnover otherwise (s.90.12). Penal offences under s.91 carry fines of CAD 5,000 to 100,000 for a natural person and CAD 15,000 to 25,000,000 or 4% of worldwide turnover otherwise; the CAI institutes penal proceedings (s.92), fines double for a subsequent offence (s.92.1), and the limitation period is five years (s.92.2). The CAD 25 million / 4% figure is a statutory maximum, not a levied fine.

## Symptom / Use-case
Your service processes personal information of Quebec residents and must satisfy the Act respecting the protection of personal information in the private sector (CQLR c. P-39.1), as amended by Law 25 (An Act to modernize legislative provisions as regards the protection of personal information), which introduced privacy-by-default settings, algorithmic transparency, PIA and cross-border transfer rules, breach notification and data portability. You need Workers-based support for these obligations.

## Context
Quebec Law 25 amended both the private-sector Act (CQLR c. P-39.1) and the public-sector access Act. For enterprises, the private-sector Act contains governance policies (s.3.2), a person in charge at the highest authority (s.3.1), a PIA for new information system projects (s.3.3) and before transfers outside Quebec (s.17), confidentiality incident duties (ss.3.5–3.8), notice and consent rules (ss.7–8, 14), transparency for identifying, locating or profiling technologies (s.8.1), a confidentiality policy (s.8.2), privacy by default for product or service privacy settings (s.9.1), automated decision transparency (s.12.1), destruction and anonymisation (s.23), access, correction and portability (ss.27, 32), de-indexing (s.28.1), and administrative and penal sanctions (ss.90.1–92.3).

Law 25 brought these into force in stages — 22 September 2022, 22 September 2023 and 22 September 2024 (portability only in the third stage). The CAI can impose monetary administrative penalties under s.90.1 (maximum CAD 50,000 for a natural person; CAD 10,000,000 or 2% of worldwide turnover otherwise, s.90.12) and institute penal proceedings under s.92 (s.91 fines: CAD 5,000 to 100,000 for a natural person; CAD 15,000 to 25,000,000 or 4% of worldwide turnover otherwise).

Unlike PIPEDA, consent under s.14 must be clear, free and informed, given for specific purposes and requested separately for each purpose; a PIA is required before any project to acquire, develop or overhaul an information system or electronic service delivery system involving personal information (s.3.3) and before communicating personal information outside Quebec, together with a written agreement (s.17).

## D1 Tables Used

```sql
CREATE TABLE IF NOT EXISTS law25_consent (
  id TEXT PRIMARY KEY,
  subject_id TEXT NOT NULL,
  purposes TEXT NOT NULL,
  language TEXT NOT NULL,
  granted_at TEXT NOT NULL,
  withdrawn_at TEXT
);

CREATE TABLE IF NOT EXISTS deletion_queue (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  subject_consent_id TEXT NOT NULL,
  scheduled_for TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS incident_log (
  id TEXT PRIMARY KEY,
  risk_of_serious_injury INTEGER NOT NULL,
  risk_factors_json TEXT NOT NULL,
  cai_notified INTEGER NOT NULL DEFAULT 0,
  cai_reference TEXT,
  cai_notified_at TEXT,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS algo_decisions (
  id TEXT PRIMARY KEY,
  subject_id TEXT NOT NULL,
  decision_type TEXT NOT NULL,
  model_id TEXT NOT NULL,
  input_features TEXT NOT NULL,
  reasons TEXT NOT NULL,
  principal_factors TEXT NOT NULL,
  outcome TEXT NOT NULL,
  informed_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS algo_observations (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  decision_id TEXT NOT NULL,
  subject_id TEXT NOT NULL,
  observations TEXT NOT NULL,
  submitted_at TEXT NOT NULL
);
```

## Privacy by Default — Product Privacy Settings (Section 9.1)

Section 9.1 requires that a technological product or service offered to the public that has privacy settings default to the **highest level of confidentiality**, without any intervention by the person concerned. The second paragraph expressly excludes **browser cookie settings** from s.9.1. For cookies and similar technologies, inform the person as required by s.8.1 before collecting personal information with functions that allow them to be identified, located or profiled, and note the means available to activate those functions; also publish a confidentiality policy under s.8.2.

```typescript
// workers/privacy-by-default.ts
// P-39.1 s.9.1 applies to privacy settings of a technological product or service offered to
// the public — not to browser cookie settings (s.9.1 para. 2).
interface PrivacySettings {
  profileVisibility: 'private' | 'connections' | 'public';
  allowProfiling: boolean;
  allowLocation: boolean;
  allowMarketing: boolean;
}

const DEFAULT_PRIVACY_SETTINGS: PrivacySettings = {
  profileVisibility: 'private',
  allowProfiling: false,
  allowLocation: false,
  allowMarketing: false,
};

export default {
  async fetch(request: Request): Promise<Response> {
    const url = new URL(request.url);

    if (request.method === 'GET' && url.pathname === '/api/privacy-settings') {
      // New accounts receive the highest level of confidentiality without intervention (s.9.1).
      // Do not pre-tick optional uses; require a separate affirmative action (see also s.8.1).
      return new Response(JSON.stringify({
        settings: DEFAULT_PRIVACY_SETTINGS,
        law25Ref: 'P-39.1 s.9.1',
      }), { status: 200, headers: { 'Content-Type': 'application/json' } });
    }

    return new Response('Not Found', { status: 404 });
  },
};
```

## Consent Management and Withdrawal (Sections 8, 14)

Section 14 requires consent to be clear, free and informed and given for specific purposes; it must be requested for each purpose in clear and simple language and, if requested in writing, presented separately from any other information. Section 8 requires informing the person at collection (and on request) of the purposes, the means of collection, their access and rectification rights, and their right to withdraw consent to the communication or use of the information. Section 22 requires use for commercial or philanthropic prospection to cease on withdrawal. A withdrawal workflow may delete or anonymise data when purposes are achieved (s.23), but no statutory 30-day deadline applies.

```typescript
// workers/law25-consent.ts
import { D1Database } from "@cloudflare/workers-types";

interface Env { DB: D1Database; }

interface ConsentRecord {
  subjectId: string;
  purposes: { id: string; description: string }[];
  language: "fr" | "en";
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);

    if (request.method === "POST" && url.pathname === "/consent") {
      const body = await request.json<ConsentRecord>();
      if (!["fr", "en"].includes(body.language)) {
        // French-language obligations for consumers in Quebec flow from the Charter of the
        // French Language (CQLR c. C-11); consent itself must be clear, free, informed and
        // requested for each specific purpose in clear and simple language (P-39.1 s.14).
        return new Response(JSON.stringify({ error: "Unsupported consent language" }), {
          status: 400, headers: { "Content-Type": "application/json" },
        });
      }

      const id = crypto.randomUUID();
      const now = new Date().toISOString();

      await env.DB.prepare(
        `INSERT INTO law25_consent (id, subject_id, purposes, language, granted_at, withdrawn_at)
         VALUES (?, ?, ?, ?, ?, NULL)`
      ).bind(id, body.subjectId, JSON.stringify(body.purposes), body.language, now).run();

      return new Response(JSON.stringify({ consentId: id, grantedAt: now }), {
        status: 201, headers: { "Content-Type": "application/json" },
      });
    }

    if (request.method === "DELETE" && url.pathname.startsWith("/consent/")) {
      const consentId = url.pathname.split("/").pop();
      const now = new Date().toISOString();

      const result = await env.DB.prepare(
        "UPDATE law25_consent SET withdrawn_at = ? WHERE id = ? AND withdrawn_at IS NULL"
      ).bind(now, consentId).run();

      if (!result.meta.changes) {
        return new Response(JSON.stringify({ error: "Consent not found or already withdrawn" }), { status: 404 });
      }

      // Internal operational workflow only: P-39.1 sets no 30-day deadline for withdrawal.
      // Once a purpose is achieved, s.23 requires destruction or anonymisation (subject to
      // statutory preservation periods); withdrawal of prospection consent requires use to
      // cease (s.22).
      await env.DB.prepare(
        "INSERT INTO deletion_queue (subject_consent_id, scheduled_for) VALUES (?, ?)"
      ).bind(consentId, new Date(Date.now() + 30 * 24 * 60 * 60 * 1000).toISOString()).run();

      return new Response(JSON.stringify({ withdrawnAt: now, deletionQueued: true }), {
        status: 200, headers: { "Content-Type": "application/json" },
      });
    }

    return new Response("Not Found", { status: 404 });
  },
};
```

## Privacy Incident Reporting to the CAI (Section 3.5 — "Promptly")

Section 3.5 requires an enterprise that has cause to believe a confidentiality incident occurred to take reasonable measures to reduce the risk of injury and prevent new incidents. If the incident presents a **risk of serious injury**, it must **promptly** notify the CAI and notify the affected persons (failing which the CAI may order it). It may notify persons or bodies that could reduce the risk and must record that communication. Notification to affected persons may be deferred while it would hamper a criminal investigation. Section 3.7 lists the risk-assessment factors (sensitivity, anticipated consequences, likelihood of injurious use), and s.3.8 requires a register of incidents, a copy of which must be sent to the CAI on request.

There is no 72-hour deadline and no CAI API. Submit the notice through the CAI's online form (https://formulaire.cai.gouv.qc.ca/) or the published PDF form, then record the reference.

```typescript
// workers/cai-incident-report.ts
import { D1Database } from "@cloudflare/workers-types";

interface Env { DB: D1Database; }

interface IncidentPayload {
  incidentId: string;
  affectedCount: number;
  infoTypes: string[];         // e.g. ["name","sin","health"]
  riskFactors: {
    sensitivity: string;
    anticipatedConsequences: string;
    likelihoodOfInjuriousUse: string;
  };
  riskOfSeriousInjury: boolean;
  detectedAt: string;
  description: string;
}

// P-39.1 s.3.5: notify the CAI "promptly" where the incident presents a risk of serious
// injury. The Act sets no 72-hour or other fixed deadline. There is no CAI API; submit the
// notice through the CAI online form (https://formulaire.cai.gouv.qc.ca/) or the published
// PDF form, then record the reference with POST /incidents/notified. Keep the s.3.8 register.
export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);

    if (request.method === "POST" && url.pathname === "/incidents") {
      const body = await request.json<IncidentPayload>();

      await env.DB.prepare(
        `INSERT INTO incident_log
           (id, risk_of_serious_injury, risk_factors_json, cai_notified, created_at)
         VALUES (?, ?, ?, 0, ?)`
      ).bind(
        body.incidentId,
        body.riskOfSeriousInjury ? 1 : 0,
        JSON.stringify(body.riskFactors),
        new Date().toISOString()
      ).run();

      return new Response(JSON.stringify({
        incidentId: body.incidentId,
        registerEntry: true,
        caiNotificationRequired: body.riskOfSeriousInjury,
        notice: body.riskOfSeriousInjury ? {
          organization: "Example inc.",
          incident_ref: body.incidentId,
          detected_at: body.detectedAt,
          affected_count: body.affectedCount,
          information_types: body.infoTypes,
          description: body.description,
          risk_assessment_factors: body.riskFactors,
          submission_url: "https://formulaire.cai.gouv.qc.ca/",
          law_ref: "P-39.1 s.3.5",
        } : null,
      }), { status: 200, headers: { "Content-Type": "application/json" } });
    }

    if (request.method === "POST" && url.pathname === "/incidents/notified") {
      const { incidentId, reference } = await request.json<{ incidentId: string; reference: string }>();
      await env.DB.prepare(
        `UPDATE incident_log
         SET cai_notified = 1, cai_reference = ?, cai_notified_at = ?
         WHERE id = ?`
      ).bind(reference, new Date().toISOString(), incidentId).run();
      return Response.json({ incidentId, caiNotified: true, reference });
    }

    return new Response("Not Found", { status: 404 });
  },
};
```

## Algorithmic Decision Transparency (Section 12.1)

Section 12.1 applies to a decision based **exclusively** on automated processing of personal information. The enterprise must inform the person concerned that the decision was made this way **not later than at the time it informs the person of the decision**. On request it must also give (1) the personal information used, (2) the reasons and the principal factors and parameters that led to the decision, and (3) the right to have that information corrected. The person must be given an opportunity to submit observations to a staff member in a position to review the decision.

```typescript
// workers/algo-transparency.ts
import { D1Database } from "@cloudflare/workers-types";

interface Env { DB: D1Database; }

interface AlgoDecision {
  subjectId: string;
  decisionType: string;
  modelId: string;
  inputFeatures: string[];
  reasons: string[];
  principalFactors: string[];
  outcome: string;
}

// P-39.1 s.12.1: inform the person no later than at the time they are informed of the
// decision; on request provide the personal information used, reasons and principal
// factors/parameters, and the right to correction; allow observations to be submitted to
// a staff member in a position to review the decision.
export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);

    if (request.method === "POST" && url.pathname === "/decisions") {
      const body = await request.json<AlgoDecision>();
      const decisionId = crypto.randomUUID();
      const now = new Date().toISOString();

      await env.DB.prepare(
        `INSERT INTO algo_decisions
           (id, subject_id, decision_type, model_id, input_features, reasons,
            principal_factors, outcome, informed_at)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`
      ).bind(
        decisionId, body.subjectId, body.decisionType, body.modelId,
        JSON.stringify(body.inputFeatures), JSON.stringify(body.reasons),
        JSON.stringify(body.principalFactors), body.outcome, now
      ).run();

      const notice = {
        decisionId,
        informedAt: now,
        automatedDecision: true,
        explanationUrl: `/decisions/${decisionId}/explanation?subjectId=${encodeURIComponent(body.subjectId)}`,
        observationsUrl: `/decisions/${decisionId}/observations`,
        correctionRight: "You may request correction of the personal information used (P-39.1 s.12.1).",
        law25Ref: "P-39.1 s.12.1",
      };

      return Response.json({ outcome: body.outcome, notice }, { status: 201 });
    }

    if (request.method === "GET" && /^\/decisions\/[^/]+\/explanation$/.test(url.pathname)) {
      const decisionId = url.pathname.split("/")[2];
      const subjectId = url.searchParams.get("subjectId");
      const row = await env.DB.prepare(
        `SELECT input_features, reasons, principal_factors FROM algo_decisions
         WHERE id = ? AND subject_id = ?`
      ).bind(decisionId, subjectId).first<{
        input_features: string;
        reasons: string;
        principal_factors: string;
      }>();
      if (!row) return new Response(JSON.stringify({ error: "Not found" }), { status: 404 });
      return Response.json({
        personalInformationUsed: JSON.parse(row.input_features),
        reasons: JSON.parse(row.reasons),
        principalFactors: JSON.parse(row.principal_factors),
        correctionRight: true,
      });
    }

    if (request.method === "POST" && /^\/decisions\/[^/]+\/observations$/.test(url.pathname)) {
      const decisionId = url.pathname.split("/")[2];
      const { subjectId, observations } = await request.json<{ subjectId: string; observations: string }>();
      await env.DB.prepare(
        `INSERT INTO algo_observations (decision_id, subject_id, observations, submitted_at)
         VALUES (?, ?, ?, ?)`
      ).bind(decisionId, subjectId, observations, new Date().toISOString()).run();
      return Response.json({
        recorded: true,
        nextStep: "A staff member in a position to review the decision must consider the observations (P-39.1 s.12.1).",
      });
    }

    return new Response("Not Found", { status: 404 });
  },
};
```

## Anti-patterns

- Treating browser cookie defaults as a s.9.1 problem — s.9.1 applies to privacy settings of a technological product or service offered to the public and expressly excludes browser cookie settings; use s.8.1 notice and the applicable consent rules.
- Delivering consent notices only in English for Quebec residents — French-language obligations flow from the Charter of the French Language (CQLR c. C-11); s.14 also requires clear and simple language and consent requested for each purpose.
- Conflating PIPEDA obligations with Law 25 — the thresholds for consent, PIAs, breach notification and penalties differ; Law 25 is stricter in most respects.
- Starting a new information system project without a PIA (s.3.3), or transferring personal information outside Quebec without a PIA and written agreement (s.17).
- Treating 72 hours as a statutory deadline — s.3.5 requires notification "promptly" when the incident presents a risk of serious injury; document the s.3.7 risk assessment and notify as soon as that risk is identified.
- Automating a POST to a non-existent CAI API — submit through the CAI online form or published PDF and record the reference in the incident log.

## Gotchas

- The s.3.5 threshold is a "risk of serious injury" — assess and document it using the s.3.7 factors (sensitivity, anticipated consequences, likelihood of injurious use) and enter every incident in the s.3.8 register.
- Private-sector enterprises must conduct a PIA and enter a written agreement before communicating personal information outside Quebec (s.17); separate localization rules apply to public bodies. There is no general residency ban for private enterprises.
- The CAI publishes forms at https://formulaire.cai.gouv.qc.ca/ and guidance for private enterprises on confidentiality incidents; the Act describes no API, so record the reference manually with POST /incidents/notified.
- Portability (s.27, in force 22 September 2024) covers computerized personal information **collected from the applicant**, not created or inferred, in a structured, commonly used technological format unless this raises serious practical difficulties. It also applies to transmission to a person or body authorized by law to collect the information.
- Section 23 requires destruction of personal information once the purposes for which it was collected or used are achieved, or anonymisation for serious and legitimate purposes, subject to statutory preservation periods; anonymisation must meet the regulation (A-2.1, r. 0.1). Wire the `deletion_queue` table to a cron-triggered Worker as an internal workflow.

## Verification

1. GET `/api/privacy-settings` returns the private defaults (`profileVisibility: "private"`, profiling/location/marketing false).
2. POST a consent record with `language: "es"` — expect HTTP 400.
3. DELETE a consent record and confirm a `deletion_queue` row exists with `scheduled_for` 30 days out (internal workflow, not a statutory deadline).
4. POST an incident with `riskOfSeriousInjury: false` — confirm DB row shows `cai_notified = 0` and response `"caiNotificationRequired": false`; with `true`, the response includes the notice and the CAI form URL.
5. POST a decision and confirm the response includes the s.12.1 notice; GET `/decisions/:id/explanation?subjectId=...` returns the information used, reasons and principal factors; POST `/decisions/:id/observations` records observations.

## Related
- [PIPEDA Canada compliance](pipeda-canada-compliance.md)
- [GDPR consent management Cloudflare Workers](gdpr-consent-management-cloudflare-workers.md)
- [Automated decision-making and profiling transparency](automated-decision-making-profiling-transparency.md)
- [GDPR breach notification 72h](gdpr-breach-notification-72h.md)
- [Data retention and automated deletion Workers](data-retention-automated-deletion-workers.md)

## Sources
- Act respecting the protection of personal information in the private sector (CQLR c. P-39.1): https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1
- Law 25 (S.Q. 2021, c. 25): https://www.publicationsduquebec.gouv.qc.ca/fileadmin/Fichiers_client/lois_et_reglements/LoisAnnuelles/en/2021/2021C25A.PDF
- Commission d'accès à l'information (CAI): https://www.cai.gouv.qc.ca/
- CAI — Incidents de confidentialité et mesures de sécurité (entreprises privées): https://www.cai.gouv.qc.ca/protection-renseignements-personnels/information-entreprises-privees/incidents-confidentialite-mesures-securite-entreprises
- CAI — Formulaires et lettres types: https://www.cai.gouv.qc.ca/commission-acces-information/formulaires-lettres-types
- CAI — Formulaires: https://formulaire.cai.gouv.qc.ca/
- CAI — Incident declaration form (October 2024): https://www.cai.gouv.qc.ca/uploads/pdfs/CAI_FO_Incident_Conf.pdf
