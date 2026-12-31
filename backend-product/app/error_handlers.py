from marshmallow import ValidationError
from app.exceptions import ProductNotFoundError, SellerNotFoundError, UserServiceUnavailableError

def register_error_handlers(app):
    @app.errorhandler(ValidationError)
    def invalid_input(error):
        return {"errors": error.messages}, 400

    @app.errorhandler(ProductNotFoundError)
    def not_found(error):
        return {"error": "Product not found"}, 404

    @app.errorhandler(SellerNotFoundError)
    def seller_not_found(error):
        return {"error": "Seller does not exist"}, 400

    @app.errorhandler(UserServiceUnavailableError)
    def user_service_down(error):
        return {"error": "User service is unavailable"}, 503