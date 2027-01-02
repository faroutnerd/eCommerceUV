from marshmallow import ValidationError
from werkzeug.exceptions import HTTPException
from ecommerce_common.exceptions import AppError
from ecommerce_common.responses import failure

def register_error_handlers(app):
    @app.errorhandler(AppError)
    def app_error(error):
        return failure(error.message, error.status_code)

    @app.errorhandler(ValidationError)
    def invalid_input(error):
        return failure("Invalid input", 400, error.messages)

    @app.errorhandler(HTTPException)
    def http_error(error):
        return failure(error.description, error.code)