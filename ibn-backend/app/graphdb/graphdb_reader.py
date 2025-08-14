from rdflib import Graph, Namespace, RDF
import requests
import os
from dotenv import load_dotenv

load_dotenv()

GRAPHDB_URL = os.getenv("GRAPHDB_URL")  # e.g., http://172.17.42.21:7200/repositories/intents
EX = Namespace("http://example.org/tio#")

def get_rdf_by_intent_id(intent_id: str) -> Graph:
    query = f"""
        PREFIX ex: <{EX}>
        CONSTRUCT {{
            ?intent ?p ?o .
            ?char ?cp ?co .
        }}
        WHERE {{
            ?intent a ex:Intent ;
                    ?p ?o ;
                    ex:hasCharacteristic ?char .
            ?char ?cp ?co .
            FILTER(CONTAINS(STR(?intent), "{intent_id}"))
        }}
        """

    response = requests.post(
        GRAPHDB_URL,
        data=query,
        headers={
            "Content-Type": "application/sparql-query",
            "Accept": "application/ld+json"
        }
    )

    response.raise_for_status()

    g = Graph()
    g.parse(data=response.text, format="json-ld")
    return g

def get_all_rdf_intents() -> Graph:
    query = f"""
    PREFIX ex: <{EX}>
    CONSTRUCT {{
        ?intent ?p ?o .
        ?char ?cp ?co .
    }}
    WHERE {{
        ?intent a ex:Intent ;
                ?p ?o ;
                ex:hasCharacteristic ?char .
        ?char ?cp ?co .
    }}
    """

    response = requests.post(
        GRAPHDB_URL,
        data=query,
        headers={
            "Content-Type": "application/sparql-query",
            "Accept": "application/ld+json"
        }
    )
    response.raise_for_status()

    full_graph = Graph()
    full_graph.parse(data=response.text, format="json-ld")
    return full_graph
