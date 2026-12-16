# Ontology CHANGELOG

## 1.1.1 (2026-12-16) - license metadata
- `dcterms:license` changed from CC BY 4.0 to MIT in all modules, reference vocabularies, and SHACL shapes. `ontology/VERSION` and `owl:versionIRI` .../1.1.0 -> .../1.1.1. No semantic change.

## 1.1.0 (2026-12-16) - ESGOnt v1.1.0 baseline
- Version label fix only; no semantic change. The ontology in use by ESGOnt1_mvp is ESGOnt 1.1.0.
- `ontology/VERSION` 2.0.0 -> 1.1.0.
- `owl:versionIRI` of core, standards, operations, assessment, reporting (2.0.0), `reference/*.ttl` and `mappings/*.ttl` (2.0.1), and `shacl/*.shacl.ttl` (2.0.0) -> `.../1.1.0`.
- `ontology/modules/*` keep their per-module version 0.1.0.
- Module content is identical to the `dist/ontology/0.1.0/` release apart from these labels.
- Frozen copy: `../ESGOnt_v1.1.0_ontology_frozen/`. ESGOnt v2 is developed in `ESGOnt_v2_ontology/`, starting from 1.1.0.

## 0.1.0 (2026-10-24)
- Module split scaffolding (core, esrs-e1, esrs-s1, units, provenance, root).
- Provenance module (PROV-O compatible).
- SHACL shapes for common/E1/S1.
- Mapping stubs.
