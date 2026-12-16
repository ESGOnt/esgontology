# Changelog

All notable changes to ESGOnt in this repository. Ontology-level details are in [ontology/CHANGELOG.md](ontology/CHANGELOG.md).

## [1.1.0] - 2026-12-16

### Added
- Modular ontology in Turtle under `ontology/`: `core`, `standards`, `operations`, `assessment`, `reporting`, plus small modules `root`, `esrs-e1`, `esrs-s1`, `units`, `provenance` (PROV-O compatible).
- Reference vocabularies for ESRS, GRI, IFRS, SASB, TNFD, and a sector taxonomy (`reference/`).
- RDF crosswalks: GRI to ESRS, SASB to IFRS, sector to indicator (`mappings/`).
- SHACL shapes for common, ESRS E1/S1, data quality, ESRS mandatory datapoints, and four sectors (`shacl/`), with valid and invalid fixtures (`shapes/tests/`).
- Competency questions and anti-pattern queries (`ontology-tests/`).
- Scripts for inventory, validation, ROBOT reports, release, and Fuseki loading (`scripts/ontology/`), a Makefile, and pytest tests (`tests/`).
- Documentation: scope, audit, governance, QC log, redesign proposal, release process, SHACL coverage, ADR-O001 and ADR-O002 (`docs/`).
- `CITATION.cff` and a README that cites the ESGOnt publications.

### Changed
- README rewritten. The previous README contained only the repository name.

### Unchanged
- `esgontology.owl`, the original OWL file in this repository, is kept as it was.

### Notes
- Trailing shell lines (`EOF`, `echo done`) left in several Markdown files by the generation process were removed. No ontology, SHACL, or test file was changed relative to the frozen 1.1.0 snapshot.
