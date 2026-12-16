#!/usr/bin/env bash
set -e
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
for f in ontology/*.ttl ontology/modules/*.ttl; do
    echo "RIOT $f"
    riot --validate "$f"
done
venv/bin/python - <<'PY'
import glob, rdflib
for f in sorted(glob.glob('ontology/*.ttl')+glob.glob('ontology/modules/*.ttl')):
    g = rdflib.Graph()
    g.parse(f, format='turtle')
    print('rdflib OK:', f, len(g), 'triples')
PY
echo "validation complete"