# ADR-O001: Scope and OWL profile decision

Status: Accepted (2026-10-24)

## Context
ESGOnt MVP covers ESRS E1 Climate and S1 Own Workforce. The ontology feeds extraction schemas, SHACL validation, provenance storage, and versioned mappings. It must be self-contained, versioned, and loadable offline for SaaS and on-prem.

## Decision
1. Scope: in scope E1 and S1 subsets plus core concepts (organization, period, datapoint, metric/quantity, unit, disclosure, topic/standard, provenance). Out of scope: other ESRS topics, full GRI/SASB/IFRS/TCFD/TNFD/VSME mappings (stubs only).
2. OWL profile: target OWL 2 DL, reasoner-friendly (HermiT). Keep constraints in SHACL, not OWL axioms. Do not import large external ontologies wholesale; reference/vocab subset only (QUDT units, W3C ORG, SKOS, PROV-O).

## Trade-offs
- OWL 2 DL vs lighter profile: DL gives consistency/coherence checking and classification, but requires careful axiom design and reasoner cost. A lighter profile (RL/QL) would scale better for large tenant data but loses expressiveness and reasoner guarantees. We accept DL for the schema/TBox; instance data stays in named graphs queried via SPARQL.
- External imports: QUDT provides units but is large and network-dependent. We will vendor a subset and use offline catalog resolution (O3/O7) rather than remove units.
- Multilingual labels: kept (en required, de optional approved), with a custom ROBOT profile to avoid false-positive multiple_labels errors.

## Consequences
- Reasoner must pass (consistent/coherent) on every release.
- SHACL carries all data validation rules.
- Deprecated terms are never deleted; use owl:deprecated + dcterms:isReplacedBy.
