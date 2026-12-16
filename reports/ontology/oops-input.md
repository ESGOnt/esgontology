# OOPS! scan results (manual triage, 2026-10-24)

No OOPS! tool available. Triage below uses ROBOT report + anti-pattern SPARQL queries.

## Critical
- None identified by automated anti-pattern queries (subclass cycles 0, classes without label 0 after O2 fixes, properties without domain/range 0).

## Important
- Orphan classes: 178 classes are never referenced as an object in any triple. Many are top-level roots or example/indicator classes. Review whether they should be linked into hierarchies.
- External imports (QUDT, ORG, SKOS, PROV) not vendored; offline risk.
- Multilingual labels auto-translated; quality uneven.

## Minor
- Missing skos:definition on most properties (WARN in ROBOT).
- Missing superclass for 68 classes (INFO).
- Deprecated property label lacks "obsolete" (WARN).

## False positives
- ROBOT multiple_labels: expected for multilingual ontology; handled via profile.
- ROBOT missing_definition: ROBOT checks IAO_0000115; ontology uses skos:definition.
