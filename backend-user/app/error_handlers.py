from marshmallow import ValidationError
from app.exceptions import EmailAlreadyExistsError, UserNotFoundError

def register_error_handlers(app):
    @app.errorhandler(ValidationError)
    def invalid_input(error):
        return {"errors": error.messages}, 400

    @app.errorhandler(UserNotFoundError)
    def user_not_found(error):
        return {"error": "User not found"}, 404

    @app.errorhandler(EmailAlreadyExistsError)
    def email_taken(error):
        return {"error": "Email already registered"}, 409