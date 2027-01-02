from flask import Blueprint, request
from app.schemas.product_schema import product_schema
from app.services import product_service
from ecommerce_common.responses import success

product_bp = Blueprint("products", __name__)

def read_body():
    return product_schema.load(request.get_json(silent=True) or {})

@product_bp.get("/products")
def get_products():
    return product_schema.dump(product_service.get_products(), many=True)

@product_bp.get("/products/<int:product_id>")
def get_product(product_id):
    return product_schema.dump(product_service.get_product(product_id))

@product_bp.post("/products")
def create_product():
    return product_schema.dump(product_service.create_product(read_body())), 201

@product_bp.put("/products/<int:product_id>")
def update_product(product_id):
    return product_schema.dump(product_service.update_product(product_id, read_body()))

@product_bp.delete("/products/<int:product_id>")
def delete_product(product_id):
    product_service.delete_product(product_id)
    return "", 204