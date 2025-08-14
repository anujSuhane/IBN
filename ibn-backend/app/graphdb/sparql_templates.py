def get_intent_by_id_query(intent_id: str) -> str:
    return f"""
    PREFIX ex: <http://example.org/tio#>
    SELECT ?name ?intentType ?enterpriseId ?status
    WHERE {{
        ?s a ex:Intent ;
           ex:name ?name ;
           ex:intentType ?intentType ;
           ex:enterpriseId ?enterpriseId ;
           ex:status ?status .
        FILTER CONTAINS(STR(?s), "{intent_id}")
    }}
    """


def delete_intent_query(intent_id: str) -> str:
    return f"""
    PREFIX ex: <http://example.org/tio#>
    DELETE {{
        ?intent ?p ?o .
        ?char ?cp ?co .
    }}
    WHERE {{
        ?intent a ex:Intent ;
                ?p ?o ;
                ex:hasCharacteristic ?char .
        ?char ?cp ?co .
        FILTER(str(?intent) = "http://example.org/tio#{intent_id}")
    }}
    """
