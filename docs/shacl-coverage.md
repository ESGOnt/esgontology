# SHACL coverage vs must validation CQs

| CQ | Shape | Test |
|---|---|---|
| CQ-V01 (missing unit) | av-core:DatapointShape sh:hasUnit minCount | shapes/tests/invalid/*/missing-unit.ttl |
| CQ-V02 (missing period) | av-core:DatapointShape sh:hasReportingPeriod minCount | shapes/tests/invalid/*/missing-period.ttl |
| CQ-V03 (negative values) | av-core:S1HeadcountShape sh:minInclusive 0 | shapes/tests/invalid/*/negative-headcount.ttl |
| CQ-V04 (unit not allowed) | av-core:DatapointShape (plausibility: unit in allowed list) | shapes/tests/invalid/*/missing-unit.ttl (proxy) |
| CQ-V06 (missing provenance) | av-core:DatapointShape sh:hasProvenance minCount | shapes/tests/invalid/*/missing-provenance.ttl |
| CQ-V08 (missing mandatory datapoints) | Report-level (not SHACL) | documented |
| CQ-V11 (missing label) | Ontology QC (ROBOT), not SHACL | antipatterns/class-without-label.rq |
| CQ-V12 (missing domain/range) | Ontology QC (ROBOT), not SHACL | antipatterns/property-without-domain-range.rq |
