# Ontology Audit (Baseline, O0)

Generated: 2026-10-24. Scope: `ontology/*.ttl` (5 modules). Read-only analysis; no ontology edits beyond archiving.

## 1. Structure overview

- Modules: `ontology/core.ttl`, `assessment.ttl`, `operations.ttl`, `reporting.ttl`, `standards.ttl`.
- Serialization: Turtle (`text/turtle`). All 5 files pass `riot --validate` and rdflib parse.
- Triples: 11,548 total (core 1,626; assessment 1,735; operations 2,122; reporting 1,564; standards 4,501).
- Terms: 315 classes, 94 object properties, 123 data properties, 0 annotation properties, 198 named individuals, 5 ontologies, 19 imports.
- Imports: QUDT (`qudt:`), SKOS, W3C ORG, PROV-O, and internal modules (core, operations, standards, assessment). See `reports/ontology/inventory.json`.
- Prefixes: 12 per file on average; full list in inventory.
- Namespace usage: 37 distinct namespaces, including `https://annasvijaya.com/examples/*` (example data mixed into ontology files).

## 2. Tooling results

- RIOT (Jena 6.2.0): all 21 Turtle files in `ontology/`, `reference/`, `mappings/`, `shacl/` parse successfully (exit 0).
- rdflib 7.6.0: all 5 ontology modules parse; triple counts above.
- ROBOT reason (Docker `obolibrary/robot:latest`, HermiT, via `offline/catalog.xml`): exit 0 for all 5 modules. Reasoner reports consistent and coherent (no unsatisfiable classes reported).
- ROBOT report (same setup): exit 1 for all modules because violations exist. Counts:

| Module | Violations | ERROR | WARN | INFO |
|---|---:|---:|---:|---:|
| core | 1216 | 1126 | 77 | 13 |
| assessment | 1357 | 1246 | 93 | 18 |
| operations | 1551 | 1432 | 110 | 9 |
| reporting | 1246 | 1132 | 99 | 15 |
| standards | 3344 | 3166 | 165 | 13 |

- Rule breakdown (counts across modules): `multiple_labels` ~8056, `missing_definition` 534, `missing_superclass` 75, `duplicate_label` 40, `missing_label` 6, `missing_obsolete_label` 10.
- ROBOT could not be run without the Docker image; it is available locally, so it was run. Full TSV outputs: `reports/ontology/*-report.tsv`.
- OOPS! not run (no image). Instructions: run the OOPS! web service or Docker image against each `ontology/*.ttl` and drop results into `reports/ontology/oops-input.md`. Not yet done (O2).

## 3. Top 20 issues (ranked by MVP impact)

