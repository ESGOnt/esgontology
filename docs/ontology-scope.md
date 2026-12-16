# Ontology Scope (O1)

## In scope (MVP)
- ESRS E1 Climate (subset relevant to MVP): climate change mitigation/adaptation, energy, GHG scope 1/2/3, targets.
- ESRS S1 Own Workforce (subset): headcount, diversity, training, health and safety, remuneration.
- Core concepts needed to support extraction, validation, provenance, reporting: Organization (reporting entity), ReportingPeriod, Datapoint, Metric/Quantity, Unit, Disclosure, Topic/Standard.
- Provenance module (O4) for extracted values.
- Units alignment (QUDT subset, licensing-safe).
- SHACL shapes for E1 and S1 (O6).

## Out of scope (MVP)
- Other ESRS topics (E2-E5, S2-S4, G1) beyond references.
- Full GRI, SASB, IFRS S1/S2, TCFD, TNFD mappings (stubs only).
- VSME / VS (value chain) specific datapoints (stubs only).
- Full multilingual label sets beyond English (+ optional German approved).
- Reasoning-heavy OWL (complex restrictions, SWRL).

## Extension points
- Other ESRS topics: add `ontology/modules/esrs-e2.ttl` etc. importing core.
- GRI/SASB/IFRS: populate `ontology/mappings/gri.csv`, `sasb.csv`, `ifrs.csv` with authoritative sources.
- VS/VSME: populate `ontology/mappings/vs-vsme.csv`.
- New languages: add labels via rdfs:label with language tags.
- New units: extend QUDT subset or OM alignment.
- New validation: add SHACL shapes in `shapes/`.

## Notes
- ESRS are under revision; mappings are versioned data and will be updated.
- No released IRI will be removed; deprecated terms use owl:deprecated + dcterms:isReplacedBy.
