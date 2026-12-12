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

### Fixed

- CRLF line endings removed from eleven Markdown files. Two controlled family indexes began `---\r\n`, so the documentation quality gate reported them as missing YAML front matter and failed.

Review dates in controlled documents are governed by the [Document Review SOP](docs/policies/sop/DOCUMENT_REVIEW_SOP.md) and are not changed by routine maintenance.
