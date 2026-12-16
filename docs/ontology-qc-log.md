# Ontology QC log (O2)

## Issues found and status

| # | Issue | Severity (ROBOT) | Cause | Fix applied | Status |
|---|---|---|---|---|---|
| 1 | missing_label (6 core classes flagged in assessment module) | ERROR | Classes used in assessment axioms; per-module report does not see imported labels | Added English rdfs:label in assessment.ttl | Fixed |
| 2 | duplicate_label (baselineValue/BaselineValue, targetValue/TargetValue, standardRef/standardReference) | ERROR | Case-identical labels across class/property pairs | Renamed property labels to "has baseline value", "has target value", "referenced standard" | Fixed |
| 3 | multiple_labels (all entities) | ERROR | ROBOT default rule treats any second rdfs:label as error; conflicts with multilingual design | Custom profile `scripts/ontology/robot-profile.txt` omits multiple_labels; kept multilingual labels | Triage: profile change (needs approval for label strategy) |
| 4 | missing_definition (534) | WARN | ROBOT checks IAO_0000115; ontology uses skos:definition | No change; documented as vocabulary choice | Triaged (WARN) |
| 5 | missing_superclass (68) | INFO | Top-level classes without rdfs:subClassOf | Reviewed; roots intentional | Triaged (INFO) |
| 6 | missing_obsolete_label (10 labels of deprecated property) | WARN | Deprecated property label lacks "obsolete" | Optional; not changed | Triaged (WARN) |
| 7 | rdfs:isDefinedBy absent on all terms | (CLAUDE rule) | Not yet added | Deferred to O4 metadata pass | Needs approval |
| 8 | External imports not vendored | (offline risk) | QUDT/ORG/SKOS/PROV fetched from network | Deferred to O3 module split | Needs approval |

## Needs approval
- Multilingual label strategy: keep 10 languages vs. English-only. Recommendation: keep English required, optional German when approved; drop auto-translated labels for other languages in O3.
- Vendoring QUDT subset for offline use.
- Adding rdfs:isDefinedBy to every term (mechanical, recommended).

## Normalization
- Line endings verified LF. Prefixes unchanged. Full reordering deferred to O3 module split.
