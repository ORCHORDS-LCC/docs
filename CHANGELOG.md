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

- Forty-three dead external source links in `docs/policies` re-pointed at current primary sources, each verified live; citation labels corrected where the source changed title, edition, or publisher.
- NIST SP 800-61 Rev. 3, SP 800-50 Rev. 1, and SP 800-161 Rev. 1 (including updates as of 11-01-2024) are now cited as the current editions. SP 800-161 Rev. 2 and SEC Staff Accounting Bulletin Topic 13 were cited but do not exist or no longer apply.
- Fourteen citations that could not be verified at all were removed rather than re-pointed at an invented equivalent: two domains in the source list do not resolve in DNS, one redirects to an unrelated retail site, and one vendor blog post no longer exists.
- Structural claims in the C-SCRM governance card that do not appear in the publication were removed: a four-domain model, a supplier-tier model, and six NIST CSF 2.0 supply-chain categories (CSF 2.0 defines one, GV.SC).
- Fourteen ISO citations in docs/policies pointed at catalogue entries for unrelated standards. Each now points at the entry for the standard it names; two titles and one edition year were corrected, and ISO 14021 moves to the 2026 edition.
- CRLF line endings removed from eleven Markdown files. Two controlled family indexes began `---\r\n`, so the documentation quality gate reported them as missing YAML front matter and failed.

Review dates in controlled documents are governed by the [Document Review SOP](docs/policies/sop/DOCUMENT_REVIEW_SOP.md) and are not changed by routine maintenance.
