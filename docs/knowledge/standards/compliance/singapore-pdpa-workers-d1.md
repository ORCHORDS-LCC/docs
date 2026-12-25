# Singapore PDPA General Compliance on Cloudflare Workers and D1

- **Date:** 2026-08-22
- **Author:** example.com
- **Status:** production

## Status correction

Earlier revisions of this card cited a "Third Schedule", a fixed 30-day opt-out window for deemed consent by notification, a statutory "sensitive personal data" consent class, a 30-calendar-day deadline for access and correction requests, and a PDPC adequacy whitelist with approved contractual clauses. Corrected on 2026-12-25 against the Personal Data Protection Act 2012 (PDPA) as at 16 October 2026, the Personal Data Protection Regulations 2021 (S 63/2021) as at 18 December 2026, and PDPC guidance:

- **Schedules:** the Third and Fourth Schedules were deleted by the Personal Data Protection (Amendment) Act 2020 (Act 40 of 2020), in force 1 February 2021. Legitimate interests are in the First Schedule Part 3, business improvement purposes in Part 5, with additional bases in the Second Schedule. "Third Schedule" references are withdrawn.
- **Deemed consent by notification (s.15A):** there is no fixed 30-day opt-out window. s.15A(2) requires the organisation to have assessed that collecting, using or disclosing the personal data is not likely to have an adverse effect on the individual, to have taken reasonable steps to bring to the individual's attention the intention, the purpose, a reasonable period within which and a reasonable manner by which the individual may notify the organisation of non-consent, and to comply with other prescribed requirements. s.15A(4)–(5) require the assessment to identify likely adverse effects and reasonable measures, and a record of the assessment. The hard-coded `optOutDeadline` of 30 days is withdrawn; the notice period is set and recorded per notice.
- **No statutory sensitive-data class:** the PDPA does not define "sensitive personal data" or require a separate statutory consent item merely because data is financial or health data. Higher-risk data is addressed through the appropriate basis, the Protection Obligation (s.24), PDPC guidance and the breach rules (significant harm under the DBN Regulations). The separate-consent claim is withdrawn.
- **Access and correction (ss.21–22, reg 5):** s.21 requires access "as soon as reasonably possible"; s.22 requires correction "as soon as practicable", correction of data sent to other organisations within the preceding year unless not needed, and annotation where correction is not made. Regulation 5 requires an organisation unable to comply within 30 days after a request to inform the applicant in writing within that time of the period within which it will respond. The blanket "respond within 30 calendar days" claim is withdrawn.
- **Transfer Limitation (s.26, regs 10–12):** there is no whitelist and no PDPC-approved standard contractual clauses. Section 26(1) requires transfers to be made in accordance with prescribed requirements for comparable protection; reg 10 sets out legally enforceable obligations (reg 11), specified APEC/Global CBPR and PRP certifications (reg 12), and alternative routes. The static `ADEQUATE_COUNTRIES` list and `PdpaTransferBasis` enum are withdrawn; see `compliance/singapore-pdpa-cross-border-data-transfer-workers.md`.
- **Legitimate interests (First Schedule Part 3):** Part 3(4) excludes a purpose that is a direct marketing message within the meaning of s.37(6) (see s.37(6) for the applicable purpose). The "direct marketing to non-customers" wording is withdrawn.
- **Retention (s.25):** an organisation must cease to retain its documents containing personal data, or remove the means by which the personal data can be associated with particular individuals, when it is reasonable to assume that the purpose for which the data was collected is no longer being served by retention, and retention is no longer necessary for legal or business purposes.
- **Penalties (s.48J):** for an organisation whose annual turnover in Singapore exceeds S$10m, a financial penalty of up to 10% of its annual turnover in Singapore; otherwise up to S$1m. For an individual, up to S$200,000 (or S$1m for an unincorporated association or other person). s.48J(2) excludes offences from the financial penalty regime.

## Symptom / Use-case

example project serves users in Singapore whose personal data is protected by the Personal Data Protection Act 2012 (PDPA), as amended by the Personal Data Protection (Amendment) Act 2020 (Act 40 of 2020). The platform must implement consent and other bases, purpose limitation, access and correction rights, retention limits, protection, and transfer controls. This article covers general PDPA compliance obligations; for breach notification timing specifically, see `compliance/singapore-pdpa-notifiable-breach-assessment-clock.md`, and for the transfer routes, see `compliance/singapore-pdpa-cross-border-data-transfer-workers.md`.

## Context

