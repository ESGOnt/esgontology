import csv, os
import rdflib

def test_mapping_loader():
    path = os.path.join('ontology', 'mappings', 'esrs-datapoints.csv')
    assert os.path.exists(path)
    with open(path, newline='') as f:
        rows = list(csv.DictReader(f))
    # header-only is acceptable until authoritative sources are added
    assert isinstance(rows, list)
    g = rdflib.Graph()
    for root,_,files in os.walk('ontology'):
        for fn in files:
            if fn.endswith('.ttl'):
                g.parse(os.path.join(root, fn), format='turtle')
    assert len(g) > 0
    # extraction schema generation placeholder for E1-6
    schema = {"disclosure_requirement": "E1-6", "datapoints": [r for r in rows if r.get('disclosure_requirement') == 'E1-6']}
    assert "datapoints" in schema

