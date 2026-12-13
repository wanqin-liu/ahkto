# Ontology Evaluation

The evaluation of AHKTO v1.0.0 comprises four complementary approaches: quantitative ontology metrics, logical consistency and coherence verification, ontology pitfall assessment, and schema-level competency question coverage.

## 1. Ontology Metrics

A quantitative analysis of AHKTO was conducted using NEOntometrics [1] to characterise its structural complexity, logical expressivity, and semantic richness. The metrics were calculated excluding imported ontologies to focus on AHKTO itself.

| Metric | Value |
|---|---:|
| Logical Axiom Count | 169 |
| Class Count | 71 |
| Object Property Count | 50 |
| Data Property Count | 0 |
| DL Expressivity | ALUI |
| Attribute Richness | 0.7042 |
| Inheritance Richness | 0.6197 |
| Relationship Richness | 0.5319 |
| Annotation Assertion Axiom Count | 310 |
| Class Hierarchy Depth | 3 |
| Class Hierarchy Breadth | 40 |
| Predefined Individual Count | 5 |

## 2. Logical Consistency and Coherence

The logical consistency and coherence of AHKTO were assessed using the HermiT reasoner (version 1.4.3.456) in Protégé, including its imported ontologies.

No logical inconsistencies or unsatisfiable named classes were identified, confirming the consistency and coherence of the ontology.

## 3. Ontology Pitfall Assessment

A qualitative evaluation of AHKTO was conducted using a locally deployed version of the OntOlogy Pitfall Scanner (OOPS!) [2].

No critical pitfalls were identified across the 33 automated checks. Several warnings originated exclusively from the imported CIDOC CRM ontology. The remaining findings concerned disjointness axioms and naming conventions. 
The complete OOPS! assessment report, machine-readable results, and associated evaluation files are available in the [Pitfall Assessment](./Pitfall_Assessment/) directory.

## 4. Schema-level Competency Question Coverage

The representational capabilities of AHKTO were evaluated at the schema level through systematic mapping of competency questions (CQs) to the corresponding ontology classes, properties, and axioms.

All 13 CQs were successfully mapped to the corresponding ontology patterns, achieving 100% CQ coverage at the schema level.

The complete list of competency questions and their corresponding ontology mappings are available in the [Competency Questions](../Competency_Questions/) directory.

## References

[1] Reiz, A., & Sandkuhl, K. (2024). NEOntometrics – A Public Endpoint for Calculating Ontology Metrics. Transactions on Graph Data and Knowledge, 2(2), 2:1–2:22.
https://doi.org/10.4230/TGDK.2.2.2

[2] Poveda-Villalón, M., Suárez-Figueroa, M. C., & Gómez-Pérez, A. (2012). Validating ontologies with OOPS! In EKAW 2012, LNCS (LNAI), vol. 7603, pp. 267–281. Springer, Heidelberg.
https://doi.org/10.1007/978-3-642-33876-2_24
