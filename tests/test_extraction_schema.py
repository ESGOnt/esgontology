import json, os, subprocess, sys

def test_extraction_schema_generation():
    subprocess.run([sys.executable, 'scripts/ontology/generate_schema.py', '--disclosure', 'E1-6'], check=True)
    assert os.path.exists('reports/ontology/extraction-schema.json')
    data = json.load(open('reports/ontology/extraction-schema.json'))
    assert data['disclosure_requirement'] == 'E1-6'

