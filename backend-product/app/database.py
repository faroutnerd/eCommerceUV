from ecommerce_common.database import Base, create_database
from app.config import DATABASE_URL

engine, SessionLocal = create_database(DATABASE_URL)