from rdflib import Graph
import requests
import os
from dotenv import load_dotenv

load_dotenv()


GRAPHDB_ENDPOINT = os.getenv("GRAPHDB_REPO_URL")

def store_rdf_to_graphdb(graph: Graph, graph_uri: str = None):
    data = graph.serialize(format='turtle')
    headers = {"Content-Type": "text/turtle"}

    url = GRAPHDB_ENDPOINT  # now ends with /statements
    if graph_uri:
        url += f"?context={graph_uri}"

    response = requests.post(url, data=data, headers=headers)

    if not response.ok:
        raise Exception(f"GraphDB store failed: {response.status_code} - {response.text}")
