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
    ENGLISH    = "english"
    SPANISH    = "spanish"
    FRENCH     = "french"
    GERMAN     = "german"
    ITALIAN    = "italian"
    PORTUGUESE = "portuguese"
    RUSSIAN    = "russian"
    CHINESE    = "chinese"
    JAPANESE   = "japanese"
    KOREAN     = "korean"
    ARABIC     = "arabic"
    HINDI      = "hindi"
    BENGALI    = "bengali"
    TURKISH    = "turkish"
    DUTCH      = "dutch"
    SWEDISH    = "swedish"
    POLISH     = "polish"
    INDONESIAN = "indonesian"
    VIETNAMESE = "vietnamese"
    THAI       = "thai"
    GREEK      = "greek"
    HEBREW     = "hebrew"
    PERSIAN    = "persian"

class Platform(str, Enum):
    TWITTER   = "twitter"
    FACEBOOK  = "facebook"
    INSTAGRAM = "instagram"
    LINKEDIN  = "linkedin"
    TIKTOK    = "tiktok"
    PINTEREST = "pinterest"
    YOUTUBE   = "youtube"
    REDDIT    = "reddit"
    BLOG      = "blog"
    NEWSLETTER= "newsletter"

class PostLength(str, Enum):
    SHORT  = "short"
    MEDIUM = "medium"
    LONG   = "long"


# --- Shared Models ---
class Flags(BaseModel):
    emojis: bool = Field(..., description="Whether the post includes emojis", example=True)
    hashtags: bool = Field(..., description="Whether the post includes hashtags", example=False)

    model_config = ConfigDict(arbitrary_types_allowed=True)


class PostConfig(BaseModel):
    length: PostLength = Field(..., description="The length of the post content", example=PostLength.MEDIUM)
    flags:   Flags      = Field(..., description="Flags indicating specific post characteristics")
    language: Language  = Field(..., description="The language of the post", example=Language.ENGLISH)
    platform: Platform  = Field(..., description="The platform on which the post is made", example=Platform.TWITTER)

    model_config = ConfigDict(arbitrary_types_allowed=True)


class Tokens(BaseModel):
    input_tokens:  int   = Field(..., description="Number of tokens used for the input prompt", example=150)
    output_tokens: int   = Field(..., description="Number of tokens generated in the response", example=250)
    total_tokens:  int   = Field(..., description="Total number of tokens used (input + output)", example=400)
    total_cost:    float = Field(..., description="Estimated cost of the request based on token usage (in USD)", example=0.0025)

    model_config = ConfigDict(arbitrary_types_allowed=True)


class QueryParams(BaseModel):
    number:     int           = Field(1, ge=1, description="Number of results (min 1)", example=2)
    user_query: str | None    = Field(None, description="User query", example="What are some eco-friendly coffee packaging ideas?")
    model_config = ConfigDict(arbitrary_types_allowed=True)
