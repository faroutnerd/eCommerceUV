from sqlalchemy.exc import SQLAlchemyError
from app.repositories.health_repository import ping_database

def is_database_up():
    try:
        ping_database()
        return True
    except SQLAlchemyError:
        return False