from flask import Flask
# from app.controllers.health_controller import health_bp
from app.controllers.product_controller import product_bp
# from app.error_handlers import register_error_handlers
from ecommerce_common.errors import register_error_handlers
from ecommerce_common.health import create_health_blueprint
from app.database import engine

def create_app():
    app = Flask(__name__)
    # app.register_blueprint(health_bp)
    app.register_blueprint(create_health_blueprint(engine))
    app.register_blueprint(product_bp)
    register_error_handlers(app)
    return app

