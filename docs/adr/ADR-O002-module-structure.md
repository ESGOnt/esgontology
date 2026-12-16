# ADR-O002: Module structure and migration strategy (proposed)

Status: Accepted (2026-10-24)

## Context
Current ontology is 5 monolithic modules. MVP needs E1/S1 specialization, provenance, units, offline loading.

## Decision
Split into `ontology/modules/` with core, esrs-e1, esrs-s1, provenance, units, root (owl:imports). Keep old IRIs; mark replaced terms owl:deprecated + dcterms:isReplacedBy; never delete.

## Consequences
- Old terms remain resolvable; migration table required.
- Release artifacts built from root module.
