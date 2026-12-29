from sqlalchemy import select
from app.models.user import User

def find_by_email(session, email):
    return session.scalar(select(User).where(User.email == email))

def add(session, user):
    session.add(user)

def find_by_id(session, user_id):
    return session.get(User, user_id)

def delete(session, user):
    session.delete(user)