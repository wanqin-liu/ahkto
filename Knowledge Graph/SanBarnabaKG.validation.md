# AHKTO population report

Inputs: `AHKTO_SanBarnaba_KG_Population(3).xlsx` and `AHKTO_v0.2.1.owl`.
Case namespace: `https://w3id.org/ahkto/data/sanbarnaba/`.

## Counts

| Item | Count |
|---|---:|
| Architectural/building/space entities | 62 |
| ComponentID identifier nodes | 62 |
| Relationship assertions (distinct) | 96 |
| New type individuals | 5 |
| Information resource nodes | 22 |
| Component–resource links | 29 |
| Directory-level resource references | 3 |
| Named individuals in ABox | 151 |
| Explicit RDF triples (no inference) | 727 |
| Entities without entity-to-entity links | 0 |
| Errors | 0 |
| Warnings (excluding missing local files) | 3 |
| Relative paths not found under checked root | 22 |
| Generated IRI identities | 151 |

## Entity classes

- Acroteria: 1
- Aedicules: 5
- Apse: 1
- Arch: 1
- ArchitecturalDecorativeFeature: 1
- ArchitecturalElement: 1
- ArchitecturalStratigraphicUnit: 4
- Architrave: 1
- Building: 1
- Choir: 1
- Column: 4
- ConstructionalLayer: 3
- Cornice: 1
- Dome: 1
- EngagedColumn: 4
- Entablature: 4
- Facade: 1
- Frieze: 1
- Nave: 1
- Pediment: 1
- Pilaster: 8
- Presbytery: 1
- Roof: 1
- RoofingTile: 6
- SculptureObject: 4
- Serliana: 1
- Vault: 3

## Relationship predicates (input rows)

- adjacentTo: 3
- bounds: 4
- hasArchitecturalSpace: 4
- hasArchitecturalStratigraphicUnit: 4
- hasClassicalOrder: 16
- hasConstructionTechnique: 4
- hasConstructionalLayer: 3
- hasDecorativeFeature: 1
- hasDiscreteBuildingUnit: 6
- hasDomeType: 1
- hasElement: 7
- hasPart: 40
- hasVaultType: 3

## Resource classes

- BIMModel: 1
- GeometricModel: 1
- Photograph: 7
- PointCloud: 10
- Text: 3

## Mapping decisions

- All three worksheets are combined into one ABox. The schema is not copied into the TTL.
- Entity IRIs are case namespace + percent-encoded ComponentID (spaces preserved as %20). Identifier nodes use `identifier/` and carry `crm:P190_has_symbolic_content` and `rdfs:label`.
- `dcterms:identifier` records the relative file locator as a literal, not a dereferenceable public URL. Resource IRIs retain the full relative path with forward slashes, under `resources/` (no duplicate prefix). Special characters are percent-encoded; external URLs are encoded under `resources/url/`. No hashes are used. Moving a file changes its generated IRI unless an external mapping is maintained.
- Each resource directory row retains its supplied class provisionally; this is not evidence that a directory is one photograph.
- Only explicit assertions are emitted; inverse/transitive/symmetric inference is left to the triplestore. No new ontology classes/properties are added.
- If ObjectType is absent or blank, the converter determines it using the declared predicate and known entity IDs, IRI syntax, and supported type-label predicates. Unresolved values are rejected.
- Plain type labels for vault/dome/construction technique are represented as local typed individuals, not new classes. Identical class/label pairs share an IRI. Type names use PascalCase without hashes. Distinct input records that generate the same IRI are rejected instead of silently merged. Existing entity and identifier IRIs are retained.
- Relationships row 66: minted VaultType individual https://w3id.org/ahkto/data/sanbarnaba/type/VaultType/BarrelVault for label "Barrel Vault".
- Relationships row 67: minted VaultType individual https://w3id.org/ahkto/data/sanbarnaba/type/VaultType/RectangularPavilionVault for label "Rectangular Pavilion Vault".
- Relationships row 68: minted VaultType individual https://w3id.org/ahkto/data/sanbarnaba/type/VaultType/QuadripartiteRibVault for label "Quadripartite Rib Vault".
- Relationships row 69: minted DomeType individual https://w3id.org/ahkto/data/sanbarnaba/type/DomeType/SemiDome for label "Semi-dome".
- Relationships row 85: minted ConstructionTechnique individual https://w3id.org/ahkto/data/sanbarnaba/type/ConstructionTechnique/MarbleCladding for label "Marble Cladding".

