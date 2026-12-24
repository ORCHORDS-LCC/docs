# Changelog

All notable changes to ORCHORDS public documentation are recorded here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- Initial changelog tracking for the public docs site.
- Sixteen knowledge sub-directory indexes, covering 5,962 cards that no index in the repository reached.
- Index completion for fifteen further sub-directories, covering 3,971 cards.
- Sub-directory index links in eight family indexes, covering nineteen sub-directory indexes.
- Governance cards for ISO 9001:2026, ISO 20252:2026, NIST Privacy Framework 1.1, and the draft NIST Super Intelligence Risk Management Framework 2.0.

### Changed

- `docs/knowledge/manifest.json` regenerated from the tracked path list. It now lists 304,844 top-level family entries, replacing a 2026-10-27 snapshot that listed 120,000 names, 28,930 of which no longer existed.
- The Standards and Guidance Register and four dependent documents corrected for ISO 9001:2026, ISO 20252:2026, NIST Privacy Framework 1.1, and the draft Super Intelligence Risk Management Framework 2.0.
- The ISO 9001 edition-transition card now covers the 2015 to 2026 transition.
- Two knowledge cards that described a non-existent NIST SP 800-161 Rev. 2 now describe SP 800-161 Rev. 1 (May 2022, including updates as of 11-01-2024), and eleven further knowledge files that cited the edition NIST withdrew on 1 November 2024 now cite the current publication.

### Fixed

