#!/usr/bin/env python3
"""Report mapping coverage for ESRS datapoints."""
import argparse, csv, glob, os
import rdflib
from rdflib import OWL, RDF

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--csv', default='ontology/mappings/esrs-datapoints.csv')
    parser.add_argument('--ontology', default='ontology')
    parser.add_argument('--out', default='reports/ontology/mapping-coverage.md')
    args=parser.parse_args()

    rows=list(csv.DictReader(open(args.csv)))
    mapped=[r for r in rows if r.get('mapping_status')=='mapped']
    partial=[r for r in rows if r.get('mapping_status')=='partial']
    missing=[r for r in rows if r.get('mapping_status')=='missing']

    # duplicate mappings: same esrs_datapoint_id mapped to multiple iris
    seen={}
    dup=[]
    for r in rows:
        seen.setdefault(r.get('esrs_datapoint_id'),[]).append(r.get('esgont_iri'))
    for k,v in seen.items():
        if len(set(v))>1 and k:
            dup.append((k,v))

    # ontology terms (classes+props) without mapping
    g=rdflib.Graph()
    for f in glob.glob(os.path.join(args.ontology,'*.ttl'))+glob.glob(os.path.join(args.ontology,'modules','*.ttl')):
        g.parse(f, format='turtle')
    terms=set()
    for t in [OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty]:
        for s in g.subjects(RDF.type, t):
            if isinstance(s, rdflib.URIRef) and 'annasvijaya.com/ontology' in str(s):
                terms.add(str(s))
    mapped_iris={r.get('esgont_iri') for r in rows if r.get('esgont_iri')}
    unmapped=sorted(terms-mapped_iris)

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out,'w') as f:
        f.write('# Mapping coverage report\n\n')
        f.write(f'- Total mapping rows: {len(rows)}\n')
        f.write(f'- Mapped: {len(mapped)}\n')
        f.write(f'- Partial: {len(partial)}\n')
        f.write(f'- Missing: {len(missing)}\n')
        f.write(f'- Duplicate mappings: {len(dup)}\n')
        f.write(f'- Ontology terms: {len(terms)}\n')
        f.write(f'- Ontology terms without mapping: {len(unmapped)}\n\n')
        if dup:
            f.write('## Duplicate mappings\n')
            for k,v in dup:
                f.write(f'- {k}: {v}\n')
        f.write('## Ontology terms without mapping (first 50)\n')
        for t in unmapped[:50]:
            f.write(f'- {t}\n')
    print(f'Wrote {args.out}')

if __name__=='__main__':
    main()
PY
chmod +x scripts/ontology/mapping_coverage.py
python3 scripts/ontology/mapping_coverage.py && head -20 reports/ontology/mapping-coverage.md