## Errors

None.

## Warnings

- Resources row 2: directory, not an individual file: resources/sanbarnaba/photos/. Kept the supplied class provisionally; enumerate files before claiming per-photo retrieval.
- Resources row 5: directory, not an individual file: resources/westfacade/photos/. Kept the supplied class provisionally; enumerate files before claiming per-photo retrieval.
- Resources row 10: directory, not an individual file: resources/westfacade/serliana/photos/. Kept the supplied class provisionally; enumerate files before claiming per-photo retrieval.

## File access

Checked relative paths under `/mnt/data`; 22 of 22 were not found. Resources are not embedded. Public URLs, file contents, and per-photo access are not validated.
- `resources/floor/constructionlayers.pdf`
- `resources/roof/roofingtile.pdf`
- `resources/sanbarnaba/documents/history.pdf`
- `resources/sanbarnaba/photos/`
- `resources/sanbarnaba/pointclouds/site.rcp`
- `resources/westfacade/WF.rcp`
- `resources/westfacade/photos/`
- `resources/westfacade/pilaster/WF-PI-03-ASU-01.jpg`
- `resources/westfacade/pilaster/WF-PI-04-ASU-01.jpg`
- `resources/westfacade/pilaster/WF-PI-05-ASU-01.jpg`
- `resources/westfacade/pilaster/WF-PI-06-ASU-01.jpg`
- `resources/westfacade/serliana/WF-SER.3dm`
- `resources/westfacade/serliana/WF-SER.rcp`
- `resources/westfacade/serliana/WF-SER.rvt`
- `resources/westfacade/serliana/arch/WF-SER-AR.rcp`
- `resources/westfacade/serliana/column/WF-SER-CO-01.rcp`
- `resources/westfacade/serliana/column/WF-SER-CO-02.rcp`
- `resources/westfacade/serliana/column/WF-SER-CO-03.rcp`
- `resources/westfacade/serliana/column/WF-SER-CO-04.rcp`
- `resources/westfacade/serliana/photos/`
- `resources/westfacade/serliana/pilaster/WF-SER-PI-01.rcp`
- `resources/westfacade/serliana/pilaster/WF-SER-PI-02.rcp`

## Validation scope

Checks local class and property declarations, referenced IDs, explicit domain/range compatibility (including named superclasses and union expressions), and RDF serialization round-trip. Includes the CRM E22→E24 and E25→E24 relationships from CRM 7.1.3; does not load all imported CRM axioms, perform OWL consistency reasoning, apply SHACL shapes, or validate architectural facts. The workbook includes interior spaces and vault/dome entities in addition to the west façade; all supplied records are retained.

RDF Turtle round-trip: PASS.

## Comparison with previous 727-triple release

- Compared against `updated_kg_v3/SanBarnabaKG.ttl` using RDF term substitution.
- 5 type IRIs and 22 resource IRIs changed; 124 other named individual IRIs remain identical (62 entities and 62 identifier nodes).
- Substituting these 27 old IRIs with the corresponding new IRIs yields exactly the new RDF triple set (727 triples); no assertions or literal values were lost, added, or otherwise changed.
- No generated IRI collisions.
- Replace the existing case named graph rather than appending the new data. Update any external references or saved queries that use the old 27 IRIs.

### IRI migration mapping

