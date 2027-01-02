from flask import Blueprint, request
from app.schemas.user_schema import user_schema
from app.services import user_service
from ecommerce_common.responses import success
user_bp = Blueprint("users", __name__)

@user_bp.post("/users")
def create_user():
    data = user_schema.load(request.get_json(silent=True) or {})
    return user_schema.dump(user_service.register_user(data)), 201

@user_bp.get("/users/<int:user_id>")
def get_user(user_id):
    return user_schema.dump(user_service.get_user(user_id))

@user_bp.put("/users/<int:user_id>")
def update_user(user_id):
    data = user_schema.load(request.get_json(silent=True) or {})
    return user_schema.dump(user_service.update_user(user_id, data))

@user_bp.delete("/users/<int:user_id>")
def delete_user(user_id):
    user_service.delete_user(user_id)
    return "", 204