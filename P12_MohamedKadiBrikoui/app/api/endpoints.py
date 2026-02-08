from flask import Blueprint, jsonify
import logging

# Definimos el Blueprint 'api_bp'
api_bp = Blueprint('api_bp', __name__)

@api_bp.route('/status')
def status():
    logging.info("Solicitud a /api/status")
    return jsonify({"status": "ok"})

@api_bp.route('/ping')
def ping():
    logging.info("Solicitud a /api/ping")
    return jsonify({"response": "pong"})

@api_bp.route('/items')
def items():
    logging.info("Solicitud a /api/items")
    # Devolvemos una lista simulada
    return jsonify(["item1", "item2", "item3"])