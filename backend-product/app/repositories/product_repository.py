from sqlalchemy import select
from app.models.product import Product

def find_all(session):
    return session.scalars(select(Product).order_by(Product.id)).all()

def find_by_id(session, product_id):
    return session.get(Product, product_id)

def add(session, product):
    session.add(product)

def delete(session, product):
    session.delete(product)