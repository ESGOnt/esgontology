# Changelog

All notable changes to ESGOnt in this repository. Ontology-level details are in [ontology/CHANGELOG.md](ontology/CHANGELOG.md).

## [1.1.1] - 2026-12-16

### Changed
- License metadata: `dcterms:license` in all Turtle files changed from CC BY 4.0 to MIT (`https://spdx.org/licenses/MIT.html`), matching the repository LICENSE. `ontology/VERSION` and `owl:versionIRI` of all 1.1.0 files raised to 1.1.1. No other change to ontology content.

## [1.1.0] - 2026-12-16

### Added
- Modular ontology in Turtle under `ontology/`: `core`, `standards`, `operations`, `assessment`, `reporting`, plus small modules `root`, `esrs-e1`, `esrs-s1`, `units`, `provenance` (PROV-O compatible).
- Reference vocabularies for ESRS, GRI, IFRS, SASB, TNFD, and a sector taxonomy (`reference/`).
- Core SHACL shapes: base, common, ESRS E1/S1, and data quality (`shacl/`), with valid and invalid fixtures (`shapes/tests/`).
- Competency questions and anti-pattern queries (`ontology-tests/`).
- Scripts for inventory, validation, ROBOT reports, release, and Fuseki loading (`scripts/ontology/`), a Makefile, and pytest tests (`tests/`).
- Documentation: scope, audit, governance, QC log, release process, SHACL coverage, ADR-O001 and ADR-O002 (`docs/`).
- `CITATION.cff` and a README that cites the ESGOnt publications.

### Changed
- README rewritten. The previous README contained only the repository name.

### Unchanged
- `esgontology.owl`, the original OWL file in this repository, is kept as it was.

### Removed before the 1.1.0 tag
- Populated crosswalks (`mappings/`), datapoint and conversion mapping rows (`ontology/mappings/`, now header-only templates), ESRS-mandatory and sector SHACL shapes, the v2 redesign proposal, and mapping methodology notes. They were briefly on `main` before the tag and are now maintained outside this repository.

### Notes
- Fixed `scripts/ontology/mapping_coverage.py`, which ended with stray shell lines and could not run.
- Trailing shell lines (`EOF`, `echo done`) left in several Markdown files by the generation process were removed. No ontology, SHACL, or test file was changed relative to the frozen 1.1.0 snapshot.
