from sqlalchemy import text
from app.database import engine

def ping_database():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))