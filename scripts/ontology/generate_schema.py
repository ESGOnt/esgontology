#!/usr/bin/env python3
"""Generate extraction schema JSON for a disclosure requirement from ontology + mappings."""
import argparse, csv, json, os
import rdflib

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--disclosure', default='E1-6')
    parser.add_argument('--mapping', default='ontology/mappings/esrs-datapoints.csv')
    parser.add_argument('--out', default='reports/ontology/extraction-schema.json')
    args=parser.parse_args()
    rows=[]
    if os.path.exists(args.mapping):
        with open(args.mapping, newline='') as f:
            rows=[r for r in csv.DictReader(f) if r.get('disclosure_requirement')==args.disclosure]
    schema={"disclosure_requirement": args.disclosure, "datapoints": rows}
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out,'w') as f:
        json.dump(schema, f, indent=2)
    print(f"Wrote {args.out} with {len(rows)} datapoints")

if __name__=='__main__':
    main()

