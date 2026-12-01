# IEC PAS 62443-2-2 IACS Security Protection Scheme Governance

## 1. Scope

This card governs the use of IEC PAS 62443-2-2, "Security for industrial automation and control systems — Part 2-2: IACS security protection scheme", when an organisation designs, validates, operates and maintains the set of technical, physical and process security measures that protect an industrial automation and control system (IACS) in operation. The part provides guidance on the development, validation, operation and maintenance of that set of measures, which the document calls the Security Protection Scheme (SPS). Its stated goal is to give the asset owner that is running an IACS security program the mechanisms and procedures that ensure the design, implementation and operation of an SPS manage the risks arising from cyberthreats to each IACS in the operating facility.

A note on identification, because the part number is often misquoted: Part 2-2 is the security protection scheme part. The security program requirements for asset owners are Part 2-1, and the technical security requirements for components are Part 4-2. Anyone citing "62443-2-2" for either of those is citing the wrong document.

## 2. Normative references

The normative references of the part are IEC TS 62443-1-1:2009 (terminology, concepts and models), IEC 62443-2-1 (security program requirements for IACS asset owners), IEC 62443-2-4:2023 (security program requirements for IACS service providers), IEC 62443-3-2:2020 (security risk assessment for system design) and IEC 62443-3-3:2013 (system security requirements and security levels).

- Part 2-2 publication page: https://webstore.iec.ch/en/publication/63886
- Part 2-2 preview PDF (publisher preview, distributed by a national member body): https://www.vde-verlag.de/iec-normen/preview-pdf/info_iecpas62443-2-2%7Bed1.0%7Den.pdf
- IEC 62443-2-1:2024 publication page: https://webstore.iec.ch/en/publication/62883
- IEC 62443-2-4:2023 publication page: https://webstore.iec.ch/en/publication/67631
- IEC 62443-3-2:2020 publication page: https://webstore.iec.ch/en/publication/30727
- IEC 62443-3-3:2013 publication page: https://webstore.iec.ch/en/publication/7033

## 3. Terms and definitions

- **Security program (SP)**: The portfolio of security services, including integration services and maintenance services, and their associated policies, procedures and products that are applicable to the IACS. For asset owners it refers to the policies and procedures defined to address cyber security concerns of the IACS.
- **Security protection scheme (SPS)**: A set of technical, physical and process security measures designed to address the cyber security concerns of an IACS during operation.
- **Security protection rating (SPR)**: The rating the scheme receives, used to express how well the security measures fulfil a requirement. The abbreviation is defined in the document's own terms clause.
- **CRS**: Cyber security requirements specification, generated as one of the first activities of the scheme.
- **SPE and sub-SPE**: The elements that security requirements are traced to in clause 6.5. The abbreviation is expanded in the document's terms clause, which is not part of the public preview, so this card does not assert an expansion.
- **SL types**: The system security levels of Part 3-3, used in the scheme alongside the SPR values.

## 4. Source status

The part is published as a Publicly Available Specification, edition 1.0, dated 11 March 2025, prepared by IEC technical committee 65 with the ISA99 liaison, with a stability date of 2026 and 44 pages (publication page read 1 December 2026). Two properties differ from the International Standards of the series and shall be recorded in any governance document that cites it. First, a PAS is a pre-normative form of publication: it is issued faster and it is automatically withdrawn after four years under the ISO/IEC Directives unless it is revised, a note the document itself carries. Second, its content is guidance rather than a set of requirements, so a claim of conformance to it is not the same kind of claim as conformance to Part 3-3 or Part 4-2.

## 5. Structure of the document

The public table of contents of the part shows eight clauses and two informative annexes:

1. Scope.
2. Normative references.
3. Terms, definitions, abbreviated terms and acronyms.
4. Relationship between this document and other documents.
5. Security program and security protection scheme, with the relationship between the two and the process steps for generating a scheme.
6. Security protection ratings, including the overview, the use of the maturity model defined in IEC 62443-2-1 for determining SPR values, the use of alternative SPR matrices for internal purposes, the grouping of security requirements, the tracing to SPEs and sub-SPEs, views, and the SPR and SL types.
7. Principal roles, with an overview and a subclause for each role.
8. Duties and activities in the IACS life cycle related to the security protection scheme, covering the generation of the CRS, the design and implementation of the security measures, the generation and documentation of the process security measures, the validation of the scheme with its technical and process parts and the prediction of the SPR values, and the periodic revalidation of the scheme during operation.

Annex A gives an example methodology for SPR verification, in a detailed requirements-based form, a detailed risk-based form and a simplified questions-based form. Annex B covers maturity level assessment, its overall work process, the assessment procedure, the security program maturity level assessment attributes and the documentation of the assessment.

## 6. Principal roles

Clause 7 separates the roles that carry the scheme: the asset owner, the integration service provider, the maintenance service provider, the product supplier, and other roles that the document groups separately. The document's introduction states that the purpose is to provide input to asset owners, integration service providers, maintenance service providers and product suppliers, so that a combination of technical, physical and organisational capabilities protects the IACS against cyberthreat. Governance shall record which role carried which activity for each measure.

## 7. Security protection ratings

The rating mechanism is what makes the scheme auditable. Clause 6 provides a maturity model based method for determining the SPR value of a scheme, using the maturity model defined in IEC 62443-2-1, and it also permits alternative SPR matrices for internal purposes where the organisation has its own scale. Clause 6 groups the security requirements so that they can be rated, and traces them to SPEs and sub-SPEs so that a rating is attached to a defined element rather than to a document as a whole. Clause 6.7 distinguishes the SL types for products from the SPR types used across the IACS life cycle. The stated purpose of the rating is to express how completely the security measures fulfil a system security requirement, so an SPR value is always reported against the requirement it fulfils.

## 8. Governance workflow and controls

1. Establish the security program that the scheme sits under, and record its scope.
2. Generate the cyber security requirements specification for the IACS in scope, using the risk assessment of Part 3-2 as input.
3. Design and implement the technical security measures, and record the role that carried each measure.
4. Generate and document the process security measures that accompany the technical ones.
5. Validate the scheme, separately for the technical measures and for the process measures, and predict the resulting SPR values, including the SPR-I figure of clause 8.5.4.
6. Publish the views of the scheme that the different roles need.
7. Revalidate the scheme periodically while the system is in operation, and record each revalidation.

An SPR value is recorded with the requirement it fulfils, the method used, the date and the assessor. Where an alternative matrix was used instead of the maturity model of Part 2-1, the choice and its rationale are recorded, because the two are not interchangeable.

## 9. Validation and evidence

- The cyber security requirements specification, with the risk assessment that fed it.
- The record of the technical security measures and of the process security measures, each with the owning role.
- The validation records for the technical measures and for the process measures.
- The predicted SPR values with the SPR-I, and the method used to obtain them.
- The mapping of the security requirements to the elements they are traced to, and the grouping used for rating.
- The maturity level assessment documentation of Annex B, where the maturity model of Part 2-1 was the basis.
- The periodic revalidation records from operation, with the changes made since the previous validation.

## 10. Failure correction

Recurring defects are an SPR value quoted without the requirement it belongs to, a rating produced from an alternative matrix without recording that choice, technical measures validated while the process measures were left unvalidated, a scheme that was never revalidated after the system changed, and roles that were not separated, so that no one owned the technical measures and no one owned the process measures. Corrective actions are to restate every rating against its requirement, record the rating method, validate the technical and the process parts together, and schedule revalidation against the life cycle changes of the system.

This card is reviewed every 180 days. The next scheduled review is 2027-05-30.
