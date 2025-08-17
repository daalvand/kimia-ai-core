from typing import List, Optional
from pydantic import BaseModel, Field
from app.models.brand_model import BrandModel
from app.models.common import Tokens, PostConfig, AiModel


class GenerateCaptionsMeta(BaseModel):
    context: str = Field(..., description="Topic text generated from different sources", examples=["Voting in Germany"])
    ideas: List[str] = Field(
        ...,
        description="List of ideas used for caption generation",
        examples=[["🗳️ Did you know? Voting is a powerful way to shape the future."]],
    )
    journey_type: str = Field(
        "text to post", description="Type of content transformation journey", examples=["text to post"]
    )
    billing_info: Tokens


class GenerateCaptionsResponse(BaseModel):
    meta: GenerateCaptionsMeta
    data: List[str] = Field(..., description="List of generated captions")


class CaptionsRequest(BaseModel):
    brand_model: Optional[BrandModel] = Field(None, description="Brand Model")
    context: str = Field(..., description="Context for the post", examples=["Voting in Germany"])
    knowledge_base_info: str = Field(
        None,
        description="Knowledge base information",
        examples=["Refer to the 'Sustainable Coffee Practices' document for guidelines."],
    )
    refine: str = Field(
        None,
        description="Refinement text to adjust the generated captions",
        examples=["Focus more on social media engagement"],
    )
    journey_type: str = Field("text to post", description="Type of Journey", examples=["text to post"])
    ideas: List[str] = Field(
        ...,
        min_length=1,
        description="List of ideas to generate captions from (must have at least one idea)",
        examples=[["🗳️ Did you know? Voting is a powerful way to shape the future."]],
    )
    number: int = Field(1, gt=0, description="Number of results (min 1)", examples=[2])
    post_config: PostConfig = Field(None, description="Configuration for the post")
    ai_model: AiModel = Field(None, description="AI Model", examples=[AiModel.OPENAI_GPT_4O_MINI])
