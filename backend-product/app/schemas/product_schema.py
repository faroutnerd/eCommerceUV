from decimal import Decimal
from marshmallow import Schema, fields, validate

class ProductSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=150))
    price = fields.Decimal(required=True, places=2, as_string=True,
                           validate=validate.Range(min=0, max=Decimal("99999999.99")))
    stock = fields.Int(required=True, validate=validate.Range(min=0, max=1_000_000))
    seller_id = fields.Int(required=True, validate=validate.Range(min=1, max=2_147_483_647))
    created_at = fields.DateTime(dump_only=True)

product_schema = ProductSchema()