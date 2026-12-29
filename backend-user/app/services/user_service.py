from sqlalchemy.exc import IntegrityError
from app.database import SessionLocal
from app.exceptions import EmailAlreadyExistsError, UserNotFoundError
from app.models.user import User
from app.repositories import user_repository

def register_user(data):
    with SessionLocal() as session:
        if user_repository.find_by_email(session, data["email"]):
            raise EmailAlreadyExistsError()

        user = User(name=data["name"], email=data["email"])
        user_repository.add(session, user)
        try:
            session.commit()
        except IntegrityError:
            raise EmailAlreadyExistsError()

        session.refresh(user)
        return user

def _find_or_fail(session, user_id):
    user = user_repository.find_by_id(session, user_id)
    if user is None:
        raise UserNotFoundError()
    return user

def get_user(user_id):
    with SessionLocal() as session:
        return _find_or_fail(session, user_id)

def update_user(user_id, data):
    with SessionLocal() as session:
        user = _find_or_fail(session, user_id)
        user.name = data["name"]
        user.email = data["email"]
        try:
            session.commit()
        except IntegrityError:
            raise EmailAlreadyExistsError()
        session.refresh(user)
        return user

def delete_user(user_id):
    with SessionLocal() as session:
        user = _find_or_fail(session, user_id)
        user_repository.delete(session, user)
        session.commit()