Singapore's PDPA is administered by the Personal Data Protection Commission (PDPC). The 2020 amendments took effect in stages (including 1 February 2021 and 1 October 2022) and introduced mandatory breach notification (Part 6A), deemed consent by notification (s.15A), business improvement and legitimate-interest bases (First Schedule Parts 3–5), and enhanced penalties. For example project, the primary obligations are the Consent Obligation (s.13), Purpose Limitation Obligation (s.18), Notification (s.20), Access and Correction (ss.21–22), Retention Limitation (s.25), Protection (s.24) and Transfer Limitation (s.26), plus the Privacy Policy (s.12) and data breach notification (Part 6A). Legitimate interests under First Schedule Part 3 and business improvement under Part 5 may be used for specified purposes without consent, subject to the conditions in those Parts and the Second Schedule.

## Consent Obligation and Deemed Consent

Section 15A of the PDPA allows processing under deemed consent by notification only where the s.15A(2) conditions are met: an assessment that processing is not likely to have an adverse effect on the individual, reasonable steps to bring the intention, purpose, reasonable period and manner of opting out to the individual's attention, and compliance with prescribed requirements. The assessment and the notice must be recorded; there is no fixed statutory number of days for the opt-out period.

```typescript
// worker/pdpa-consent.ts
// PDPA 2012 ss.13, 15, 15A; First Schedule Parts 3 and 5.
export type PdpaBasis =
  | "consent"               // s.13 / s.15
  | "deemed_notification"   // s.15A
  | "legitimate_interest"   // First Schedule Part 3
  | "business_improvement"; // First Schedule Part 5

export interface PdpaConsentRecord {
  subjectRef: string;
  purpose: string;
  basis: PdpaBasis;
  assessedAt: number | null;         // when the s.15A(2)(a) / First Schedule assessment was recorded
  notifiedAt: number | null;         // when the s.15A(2)(b) notice was brought to attention
  noticePeriodEndsAt: number | null; // end of the reasonable period stated in that notice
  consentedAt: number | null;
  withdrawnAt: number | null;
}

export async function upsertPdpaConsent(
  db: D1Database,
  record: PdpaConsentRecord,
): Promise<void> {
  await db
    .prepare(
      `INSERT INTO pdpa_consents
         (subject_ref, purpose, basis, assessed_at, notified_at,
          notice_period_ends_at, consented_at, withdrawn_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?)
       ON CONFLICT (subject_ref, purpose)
       DO UPDATE SET
         basis                = excluded.basis,
         assessed_at          = excluded.assessed_at,
         notified_at          = excluded.notified_at,
         notice_period_ends_at = excluded.notice_period_ends_at,
         consented_at         = excluded.consented_at,
         withdrawn_at         = excluded.withdrawn_at`,
    )
    .bind(
      record.subjectRef,
      record.purpose,
      record.basis,
      record.assessedAt,
      record.notifiedAt,
      record.noticePeriodEndsAt,
      record.consentedAt,
      record.withdrawnAt,
    )
    .run();
}

export async function isProcessingPermitted(
  db: D1Database,
  subjectRef: string,
  purpose: string,
): Promise<boolean> {
  const row = await db
    .prepare(
      `SELECT basis, assessed_at, notified_at, notice_period_ends_at,
              consented_at, withdrawn_at
         FROM pdpa_consents
        WHERE subject_ref = ? AND purpose = ?`,
    )
    .bind(subjectRef, purpose)
    .first<{
      basis: PdpaBasis;
      assessed_at: number | null;
      notified_at: number | null;
      notice_period_ends_at: number | null;
      consented_at: number | null;
      withdrawn_at: number | null;
    }>();

  if (!row || row.withdrawn_at !== null) return false;

  switch (row.basis) {
    case "consent":
      return row.consented_at !== null;
    case "legitimate_interest":
    case "business_improvement":
      return row.assessed_at !== null;
    case "deemed_notification":
      // Conservative gate: assessment recorded, notice given, and the reasonable
      // period stated in that notice has ended. s.15A sets no fixed 30-day period.
      return (
        row.assessed_at !== null &&
        row.notified_at !== null &&
        row.notice_period_ends_at !== null &&
        Date.now() >= row.notice_period_ends_at
      );
    default:
      return false;
  }
}
```

## Retention Limitation Obligation

Section 25 of the PDPA requires an organisation to cease to retain documents containing personal data, or remove the means by which the personal data can be associated with particular individuals, when it is reasonable to assume that the purpose for which the data was collected is no longer being served by retention and retention is no longer necessary for legal or business purposes. The Worker runs a scheduled D1 cleanup job using Cloudflare Cron Triggers; the periods must match the purposes stated in the privacy notice.

