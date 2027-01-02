from flask import Blueprint
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

def create_health_blueprint(engine):
    health_bp = Blueprint("health", __name__)

    @health_bp.get("/health")
    def health():
        try:
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
        except SQLAlchemyError:
            return {"status": "DOWN", "database": "DOWN"}, 503
        return {"status": "UP", "database": "UP"}

    return health_bp