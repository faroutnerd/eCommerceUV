from flask import Flask
from app.controllers.health_controller import health_bp
from app.controllers.product_controller import product_bp
from app.error_handlers import register_error_handlers

def create_app():
    app = Flask(__name__)
    app.register_blueprint(health_bp)
    app.register_blueprint(product_bp)
    register_error_handlers(app)
    return app