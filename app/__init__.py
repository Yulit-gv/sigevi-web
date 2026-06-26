from flask import Flask, render_template
from config import Config
import os

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Crear carpetas base si no existen
    os.makedirs(Config.BASE_PATH, exist_ok=True)
    os.makedirs(Config.EMPRESAS_PATH, exist_ok=True)
    os.makedirs(Config.PROYECTOS_PATH, exist_ok=True)
    os.makedirs(Config.PLANTILLAS_PATH, exist_ok=True)
    
    # Registrar blueprints
    from app.routes import empresas, proyectos, reportes, bitacora
    app.register_blueprint(empresas.bp)
    app.register_blueprint(proyectos.bp)
    app.register_blueprint(reportes.bp)
    app.register_blueprint(bitacora.bp)
    
    # Ruta principal
    @app.route('/')
    def index():
        return render_template('index.html')
    
    return app
