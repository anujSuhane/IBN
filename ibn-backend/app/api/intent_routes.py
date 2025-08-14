from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from ..services.intent_service import IntentService

intent_bp = Blueprint('intent', __name__)
intent_service = IntentService()

# POST /intent
@intent_bp.route('/intent', methods=['POST'])
def create_intent():
    try:
        result = intent_service.create_intent(request.json)
        return jsonify(result), 202
    except ValidationError as e:
        return jsonify({
            "status": "error",
            "message": "Validation failed",
            "errors": e.errors()
        }), 422
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

# GET /intent
@intent_bp.route('/intent', methods=['GET'])
def get_all_intents():
    try:
        intents = intent_service.get_all_intents()
        return jsonify(intents), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# GET /intent/<id>
@intent_bp.route('/intent/<intent_id>', methods=['GET'])
def get_intent_by_id(intent_id):
    intent = intent_service.get_intent_by_id(intent_id)
    if intent:
        return jsonify(intent), 200
    return jsonify({'error': 'Intent not found'}), 404

@intent_bp.route('/intent/<intent_id>', methods=['PATCH'])
def update_intent(intent_id):
    try:
        data = request.get_json()
        updated = intent_service.update_intent(intent_id, data)
        if updated:
            return jsonify(updated), 200
        return jsonify({'error': 'Intent not found'}), 404
    except ValidationError as e:
        return jsonify({
            "status": "error",
            "message": "Validation failed",
            "errors": e.errors()
        }), 422
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500


# DELETE /intent/<id>
@intent_bp.route('/intent/<intent_id>', methods=['DELETE'])
def delete_intent(intent_id):
    if intent_service.delete_intent(intent_id):
        return jsonify({'message': 'Intent deleted'}), 200
    return jsonify({'error': 'Intent not found'}), 404
