# AHKTO v1.0.0 — OOPS! Assessment

AHKTO v1.0.0 was evaluated using a locally deployed version of the OntOlogy Pitfall Scanner (OOPS!). All 33 automated checks completed, with no execution errors and no CRITICAL findings. The scanner reported seven finding categories: two IMPORTANT and five MINOR. The input ontology was not modified.

## Scope and interpretation

The scan retained the CIDOC CRM import and mappings and used the scanner’s default model loading. P07, P08-A, P11, P13-S and P13-Y identify only imported CIDOC CRM entities. P10 is an ontology-level finding with no individual affected entities listed. P22 lists AHKTO’s BIMModel and the imported CRM class E25_Human-Made_Feature. No licensing-related finding (P41) was reported.

OOPS! provides heuristic quality checks. Findings are not automatically confirmed modelling errors, and the absence of CRITICAL findings is not a proof of logical consistency or completeness. Reported counts may represent groups or pairs rather than distinct entities; consult the original Turtle output for the full structure.

## Execution provenance

- Scan started: 2026-12-13T12:25:05.770741+01:00
- Scan completed: 2026-12-13T12:25:48.661131+01:00
- Upstream repository: https://github.com/oeg-upm/OOPS
- Source commit: `11572ea6b31cba29dd3f8a443e24311652f059de`
- Input SHA-256: `69c8813bec55c93b1f9e4f96fae0472809d4c0eaf1e339ba122dc2a76e4a544b`

This run reused the local P06 fix from 25 November 2026: index-based traversal of the growing ancestor list and corrected skipping of owl:Thing. The patch is included. This is a locally patched run, not an unmodified upstream execution.

## Findings overview

| Code | Severity | Scanner count | AHKTO entities | External entities |
| --- | --- | ---: | ---: | ---: |
| P07 | MINOR | 1 | 0 | 1 |
| P08-A | MINOR | 7 | 0 | 7 |
| P10 | IMPORTANT | 1 | 0 | 0 |
| P11 | IMPORTANT | 19 | 0 | 19 |
| P13-S | MINOR | 56 | 0 | 56 |
| P13-Y | MINOR | 2 | 0 | 4 |
| P22 | MINOR | 1 | 1 | 1 |

## Detailed scanner findings

### P07 - Merging different concepts in the same class

**Severity:** MINOR

A class whose name refers to two or more different concepts is created.

<details><summary>AHKTO entities (0)</summary>

None listed.

</details>

<details><summary>External entities (1)</summary>

- `http://www.cidoc-crm.org/cidoc-crm/E29_Design_or_Procedure`

</details>

### P08-A - Missing annotations - Label & Comment

**Severity:** MINOR

This pitfall consists in creating an ontology element and failing to provide human readable annotations attached to it. Consequently, ontology elements lack annotation properties that label them (e.g. rdfs:label, lemon:LexicalEntry, skos:prefLabel or skos:altLabel) or that define them (e.g. rdfs:comment or dc:description). This pitfall is related to the guidelines provided in [5].

<details><summary>AHKTO entities (0)</summary>

None listed.

</details>

<details><summary>External entities (7)</summary>

- `http://www.cidoc-crm.org/cidoc-crm/E33_E41_Linguistic_Appellation`
- `http://www.cidoc-crm.org/cidoc-crm/P81a_end_of_the_begin`
- `http://www.cidoc-crm.org/cidoc-crm/P81b_begin_of_the_end`
- `http://www.cidoc-crm.org/cidoc-crm/P82a_begin_of_the_begin`
- `http://www.cidoc-crm.org/cidoc-crm/P82b_end_of_the_end`
- `http://www.cidoc-crm.org/cidoc-crm/P90a_has_lower_value_limit`
- `http://www.cidoc-crm.org/cidoc-crm/P90b_has_upper_value_limit`

</details>

### P10 - Missing disjoint-ness

**Severity:** IMPORTANT

The ontology lacks disjoint axioms between classes or between properties that should be defined as disjoint. This pitfall is related to the guidelines provided in [6], [2] and [7].

<details><summary>AHKTO entities (0)</summary>

None listed.

</details>

<details><summary>External entities (0)</summary>

None listed.

</details>

### P11 - Missing domain or range in properties

**Severity:** IMPORTANT

Object and/or datatype properties missing domain or range (or both of them) are included in the ontology.

<details><summary>AHKTO entities (0)</summary>

None listed.

</details>

<details><summary>External entities (19)</summary>

