
from rdflib import Namespace, URIRef, Literal
from rdflib.graph import Graph
from rdflib.namespace import RDF

def serialize_intent(intent):
    return {
        "id": intent.id,
        "name": intent.name,
        "intentType": intent.intent_type,
        "enterpriseId": intent.enterprise_id,
        "characteristic": intent.characteristics,
        "status": intent.status,
        "createdAt": intent.created_at.isoformat() if intent.created_at else None,
        "updatedAt": intent.updated_at.isoformat() if intent.updated_at else None
    }



EX = Namespace("http://example.org/tio#")


def serialize_rdf_graph(graph: Graph, intent_id: str = None):
    """
    Convert an RDFLib Graph representing a single intent into a dictionary.
    """
    result = {}
    for subj in graph.subjects(RDF.type, EX.Intent):
        result["id"] = intent_id or subj.split("#")[-1]
        result["name"] = str(graph.value(subj, EX.name))
        result["intentType"] = str(graph.value(subj, EX.intentType))
        result["enterpriseId"] = str(graph.value(subj, EX.enterpriseId))
        result["status"] = str(graph.value(subj, EX.status))
        result["createdAt"] = str(graph.value(subj, EX.createdAt))
        result["updatedAt"] = str(graph.value(subj, EX.updatedAt))

        characteristics = []
        for char in graph.objects(subj, EX.hasCharacteristic):
            char_obj = {
                "name": str(graph.value(char, EX.name)),
                "value": float(graph.value(char, EX.value)),
                "valueType": str(graph.value(char, EX.valueType))
            }
            characteristics.append(char_obj)

        result["characteristic"] = characteristics
        break

    return result



def serialize_rdf_graph_list(graph: Graph):
    """
    Parse RDFLib Graph of multiple intents into a list of JSON dicts.
    """
    intents = []
    seen = set()

    for subj in graph.subjects(RDF.type, EX.Intent):
        if subj in seen:
            continue
        seen.add(subj)

        intent_data = {
            "id": subj.split("#")[-1],
            "name": str(graph.value(subj, EX.name)),
            "intentType": str(graph.value(subj, EX.intentType)),
            "enterpriseId": str(graph.value(subj, EX.enterpriseId)),
        }

        # Collect characteristics
        characteristics = []
        for char in graph.objects(subject=subj, predicate=EX.hasCharacteristic):
            char_obj = {
                "name": str(graph.value(char, EX.name)),
                "value": float(graph.value(char, EX.value)),
                "valueType": str(graph.value(char, EX.valueType))
            }
            characteristics.append(char_obj)

        intent_data["characteristic"] = characteristics
        intents.append(intent_data)

    return intents
