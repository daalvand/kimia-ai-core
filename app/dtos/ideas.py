from marshmallow import fields, Schema

from app.dtos.brand_model import BrandModelSchema
from app.dtos.common import TokensSchema, number, user_query


class GenerateIdeasMetaSchema(Schema):
    context = fields.String(
        description="Topic text generated from different sources",
        example="Discover the latest sustainable coffee trends and brewing techniques.",
    )
    user_query = user_query
    knowledge_base_info = fields.String(
        description="Knowledge base information",
        example="Refer to the 'Sustainable Coffee Practices' document for guidelines.",
    )
    billing_info = fields.Nested(TokensSchema, description="Billing information")


class GenerateIdeasResponseSchema(Schema):
    meta = fields.Nested(GenerateIdeasMetaSchema, required=True)
    data = fields.List(
        fields.String, description="List of generated ideas", required=True
    )


class IdeasRequestSchema(Schema):
    brand_model = fields.Nested(
        BrandModelSchema, required=True, description="Brand information"
    )
    user_query = user_query
    refine = fields.String(
        missing=None, description="Refine the query to get new ideas"
    )
    number = number
    context = fields.String(
        missing="☕️ Unwind at Bean & Leaf Café with a cup of freshly brewed coffee and cozy vibes ☕️",
        description="Context generated from different sources",
    )
    journey_type = fields.String(missing="text to text", description="Type of Journey")
