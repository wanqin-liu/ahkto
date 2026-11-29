# Competency Questions

This directory documents the competency questions for AHKTO and the San Barnaba knowledge graph.

| Set | Count | Human-readable | Machine-readable |
| --- | ---: | --- | --- |
| Ontology design (generic) | 13 | [Markdown](AHKTO_Design_CQs.md) | [CSV](AHKTO_Design_CQs.csv) |
| KG functional validation (case-specific) | 35 | [Markdown](SanBarnaba_KG_CQs.md) | [CSV](SanBarnaba_KG_CQs.csv) |
| Future development | 2 | [Markdown](Future_CQs.md) | [CSV](Future_CQs.csv) |

The 35 case-specific CQs are organised into six dimensions: AD (8), SC (6), ST (5), MR (7), TC (6), and CI (3). The future CQs are not included in this count.

## Source and reproducibility

- [Original CQ workbook](AHKTO_Competency_Questions.xlsx): preserved as supplied. The Markdown and CSV design tables incorporate the subsequently reported CQ7 domain correction, which is not yet reflected in the original workbook.
- [SPARQL queries and results](../AHKTO_SPARQL/README.md): companion directory, expected at the repository root.
- [Query execution summary](../AHKTO_SPARQL/validation_summary.csv): observed execution results, not independently established ground truth.

The generic CQs document schema-level requirements; the case-specific CQs document instance-level query tasks. Successful non-empty query execution alone does not establish semantic correctness or completeness.
