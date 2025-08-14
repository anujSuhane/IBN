ibn-backend/
├── app/
│   ├── __init__.py
│   ├── config.py
│
│   ├── api/                        # TMF921 REST API Layer
│   │   ├── __init__.py
│   │   └── intent_routes.py
│
│   ├── services/                  # Business logic layer
│   │   ├── __init__.py
│   │   ├── intent_service.py
│   │   ├── parser_service.py
│   │   ├── validator_service.py
│   │   ├── orchestrator_service.py
│   │   └── status_notifier.py
│
│   ├── models/                    # payload schema
│   │   ├── __init__.py
│   │   └── intent_model.py
│
│   ├── graphdb/                   # GraphDB SPARQL connector
│   │   ├── __init__.py
│   │   └── graphdb_client.py
│
│   ├── specdb/                    # Ontology & SHACL validation
│   │   ├── __init__.py
│   │   └── specdb_client.py
│
│   ├── db/                        # (Optional) SQL DB for audit/logs/mock
│   │   ├── __init__.py
│   │   └── mock_db.py
│
│   ├── utils/                     # Utility classes
│   │   ├── __init__.py
│   │   ├── jsonld_utils.py
│   │   ├── rdf_utils.py
│   │   └── logger.py
│
├── tests/                         # Unit/Integration tests
│   ├── __init__.py
│   └── test_intent.py
│
├── run.py                         # Flask entrypoint
├── requirements.txt
├── README.md
└── .env  



Pydantic:  library uses to define "schemas" or "models" that enforce correct data formats and types — especially useful in API development, configuration loading, and data validation tasks.

sqlalchemy: used for database integration

rdflib: use to create RDF from the POSTed intent JSON.
pySHACL: to validate RDF against constraints defined in SHACL