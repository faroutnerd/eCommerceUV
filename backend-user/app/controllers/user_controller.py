from flask import Blueprint, request
from app.schemas.user_schema import user_schema
from app.services import user_service

user_bp = Blueprint("users", __name__)

@user_bp.post("/users")
def create_user():
    data = user_schema.load(request.get_json(silent=True) or {})
    return user_schema.dump(user_service.register_user(data)), 201