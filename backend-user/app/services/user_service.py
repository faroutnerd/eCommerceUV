from sqlalchemy.exc import IntegrityError
from app.database import SessionLocal
from app.exceptions import EmailAlreadyExistsError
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