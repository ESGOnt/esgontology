# Ontology Overview (O4/O7)

## Modules
core, standards, assessment, operations, reporting, modules/{root,esrs-e1,esrs-s1,units,provenance}.

## Naming
Classes UpperCamelCase; properties lowerCamelCase; IRIs stable without version numbers.

## Validation vs inference
OWL handles classification/inference; SHACL handles data validation (required props, cardinality, datatypes, ranges). See `shapes/`.

## Provenance example

```turtle
@prefix av-core: <https://annasvijaya.com/ontology/core#> .
@prefix av-prov: <https://annasvijaya.com/ontology/provenance#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://annasvijaya.com/examples/dp/scope1-2024> a av-core:Datapoint ;
    av-core:hasReportingPeriod <https://annasvijaya.com/examples/period/2024> ;
    av-prov:hasProvenance <https://annasvijaya.com/examples/prov/p1> .

<https://annasvijaya.com/examples/prov/p1> a av-prov:ProvenanceRecord ;
    av-prov:sourceDocument <https://annasvijaya.com/examples/doc/annual-report-2024> ;
    av-prov:page 42 ;
    av-prov:textQuote "Scope 1 emissions were 1,234.5 tCO2e." ;
    av-prov:extractedByModel "llama3.1:8b" ;
    av-prov:promptVersion "v1.2" ;
    av-prov:ontologyVersion "1.1.0" ;
    av-prov:confidence "0.92"^^xsd:decimal ;
    av-prov:reviewStatus "pending" ;
    av-prov:extractedAt "2026-10-24T10:00:00Z"^^xsd:dateTime .
```

## Where does this number come from?

```sparql
PREFIX av-core: <https://annasvijaya.com/ontology/core#>
PREFIX av-prov: <https://annasvijaya.com/ontology/provenance#>
SELECT ?doc ?page ?quote ?model ?prompt ?ontoVer ?conf ?status WHERE {
  <https://annasvijaya.com/examples/dp/scope1-2024> av-prov:hasProvenance ?p .
  ?p av-prov:sourceDocument ?doc ;
     av-prov:page ?page ;
     av-prov:textQuote ?quote ;
     av-prov:extractedByModel ?model ;
     av-prov:promptVersion ?prompt ;
     av-prov:ontologyVersion ?ontoVer ;
     av-prov:confidence ?conf ;
     av-prov:reviewStatus ?status .
}
```

## Mismatches with backend data model
`docs/data-model.md` is absent. Mismatch list (assumed from task description): backend `datapoint_provenance` table fields must include page, text_quote, model_name, model_version, prompt_version, ontology_version, confidence, review_status, reviewer_id, timestamps. If the table lacks any of these, add in Phase 1/2. Open question: confirm exact column names with backend team.