```typescript
// worker/pdpa-retention.ts – executed by a Cron Trigger
export async function purgeExpiredData(db: D1Database): Promise<number> {
  const nowMs = Date.now();

  // Delete posts beyond the 2-year retention period stated in the privacy notice
  const postResult = await db
    .prepare(
      `DELETE FROM posts
        WHERE created_at < ?
          AND subject_ref IN (
            SELECT subject_ref FROM pdpa_consents
             WHERE purpose = 'content_hosting'
               AND (withdrawn_at IS NOT NULL OR consented_at < ?)
          )`,
    )
    .bind(nowMs - 2 * 365 * 24 * 60 * 60 * 1000, nowMs - 2 * 365 * 24 * 60 * 60 * 1000)
    .run();

  // Remove the association when the subject is gone
  await db
    .prepare(
      `DELETE FROM pdpa_consents
        WHERE subject_ref NOT IN (SELECT subject_ref FROM user_profiles)`,
    )
    .run();

  return postResult.meta.changes;
}
```

## Access and Correction Rights

Sections 21 and 22 of the PDPA grant data subjects the right to access their personal data and to correct inaccuracies. Access must be provided as soon as reasonably possible and correction made as soon as practicable. Where an organisation cannot comply within 30 days after receiving a request, regulation 5 of the Personal Data Protection Regulations 2021 requires it to inform the applicant in writing within that time of the period within which it will respond. Corrections must be sent to other organisations to which the data was disclosed within the preceding year unless not needed, and if correction is not made the data must be annotated.

```typescript
// worker/pdpa-rights.ts
// PDPA 2012 ss.21-22; Personal Data Protection Regulations 2021 reg 5.
export interface PdpaRightsRequest {
  requestId: string;
  subjectRef: string;
  type: "access" | "correction";
  receivedAt: number;
  // reg 5: if the organisation cannot comply within 30 days after the request,
  // it must within that time tell the applicant in writing when it will respond.
  timeframeNoticeDueAt: number;
  timeframeNoticeSentAt: number | null;
  completedAt: number | null;
}

export async function handlePdpaAccessRequest(
  db: D1Database,
  subjectRef: string,
): Promise<Response> {
  const [profile, posts, consents] = await Promise.all([
    db
      .prepare("SELECT display_name, bio, created_at FROM user_profiles WHERE subject_ref = ?")
      .bind(subjectRef)
      .first(),
    db
      .prepare("SELECT post_id, content_hash, created_at FROM posts WHERE subject_ref = ? ORDER BY created_at DESC")
      .bind(subjectRef)
      .all(),
    db
      .prepare("SELECT purpose, basis, consented_at, withdrawn_at FROM pdpa_consents WHERE subject_ref = ?")
      .bind(subjectRef)
      .all(),
  ]);

  return Response.json({
    profile,
    posts: posts.results,
    processingBases: consents.results,
    generatedAt: new Date().toISOString(),
    // No fixed statutory response deadline: s.21 requires "as soon as reasonably possible";
    // if unable to comply within 30 days, send the reg 5 written timeframe notice.
    responseDeadlineDays: null,
  });
}

export async function handlePdpaCorrectionRequest(
  db: D1Database,
  subjectRef: string,
  field: string,
  newValue: string,
): Promise<Response> {
  const CORRECTABLE = new Set(["display_name", "bio"]);
  if (!CORRECTABLE.has(field)) {
    return new Response("Field cannot be corrected via self-service", { status: 422 });
  }

  await db
    .prepare(`UPDATE user_profiles SET ${field} = ?, updated_at = ? WHERE subject_ref = ?`)
    .bind(newValue, Date.now(), subjectRef)
    .run();

  // s.22: send the correction to recipients within the preceding year unless not needed;
  // annotate the record where correction is not made.
  return Response.json({ corrected: field, updatedAt: new Date().toISOString() });
}
```

## Transfer Limitation Obligation

Section 26 of the PDPA restricts transfers of personal data to countries or territories outside Singapore unless made in accordance with prescribed requirements for comparable protection. There is no statutory adequacy whitelist and no PDPC-approved standard contractual clauses; the Personal Data Protection Regulations 2021 set out the transfer routes, including legally enforceable obligations under a law, contract, binding corporate rules or other binding instrument (reg 11), specified APEC/Global CBPR and PRP certifications (reg 12), and the reg 10(2) alternatives (consent subject to reg 10(3), deemed consent, necessity, data in transit and publicly available data). See `compliance/singapore-pdpa-cross-border-data-transfer-workers.md` for the full route register and guard.

