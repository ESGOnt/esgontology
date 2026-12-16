#!/usr/bin/env python3
"""Inventory ontology files (Turtle) and emit JSON + Markdown reports.

Usage:
    python scripts/ontology/inventory.py [--input ontology] [--out reports/ontology]
"""

import argparse
import json
import os
from collections import Counter, defaultdict
from pathlib import Path

from rdflib import Graph, URIRef, RDF, OWL, RDFS
from rdflib.namespace import SKOS, DCTERMS

OWL_CLASS = OWL.Class
OWL_OBJECT_PROPERTY = OWL.ObjectProperty
OWL_DATA_PROPERTY = OWL.DatatypeProperty
OWL_ANNOTATION_PROPERTY = OWL.AnnotationProperty
OWL_NAMED_INDIVIDUAL = OWL.NamedIndividual
OWL_ONTOLOGY = OWL.Ontology

LABEL = RDFS.label
DEFINITION = SKOS.definition
IS_DEFINED_BY = RDFS.isDefinedBy


def parse_file(path: Path):
    g = Graph()
    g.parse(str(path), format="turtle")
    return g


def ns_of(iri: str) -> str:
    # namespace = up to and including last '#' or last '/' segment boundary
    if "#" in iri:
        return iri.rsplit("#", 1)[0] + "#"
    # last path segment
    idx = iri.rfind("/")
    if idx != -1:
        return iri[: idx + 1]
    return iri


def has_label_en(graph: Graph, subject) -> bool:
    for o in graph.objects(subject, LABEL):
        if getattr(o, "language", None) == "en":
            return True
    # fall back to any label
    return any(True for _ in graph.objects(subject, LABEL))


def has_definition(graph: Graph, subject) -> bool:
    return any(True for _ in graph.objects(subject, DEFINITION))


def has_is_defined_by(graph: Graph, subject) -> bool:
    return any(True for _ in graph.objects(subject, IS_DEFINED_BY))


