from marshmallow import ValidationError
from app.exceptions import ProductNotFoundError

def register_error_handlers(app):
    @app.errorhandler(ValidationError)
    def invalid_input(error):
        return {"errors": error.messages}, 400

    @app.errorhandler(ProductNotFoundError)
    def not_found(error):
        return {"error": "Product not found"}, 404