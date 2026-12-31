from app.database import SessionLocal
from app.exceptions import ProductNotFoundError
from app.models.product import Product
from app.repositories import product_repository

from app.clients import user_client

def _find_or_fail(session, product_id):
    product = product_repository.find_by_id(session, product_id)
    if product is None:
        raise ProductNotFoundError()
    return product

def get_products():
    with SessionLocal() as session:
        return product_repository.find_all(session)

def get_product(product_id):
    with SessionLocal() as session:
        return _find_or_fail(session, product_id)

def create_product(data):
    user_client.ensure_user_exists(data["seller_id"])
    with SessionLocal() as session:
        product = Product(**data)
        product_repository.add(session, product)
        session.commit()
        session.refresh(product)
        return product

def update_product(product_id, data):
    user_client.ensure_user_exists(data["seller_id"])
    with SessionLocal() as session:
        product = _find_or_fail(session, product_id)
        for key, value in data.items():
            setattr(product, key, value)
        session.commit()
        session.refresh(product)
        return product

def delete_product(product_id):
    with SessionLocal() as session:
        product = _find_or_fail(session, product_id)
        product_repository.delete(session, product)
        session.commit()