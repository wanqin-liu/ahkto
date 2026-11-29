# San Barnaba KG — Case-specific Competency Questions

35 CQs across six functional evaluation dimensions. These questions correspond to the existing SPARQL query suite; execution results are maintained separately.

## Architectural Decomposition (AD) — 8 CQs

| CQ | Competency question | Evaluated capability | Query |
| --- | --- | --- | --- |
| AD-CQ01 | Which architectural elements constitute San Barnaba? | Building-level decomposition | [AD-CQ01.rq](../AHKTO_SPARQL/AD/AD-CQ01.rq) |
| AD-CQ02 | Which architectural elements directly constitute the west façade? | Direct component retrieval | [AD-CQ02.rq](../AHKTO_SPARQL/AD/AD-CQ02.rq) |
| AD-CQ03 | Which architectural elements constitute the Serliana (WF-SER)? | Sub-component retrieval | [AD-CQ03.rq](../AHKTO_SPARQL/AD/AD-CQ03.rq) |
| AD-CQ04 | Which architectural elements constitute the entablature WF-ENT-01? | Fine-grained architectural decomposition | [AD-CQ04.rq](../AHKTO_SPARQL/AD/AD-CQ04.rq) |
| AD-CQ05 | What are all the architectural elements and sub-elements of the west façade? | Multi-granular hierarchical retrieval | [AD-CQ05.rq](../AHKTO_SPARQL/AD/AD-CQ05.rq) |
| AD-CQ06 | Which sculptural objects form part of the west façade? | Sculptural object retrieval | [AD-CQ06.rq](../AHKTO_SPARQL/AD/AD-CQ06.rq) |
| AD-CQ07 | Which architectural elements contain sculptural objects as their parts? | Inverse part–whole retrieval | [AD-CQ07.rq](../AHKTO_SPARQL/AD/AD-CQ07.rq) |
| AD-CQ08 | Which architectural decorative features are present on the pediment? | Decorative feature retrieval | [AD-CQ08.rq](../AHKTO_SPARQL/AD/AD-CQ08.rq) |

## Stratigraphic and Constructional Representation (SC) — 6 CQs

| CQ | Competency question | Evaluated capability | Query |
| --- | --- | --- | --- |
| SC-CQ01 | Which architectural stratigraphic units constitute the pilaster WF-PI-03? | Stratigraphic decomposition | [SC-CQ01.rq](../AHKTO_SPARQL/SC/SC-CQ01.rq) |
| SC-CQ02 | Which constructional layers constitute the floor of San Barnaba? | Constructional layer retrieval | [SC-CQ02.rq](../AHKTO_SPARQL/SC/SC-CQ02.rq) |
| SC-CQ03 | Which discrete building units constitute the roof of San Barnaba? | Discrete-unit retrieval | [SC-CQ03.rq](../AHKTO_SPARQL/SC/SC-CQ03.rq) |
| SC-CQ04 | Which construction technique is associated with the architectural stratigraphic unit WF-PI-03-ASU-01? | Construction technique retrieval | [SC-CQ04.rq](../AHKTO_SPARQL/SC/SC-CQ04.rq) |
| SC-CQ05 | Which architectural stratigraphic units are associated with the marble cladding technique? | Technique-based stratigraphic retrieval | [SC-CQ05.rq](../AHKTO_SPARQL/SC/SC-CQ05.rq) |
| SC-CQ06 | Which architectural elements contain architectural stratigraphic units associated with the marble cladding technique? | Combined stratigraphic and constructional retrieval | [SC-CQ06.rq](../AHKTO_SPARQL/SC/SC-CQ06.rq) |

## Spatial Topology (ST) — 5 CQs

| CQ | Competency question | Evaluated capability | Query |
| --- | --- | --- | --- |
| ST-CQ01 | Which architectural spaces are associated with San Barnaba? | Building–space association retrieval | [ST-CQ01.rq](../AHKTO_SPARQL/ST/ST-CQ01.rq) |
| ST-CQ02 | Which architectural spaces are adjacent to the presbytery? | Spatial adjacency retrieval | [ST-CQ02.rq](../AHKTO_SPARQL/ST/ST-CQ02.rq) |
| ST-CQ03 | Which architectural elements bound the nave? | Space-to-component retrieval | [ST-CQ03.rq](../AHKTO_SPARQL/ST/ST-CQ03.rq) |
| ST-CQ04 | Which architectural space is bounded by the vault RPV? | Component-to-space retrieval | [ST-CQ04.rq](../AHKTO_SPARQL/ST/ST-CQ04.rq) |
| ST-CQ05 | What types of vaults bound the architectural spaces of San Barnaba? | Combined topological and typological retrieval | [ST-CQ05.rq](../AHKTO_SPARQL/ST/ST-CQ05.rq) |

