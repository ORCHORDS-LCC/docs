# CISA 2026 Minimum Elements for a Software Bill of Materials Governance

## 1. Scope

This card governs the use of the 2026 Minimum Elements for a Software Bill of Materials (SBOM), the joint guidance published by the Cybersecurity and Infrastructure Security Agency (CISA) with the National Security Agency, the Federal Bureau of Investigation, and international partners. It applies to organisations that produce software, procure software, or operate software. The document updates and replaces the Minimum Elements published by the National Telecommunications and Information Administration (NTIA) in 2021, and it preserves the core principles of that earlier version while reflecting current tooling maturity and stakeholder feedback from the 2025 public comment period.

## 2. Normative references

- 2026 Minimum Elements for a Software Bill of Materials (SBOM), published 29 July 2026.
- NTIA, The Minimum Elements for a Software Bill of Materials, 12 July 2021, which this document replaces.
- Framing Software Component Transparency: Establishing a Common Software Bill of Materials (SBOM), third edition, 3 September 2024.
- A Shared Vision of Software Bill of Materials (SBOM) for Cybersecurity, 3 September 2025.
- Executive Order 14028, Improving the Nation's Cybersecurity, which directed the original minimum elements.

## 3. Terms and definitions

- **SBOM**: A formal record containing the details and supply chain relationships of the components used in building software, described as a nested inventory of ingredients.
- **Minimum elements**: The baseline data fields and the practices and processes an SBOM should carry.
- **Generation context**: The relative software life-cycle phase, and the data available at the time, when the SBOM author produced the SBOM.
- **Coverage**: The set of components the SBOM describes, including transitive dependencies.
- **Known unknowns**: Dependencies the SBOM author knows exist but cannot enumerate, which must be stated explicitly rather than left implicit.
- **Automation support**: The elements that let a machine consume and process SBOM data at scale.

## 4. Categories of minimum elements

The minimum elements are grouped into three categories:

1. **Data fields** — the baseline information about the target component and every subcomponent it enumerates.
2. **Automation support** — the elements that make SBOM data machine-processable.
3. **Practices and processes** — the organisational behaviour that produces and consumes SBOM data.

## 5. Data fields

- **SBOM Author**: the entity that creates the SBOM data for the component.
- **Software Producer**: the entity that creates, defines, and identifies the components.
- **Component Name**: the name assigned by the software producer to a component.
- **Component Version**: the identifier the producer uses to specify a change in software from a previously identified version.
- **Software Identifiers**: identifiers used to identify a component or serve as a look-up key in relevant databases.
- **Component Hash**: the cryptographic value generated from hashing the component.
- **License**: the licence or licences under which the component is made available.
- **Dependency Relationship**: the relationship between two components, such as one including the other, or one being largely derived from the other.
- **Tool Name**: the name of the tool the SBOM author used to generate the SBOM.
- **Timestamp**: the date and time of the most recent update to the SBOM data.
- **Generation Context**: the life-cycle phase and available data when the SBOM was produced.

## 6. Automation support and coverage

Automation support elements include the SBOM author signature, the SBOM data format name and version, the SBOM generation context, the SBOM tool name and version, the SBOM version, the component hash value and algorithm, and the component licence. Automation remains the critical mechanism for driving transparency at scale, and this is the element the 2026 update retains from the 2021 baseline.

Each software version or update shall have an associated SBOM. Coverage shall include every component that makes up the target software, including transitive dependencies, with no minimum depth. Where multiple instances of a component differ in metadata, each instance shall be listed separately with its dependency relationship. If an SBOM cannot list all dependencies, the SBOM author shall explicitly identify the known unknowns.

## 7. Governance workflow and controls

1. Request SBOMs from suppliers that satisfy the minimum elements, and record the request.
2. Use available tooling to generate, ingest, and analyse SBOM data, and keep the tool name and version with the artefact.
3. Generate SBOMs for the organisation's own software that satisfy the minimum elements.
4. Tie the SBOM to a released version and to the artefact hash, so the inventory can be matched to what actually runs.
5. Correlate the component identifiers and hashes against vulnerability advisories to drive risk decisions.
6. Track known unknowns explicitly and treat an unresolved known unknown as a supply-chain risk item.
7. Review the licence data as a compliance input, not only as an inventory field.

## 8. Validation and evidence

- The SBOM artefact with its format name and version, and the tool name and version that produced it.
- A component inventory showing the coverage claim, including the transitive dependency set.
- The mapping from each advisory or vulnerability identifier to the components present, produced from the identifiers and hashes.
- A record of the known unknowns and their disposition.
- The licence register derived from the licence data field.

## 9. Failure correction

Common defects are SBOMs that list only direct dependencies, hashes that are missing or stale, licences treated as an optional field, tool identity omitted so the artefact cannot be regenerated, and an undocumented gap presented as complete coverage. Corrective actions are to enforce a transitive coverage claim, regenerate hashes at release time, require the licence field, record tool identity with every artefact, and require known unknowns to be named in the artefact itself.

## 10. Source status

The 2025 minimum elements were published as a public comment draft in August 2025 and were open for comment until 3 October 2025. The 2026 document is the final joint guidance that replaced the NTIA 2021 minimum elements, and it reflects the feedback from that comment period. Separate joint guidance, A Shared Vision of Software Bill of Materials for Cybersecurity, was published on 3 September 2025 with 19 international cybersecurity organisations and sets out a shared global vision for SBOM use.

This card is reviewed every 180 days. The next scheduled review is 2027-05-30.