- `http://www.cidoc-crm.org/cidoc-crm/P168_place_is_defined_by`
- `http://www.cidoc-crm.org/cidoc-crm/P169i_spacetime_volume_is_defined_by`
- `http://www.cidoc-crm.org/cidoc-crm/P170i_time_is_defined_by`
- `http://www.cidoc-crm.org/cidoc-crm/P171_at_some_place_within`
- `http://www.cidoc-crm.org/cidoc-crm/P172_contains`
- `http://www.cidoc-crm.org/cidoc-crm/P190_has_symbolic_content`
- `http://www.cidoc-crm.org/cidoc-crm/P3_has_note`
- `http://www.cidoc-crm.org/cidoc-crm/P57_has_number_of_parts`
- `http://www.cidoc-crm.org/cidoc-crm/P79_beginning_is_qualified_by`
- `http://www.cidoc-crm.org/cidoc-crm/P80_end_is_qualified_by`
- `http://www.cidoc-crm.org/cidoc-crm/P81_ongoing_throughout`
- `http://www.cidoc-crm.org/cidoc-crm/P81a_end_of_the_begin`
- `http://www.cidoc-crm.org/cidoc-crm/P81b_begin_of_the_end`
- `http://www.cidoc-crm.org/cidoc-crm/P82_at_some_time_within`
- `http://www.cidoc-crm.org/cidoc-crm/P82a_begin_of_the_begin`
- `http://www.cidoc-crm.org/cidoc-crm/P82b_end_of_the_end`
- `http://www.cidoc-crm.org/cidoc-crm/P90_has_value`
- `http://www.cidoc-crm.org/cidoc-crm/P90a_has_lower_value_limit`
- `http://www.cidoc-crm.org/cidoc-crm/P90b_has_upper_value_limit`

</details>

### P13-S - Inverse relationships not explicitly declared - Symmetric or Transitive?

**Severity:** MINOR

This pitfall appears when any relationship (except for those that are defined as symmetric properties using owl:SymmetricProperty) does not have an inverse relationship (owl:inverseOf) defined within the ontology.

<details><summary>AHKTO entities (0)</summary>

None listed.

</details>

<details><summary>External entities (56)</summary>

