from flask import Blueprint, request
from marshmallow import ValidationError
from app.exceptions import EmailAlreadyExistsError
from app.schemas.user_schema import user_schema
from app.services import user_service

user_bp = Blueprint("users", __name__)

@user_bp.post("/users")
def create_user():
    try:
        data = user_schema.load(request.get_json(silent=True) or {})
        user = user_service.register_user(data)
    except ValidationError as error:
        return {"errors": error.messages}, 400
    except EmailAlreadyExistsError:
        return {"error": "Email already registered"}, 409

    return user_schema.dump(user), 201