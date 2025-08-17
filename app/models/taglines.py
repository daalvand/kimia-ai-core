from typing import List, Optional
from pydantic import BaseModel, Field
from app.models.brand_model import BrandModel
from app.models.common import Tokens, AiModel


class GenerateTaglinesMeta(BaseModel):
    refine: str = Field(
        None,
        description="Refinement text used for tagline generation",
        examples=["Focus on sustainability and creativity"],
    )
    billing_info: Tokens


class GenerateTaglinesResponse(BaseModel):
    meta: GenerateTaglinesMeta
    data: List[str] = Field(..., description="List of generated taglines")


class TaglinesRequest(BaseModel):
    brand_model: Optional[BrandModel] = Field(None, description="Brand Model")
    refine: Optional[str] = Field(
        None,
        description="Refinement text to adjust the generated taglines",
        examples=["Focus on sustainability and creativity"],
    )
    number: int = Field(1, gt=0, description="Number of taglines to generate", examples=[2])
    ai_model: AiModel = Field(None, description="AI Model", examples=[AiModel.OPENAI_GPT_4O_MINI])