- `http://www.cidoc-crm.org/cidoc-crm/P106_is_composed_of`
- `http://www.cidoc-crm.org/cidoc-crm/P106i_forms_part_of`
- `http://www.cidoc-crm.org/cidoc-crm/P10_falls_within`
- `http://www.cidoc-crm.org/cidoc-crm/P10i_contains`
- `http://www.cidoc-crm.org/cidoc-crm/P121_overlaps_with`
- `http://www.cidoc-crm.org/cidoc-crm/P122_borders_with`
- `http://www.cidoc-crm.org/cidoc-crm/P127_has_broader_term`
- `http://www.cidoc-crm.org/cidoc-crm/P127i_has_narrower_term`
- `http://www.cidoc-crm.org/cidoc-crm/P130_shows_features_of`
- `http://www.cidoc-crm.org/cidoc-crm/P130i_features_are_also_found_on`
- `http://www.cidoc-crm.org/cidoc-crm/P132_spatiotemporally_overlaps_with`
- `http://www.cidoc-crm.org/cidoc-crm/P133_is_spatiotemporally_separated_from`
- `http://www.cidoc-crm.org/cidoc-crm/P134_continued`
- `http://www.cidoc-crm.org/cidoc-crm/P134i_was_continued_by`
- `http://www.cidoc-crm.org/cidoc-crm/P139_has_alternative_form`
- `http://www.cidoc-crm.org/cidoc-crm/P139i_is_alternative_form_of`
- `http://www.cidoc-crm.org/cidoc-crm/P148_has_component`
- `http://www.cidoc-crm.org/cidoc-crm/P148i_is_component_of`
- `http://www.cidoc-crm.org/cidoc-crm/P150_defines_typical_parts_of`
- `http://www.cidoc-crm.org/cidoc-crm/P150i_defines_typical_wholes_for`
- `http://www.cidoc-crm.org/cidoc-crm/P152_has_parent`
- `http://www.cidoc-crm.org/cidoc-crm/P152i_is_parent_of`
- `http://www.cidoc-crm.org/cidoc-crm/P173_starts_before_or_with_the_end_of`
- `http://www.cidoc-crm.org/cidoc-crm/P173i_ends_after_or_with_the_start_of`
- `http://www.cidoc-crm.org/cidoc-crm/P174_starts_before_the_end_of`
- `http://www.cidoc-crm.org/cidoc-crm/P174i_ends_after_the_start_of`
- `http://www.cidoc-crm.org/cidoc-crm/P175_starts_before_or_with_the_start_of`
- `http://www.cidoc-crm.org/cidoc-crm/P175i_starts_after_or_with_the_start_of`
- `http://www.cidoc-crm.org/cidoc-crm/P176_starts_before_the_start_of`
- `http://www.cidoc-crm.org/cidoc-crm/P176i_starts_after_the_start_of`
- `http://www.cidoc-crm.org/cidoc-crm/P182_ends_before_or_with_the_start_of`
- `http://www.cidoc-crm.org/cidoc-crm/P182i_starts_after_or_with_the_end_of`
- `http://www.cidoc-crm.org/cidoc-crm/P183_ends_before_the_start_of`
- `http://www.cidoc-crm.org/cidoc-crm/P183i_starts_after_the_end_of`
- `http://www.cidoc-crm.org/cidoc-crm/P184_ends_before_or_with_the_end_of`
- `http://www.cidoc-crm.org/cidoc-crm/P184i_ends_with_or_after_the_end_of`
- `http://www.cidoc-crm.org/cidoc-crm/P185_ends_before_the_end_of`
- `http://www.cidoc-crm.org/cidoc-crm/P185i_ends_after_the_end_of`
- `http://www.cidoc-crm.org/cidoc-crm/P189_approximates`
- `http://www.cidoc-crm.org/cidoc-crm/P189i_is_approximated_by`
- `http://www.cidoc-crm.org/cidoc-crm/P198_holds_or_supports`
- `http://www.cidoc-crm.org/cidoc-crm/P198i_is_held_or_supported_by`
- `http://www.cidoc-crm.org/cidoc-crm/P46_is_composed_of`
- `http://www.cidoc-crm.org/cidoc-crm/P46i_forms_part_of`
- `http://www.cidoc-crm.org/cidoc-crm/P5_consists_of`
- `http://www.cidoc-crm.org/cidoc-crm/P5i_forms_part_of`
- `http://www.cidoc-crm.org/cidoc-crm/P69_has_association_with`
- `http://www.cidoc-crm.org/cidoc-crm/P69i_is_associated_with`
- `http://www.cidoc-crm.org/cidoc-crm/P73_has_translation`
- `http://www.cidoc-crm.org/cidoc-crm/P73i_is_translation_of`
- `http://www.cidoc-crm.org/cidoc-crm/P86_falls_within`
- `http://www.cidoc-crm.org/cidoc-crm/P86i_contains`
- `http://www.cidoc-crm.org/cidoc-crm/P89_falls_within`
- `http://www.cidoc-crm.org/cidoc-crm/P89i_contains`
- `http://www.cidoc-crm.org/cidoc-crm/P9_consists_of`
- `http://www.cidoc-crm.org/cidoc-crm/P9i_forms_part_of`

</details>

### P13-Y - Inverse relationships not explicitly declared - With Suggestion

**Severity:** MINOR

This pitfall appears when any relationship (except for those that are defined as symmetric properties using owl:SymmetricProperty) does not have an inverse relationship (owl:inverseOf) defined within the ontology.

<details><summary>AHKTO entities (0)</summary>

None listed.

</details>

<details><summary>External entities (4)</summary>

- `http://www.cidoc-crm.org/cidoc-crm/P121_overlaps_with`
- `http://www.cidoc-crm.org/cidoc-crm/P122_borders_with`
- `http://www.cidoc-crm.org/cidoc-crm/P132_spatiotemporally_overlaps_with`
- `http://www.cidoc-crm.org/cidoc-crm/P133_is_spatiotemporally_separated_from`

</details>

### P22 - Using different naming conventions in the ontology

**Severity:** MINOR

The ontology elements are not named following the same convention (for example CamelCase or use of delimiters as "-" or "_"). Some notions about naming conventions are provided in [2].

<details><summary>AHKTO entities (1)</summary>

- `https://w3id.org/ahkto/BIMModel`

</details>

<details><summary>External entities (1)</summary>

- `http://www.cidoc-crm.org/cidoc-crm/E25_Human-Made_Feature`

</details>

## Supporting files

- [English HTML report](report.html)
- [Original scanner output (Turtle)](tstOut.model.ttl)
- [Structured findings (JSON)](findings.json)
- [Run metadata (JSON)](run-metadata.json)
- [Local P06 patch](p06-local-fix.patch)