```typescript
// worker/pdpa-transfer.ts
// PDPA 2012 s.26; Personal Data Protection Regulations 2021 regs 10-12.
// No adequacy whitelist: look up the recorded route for the recipient and destination.
export async function requireRecordedTransferRoute(
  db: D1Database,
  recipient: string,
  destinationCountry: string,
): Promise<{ id: string; mechanism: string }> {
  const row = await db
    .prepare(
      `SELECT id, mechanism FROM transfer_decisions
        WHERE recipient = ? AND destination = ? AND status = 'active'`,
    )
    .bind(recipient, destinationCountry)
    .first<{ id: string; mechanism: string }>();

  if (!row) {
    throw new Error(
      `No recorded PDPA s.26 transfer route for ${recipient} -> ${destinationCountry}`,
    );
  }
  return row;
}
```

## Anti-patterns

- Relying on deemed consent by notification (s.15A) without the assessment that processing is not likely to have an adverse effect, the notice of intention, purpose, reasonable period and manner of opting out, and compliance with prescribed requirements; s.15A is not an automatic opt-out window and has no fixed 30-day period.
- Using a single retention period for all data categories; s.25 ties retention to the purpose served and to legal or business necessity, and the privacy notice must state the periods.
- Treating financial or health data as a statutory "sensitive personal data" class requiring a separate consent item; the PDPA defines no such class. Select an appropriate basis and apply enhanced protection and breach assessment for higher-risk data.
- Assuming every access or correction request must be answered within 30 calendar days. Section 21 requires access as soon as reasonably possible and s.22 correction as soon as practicable; reg 5 requires a written notice of the timeframe if compliance within 30 days is not possible.

## Gotchas

- First Schedule Part 3 (legitimate interests) is narrower than GDPR Article 6(1)(f): it requires an assessment that the purpose is not likely to have an adverse effect on the individual, reasonable steps to bring the assessment to the individual's attention, and the purpose must not be a direct marketing message within s.37(6) (First Schedule Part 3(4)). First Schedule Part 5 covers business improvement purposes, and the Second Schedule adds further bases.
- Section 15A deemed consent by notification requires the assessment and notice to be documented. The PDPC Advisory Guidelines on Key Concepts (revised 29 April 2026) and the Personal Data Protection Regulations 2021 (reg 13 excluded purposes) set out the detailed conditions.
- Singapore's PDPC issues advisory guidelines that are not legally binding but are treated as authoritative in enforcement decisions; review the relevant PDPC guidelines before finalising a compliance design.
- Under s.4(2), Parts 3 to 6A do not impose duties on a data intermediary except the Protection Obligation (s.24) and Retention Limitation Obligation (s.25) and the breach escalation duties in s.26C(3)(a) and s.26E; most other obligations sit with the organisation.
- Enforceable penalties under s.48J are up to 10% of annual turnover in Singapore for organisations with turnover above S$10m (and up to S$1m otherwise); s.48J(2) excludes offences from the financial penalty regime.

## Verification

```bash
# Confirm consent records include the basis, assessment and notice period
wrangler d1 execute example project-prod \
  --command "SELECT purpose, basis, assessed_at, notified_at, notice_period_ends_at FROM pdpa_consents WHERE basis='deemed_notification' LIMIT 10;"

# Test access rights endpoint
curl -si -H "Authorization: Bearer $TEST_TOKEN" \
  https://example project.example.com/pdpa/access | jq .profile

# Check retention purge metrics from last cron run
wrangler d1 execute example project-prod \
  --command "SELECT * FROM cron_audit_log WHERE task='pdpa_retention' ORDER BY run_at DESC LIMIT 3;"
```

## Related

- `compliance/singapore-pdpa-notifiable-breach-assessment-clock.md`
- `compliance/singapore-pdpa-cross-border-data-transfer-workers.md`
- `compliance/cross-border-data-transfer-mechanisms.md`
- `compliance/data-retention-automated-deletion-workers.md`

## Sources

- https://sso.agc.gov.sg/Act/PDPA2012
- https://sso.agc.gov.sg/SL/PDPA2012-S63-2021
- https://www.pdpc.gov.sg/organisations/resources/guidance-by-topic/guide-to-cross-border-data-transfers
- https://www.pdpc.gov.sg/assets/34058be5-ae13-4c40-89e6-1c945d19f65c
- https://www.pdpc.gov.sg/help-and-resources/2021/01/guide-on-managing-and-notifying-data-breaches-under-the-pdpa