1. `rdfs:isDefinedBy` is absent on every term (0/532 classes+properties). Breaks CLAUDE.md ontology rule and term provenance. IRI example: `https://annasvijaya.com/ontology/core#AffectedCommunities`.
2. `skos:definition` missing on 93/94 object properties and 123/123 data properties. Blocks extraction schema descriptions and documentation. Example: `https://annasvijaya.com/ontology/core#hasValue`.
3. ROBOT `multiple_labels` (8,056): every multilingual entity is flagged because ROBOT's default rule treats any second `rdfs:label` as an error. This makes ROBOT report unusable as a CI gate without a custom profile. Affects all modules.
4. Eight indicator classes carry duplicate labels in every language (each language twice): `CI_WasteByDisposalMethod`, `CI_EnergyTotal`, `CI_GenderPayGap`, `CI_EmployeeCountByGender`, `CI_Scope1_Total`, `CI_TRIR`, `CI_WaterWithdrawalTotal`, `CI_Scope2_LocationBased` in `ontology/standards.ttl`.
5. `duplicate_label`: 40 entities share a label with another entity (20 in assessment, 20 in reporting). Ambiguous UI/search labels.
6. `missing_label`: 6 classes in `ontology/assessment.ttl` have no `rdfs:label`.
7. `missing_obsolete_label`: 10 deprecated terms in `ontology/standards.ttl` lack the expected obsolete marker.
8. `missing_superclass`: 75 classes have no `rdfs:subClassOf` (13 core? see counts). Some are intentional roots, but the set is large and unreviewed. Example: `https://annasvijaya.com/ontology/assessment#MaterialityAssessment`.
9. Zero `owl:inverseOf` declarations across 217 properties. Graph traversal and SPARQL queries must hand-code both directions.
10. External imports (QUDT, W3C ORG, SKOS, PROV-O) are fetched from the network; `offline/catalog.xml` maps only internal IRIs. Breaks the offline/on-prem self-contained requirement.
11. No root ontology module imports all modules; no `ontology/VERSION` file; no versioned release artifact. Versioning is only per-module IRIs.
12. Example/instance data (198 named individuals under `https://annasvijaya.com/examples/*`) is embedded in ontology files, mixing TBox and ABox. Inflates release size and reasoner load.
13. `rdfs:comment`/description duplicated in English on several ontology headers (core, standards) ("Patched for ..."), which reads as build noise.
14. German (and other) labels are machine-translated and inconsistent (e.g. "AV ESG تقييم Ontology"). Localization quality risk.
15. `ontology/standards.ttl` is 4,501 triples (39% of total) and defines `CI_*` indicators that are not mapped to ESRS datapoint IDs. High risk of scope creep.
16. No `owl:deprecated`/`dcterms:isReplacedBy` usage except 1 property; migration/deprecation policy not exercised.
17. QUDT import pulls thousands of external terms and most ROBOT violations; large, unstable dependency.
18. Ontology metadata lacks `dcterms:modified` consistency (some modules have it, reporting/assessment? assessment has no modified). Minor.
19. No SHACL linkage from ontology (shapes are separate files, not referenced). Contributors may not know where constraints live.
20. `docs/inputs/standards/` is absent, so ESRS E1/S1 datapoint coverage cannot be verified against an authoritative source (see Gap list).

## 4. Quick wins (mechanical, low risk)

- Add `rdfs:isDefinedBy` to every term (points to its module IRI).
- Add `skos:definition` to properties where a definition can be derived from label/context, or mark as TODO.
- Delete the duplicate label block for the 8 `CI_*` indicators.
- Add `rdfs:label` to the 6 unlabeled assessment classes.
- Add a custom ROBOT profile (`reports/ontology/robot-profile.txt` or ROBOT `--profile`) that permits multiple `rdfs:label` values distinguished by language, so CI can pass while keeping multilingual labels.
- Move example individuals out of ontology files into `instances/` or `examples/`.
- Add `dcterms:modified` to modules missing it.

## 5. Risky areas (need approval before changes)

- Changing the multilingual label strategy (single English label vs. many languages).
- Replacing or vendoring QUDT (affects unit IRIs stored in data).
- Splitting `standards.ttl` into per-standard modules.
- Adding inverse properties (new axioms, reasoner impact).
- Any change to class hierarchy (subclass vs. part-of).

## 6. Gap list versus ESRS E1/S1

Blocked: `docs/inputs/standards/` does not exist in this repository, and no ESRS datapoint list or EFRAG taxonomy files were found. Therefore no authoritative gap comparison was performed. Open questions:

- Where are the authoritative ESRS E1/S1 datapoint files expected by O5? Candidate found: `reference/ref-esrs.ttl` (not under `docs/inputs/standards/`). Is this authoritative or a derived reference?
- Where is the golden set (`docs/inputs/golden/`) referenced by O1?
- Should gap analysis use `reference/ref-esrs.ttl` as a stand-in, or wait for official EFRAG datapoint CSV/XBRL inputs?
- The ontology's `CI_*` indicators in `standards.ttl` appear to be a custom indicator set; their relationship to ESRS disclosure requirements (E1-1..E1-9, S1-1..) is undocumented.

## 7. Open questions

- Is the intended OWL profile OWL 2 DL (current) or a lighter profile? Current ontology imports QUDT and uses multilingual labels; reasoner passes.
- Should example individuals remain in ontology files for documentation?
- What is the canonical root module and release version (currently 2.0.0 per module)?

## 8. Missing referenced context

The following files referenced by the task were not present in the repository at audit time: `docs/ontology-notes/intent.md`, `docs/adr/` (empty), `docs/inputs/standards/`, `docs/inputs/golden/`. No ADRs or competency questions exist yet. These are prerequisites for stages O1-O7 and are listed as blockers in section 6.
