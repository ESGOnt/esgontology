# ESGOnt: an ontology for ESG assessment, reporting, and SDG alignment

ESGOnt is an OWL ontology that gives Environmental, Social, and Governance (ESG) data a shared, machine-readable structure. It links ESG categories, performance indicators, reporting standards, maturity assessment, and the UN Sustainable Development Goals (SDGs), so that ESG information from different frameworks can be integrated, validated, and queried consistently.

This repository is the public home of ESGOnt referenced in the publications listed under [Publications](#publications).

| Version | Status | Where |
|---|---|---|
| **1.1.0** | Current release | Modular Turtle files in [`ontology/`](ontology/), with reference data, crosswalks, SHACL shapes, and tests. See [CHANGELOG.md](CHANGELOG.md). |
| Original OWL file | Kept unchanged for reproducibility | [`esgontology.owl`](esgontology.owl) (RDF/XML, namespace `http://www.annasvijaya.com/ESGOnt/esgontology`). This is the file that was in this repository before release 1.1.0. |

## What is in release 1.1.0

ESGOnt 1.1.0 restructures the ontology into modules and adds validation and quality-control assets.

| Folder | Content |
|---|---|
| `ontology/` | Core modules in Turtle: `core`, `standards`, `operations`, `assessment`, `reporting`. Small modules in `ontology/modules/`: `root`, `esrs-e1`, `esrs-s1`, `units`, `provenance` (PROV-O compatible). `VERSION`, `CHANGELOG.md`, and mapping tables in `ontology/mappings/`. |
| `reference/` | Reference vocabularies for reporting frameworks: ESRS, GRI, IFRS, SASB, TNFD, and a sector taxonomy. These contain identifiers, labels, and short references, not the text of the standards. |
| `mappings/` | RDF crosswalks: GRI to ESRS, SASB to IFRS, and a sector-to-indicator map. |
| `shacl/` | SHACL shapes for data validation: common, ESRS E1 and S1, data quality, ESRS mandatory datapoints, and sector shapes (banking, energy, manufacturing, retail). |
| `shapes/tests/` | Valid and invalid fixtures for the SHACL tests. |
| `ontology-tests/` | Competency questions (`cq/*.rq` with expected results) and anti-pattern SPARQL queries. |
| `offline/catalog.xml` | XML catalog that maps ontology IRIs to local files (paths assume a `/app` mount; edit them for your setup). |
| `scripts/ontology/` | Inventory, validation, ROBOT report, release, and Fuseki loading scripts. |
| `tests/` | pytest tests for SHACL shapes, mapping tables, and extraction-schema generation. |
| `docs/` | Ontology scope, audit, governance, QC log, redesign proposal, release process, SHACL coverage, and ADRs. |
| `reports/ontology/` | Inventory and ROBOT report output for the 1.1.0 modules. |
| `instances/` | Small fictional sample data for testing. |

Size of the main modules (`ontology/*.ttl` and `ontology/modules/*.ttl`, counted with rdflib): 11,631 triples, 319 classes, 97 object properties, 132 datatype properties, 198 named individuals.

### Namespaces

| Module | Ontology IRI | Version IRI |
|---|---|---|
| core | `https://annasvijaya.com/ontology/core` | `https://annasvijaya.com/ontology/core/1.1.0` |
| standards | `https://annasvijaya.com/ontology/standards` | `.../standards/1.1.0` |
| operations | `https://annasvijaya.com/ontology/operations` | `.../operations/1.1.0` |
| assessment | `https://annasvijaya.com/ontology/assessment` | `.../assessment/1.1.0` |
| reporting | `https://annasvijaya.com/ontology/reporting` | `.../reporting/1.1.0` |

The small modules in `ontology/modules/` keep their own version, 0.1.0.

## Quick start

```bash
git clone https://github.com/ESGOnt/esgontology.git
cd esgontology
python3 -m venv venv && source venv/bin/activate
pip install -r requirements-ontology.txt

make ontology-shapes                         # SHACL and mapping tests
python -m pytest tests/ -q                   # all tests
make ontology-inventory                      # writes reports/ontology/inventory.*
```

`make ontology-validate` needs Apache Jena `riot`. `make ontology-report` and `make ontology-release` need Docker with the `obolibrary/robot` image.

Load the core modules with rdflib:

```python
import glob, rdflib
g = rdflib.Graph()
for f in sorted(glob.glob("ontology/*.ttl") + glob.glob("ontology/modules/*.ttl")):
    g.parse(f, format="turtle")
print(len(g), "triples")
```

You can also open `ontology/core.ttl` and the other modules in Protégé.

## Publications

Please cite the article below when you use ESGOnt.

1. Vijaya, A., Qadri, F. D., Angreani, L. S., & Wicaksono, H. (2025). ESGOnt: An ontology-based framework for Enhancing Environmental, Social, and Governance (ESG) assessments and aligning with Sustainable Development Goals (SDG). *Resources, Environment and Sustainability, 22*, 100262. https://doi.org/10.1016/j.resenv.2025.100262

   Introduces the ESGOnt framework, its development with Methontology and NeOn, the ESG maturity model, and validation with use cases. This article points to this repository.

2. Vijaya, A., Qadri, F. D., Angreani, L. S., & Wicaksono, H. (2026). From fragmentation to interoperability: How semantic models transform environmental, social, governance (ESG) reporting, knowledge, and sustainability governance. *Journal of Innovation & Knowledge, 13*, 100924. https://doi.org/10.1016/j.jik.2025.100924

   A PRISMA 2020 systematic literature review of ontology-based ESG reporting, and a framework that combines an ESG ontology, SDG ontologies, fuzzy multi-criteria decision-making (MCDM), and an ESG maturity model. This article refers to the ESGOnt project in this repository.

3. Vijaya, A., Meisterknecht, J. P. S., Angreani, L. S., & Wicaksono, H. (2025). Advancing sustainability in the automotive sector: A critical analysis of environmental, social, and governance (ESG) performance indicators. *Cleaner Environmental Systems, 16*, 100248. https://doi.org/10.1016/j.cesys.2024.100248

   Related work by the same research group: identifies ESG key performance indicators from reporting standards and ranks them for the automotive industry with Fuzzy DEMATEL and Fuzzy TOPSIS.

All three articles are open access under CC BY 4.0.

### BibTeX

```bibtex
@article{vijaya2025esgont,
  author  = {Vijaya, Annas and Qadri, Faris Dzaudan and Angreani, Linda Salma and Wicaksono, Hendro},
  title   = {{ESGOnt}: An ontology-based framework for Enhancing Environmental, Social, and Governance ({ESG}) assessments and aligning with Sustainable Development Goals ({SDG})},
  journal = {Resources, Environment and Sustainability},
  volume  = {22},
  pages   = {100262},
  year    = {2025},
  doi     = {10.1016/j.resenv.2025.100262}
}

@article{vijaya2026fragmentation,
  author  = {Vijaya, Annas and Qadri, Faris Dzaudan and Angreani, Linda Salma and Wicaksono, Hendro},
  title   = {From fragmentation to interoperability: How semantic models transform environmental, social, governance ({ESG}) reporting, knowledge, and sustainability governance},
  journal = {Journal of Innovation \& Knowledge},
  volume  = {13},
  pages   = {100924},
  year    = {2026},
  doi     = {10.1016/j.jik.2025.100924}
}

@article{vijaya2025automotive,
  author  = {Vijaya, Annas and Meisterknecht, Johanne Paula Sophia and Angreani, Linda Salma and Wicaksono, Hendro},
  title   = {Advancing sustainability in the automotive sector: A critical analysis of environmental, social, and governance ({ESG}) performance indicators},
  journal = {Cleaner Environmental Systems},
  volume  = {16},
  pages   = {100248},
  year    = {2025},
  doi     = {10.1016/j.cesys.2024.100248}
}
```

Citation metadata for GitHub's "Cite this repository" button is in [CITATION.cff](CITATION.cff).

## Known limitations in 1.1.0

- `ontology/modules/esrs-e1.ttl`, `esrs-s1.ttl`, and `units.ttl` are stubs (5 triples each).
- `ontology/mappings/gri.csv`, `sasb.csv`, `ifrs.csv`, and `vs-vsme.csv` contain headers only. Rows in `esrs-datapoints.csv` have `mapping_status=missing` and are candidates derived from `reference/ref-esrs.ttl`, not the official EFRAG datapoint list. Nine rows in that file have English names that contain Arabic words.
- Some documents still mention version 2.0.0 or 2.0.1. These were earlier, incorrect labels for the same content (see `ontology/CHANGELOG.md`). `ontology/mappings/SOURCES.md` refers to `docs/inputs/standards/MANIFEST.md`, which is not published here.
- The 1.1.0 modules use a new namespace and do not import `esgontology.owl`. No term-by-term mapping between the original file and 1.1.0 is published yet.

## Standards content

ESGOnt refers to ESRS (EFRAG), GRI, IFRS Sustainability Disclosure Standards, SASB, and TNFD by identifier and short reference. The standards themselves are copyrighted by their publishers and are not included in this repository. See [docs/legal/standards-licensing.md](docs/legal/standards-licensing.md).

## License

The repository is released under the [MIT License](LICENSE). The ontology and reference Turtle files also declare `dcterms:license` [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) in their metadata.

## Contact

Annas Vijaya, Constructor University, Bremen, Germany. Corresponding-author e-mail as given in the articles above.
