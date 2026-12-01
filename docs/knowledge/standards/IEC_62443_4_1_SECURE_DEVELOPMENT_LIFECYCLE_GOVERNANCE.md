# IEC 62443-4-1 Secure Product Development Lifecycle Governance

## 1. Scope

This card governs the use of IEC 62443-4-1, "Security for industrial automation and control systems — Part 4-1: Secure product development lifecycle requirements", by organisations that develop, maintain, or buy IACS products and components. The part specifies process requirements for the secure development of products used in industrial automation and control systems and defines a secure development life cycle (SDL) covering security requirements definition, secure design, secure implementation including coding guidelines, verification and validation, defect management, patch management, and product end-of-life. It is the process counterpart of Part 3-3 (system requirements and security levels) and Part 4-2 (component technical requirements).

## 2. Normative references

- IEC 62443-1-1, Terminology, concepts and modules.
- IEC 62443-2-1, Security program requirements for asset owners (revised 2024).
- IEC 62443-3-2, Security risk assessment, system partitioning and security levels (2020).
- IEC 62443-3-3, System security requirements and security levels (2013, with the 2014 corrigendum).
- IEC 62443-4-1, Secure product development lifecycle requirements (2018).
- IEC 62443-4-2, Technical security requirements for IACS components (2019).
- ISA-62443-4-1:2018, the ANSI/ISA adoption of Part 4-1.

## 3. Terms and definitions

- **SDL**: Secure development life cycle. The repeatable process by which a product is designed, implemented, verified, maintained, and retired with security built in rather than added later.
- **Practice**: The named activity group in Part 4-1 that carries the requirements, identified by a two-letter code.
- **Maturity level (ML)**: The four-level model, derived from CMMI-DEV, that describes how completely an organisation's secure development practices are defined, practised, and improved. ML runs from 1 to 4 and is distinct from the security levels of Parts 3-3 and 4-2, which describe the adversary resistance of a system or a component.
- **Security capability level (SL-C)**: The level of technical capability a product or component demonstrates, defined in Parts 3-3 and 4-2.

## 4. The eight security practices

Part 4-1 organises its requirements into eight practices:

| Code | Practice | Subject |
|---|---|---|
| SM | Security management | Development process, roles, security expertise, environment and file integrity |
| SR | Specification of security requirements | Product security context, threat model, requirements and review |
| SD | Secure by design | Design principles, defence in depth, design review |
| SI | Secure implementation | Coding standards, implementation review, third-party components |
| SVV | Security verification and validation testing | Requirement, threat, vulnerability and penetration testing, tester independence |
| DM | Management of security-related issues | Receiving, assessing, fixing and disclosing issues |
| SUM | Security update management | Qualifying, documenting and delivering security patches |
| SG | Security guidelines | Guidance to users for hardening, operation, accounts and disposal |

## 5. Maturity levels

| Level | Name | Character |
|---|---|---|
| ML 1 | Initial | Ad hoc or incompletely documented development; repeatability across projects is unreliable |
| ML 2 | Managed | Written policies and procedures exist and people are trained, but processes are not yet practised on real products |
| ML 3 | Defined | Processes are practised with evidence and performance is repeatable across the organisation |
| ML 4 | Improving | Metrics drive effectiveness and continuous improvement |

An organisation may sit at a different maturity for different requirements, so a maturity claim is always stated per requirement, never as a single number for the supplier.

## 6. Governance workflow and controls

1. Define the product security context: the intended use, the environment, the actors, and the data handled.
2. Produce a threat model and derive explicit, testable product security requirements from it.
3. Review the requirements before implementation, and record the review.
4. Apply secure design principles with defence in depth, and record the design review.
5. Implement against documented secure coding standards, with implementation review and controls over third-party and open components.
6. Verify and validate: test the requirements, test that the threat model is mitigated, test for vulnerabilities, and penetration test where required. Testers shall be independent of the development of the item under test.
7. Manage security issues through a defined intake, assessment, fix, and disclosure process.
8. Qualify, document, and deliver security patches, and manage product end-of-life including the communication of support status.

## 7. Validation and evidence

- The SDL procedure set for the product, showing the practice, the requirement, and the maturity level claimed for each.
- The security requirements specification with its threat model and the recorded requirements review.
- The design review record and the implementation review record.
- Verification and validation evidence per requirement, with tester independence demonstrated.
- The issue management and patch qualification records, including the end-of-life communication.
- For suppliers seeking formal recognition, the security development lifecycle assurance route against Part 4-1, which is the prerequisite for component assurance against Part 4-2.

## 8. Failure correction

Recurring defects are a maturity claim stated as a single organisation-wide number, a maturity level claimed without practised evidence, requirements that were never reviewed before implementation, verification performed by the same people who wrote the code, and patch qualification that records no end-of-life position. Corrective actions are to restate maturity per requirement with evidence, schedule the missing reviews, separate test from development, and record the patch and end-of-life position for each released version.

## 9. Relationship to the rest of the series

Part 4-1 governs process, Part 4-2 governs component technical capability, and Part 3-3 governs system capability and the security levels. A supplier that claims a component security level must show the Part 4-1 maturity that supports it; an asset owner that claims a system security level must show the Part 3-3 requirements and the Part 4-2 capability of the components underneath. NIST SP 800-82 Rev. 3 remains complementary guidance for the general OT context and does not replace this series.

This card is reviewed every 180 days. The next scheduled review is 2027-05-30.
