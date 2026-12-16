import glob, os
import rdflib
from pyshacl import validate

SHAPES = ['shacl/common.shapes.ttl', 'shacl/e1.shapes.ttl', 'shacl/s1.shapes.ttl']

def load_shapes():
    g = rdflib.Graph()
    for s in SHAPES:
        g.parse(s, format='turtle')
    return g

SHAPES_GRAPH = load_shapes()

def test_valid_fixtures():
    for path in glob.glob('shapes/tests/valid/**/*.ttl', recursive=True):
        data = rdflib.Graph()
        data.parse(path, format='turtle')
        conforms, _, _ = validate(data, shacl_graph=SHAPES_GRAPH, ont_graph=None)
        assert conforms, f"Expected conform: {path}"

def test_invalid_fixtures():
    for path in glob.glob('shapes/tests/invalid/**/*.ttl', recursive=True):
        data = rdflib.Graph()
        data.parse(path, format='turtle')
        conforms, _, _ = validate(data, shacl_graph=SHAPES_GRAPH, ont_graph=None)
        assert not conforms, f"Expected non-conform: {path}"

