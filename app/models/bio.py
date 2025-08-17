from typing import List
from pydantic import BaseModel, Field, ConfigDict

from app.models.brand_model import BrandModel
from app.models.common import Tokens, AiModel


class BioRequest(BaseModel):
    brand_model: BrandModel
    refine: str = Field(
        None, description="Refine the prompt/idea", examples=["Please use a more playful tone and include emojis"]
    )
    number: int = Field(1, gt=0, description="Number of bios to generate", examples=[2])


class ResponseMeta(BaseModel):
    billing_info: Tokens
    model_config = ConfigDict(arbitrary_types_allowed=True)


class BioResponse(BaseModel):
    data: List[str] = Field(
        ...,
        description="Generated bios",
        examples=[
            [
                "Welcome to Bean & Leaf Café, where every cup is a journey into flavor! ☕️✨",
                "Discover the perfect blend of taste and sustainability at Bean & Leaf Café. ♻️🌿",
                "Experience coffee redefined—fresh, flavorful, and eco-friendly! 🌍💚",
            ]
        ],
    )
    meta: ResponseMeta
    model_config = ConfigDict(arbitrary_types_allowed=True)
    ai_model: AiModel = Field(None, description="AI Model", examples=[AiModel.OPENAI_GPT_4O_MINI])
