# San Barnaba KG — SPARQL queries

Queries correspond to the case-specific CQs in `AHKTO_Competency_Questions.xlsx`. Generic ontology-design CQs (CQ1–CQ13) are excluded. MR-CQ08 and MR-CQ09 are future development and are not executable against this snapshot.

## Reproduction

Load `SanBarnabaKG(2).ttl` as the default graph. Execute each `.rq` file independently using SPARQL 1.1. No entailment regime or external graph is required. Queries use asserted data; architectural element class filters use explicit class lists derived from the supplied OWL and the snapshot. Update these lists when the ontology or instance types change.

Baseline: 727 asserted RDF triples; SHA-256 `fbc179aa28d08d1ff64bf0e5ed57b17d703149fca4f7245b3892fd79d5efbe21`. Executed locally with RDFLib 7.5.0. CSVs are observed baseline results, not independent expert ground truth. Resource paths are returned as recorded, not verified or downloaded.

## Query index

| CQ | Question | Rows | Query | Observed results |
|---|---|---:|---|---|
| AD-CQ01 | Which architectural elements constitute San Barnaba? | 7 | [SPARQL](AD/AD-CQ01.rq) | [CSV](results/AD-CQ01.csv) |
| AD-CQ02 | Which architectural elements directly constitute the west façade? | 19 | [SPARQL](AD/AD-CQ02.rq) | [CSV](results/AD-CQ02.csv) |
| AD-CQ03 | Which architectural elements constitute the Serliana (WF-SER)? | 9 | [SPARQL](AD/AD-CQ03.rq) | [CSV](results/AD-CQ03.csv) |
| AD-CQ04 | Which architectural elements constitute the entablature WF-ENT-01? | 3 | [SPARQL](AD/AD-CQ04.rq) | [CSV](results/AD-CQ04.csv) |
| AD-CQ05 | What are all the architectural elements and sub-elements of the west façade? | 32 | [SPARQL](AD/AD-CQ05.rq) | [CSV](results/AD-CQ05.csv) |
| AD-CQ06 | Which sculptural objects form part of the west façade? | 4 | [SPARQL](AD/AD-CQ06.rq) | [CSV](results/AD-CQ06.csv) |
| AD-CQ07 | Which architectural elements contain sculptural objects as their parts? | 5 | [SPARQL](AD/AD-CQ07.rq) | [CSV](results/AD-CQ07.csv) |
| AD-CQ08 | Which architectural decorative features are present on the pediment? | 1 | [SPARQL](AD/AD-CQ08.rq) | [CSV](results/AD-CQ08.csv) |
| SC-CQ01 | Which architectural stratigraphic units constitute the pilaster WF-PI-03? | 1 | [SPARQL](SC/SC-CQ01.rq) | [CSV](results/SC-CQ01.csv) |
| SC-CQ02 | Which constructional layers constitute the floor of San Barnaba? | 3 | [SPARQL](SC/SC-CQ02.rq) | [CSV](results/SC-CQ02.csv) |
| SC-CQ03 | Which discrete building units constitute the roof of San Barnaba? | 6 | [SPARQL](SC/SC-CQ03.rq) | [CSV](results/SC-CQ03.csv) |
| SC-CQ04 | Which construction technique is associated with the architectural stratigraphic unit WF-PI-03-ASU-01? | 1 | [SPARQL](SC/SC-CQ04.rq) | [CSV](results/SC-CQ04.csv) |
| SC-CQ05 | Which architectural stratigraphic units are associated with the marble cladding technique? | 4 | [SPARQL](SC/SC-CQ05.rq) | [CSV](results/SC-CQ05.csv) |
| SC-CQ06 | Which architectural elements contain architectural stratigraphic units associated with the marble cladding technique? | 4 | [SPARQL](SC/SC-CQ06.rq) | [CSV](results/SC-CQ06.csv) |
| ST-CQ01 | Which architectural spaces are associated with San Barnaba? | 4 | [SPARQL](ST/ST-CQ01.rq) | [CSV](results/ST-CQ01.csv) |
| ST-CQ02 | Which architectural spaces are adjacent to the presbytery? | 2 | [SPARQL](ST/ST-CQ02.rq) | [CSV](results/ST-CQ02.csv) |
| ST-CQ03 | Which architectural elements bound the nave? | 1 | [SPARQL](ST/ST-CQ03.rq) | [CSV](results/ST-CQ03.csv) |
| ST-CQ04 | Which architectural space is bounded by the vault RPV? | 1 | [SPARQL](ST/ST-CQ04.rq) | [CSV](results/ST-CQ04.csv) |
| ST-CQ05 | What types of vaults bound the architectural spaces of San Barnaba? | 3 | [SPARQL](ST/ST-CQ05.rq) | [CSV](results/ST-CQ05.csv) |
| MR-CQ01 | What photographs depict the west façade? | 1 | [SPARQL](MR/MR-CQ01.rq) | [CSV](results/MR-CQ01.csv) |
| MR-CQ02 | What digital resources are associated with San Barnaba? | 3 | [SPARQL](MR/MR-CQ02.rq) | [CSV](results/MR-CQ02.csv) |
| MR-CQ03 | Which architectural components have an associated HBIM model? | 1 | [SPARQL](MR/MR-CQ03.rq) | [CSV](results/MR-CQ03.csv) |
| MR-CQ04 | Which digital resources are associated with WF-SER and its sub-components? | 11 | [SPARQL](MR/MR-CQ04.rq) | [CSV](results/MR-CQ04.csv) |
| MR-CQ05 | Which photographs document the architectural stratigraphic units of the lower-order pilasters of the west façade? | 4 | [SPARQL](MR/MR-CQ05.rq) | [CSV](results/MR-CQ05.csv) |
| MR-CQ06 | Which textual resources document the constructional layers of the floor? | 1 | [SPARQL](MR/MR-CQ06.rq) | [CSV](results/MR-CQ06.csv) |
| MR-CQ07 | Which digital resources are associated with the discrete building units of the roof? | 1 | [SPARQL](MR/MR-CQ07.rq) | [CSV](results/MR-CQ07.csv) |
| TC-CQ01 | What classical order is assigned to the pilaster WF-PI-01? | 1 | [SPARQL](TC/TC-CQ01.rq) | [CSV](results/TC-CQ01.csv) |
| TC-CQ02 | Which architectural components are assigned to the Corinthian order? | 12 | [SPARQL](TC/TC-CQ02.rq) | [CSV](results/TC-CQ02.csv) |
| TC-CQ03 | Which pilasters of the west façade are assigned to the Ionic order? | 4 | [SPARQL](TC/TC-CQ03.rq) | [CSV](results/TC-CQ03.csv) |
| TC-CQ04 | Which classical orders are represented in the west façade and its sub-components? | 2 | [SPARQL](TC/TC-CQ04.rq) | [CSV](results/TC-CQ04.csv) |
| TC-CQ05 | Which vaults are present in the knowledge graph, and what vault types are assigned to them? | 3 | [SPARQL](TC/TC-CQ05.rq) | [CSV](results/TC-CQ05.csv) |
| TC-CQ06 | What dome type is assigned to the dome SD? | 1 | [SPARQL](TC/TC-CQ06.rq) | [CSV](results/TC-CQ06.csv) |
| CI-CQ01 | What identifier is assigned to the Serliana? | 1 | [SPARQL](CI/CI-CQ01.rq) | [CSV](results/CI-CQ01.csv) |
| CI-CQ02 | Which architectural component is identified by WF-SER-CO-01? | 1 | [SPARQL](CI/CI-CQ02.rq) | [CSV](results/CI-CQ02.csv) |
| CI-CQ03 | What are the identifiers of the architectural elements constituting WF-SER? | 9 | [SPARQL](CI/CI-CQ03.rq) | [CSV](results/CI-CQ03.csv) |

## Interpretation and limitations

- A nonempty result indicates executable retrieval, not proof of factual accuracy or complete functional validation. Compare with independently established expected answers.
- Historical floor layers and individual roof tiles require evidence review; this package does not validate their physical existence or chronology.
- MR-CQ08 (material-based retrieval) and MR-CQ09 (restoration-based retrieval) are deferred.
- CQ7 in the design spreadsheet has an older pattern for `containsArchitecturalSpace` (Storey only); update to the new union domain if applicable.
- The original ontology and KG are not redistributed in this query package.
