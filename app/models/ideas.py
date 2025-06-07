from typing import List
from pydantic import BaseModel, Field
from app.models.brand_model import BrandModel
from app.models.common import Tokens


class GenerateIdeasMeta(BaseModel):
    context: str = Field(
        ...,
        description="Topic text generated from different sources",
        example="Discover the latest sustainable coffee trends and brewing techniques.",
    )
    user_query: str = Field(...)
    knowledge_base_info: str = Field(
        ...,
        description="Knowledge base information",
        example="Refer to the 'Sustainable Coffee Practices' document for guidelines.",
    )
    billing_info: Tokens = Field(...)


class GenerateIdeasResponse(BaseModel):
    meta: GenerateIdeasMeta
    data: List[str] = Field(..., description="List of generated ideas")


from typing import Optional
from pydantic import BaseModel, Field
from app.models.brand_model import BrandModel


class IdeasRequest(BaseModel):
    brand_model: Optional[BrandModel] = Field(
        None,
        description="Brand Model"
    )
    context: str = Field(
        ...,
        description="Context generated from different sources",
        example="☕️ Unwind at Bean & Leaf Café with a cup of freshly brewed coffee and cozy vibes ☕️"
    )
    number: int = Field(
        1,
        ge=1,
        description="Number of ideas to generate",
        example=3
    )
    user_query: Optional[str] = Field(
        None,
        description="User's query or prompt for idea generation",
        example="How can we promote our eco-friendly packaging?"
    )
    refine: Optional[str] = Field(
        ...,
        description="Refinement text to adjust the generated ideas",
        example="Focus more on social media channels"
    )
    journey_type: Optional[str] = Field(
        "text to post",
        description="Type of content transformation journey",
        example="text to post"
    )
