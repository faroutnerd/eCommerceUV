from flask import Blueprint
from app.services.health_service import is_database_up

health_bp = Blueprint("health", __name__)

@health_bp.get("/health")
def health():
    if is_database_up():
        return {"status": "UP", "database": "UP"}, 200
    return {"status": "DOWN", "database": "DOWN"}, 503