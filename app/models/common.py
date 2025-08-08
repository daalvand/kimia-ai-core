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
    # OpenAI (Official) 
    GPT4                   = "gpt4"                  # openai/gpt-4
    GPT4_TURBO             = "gpt4_turbo"            # openai/gpt-4-turbo
    GPT3_5                 = "gpt3_5"                # openai/gpt-3.5
    GPT3_5_TURBO           = "gpt3_5_turbo"          # openai/gpt-3.5-turbo
    GPT4O                  = "gpt4o"                 # openai/gpt-4o
    GPT4O_2024_08_06       = "gpt4o_2024_08_06"      # openai/gpt-4o-2024-08-06
    GPT4O_MINI             = "gpt4o_mini"            # openai/gpt-4o-mini
    GPT4O_MINI_2024_07_18  = "gpt4o_mini_2024_07_18" # openai/gpt-4o-mini-2024-07-18

    # OpenRouter (Paid)
    DS_V3_BASE             = "ds_v3_base"            # deepseek/deepseek-v3-base
    DS_V3_CHAT             = "ds_v3_chat"            # deepseek/deepseek-chat-v3-0324
    DS_R1                  = "ds_r1"                 # deepseek/deepseek-r1
    DS_R1_0528             = "ds_r1_0528"            # deepseek/deepseek-r1-0528
    LLAMA3_8B              = "llama3_8b"             # meta-llama/llama-3-8b-instruct
    LLAMA3_70B             = "llama3_70b"            # meta-llama/llama-3-70b-instruct
    LLAMA4_MAVERICK        = "llama4_maverick"       # meta-llama/llama-4-maverick
    LLAMA4_SCOUT           = "llama4_scout"          # meta-llama/llama-4-scout
    PHI_3_5                = "phi_3_5"               # microsoft/phi-3.5-mini-128k-instruct
    QWEN_2_5               = "qwen_2_5"              # qwen/qwen-2.5-72b-instruct
    QWEN_CODER_32B         = "qwen_coder_32b"        # qwen/qwen-2.5-coder-32b-instruct
    MISTRAL_7B             = "mistral_7b"            # mistralai/mistral-7b-instruct
    MISTRAL_LARGE          = "mistral_large"         # mistralai/mistral-large
    PERPLEXITY             = "perplexity"            # perplexity/r1-1776

    # OpenRouter (Free)
    DS_V3_CHAT_FREE        = "ds_v3_chat_free"       # deepseek/deepseek-chat-v3-0324:free
    DS_R1_FREE             = "ds_r1_free"            # deepseek/deepseek-r1:free
    DS_R1_0528_FREE        = "ds_r1_0528_free"       # deepseek/deepseek-r1-0528:free
    DS_R1_LLAMA_FREE       = "ds_r1_llama_free"      # deepseek/deepseek-r1-distill-llama-70b:free
    LLAMA3_FREE            = "llama3_free"           # meta-llama/llama-3.1-405b-instruct:free
    QWEN_2_5_FREE          = "qwen_2_5_free"         # qwen/qwen-2.5-72b-instruct:free
    QWEN_CODER_32B_FREE    = "qwen_coder_32b_free"   # qwen/qwen-2.5-coder-32b-instruct:free
    MISTRAL_NEMO_FREE      = "mistral_nemo_free"     # mistralai/mistral-nemo:free
    MISTRAL_SMALL_FREE     = "mistral_small_free"    # mistralai/mistral-small-24b-instruct:free
    SHISA_V2_FREE          = "shisa_v2_free"         # shisa-ai/shisa-v2-llama3.3-70b:free
    MISTRAL_SMALL_24B_FREE = "MISTRAL_SMALL_24B_FREE" # mistralai/mistral-small-24b-instruct:free
