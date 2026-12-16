# Competency Questions (O1)

Derived from the ontology structure, CLAUDE.md rules, and the ESRS reporting scope (E1 climate, S1 own workforce). Authoritative ESRS datapoint sources are not present in `docs/inputs/standards/`; mapping questions reference `reference/ref-esrs.ttl` as a stand-in and are marked partial.

Priority: must / should / could. Expected answer shape: scalar, list, table, or boolean.

## A. Datapoint structure

| ID | Question | Why it matters | Priority | Expected answer shape |
|---|---|---|---|---|
| CQ-D01 | What is the English rdfs:label of a given ontology term (by IRI)? | UI and schema generation need human-readable names. | must | scalar (string) |
| CQ-D02 | Does every class and property have an skos:definition? | Definitions drive extraction prompts and documentation. | must | boolean / count |
| CQ-D03 | What is the rdfs:domain and rdfs:range of a given property? | Backend needs to know valid subject/object types. | must | pair of IRIs |
| CQ-D04 | Which unit is declared for a given indicator or datapoint? | Values without units are uninterpretable. | must | IRI (unit) |
| CQ-D05 | What is the reporting period (start/end) associated with a value? | ESRS values are period-bound. | must | date pair |
| CQ-D06 | Which qualifiers (gender, scope, geography, activity) are required for a datapoint? | ESRS requires breakdowns; missing qualifiers fail validation. | must | list of IRIs |
| CQ-D07 | What is the data type (xsd) of a given data property? | Extraction schema typing. | should | IRI (datatype) |
| CQ-D08 | Is a given property functional (single value per subject)? | Cardinality affects storage and UI. | should | boolean |
| CQ-D09 | Which indicators are classified as absolute vs. intensity? | Reporting semantics differ. | should | list of IRIs |
| CQ-D10 | Which disclosure requirement does an indicator belong to? | Groups datapoints for reporting. | must | IRI |
| CQ-D11 | Which ontology module defines a given term? | Traces origin and version. | should | IRI (ontology) |
| CQ-D12 | Are there duplicate labels across terms in the same language? | Causes ambiguous search/UI. | should | list of IRIs |
| CQ-D13 | Which terms are deprecated and what replaces them? | Migration and backward compatibility. | should | list of (old, new) pairs |
| CQ-D14 | Which classes have no superclass (top-level roots)? | Review classification quality. | could | list of IRIs |
| CQ-D15 | How many terms does each module define? | Size and ownership tracking. | could | table |

## B. Provenance

| ID | Question | Why it matters | Priority | Expected answer shape |
|---|---|---|---|---|
| CQ-P01 | Which source document supports a given reported value? | Audit trail and evidence. | must | IRI (document) |
| CQ-P02 | Which page number and text quote support a value? | Human verification. | must | page (int) + string |
| CQ-P03 | Which software agent (model name/version) extracted a value? | Reproducibility. | must | string |
| CQ-P04 | Which prompt version was used for extraction? | Reproducibility. | must | string |
| CQ-P05 | Which ontology version was in force when a value was extracted? | Schema drift detection. | must | IRI/version string |
| CQ-P06 | What is the confidence score of an extracted value? | Review triage. | must | decimal |
| CQ-P07 | What is the review status of a value (pending/approved/rejected)? | Workflow control. | must | enum |
| CQ-P08 | Who reviewed a value and when? | Accountability. | should | agent + timestamp |
| CQ-P09 | When was a value extracted (timestamp)? | Audit ordering. | should | xsd:dateTime |
| CQ-P10 | What is the extraction activity IRI for a value? | PROV-O lineage. | should | IRI |
| CQ-P11 | Does every reported value have at least one provenance record? | Completeness check. | must | boolean / count |
| CQ-P12 | Which values lack a source document? | Gap detection. | should | list of IRIs |

## C. Validation

| ID | Question | Why it matters | Priority | Expected answer shape |
|---|---|---|---|---|
| CQ-V01 | Which reported values are missing a unit? | Unit is mandatory. | must | list of IRIs |
| CQ-V02 | Which values are missing a reporting period? | Period is mandatory. | must | list of IRIs |
| CQ-V03 | Which numeric values are negative where only non-negative allowed? | Plausibility. | must | list of IRIs |
| CQ-V04 | Which values use a unit not allowed for their indicator? | Unit correctness. | must | list of IRIs |
| CQ-V05 | Which values fall outside a plausible range? | Plausibility (labelled as such). | should | list of IRIs |
| CQ-V06 | Which values lack a provenance record? | Evidence gap. | must | list of IRIs |
| CQ-V07 | Which values have an invalid review status? | Enum enforcement. | should | list of IRIs |
| CQ-V08 | Which disclosures are missing mandatory datapoints? | Completeness. | must | list of (disclosure, datapoint) |
| CQ-V09 | Are reporting periods consistent within a report? | Period integrity. | should | boolean |
| CQ-V10 | Which values have confidence below a threshold? | Review prioritization. | should | list of IRIs |
| CQ-V11 | Which classes lack an English label? | QC gate. | must | list of IRIs |
| CQ-V12 | Which properties lack domain or range? | QC gate. | must | list of IRIs |

## D. Reporting and mapping

| ID | Question | Why it matters | Priority | Expected answer shape |
|---|---|---|---|---|
| CQ-M01 | Which ESRS datapoint maps to a given ontology term? | Extraction schema generation. | must | datapoint ID |
| CQ-M02 | Which ontology term maps to a given ESRS datapoint ID? | Reverse lookup. | must | IRI |
| CQ-M03 | Which datapoints are mapped vs. partial vs. missing? | Coverage tracking. | must | counts/table |
| CQ-M04 | Which ontology terms have no ESRS mapping? | Scope/coverage gaps. | should | list of IRIs |
| CQ-M05 | Which disclosure requirement does a datapoint belong to? | Reporting grouping. | must | string/IRI |
| CQ-M06 | Which taxonomy concept (EFRAG) corresponds to a datapoint? | XBRL filing. | should | IRI |
| CQ-M07 | Are there duplicate mappings for the same datapoint? | Data integrity. | should | list |
| CQ-M08 | Which ESRS standard (E1/S1) does a datapoint belong to? | Filtering. | must | string |
| CQ-M09 | What is the mandatory flag for a datapoint (as stated in source)? | Requiredness. | should | boolean/string |
| CQ-M10 | Which units are declared for a datapoint in the source? | Unit alignment. | should | string/IRI |
| CQ-M11 | Which mappings need review (status partial/missing)? | Work queue. | could | list |
| CQ-M12 | What is the source file and version for a mapping row? | Traceability. | could | string |

Total: 52 CQs (15 + 12 + 12 + 13? recount: D15, P12, V12, M12 = 51). Priorities: must = 26.