## Multimodal Resource Retrieval (MR) — 7 CQs

| CQ | Competency question | Evaluated capability | Query |
| --- | --- | --- | --- |
| MR-CQ01 | What photographs depict the west façade? | Single-modality retrieval | [MR-CQ01.rq](../AHKTO_SPARQL/MR/MR-CQ01.rq) |
| MR-CQ02 | What digital resources are associated with San Barnaba? | Multimodal resource retrieval | [MR-CQ02.rq](../AHKTO_SPARQL/MR/MR-CQ02.rq) |
| MR-CQ03 | Which architectural components have an associated HBIM model? | Resource-based component retrieval | [MR-CQ03.rq](../AHKTO_SPARQL/MR/MR-CQ03.rq) |
| MR-CQ04 | Which digital resources are associated with WF-SER and its sub-components? | Multi-granular topology-based retrieval | [MR-CQ04.rq](../AHKTO_SPARQL/MR/MR-CQ04.rq) |
| MR-CQ05 | Which photographs document the architectural stratigraphic units of the lower-order pilasters of the west façade? | Stratigraphic unit-based resource retrieval | [MR-CQ05.rq](../AHKTO_SPARQL/MR/MR-CQ05.rq) |
| MR-CQ06 | Which textual resources document the constructional layers of the floor? | Constructional layer-based resource retrieval | [MR-CQ06.rq](../AHKTO_SPARQL/MR/MR-CQ06.rq) |
| MR-CQ07 | Which digital resources are associated with the discrete building units of the roof? | Discrete unit-based resource retrieval | [MR-CQ07.rq](../AHKTO_SPARQL/MR/MR-CQ07.rq) |

## Typological Classification (TC) — 6 CQs

| CQ | Competency question | Evaluated capability | Query |
| --- | --- | --- | --- |
| TC-CQ01 | What classical order is assigned to the pilaster WF-PI-01? | Component-based typological retrieval | [TC-CQ01.rq](../AHKTO_SPARQL/TC/TC-CQ01.rq) |
| TC-CQ02 | Which architectural components are assigned to the Corinthian order? | Type-based component retrieval | [TC-CQ02.rq](../AHKTO_SPARQL/TC/TC-CQ02.rq) |
| TC-CQ03 | Which pilasters of the west façade are assigned to the Ionic order? | Composition- and type-based retrieval | [TC-CQ03.rq](../AHKTO_SPARQL/TC/TC-CQ03.rq) |
| TC-CQ04 | Which classical orders are represented in the west façade and its sub-components? | Multi-granular typological retrieval | [TC-CQ04.rq](../AHKTO_SPARQL/TC/TC-CQ04.rq) |
| TC-CQ05 | Which vaults are present in the knowledge graph, and what vault types are assigned to them? | Vault typology retrieval | [TC-CQ05.rq](../AHKTO_SPARQL/TC/TC-CQ05.rq) |
| TC-CQ06 | What dome type is assigned to the dome SD? | Dome typology retrieval | [TC-CQ06.rq](../AHKTO_SPARQL/TC/TC-CQ06.rq) |

## Component Identification (CI) — 3 CQs

| CQ | Competency question | Evaluated capability | Query |
| --- | --- | --- | --- |
| CI-CQ01 | What identifier is assigned to the Serliana? | Component identifier retrieval | [CI-CQ01.rq](../AHKTO_SPARQL/CI/CI-CQ01.rq) |
| CI-CQ02 | Which architectural component is identified by WF-SER-CO-01? | Identifier-based component retrieval | [CI-CQ02.rq](../AHKTO_SPARQL/CI/CI-CQ02.rq) |
| CI-CQ03 | What are the identifiers of the architectural elements constituting WF-SER? | Composition-based identifier retrieval | [CI-CQ03.rq](../AHKTO_SPARQL/CI/CI-CQ03.rq) |

