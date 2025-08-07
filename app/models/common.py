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
    OPENAI_GPT4                  = "openai_gpt4"                  # openai/gpt-4
    OPENAI_GPT4_TURBO            = "openai_gpt4_turbo"            # openai/gpt-4-turbo
    OPENAI_GPT3_5                = "openai_gpt3_5"                # openai/gpt-3.5
    OPENAI_GPT3_5_TURBO          = "openai_gpt3_5_turbo"          # openai/gpt-3.5-turbo
    OPENAI_GPT4O                 = "openai_gpt4o"                 # openai/gpt-4o
    OPENAI_GPT4O_2024_08_06      = "openai_gpt4o_2024_08_06"      # openai/gpt-4o-2024-08-06
    OPENAI_GPT4O_MINI            = "openai_gpt4o_mini"            # openai/gpt-4o-mini
    OPENAI_GPT4O_MINI_2024_07_18 = "openai_gpt4o_mini_2024_07_18" # openai/gpt-4o-mini-2024-07-18

    # OpenRouter (Paid)
    ROUTER_DS_V3_BASE            = "router_ds_v3_base"            # deepseek/deepseek-v3-base
    ROUTER_DS_V3_CHAT            = "router_ds_v3_chat"            # deepseek/deepseek-chat-v3-0324
    ROUTER_DS_R1                 = "router_ds_r1"                 # deepseek/deepseek-r1
    ROUTER_DS_R1_0528            = "router_ds_r1_0528"            # deepseek/deepseek-r1-0528
    ROUTER_LLAMA3_8B             = "router_llama3_8b"             # meta-llama/llama-3-8b-instruct
    ROUTER_LLAMA3_70B            = "router_llama3_70b"            # meta-llama/llama-3-70b-instruct
    ROUTER_LLAMA4_MAVERICK       = "router_llama4_maverick"       # meta-llama/llama-4-maverick
    ROUTER_LLAMA4_SCOUT          = "router_llama4_scout"          # meta-llama/llama-4-scout
    ROUTER_PHI_3_5               = "router_phi_3_5"               # microsoft/phi-3.5-mini-128k-instruct
    ROUTER_QWEN_2_5              = "router_qwen_2_5"              # qwen/qwen-2.5-72b-instruct
    ROUTER_QWEN_CODER_32B        = "router_qwen_coder_32b"        # qwen/qwen-2.5-coder-32b-instruct
    ROUTER_MISTRAL_7B            = "router_mistral_7b"            # mistralai/mistral-7b-instruct
    ROUTER_MISTRAL_LARGE         = "router_mistral_large"         # mistralai/mistral-large
    ROUTER_PERPLEXITY            = "router_perplexity"            # perplexity/r1-1776

    # OpenRouter (Free)
    ROUTER_DS_V3_CHAT_FREE       = "router_ds_v3_chat_free"       # deepseek/deepseek-chat-v3-0324:free
    ROUTER_DS_R1_FREE            = "router_ds_r1_free"            # deepseek/deepseek-r1:free
    ROUTER_DS_R1_0528_FREE       = "router_ds_r1_0528_free"       # deepseek/deepseek-r1-0528:free
    ROUTER_DS_R1_LLAMA_FREE      = "router_ds_r1_llama_free"      # deepseek/deepseek-r1-distill-llama-70b:free
    ROUTER_LLAMA3_FREE           = "router_llama3_free"           # meta-llama/llama-3.1-405b-instruct:free
    ROUTER_QWEN_2_5_FREE         = "router_qwen_2_5_free"         # qwen/qwen-2.5-72b-instruct:free
    ROUTER_QWEN_CODER_32B_FREE   = "router_qwen_coder_32b_free"   # qwen/qwen-2.5-coder-32b-instruct:free
    ROUTER_MISTRAL_NEMO_FREE     = "router_mistral_nemo_free"     # mistralai/mistral-nemo:free
    ROUTER_MISTRAL_SMALL_FREE    = "router_mistral_small_free"    # mistralai/mistral-small-24b-instruct:free
    ROUTER_SHISA_V2_FREE         = "router_shisa_v2_free"         # shisa-ai/shisa-v2-llama3.3-70b:free
