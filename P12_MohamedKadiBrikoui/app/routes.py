from flask import Blueprint
import socket
import logging

# Definimos el Blueprint 'web_bp' para las rutas web normales
web_bp = Blueprint('web_bp', __name__)

@web_bp.route('/')
def index():
    logging.info("Acceso a la pagina principal")
    return "<h1>Bienvenido a la Practica 12</h1><p>Visita /info o /api/ping</p>"

@web_bp.route('/info')
def info():
    logging.info("Solicitud a /info")
    # Obtenemos el nombre del host (útil para ver el ID del contenedor Docker)
    hostname = socket.gethostname()
    return f"<h3>Instancia (Hostname): {hostname}</h3>"