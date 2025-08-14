import requests
import os
from dotenv import load_dotenv

load_dotenv()

GRAPHDB_ENDPOINT = os.getenv("GRAPHDB_URL")

def run_sparql_query(query: str):
    headers = {"Accept": "application/sparql-results+json"}
    response = requests.post(
        GRAPHDB_ENDPOINT,
        data={"query": query},
        headers=headers
    )
    if not response.ok:
        raise Exception(f"GraphDB query failed: {response.text}")
    return response.json()

# graphdb/rdf_query.py

def run_update_query(query: str):
    headers = {
        "Content-Type": "application/sparql-update"
    }
    response = requests.post(
        GRAPHDB_ENDPOINT + "/statements",  
        data=query,
        headers=headers
    )
    if not response.ok:
        raise Exception(f"GraphDB update failed: {response.text}")