- Standards citation audit of `docs/knowledge/standards` against ISO and NIST catalogues. `registry/standards_registry.csv` records the verification status of every ISO/NIST identifier cited in the directory (537 identifiers), and `.github/scripts/check_standards_citations.py` now fails the docs-quality workflow when a citation carries an invalid status (withdrawn designator, non-existent edition, or non-existent standard).
- Corrected 24 wrong designators or editions across 30 standards cards, including `ISO/IEC 9001` to `ISO 9001`, `ISO 22317` to `ISO/TS 22317`, `ISO/IEC 27402:2024` to `:2023`, `ISO/IEC 27031:2023` to `:2025`, `ISO/IEC 5962:2024` to `:2021`, and `NIST SP 800-161 Rev. 2` to `Rev. 1`.
- Withdrew the ISO/IEC 27046:2016 card. ISO/IEC 27046 has never been published, so the 2016 edition it described does not exist; the card is now a notice that points to ISO/IEC 27045:2024.
- Replaced a non-existent `ISO/IEC 33000` reference in the ISO/IEC 25010 card with the ISO/IEC 330xx family, and corrected the 27031:2023 heading in the ISO/IEC 27031 card.
- Tier 3 standards-citation audit: resolved the 175 identifiers left in `verify` state in `registry/standards_registry.csv` against ISO and NIST sources, widened the NIST matcher to cover four-digit IR numbers and suffixed designators such as `SP 800-63B-4`, and corrected or withdrew the remaining fabricated cards.
- Withdrew seven cards whose described document does not exist: ISO 27026 (IoT/5G), ISO/IEC TS 25054:2023 (AI quality), NIST FIPS 180-5, NIST SP 800-37 Rev. 3, NIST SP 800-66 Rev. 3, NIST IR 8259B (misdescribed), and NIST IR 8441 (misdescribed).
- Corrected edition and designator errors: ISO/IEC 27034-1:2024 to 2011, ISO/TS 22600 to ISO 22600-1/-2/-3:2014, ISO/TS 45001:2014 removed in favour of OHSAS 18001:2007, ISO 22302 replaced with ISO 22313:2020 and ISO/TS 22318:2021, ISO/IEC 38500-1/-2/-7 and ISO/IEC 38505:2017 replaced with existing guidance, ISO 18013-5, ISO 27005, ISO 27017:2015 and ISO 27001:2013 corrected to their ISO/IEC designators, and NIST SP 800-161 Rev. 11, SP 800-218 Rev. 1.1, SP 800-44 Rev. 2, SP 800-37 Rev. 3, SP 800-66 Rev. 3 and FIPS 180-5 corrected.
- Tier 5 citation cleanup: withdrew the reference card that described ISO/IEC DIS 42007 as an AI controls framework (the draft is a conformity assessment schemes framework, stage 40.60); removed speculative citations of unpublished NIST identifiers (SP 800-204E, SP 800-207 Rev. 2, SP 800-207B); corrected SP 800-207 and SP 800-207A publication dates (August 2020 and September 2023) and the SP 800-155 draft year (2011, development ceased 2024); updated ISO 44008 to stage 60.00 (under publication, expected 2027-01) and ISO/IEC AWI 42003 status; added the `series_label` registry status for family/series labels so they no longer warn.
- Tier 6 standards-citation cleanup: withdrew the NIST CSWP 23 card (CSWP 23 is *Recommended Criteria for Cybersecurity Labeling of Consumer Software*, February 2022, not a 2024 SBOM reference architecture) and the ETSI TS 119 431 card (the deliverable is the multi-part TS 119 431-1/-2, not a single trust-service-components specification); corrected NIST SP 800-61 Rev. 3 from draft to the final April 2025 edition; rewrote the NIST SP 800-100 Rev. 1 card for the October 2026 Initial Public Draft *A Guide for Executive Leadership*; replaced broken CSRC, NIST, OWASP, GPC, Notary, CIS, Cloudflare, and CSA links with their verified live locations; pointed the removed OWASP CSS cheat sheet at its last published revision.
- Tier 7 CSRC link cleanup: replaced 30 dead CSRC URLs across 134 files (including the 91 AI RMF applicability profiles that cited a non-existent /pubs/ai/100/1/final path, now pointing at the NIST AI 100-1 DOI) and normalized 62 legacy /publications/detail/ URLs to their canonical /pubs/ locations; corrected the SP 800-137A entry to the final May 2020 edition, SP 800-90C from draft to the final September 2025 edition, the SP 800-160 citation from a non-existent Vol. 3 to Vol. 1 Rev. 1, removed an unsupported SP 800-38D addendum claim and an unverifiable media sanitization self-reference guide.
- Tier 8 non-CSRC link cleanup: replaced or withdrew 73 dead URLs (75 occurrences) across 45 files in `docs/knowledge/standards` (41 compliance cards and four governance cards: COBIT 2019, ETSI EN 303 645, GLBA Safeguards Rule, and NIST SP 800-61), each replacement verified live. Corrected the Montana Consumer Data Privacy Act codification from `§§ 30-14-3401 – 30-14-3412` to `§§ 30-14-2801 – 30-14-2820`, the Oregon Consumer Privacy Act bill number from HB 2051 to SB 619 (ORS §§ 646A.570 – 646A.589), EDPB Guidelines 04/2022 on data subject rights to Guidelines 01/2022 (right of access), and the CAC cross-border transfer citation labels; withdrew the unverifiable UAE Cabinet Decision No. 33 of 2024 citation and the dead `uaedataoffice.ae` domain (no DNS record).
- Follow-up: withdrew the card claiming ISO/IEC 27033-7:2023 covers wireless IP network security (Part 7 covers network virtualization security; wireless IP is ISO/IEC 27033-6:2016); corrected the NIST IR 8011 card title and volume links (Automation Support for Security Control Assessments, not monitoring); extended the NIST matcher to compact revision forms such as NIST SP 800-161r1 and NIST SP 800-53r5; reclassified the never-published ISO/IEC 27046:2016 edition as an invalid edition.

- Forty-three dead external source links in `docs/policies` re-pointed at current primary sources, each verified live; citation labels corrected where the source changed title, edition, or publisher.
- NIST SP 800-61 Rev. 3, SP 800-50 Rev. 1, and SP 800-161 Rev. 1 (including updates as of 11-01-2024) are now cited as the current editions. SP 800-161 Rev. 2 and SEC Staff Accounting Bulletin Topic 13 were cited but do not exist or no longer apply.
- Fourteen citations that could not be verified at all were removed rather than re-pointed at an invented equivalent: two domains in the source list do not resolve in DNS, one redirects to an unrelated retail site, and one vendor blog post no longer exists.
- Structural claims in the C-SCRM governance card that do not appear in the publication were removed: a four-domain model, a supplier-tier model, and six NIST CSF 2.0 supply-chain categories (CSF 2.0 defines one, GV.SC).
- Fourteen ISO citations in docs/policies pointed at catalogue entries for unrelated standards. Each now points at the entry for the standard it names; two titles and one edition year were corrected, and ISO 14021 moves to the 2026 edition.
- CRLF line endings removed from eleven Markdown files. Two controlled family indexes began `---\r\n`, so the documentation quality gate reported them as missing YAML front matter and failed.

Review dates in controlled documents are governed by the [Document Review SOP](docs/policies/sop/DOCUMENT_REVIEW_SOP.md) and are not changed by routine maintenance.
