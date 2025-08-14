from pyshacl import validate
from rdflib import Graph
from app.utils.json_to_rdf import convert_intent_json_to_rdf  

def validate_rdf(rdf_graph, shacl_path="app/shacl/shacl_shapes.ttl"):
    """
    Validate an RDF graph against SHACL rules.
    """
    shapes_graph = Graph()
    shapes_graph.parse(shacl_path, format="turtle")

    conforms, report_graph, report_text = validate(
        data_graph=rdf_graph,
        shacl_graph=shapes_graph,
        inference='rdfs',
        abort_on_first=False,
        debug=False
    )

    return conforms, report_text

"""
# Sample input
sample_intent = {
    "name": "Private 5G Slice",
    "intentType": "Private5GSlice",
    "enterpriseId": "enterprise-1",
    "characteristic": [
        {"name": "latencyTarget", "value": 10, "valueType": "ms"},
        {"name": "bandwidth", "value": 1000, "valueType": "Mbps"}
    ]
}

rdf_graph = convert_intent_json_to_rdf(sample_intent)  # returns rdflib.Graph

conforms, report = validate_rdf(rdf_graph)
print("Conforms:", conforms)
print(report)

"""
