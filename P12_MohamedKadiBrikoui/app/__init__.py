from flask import Flask
import logging
# Importamos los blueprints que acabamos de crear
from app.api.endpoints import api_bp
from app.routes import web_bp

def create_app():
    app = Flask(__name__)

    # Configuración de Logging
    # Se guardará en la carpeta logs/app.log
    logging.basicConfig(filename='logs/app.log', level=logging.INFO, 
                        format='%(asctime)s %(levelname)s: %(message)s')

    # Registro de Blueprints
    # La API tendrá el prefijo /api (ej: /api/ping)
    app.register_blueprint(api_bp, url_prefix='/api')
    
    # La web estará en la raíz /
    app.register_blueprint(web_bp)

    return app