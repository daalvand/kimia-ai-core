from typing import List
from pydantic import BaseModel, Field
from app.models.brand_model import BrandModel
from app.models.common import Tokens, PostConfig, AiModel
from typing import Optional


class GenerateFirstCommentMeta(BaseModel):
    post: str = Field(
        ..., description="Original post content", examples=["Check out our new eco-friendly packaging! 🌱"]
    )
    billing_info: Tokens


class GenerateFirstCommentResponse(BaseModel):
    meta: GenerateFirstCommentMeta
    data: List[str] = Field(..., description="List of generated first comments")


class FirstCommentRequest(BaseModel):
    brand_model: Optional[BrandModel] = Field(None, description="Brand Model")
    post: str = Field(
        ...,
        description="Original post content to generate first comments for",
        examples=[
            "Just launched our new sustainable coffee collection! ☕️🌱 We've partnered with local farmers to bring you the finest organic beans while supporting fair trade practices. Every cup you enjoy helps protect our planet and supports communities. What's your favorite way to brew your morning coffee? Share your rituals below! #SustainableCoffee #FairTrade #OrganicBeans #MorningRitual"
        ],
    )
    number: int = Field(1, gt=0, description="Number of first comments to generate", examples=[3])
    post_config: PostConfig = Field(None, description="Configuration for the comment")
    ai_model: AiModel = Field(None, description="AI Model", examples=[AiModel.OPENAI_GPT_4O_MINI])
