from app.models.intent_sql_model import IntentDB
from app.db.database import SessionLocal
from ..models.intent_model import Intent
from pydantic import ValidationError
from ..utils.serializer import serialize_intent
from app.utils.json_to_rdf import convert_intent_json_to_rdf
from app.utils.shacl_validator import validate_rdf
from app.graphdb.rdf_store import store_rdf_to_graphdb
from app.graphdb.rdf_query import run_sparql_query
from app.graphdb.sparql_templates import get_intent_by_id_query
from app.graphdb.graphdb_reader import get_rdf_by_intent_id, get_all_rdf_intents
from app.utils.serializer import serialize_rdf_graph
from app.utils.serializer import serialize_rdf_graph_list
from app.graphdb.rdf_query import run_sparql_query, run_update_query
from app.graphdb.sparql_templates import delete_intent_query
import uuid

class IntentService:
    def __init__(self):
        self.db = SessionLocal()

    def create_intent(self, data):
        try:
            # Step 1: Validate with Pydantic (JSON Schema)
            validated = Intent(**data)
            intent_id = f"INTENT-{uuid.uuid4().hex[:6]}"
            # Step 2: Convert JSON to RDF Graph
            rdf_graph = convert_intent_json_to_rdf(data, intent_id)

            # Step 3: SHACL Validation
            conforms, report_text = validate_rdf(rdf_graph)
            if not conforms:
                return {
                    "status": "error",
                    "message": "SHACL validation failed",
                    "details": report_text
                }, 422

            # Step 4: Store intent in SQL DB
            
            intent_db = IntentDB(
                id=intent_id,
                name=validated.name,
                intent_type=validated.intentType,
                enterprise_id=validated.enterpriseId,
                status="acknowledged",
                characteristics=[c.dict() for c in validated.characteristic]
            )

            self.db.add(intent_db)
            self.db.commit()
            self.db.refresh(intent_db)

            # Step 5: Store RDF in GraphDB
            try:
                store_rdf_to_graphdb(rdf_graph)
            except Exception as e:
                # Optional: rollback SQL if you want atomic operation
                return {
                    "status": "error",
                    "message": f"GraphDB store failed: {str(e)}"
                }, 500

            # Success Response
            return {
                "intentId": intent_db.id,
                "status": intent_db.status
            }, 202

        except ValidationError as e:
            return {
                "status": "error",
                "message": "Pydantic validation failed",
                "errors": e.errors()
            }, 422

        except Exception as e:
            return {
                "status": "error",
                "message": str(e)
            }, 500


    def get_intent_by_id(self, intent_id):
        
        rdf_graph = get_rdf_by_intent_id(intent_id)
        print(f"Fetched {len(rdf_graph)} triples for intent ID: {intent_id}")
        if rdf_graph and len(rdf_graph) > 0:
            return serialize_rdf_graph(rdf_graph, intent_id)
        return None

    def get_all_intents(self):
        # Get list of RDF graphs from GraphDB
        rdf_graphs = get_all_rdf_intents()
        return serialize_rdf_graph_list(rdf_graphs)

    def update_intent(self, intent_id, data):
            # Fetch existing RDF and update
            from app.models.intent_model import Intent  # Avoid circular import

            # Merge existing intent with new data
            existing = self.get_intent_by_id(intent_id)
            if not existing:
                return None

            merged = existing.copy()
            merged.update(data)

            try:
                validated = Intent(**merged)
            except ValidationError as e:
                raise e

            # Convert to RDF
            rdf_graph = convert_intent_json_to_rdf(merged, intent_id)

            # SHACL validation
            conforms, report = validate_rdf(rdf_graph)
            if not conforms:
                return {
                    "status": "error",
                    "message": "SHACL validation failed",
                    "details": report
                }, 422

            # Delete old triples
            delete_query = delete_intent_query(intent_id)
            run_update_query(delete_query)

            # Store updated RDF
            store_rdf_to_graphdb(rdf_graph)
            merged["status"] = "updated"
            return serialize_rdf_graph(rdf_graph, intent_id)  # You may use `serialize_rdf_graph` if needed

    def delete_intent(self, intent_id):
        print(f"Deleting intent with ID: {intent_id}")
        query = delete_intent_query(intent_id)
        try:
            run_update_query(query)
            return True
        except Exception as e:
            print(f"Delete failed: {str(e)}")
            return False