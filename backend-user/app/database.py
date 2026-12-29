from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase
from app.config import DATABASE_URL

from sqlalchemy.orm import sessionmaker


engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass