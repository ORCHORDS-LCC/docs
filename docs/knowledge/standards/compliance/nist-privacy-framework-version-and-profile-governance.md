# NIST Privacy Framework version and profile governance

**Issue:** Privacy controls drift when teams mix identifiers and guidance from NIST Privacy Framework 1.0 with the 1.1 initial public draft, or treat a voluntary framework as a binding legal requirement.

**Date:** 2026-08-17
**Updated:** 2026-12-12
**Author:** ORCHORDS
**Status:** documented

## Decision

Pin every organizational privacy profile to an identified NIST Privacy Framework publication status. NIST published Privacy Framework 1.1 as a final version on 8 December 2026 (NIST Cybersecurity White Paper 40); Version 1.0 is now archived. Profiles pinned to 1.0 should be re-baselined to 1.1 through a documented gap review rather than silently re-labelled.

The framework is a voluntary enterprise-risk tool and does not itself establish legal compliance.

## Controls

- Maintain a Current Profile describing present outcomes and a Target Profile describing prioritized improvement.
- Record framework version, publication status, approval date, owner, and applicable products.
- Map privacy risks, data processing, affected individuals, controls, metrics, and evidence to stable internal identifiers before mapping external subcategories.
- Keep a versioned crosswalk between 1.0 and 1.1, and record which outcomes changed.
- Evaluate the 1.1 changes in a sandbox governance branch and approve migration only after a gap review against the final text.
- Link legal obligations separately with jurisdiction, applicability decision, and counsel-approved interpretation.

## Verification

1. Sample controls and trace internal requirement, framework mapping, implementation, and evidence.
2. Detect mixed-version identifiers in policy-as-code.
3. Review profile scope after new data uses, AI features, vendors, or jurisdictions.
4. Re-run the crosswalk: NIST published the final 1.1 on 8 December 2026.
5. Confirm reports say “aligned to” rather than claiming certification.

## Gotchas

Framework alignment is not proof that processing is lawful. Draft content can change. Cybersecurity risk and privacy risk overlap but are not interchangeable.

## Sources

- [NIST Privacy Framework](https://www.nist.gov/privacy-framework)
- [NIST Privacy Framework](https://www.nist.gov/privacy-framework)
- [NIST Privacy Framework 1.1 (final, December 2026)](https://www.nist.gov/privacy-framework/privacy-framework)
- [NIST Privacy Framework 1.1, NIST CSWP 40](https://doi.org/10.6028/NIST.CSWP.40)
- [NIST announcement: NIST finalizes update to Privacy Framework, releases Version 1.1](https://www.nist.gov/news-events/news/2026/12/nist-finalizes-update-privacy-framework-releases-version-11)
