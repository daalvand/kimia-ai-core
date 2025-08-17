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
    OPENAI_GPT_5 = "OpenAI: GPT-5"
    OPENAI_GPT_5_MINI = "OpenAI: GPT-5 Mini"
    OPENAI_GPT_4O_MINI = "OpenAI: GPT-4o-mini"
    OPENAI_GPT_5_NANO = "OpenAI: GPT-5 Nano"
    ANTHROPIC_CLAUDE_SONNET_4 = "Anthropic: Claude Sonnet 4"
    ANTHROPIC_CLAUDE_3_5_HAIKU = "Anthropic: Claude 3.5 Haiku"
    GOOGLE_GEMINI_2_5_PRO = "Google: Gemini 2.5 Pro"
    GOOGLE_GEMINI_2_5_FLASH = "Google: Gemini 2.5 Flash"
    GOOGLE_GEMINI_2_5_FLASH_LITE = "Google: Gemini 2.5 Flash Lite"
    XAI_GROK_4 = "xAI: Grok 4"
    PERPLEXITY_SONAR_DEEP_RESEARCH = "Perplexity: Sonar Deep Research"
    PERPLEXITY_SONAR = "Perplexity: Sonar"
    MOONSHOTAI_KIMI_K2 = "MoonshotAI: Kimi K2"
    DEEPSEEK_R1 = "DeepSeek R1"
    DEEPSEEK_R1_DISTILL_LLAMA = "DeepSeek R1 (Distill Llama)"
    DEEPSEEK_V3 = "DeepSeek V3"
    QWEN3 = "Qwen3"
    QWEN_TURBO = "Qwen-Turbo"
    MISTRAL_MEDIUM_3_1 = "Mistral Medium 3.1"
    MISTRAL_SMALL_3_2 = "Mistral Small 3.2"
    META_LLAMA_4_MAVERICK = "Meta: Llama 4 Maverick"
    META_LLAMA_4_SCOUT = "Meta: Llama 4 Scout"
    META_LLAMA_3_3 = "Meta: Llama 3.3"
    Z_AI_GLM_4_5 = "Z.AI: GLM 4.5"
