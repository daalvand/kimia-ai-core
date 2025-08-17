from typing import List
from pydantic import BaseModel, Field
from app.models.brand_model import BrandModel
from app.models.common import Tokens, PostConfig, AiModel
from typing import Optional


user_query = Field(
    None,
    description="User's query or prompt for idea generation",
    examples=["How can we promote our eco-friendly packaging?"],
)


class GenerateIdeasMeta(BaseModel):
    context: str = Field(
        ...,
        description="Topic text generated from different sources",
        examples=["Discover the latest sustainable coffee trends and brewing techniques."],
    )
    user_query: str | None = user_query
    billing_info: Tokens
    knowledge_base_info: str = Field(
        ...,
        description="Knowledge base information",
        examples=["Refer to the 'Sustainable Coffee Practices' document for guidelines."],
    )


class GenerateIdeasResponse(BaseModel):
    meta: GenerateIdeasMeta
    data: List[str] = Field(..., description="List of generated ideas")


class IdeasRequest(BaseModel):
    brand_model: Optional[BrandModel] = Field(None, description="Brand Model")
    context: str = Field(
        ...,
        description="Context generated from different sources",
        examples=["☕️ Unwind at Bean & Leaf Café with a cup of freshly brewed coffee and cozy vibes ☕️"],
    )
    post_config: PostConfig = Field(None, description="Configuration for the post")
    number: int = Field(1, gt=0, description="Number of ideas to generate", examples=[2])
    user_query: Optional[str | None] = user_query
    refine: Optional[str | None] = Field(
        None,
        description="Refinement text to adjust the generated ideas",
        examples=["Focus more on social media channels"],
    )
    journey_type: Optional[str] = Field(
        "text to post",
        description="Type of content transformation journey",
        examples=["text to post"],
    )
    ai_model: AiModel = Field(None, description="AI Model", examples=[AiModel.OPENAI_GPT_4O_MINI])