def inventory(input_dir: Path, out_dir: Path):
    files = sorted(input_dir.glob("*.ttl"))
    out_dir.mkdir(parents=True, exist_ok=True)

    per_file = []
    total_triples = 0
    all_graph = Graph()

    classes = set()
    obj_props = set()
    data_props = set()
    ann_props = set()
    individuals = set()
    ontologies = []

    imports = []
    prefixes_global = set()

    ns_counter = Counter()

    # annotation coverage accumulators
    coverage = {
        "class": {"total": 0, "label_en": 0, "definition": 0, "isDefinedBy": 0},
        "object_property": {"total": 0, "label_en": 0, "definition": 0, "isDefinedBy": 0},
        "data_property": {"total": 0, "label_en": 0, "definition": 0, "isDefinedBy": 0},
        "annotation_property": {"total": 0, "label_en": 0, "definition": 0, "isDefinedBy": 0},
    }

    def bump_coverage(kind, subj, g):
        coverage[kind]["total"] += 1
        if has_label_en(g, subj):
            coverage[kind]["label_en"] += 1
        if has_definition(g, subj):
            coverage[kind]["definition"] += 1
        if has_is_defined_by(g, subj):
            coverage[kind]["isDefinedBy"] += 1

    for path in files:
        g = parse_file(path)
        triples = len(g)
        total_triples += triples
        all_graph += g

        # prefixes
        file_prefixes = {}
        for prefix, ns in g.namespaces():
            file_prefixes[prefix] = str(ns)
            prefixes_global.add((prefix, str(ns)))

        # imports
        file_imports = []
        for s in g.subjects(RDF.type, OWL_ONTOLOGY):
            ontologies.append(str(s))
            for imp in g.objects(s, OWL.imports):
                file_imports.append(str(imp))
                imports.append({"ontology": str(s), "import": str(imp), "file": path.name})

        # classes
        file_classes = []
        for s in g.subjects(RDF.type, OWL_CLASS):
            if isinstance(s, URIRef):
                classes.add(str(s))
                file_classes.append(str(s))
                bump_coverage("class", s, g)
        # object props
        file_obj = []
        for s in g.subjects(RDF.type, OWL_OBJECT_PROPERTY):
            if isinstance(s, URIRef):
                obj_props.add(str(s))
                file_obj.append(str(s))
                bump_coverage("object_property", s, g)
        # data props
        file_data = []
        for s in g.subjects(RDF.type, OWL_DATA_PROPERTY):
            if isinstance(s, URIRef):
                data_props.add(str(s))
                file_data.append(str(s))
                bump_coverage("data_property", s, g)
        # annotation props
        file_ann = []
        for s in g.subjects(RDF.type, OWL_ANNOTATION_PROPERTY):
            if isinstance(s, URIRef):
                ann_props.add(str(s))
                file_ann.append(str(s))
                bump_coverage("annotation_property", s, g)
        # individuals
        file_inds = []
        for s in g.subjects(RDF.type, OWL_NAMED_INDIVIDUAL):
            if isinstance(s, URIRef):
                individuals.add(str(s))
                file_inds.append(str(s))

        # namespace usage for this file
        file_ns = Counter()
        for s, p, o in g:
            for node in (s, p, o):
                if isinstance(node, URIRef):
                    file_ns[ns_of(str(node))] += 1
                    ns_counter[ns_of(str(node))] += 1

        per_file.append({
            "file": path.name,
            "path": str(path),
            "format": "Turtle",
            "serialization": "text/turtle",
            "triples": triples,
            "prefixes": file_prefixes,
            "ontology_iris": ontologies[-1:] if False else [str(s) for s in g.subjects(RDF.type, OWL_ONTOLOGY)],
            "imports": file_imports,
            "counts": {
                "classes": len(file_classes),
                "object_properties": len(file_obj),
                "data_properties": len(file_data),
                "annotation_properties": len(file_ann),
                "named_individuals": len(file_inds),
            },
            "namespace_usage": dict(sorted(file_ns.items())),
        })

    # namespace usage global
    namespace_usage = dict(sorted(ns_counter.items()))

    # ontology-level metadata check
    onto_meta = []
    for s in all_graph.subjects(RDF.type, OWL_ONTOLOGY):
        meta = {
            "iri": str(s),
            "labels": [str(o) for o in all_graph.objects(s, RDFS.label)],
            "title": [str(o) for o in all_graph.objects(s, DCTERMS.title)],
            "description": [str(o) for o in all_graph.objects(s, DCTERMS.description)],
            "license": [str(o) for o in all_graph.objects(s, DCTERMS.license)],
            "version_iri": [str(o) for o in all_graph.objects(s, OWL.versionIRI)],
            "version_info": [str(o) for o in all_graph.objects(s, OWL.versionInfo)],
            "created": [str(o) for o in all_graph.objects(s, DCTERMS.created)],
            "modified": [str(o) for o in all_graph.objects(s, DCTERMS.modified)],
            "creator": [str(o) for o in all_graph.objects(s, DCTERMS.creator)],
            "imports": [str(o) for o in all_graph.objects(s, OWL.imports)],
        }
        onto_meta.append(meta)

    result = {
        "generated_at": None,
        "input_dir": str(input_dir),
        "files": per_file,
        "totals": {
            "files": len(files),
            "triples": total_triples,
            "classes": len(classes),
            "object_properties": len(obj_props),
            "data_properties": len(data_props),
            "annotation_properties": len(ann_props),
            "named_individuals": len(individuals),
            "ontologies": len(ontologies),
            "imports": len(imports),
        },
        "distinct": {
            "classes": sorted(classes),
            "object_properties": sorted(obj_props),
            "data_properties": sorted(data_props),
            "annotation_properties": sorted(ann_props),
            "named_individuals": sorted(individuals),
        },
        "imports": imports,
        "prefixes": sorted([{"prefix": p, "namespace": n} for p, n in prefixes_global], key=lambda x: x["prefix"]),
        "namespace_usage": namespace_usage,
        "annotation_coverage": coverage,
        "ontology_metadata": onto_meta,
    }

    # generated_at
    import datetime
    result["generated_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()

    json_path = out_dir / "inventory.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    # markdown summary
    md_path = out_dir / "inventory.md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("# Ontology Inventory\n\n")
        f.write(f"Generated: {result['generated_at']}\n\n")
        f.write(f"Input directory: `{input_dir}`\n\n")
        f.write("## Files\n\n")
        f.write("| File | Triples | Classes | Object props | Data props | Annotation props | Individuals |\n")
        f.write("|---|---:|---:|---:|---:|---:|---:|\n")
        for pf in per_file:
            c = pf["counts"]
            f.write(f"| {pf['file']} | {pf['triples']} | {c['classes']} | {c['object_properties']} | {c['data_properties']} | {c['annotation_properties']} | {c['named_individuals']} |\n")
        f.write("\n## Totals\n\n")
        t = result["totals"]
        f.write(f"- Files: {t['files']}\n")
        f.write(f"- Triples: {t['triples']}\n")
        f.write(f"- Classes: {t['classes']}\n")
        f.write(f"- Object properties: {t['object_properties']}\n")
        f.write(f"- Data properties: {t['data_properties']}\n")
        f.write(f"- Annotation properties: {t['annotation_properties']}\n")
        f.write(f"- Named individuals: {t['named_individuals']}\n")
        f.write(f"- Ontologies: {t['ontologies']}\n")
        f.write(f"- Imports: {t['imports']}\n\n")
        f.write("## Prefixes\n\n")
        for pr in result["prefixes"]:
            f.write(f"- `{pr['prefix']}`: `{pr['namespace']}`\n")
        f.write("\n## Imports\n\n")
        for imp in imports:
            f.write(f"- {imp['ontology']} -> {imp['import']} ({imp['file']})\n")
        f.write("\n## Annotation coverage\n\n")
        f.write("| Kind | Total | label(en) | skos:definition | rdfs:isDefinedBy |\n")
        f.write("|---|---:|---:|---:|---:|\n")
        for kind, cov in coverage.items():
            f.write(f"| {kind} | {cov['total']} | {cov['label_en']} | {cov['definition']} | {cov['isDefinedBy']} |\n")
        f.write("\n## Namespace usage (triples touched)\n\n")
        for ns, cnt in namespace_usage.items():
            f.write(f"- `{ns}`: {cnt}\n")
        f.write("\n## Ontology metadata\n\n")
        for m in onto_meta:
            f.write(f"### {m['iri']}\n")
            for k in ["title", "description", "license", "version_iri", "version_info", "created", "modified", "creator"]:
                f.write(f"- {k}: {m[k]}\n")
            f.write(f"- imports: {m['imports']}\n")
        f.write("\n")

    print(f"Wrote {json_path} and {md_path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="ontology", help="input directory with .ttl files")
    parser.add_argument("--out", default="reports/ontology", help="output directory")
    args = parser.parse_args()
    inventory(Path(args.input), Path(args.out))


if __name__ == "__main__":
    main()

