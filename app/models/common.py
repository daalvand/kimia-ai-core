from enum import Enum
from typing import Generic, TypeVar, Dict, Any
from pydantic import BaseModel, Field, ConfigDict

T = TypeVar("T")


class SuccessResponse(BaseModel, Generic[T]):
    meta: Dict[str, Any] = Field(default_factory=dict, description="Metadata about the response")
    data: T

    model_config = ConfigDict(arbitrary_types_allowed=True)


class ErrorResponse(BaseModel):
    message: str = Field(..., description="Error message description")
    errors: Dict[str, Any] = Field(..., description="Detailed error information")
    code: int = Field(..., description="Numeric error code")

    model_config = ConfigDict(arbitrary_types_allowed=True)


# --- Shared Enums ---
class Language(str, Enum):
    ENGLISH = "english"
    SPANISH = "spanish"
    FRENCH = "french"
    GERMAN = "german"
    ITALIAN = "italian"
    PORTUGUESE = "portuguese"
    RUSSIAN = "russian"
    CHINESE = "chinese"
    JAPANESE = "japanese"
    KOREAN = "korean"
    ARABIC = "arabic"
    HINDI = "hindi"
    BENGALI = "bengali"
    TURKISH = "turkish"
    DUTCH = "dutch"
    SWEDISH = "swedish"
    POLISH = "polish"
    INDONESIAN = "indonesian"
    VIETNAMESE = "vietnamese"
    THAI = "thai"
    GREEK = "greek"
    HEBREW = "hebrew"
    PERSIAN = "persian"


class Platform(str, Enum):
    TWITTER = "twitter"
    FACEBOOK = "facebook"
    INSTAGRAM = "instagram"
    LINKEDIN = "linkedin"
    TIKTOK = "tiktok"
    PINTEREST = "pinterest"
    YOUTUBE = "youtube"
    REDDIT = "reddit"
    BLOG = "blog"
    NEWSLETTER = "newsletter"


class PostLength(str, Enum):
    SHORT = "short"
    MEDIUM = "medium"
    LONG = "long"


# --- Shared Models ---
class Flags(BaseModel):
    emojis: bool = Field(False, description="Whether the post includes emojis", examples=[True])
    hashtags: bool = Field(False, description="Whether the post includes hashtags", examples=[False])
    model_config = ConfigDict(arbitrary_types_allowed=True)


class PostConfig(BaseModel):
    length: PostLength = Field(
        PostLength.MEDIUM, description="The length of the post content", examples=[PostLength.MEDIUM]
    )
    flags: Flags = Field(description="Flags indicating specific post characteristics")
    language: Language = Field(Language.ENGLISH, description="The language of the post", examples=[Language.ENGLISH])
    platform: Platform = Field(
        Platform.TWITTER, description="The platform on which the post is made", examples=[Platform.TWITTER]
    )
    model_config = ConfigDict(arbitrary_types_allowed=True)


class Tokens(BaseModel):
    input_tokens: int = Field(..., description="Number of tokens used for the input prompt", examples=[150])
    output_tokens: int = Field(..., description="Number of tokens generated in the response", examples=[250])
    total_tokens: int = Field(..., description="Total number of tokens used (input + output)", examples=[400])
    total_cost: float = Field(
        ..., description="Estimated cost of the request based on token usage (in USD)", examples=[0.0025]
    )

    model_config = ConfigDict(arbitrary_types_allowed=True)


class QueryParams(BaseModel):
    number: int = Field(1, gt=0, description="Number of results (min 1)", examples=[2])
    user_query: str | None = Field(
        None, description="User query", examples=["What are some eco-friendly coffee packaging ideas?"]
    )
    model_config = ConfigDict(arbitrary_types_allowed=True)

class AiModel(str, Enum):
    # OpenAI
    GPT4               = "gpt4"
    GPT4_TURBO         = "gpt4_turbo"
    GPT3_5             = "gpt3_5"
    GPT3_5_TURBO       = "gpt3_5_turbo"

    # OpenRouter free‑tier
    DEEPSEEK_R1        = "deepseek_r1"         # maps to deepseek/deepseek-r1:free
    DEEPSEEK_R1_0528   = "deepseek_r1_0528"    # maps to deepseek/deepseek-r1-0528:free
    DEEPSEEK_R1_LLAMA  = "deepseek_r1_llama"   # maps to deepseek/deepseek-r1-distill-llama-70b:free
    DEEPSEEK_V3_0324   = "deepseek_v3_0324"    # maps to deepseek/deepseek-chat-v3-0324:free
    SHISA_V2           = "shisa_v2"            # maps to shisa-ai/shisa-v2-llama3.3-70b:free