| Previous IRI suffix (relative to case namespace) | New IRI suffix |
|---|---|
| `resource/667845246299b4ec62ce30ae2440a3942dcb88d344b198971ce23a0b7f883967` | `resources/floor/constructionlayers.pdf` |
| `resource/a80a45ae3853dcfd358f4540d40f6f2e645117bbfa7e73960eed2f1848fb0b1f` | `resources/roof/roofingtile.pdf` |
| `resource/aa570dc9577bc550ab089ed7c7c4e1bf8b6dc6e08600e6917bb2591183ddaa8a` | `resources/sanbarnaba/documents/history.pdf` |
| `resource/2c28d700d2cc70856de263f9dd263394e2402129549614968f7eeb8eab6f7b70` | `resources/sanbarnaba/photos/` |
| `resource/bda119e712523843d371d7486ae7021c3420e763048ec0f010393c2e220a5758` | `resources/sanbarnaba/pointclouds/site.rcp` |
| `resource/5e38d64dc3f30c36fc9dc18d215baba728704eb4697ec7e6ee69add8745328b0` | `resources/westfacade/WF.rcp` |
| `resource/a4b053ca9700d5331f69adbb5a5b10179bc8f8ba2db6b872ff448a65d2c98a3c` | `resources/westfacade/photos/` |
| `resource/d0c3b27c31f632976d8ed4307c868dca50ecfea9305dbbd2df82b7ac98911734` | `resources/westfacade/pilaster/WF-PI-03-ASU-01.jpg` |
| `resource/25c6652e46774c60f975c4316ea102caee7ec3771060d29a0657ea59d10b8802` | `resources/westfacade/pilaster/WF-PI-04-ASU-01.jpg` |
| `resource/400b97b6465b425f0beef5faaed08b5a0c492088df1df419a3c94e0be033064b` | `resources/westfacade/pilaster/WF-PI-05-ASU-01.jpg` |
| `resource/92e617846c17f96623b3a39acfb77700a4496188359144b16dae8186ade98802` | `resources/westfacade/pilaster/WF-PI-06-ASU-01.jpg` |
| `resource/c84746bc246795c3e19cb4b65f7dbce9eee9d48143a0de5b9afa93d9cb7e257a` | `resources/westfacade/serliana/WF-SER.3dm` |
| `resource/e864bc4f20894fe57e197228461efb1a00da4a0a1d3fdbf5ffd76d74f27b5d07` | `resources/westfacade/serliana/WF-SER.rcp` |
| `resource/52ca349176712bf2fb85f875bff9466c95ec0013298c4906fbc843f29751439d` | `resources/westfacade/serliana/WF-SER.rvt` |
| `resource/1b5d075399c694910f37d3c1661144f086f20a85fba569b6a954ef17ecb55ac6` | `resources/westfacade/serliana/arch/WF-SER-AR.rcp` |
| `resource/e392459f909b06feaed753f8f51d48add12d6bb66cb935608d9831ae10816194` | `resources/westfacade/serliana/column/WF-SER-CO-01.rcp` |
| `resource/53a9610bbaf095de6f4edf6ff6ac65d7df33e7f7cc42e35a69843eeea2436e54` | `resources/westfacade/serliana/column/WF-SER-CO-02.rcp` |
| `resource/c06c99b5947804b659c19f0b51c9d54226e9bec7b07d859bf72d3d34cc318515` | `resources/westfacade/serliana/column/WF-SER-CO-03.rcp` |
| `resource/cbccfdef24107b2b588db0ee32bd9fe1abdc6a0afc51bef3f8a50c0f7fa45310` | `resources/westfacade/serliana/column/WF-SER-CO-04.rcp` |
| `resource/c6be000fc175897603375236272bb74aecf65be0ddece2f6e94ae2b46085141e` | `resources/westfacade/serliana/photos/` |
| `resource/8a0d47ad051d3e677ec36e0e173ec7594396921bc24d17086dcc02ace92c6f35` | `resources/westfacade/serliana/pilaster/WF-SER-PI-01.rcp` |
| `resource/2d95b8559f757c7cd15e142edcf157a4fb36b34616e84dc4154965e76ea1c866` | `resources/westfacade/serliana/pilaster/WF-SER-PI-02.rcp` |
| `type/ConstructionTechnique/marble-cladding-11dbe4edc6` | `type/ConstructionTechnique/MarbleCladding` |
| `type/DomeType/semi-dome-168984801e` | `type/DomeType/SemiDome` |
| `type/VaultType/barrel-vault-849aa745e0` | `type/VaultType/BarrelVault` |
| `type/VaultType/quadripartite-rib-vault-aa4727dffa` | `type/VaultType/QuadripartiteRibVault` |
| `type/VaultType/rectangular-pavilion-vault-4216f8b6ec` | `type/VaultType/RectangularPavilionVault` |
