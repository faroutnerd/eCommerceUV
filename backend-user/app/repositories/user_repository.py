from sqlalchemy import select
from app.models.user import User

def find_by_email(session, email):
    return session.scalar(select(User).where(User.email == email))

def add(session, user):
    session.add(user)