from rdflib import Graph, Namespace, URIRef, Literal
from rdflib.namespace import RDF, XSD
from datetime import datetime
# Define the base namespace
EX = Namespace("http://example.org/tio#")

def convert_intent_json_to_rdf(intent_json, intent_id: str):
    """
    Convert validated JSON intent into RDF triples using rdflib.
    """
    g = Graph()
    g.bind("ex", EX)
    g.bind("xsd", XSD)

    now = datetime.utcnow().isoformat()

    # Use the actual intent ID to construct the URI
    intent_uri = URIRef(f"http://example.org/tio#{intent_id}")

    # Add creation and update timestamps
    if 'createdAt' in intent_json:
        created = intent_json['createdAt']
    else:
        created = now

    # Add type and properties
    g.add((intent_uri, RDF.type, EX.Intent))
    g.add((intent_uri, EX.id, Literal(intent_id, datatype=XSD.string)))
    g.add((intent_uri, EX.name, Literal(intent_json['name'], datatype=XSD.string)))
    g.add((intent_uri, EX.intentType, Literal(intent_json['intentType'], datatype=XSD.string)))
    g.add((intent_uri, EX.enterpriseId, Literal(intent_json['enterpriseId'], datatype=XSD.string)))
    g.add((intent_uri, EX.createdAt, Literal(created, datatype=XSD.dateTime)))
    g.add((intent_uri, EX.updatedAt, Literal(now, datatype=XSD.dateTime)))

    # Add characteristics
    for char in intent_json.get('characteristic', []):
        char_node = URIRef(f"{intent_uri}/{char['name']}")
        g.add((intent_uri, EX.hasCharacteristic, char_node))
        g.add((char_node, RDF.type, EX.Characteristic))
        g.add((char_node, EX.name, Literal(char['name'], datatype=XSD.string)))
        g.add((char_node, EX.value, Literal(char['value'], datatype=XSD.float)))
        g.add((char_node, EX.valueType, Literal(char['valueType'], datatype=XSD.string)))

    return g


""" # Uncomment to test the function
sample_intent = {
    "name": "Private 5G Slice",
    "intentType": "Private5GSlice",
    "enterpriseId": "enterprise-1",
    "characteristic": [
        {"name": "latencyTarget", "value": 10, "valueType": "ms"},
        {"name": "bandwidth", "value": 1000, "valueType": "Mbps"}
    ]
}

rdf_graph = convert_intent_json_to_rdf(sample_intent)

# Print as Turtle
print(rdf_graph.serialize(format="turtle"))
"""
