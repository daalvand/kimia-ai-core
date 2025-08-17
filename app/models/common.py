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
    GERMAN = "german"
    FRENCH = "french"
    SPANISH = "spanish"
    PORTUGUESE = "portuguese"
    RUSSIAN = "russian"
    ITALIAN = "italian"
    DUTCH = "dutch"
    POLISH = "polish"
    UKRAINIAN = "ukrainian"
    ROMANIAN = "romanian"
    HUNGARIAN = "hungarian"
    CZECH = "czech"
    SWEDISH = "swedish"
    BULGARIAN = "bulgarian"
    SERBIAN = "serbian"
    GREEK = "greek"
    SLOVAK = "slovak"
    CROATIAN = "croatian"
    DANISH = "danish"
    FINNISH = "finnish"
    NORWEGIAN = "norwegian"
    IRISH = "irish"
    LITHUANIAN = "lithuanian"
    LATVIAN = "latvian"
    SLOVENIAN = "slovenian"
    ESTONIAN = "estonian"
    ALBANIAN = "albanian"
    MALTESE = "maltese"
    CHINESE = "chinese"
    HINDI = "hindi"
    ARABIC = "arabic"
    BENGALI = "bengali"
    URDU = "urdu"
    TURKISH = "turkish"
    PERSIAN = "persian"
    INDONESIAN = "indonesian"
    JAPANESE = "japanese"
    KOREAN = "korean"
    VIETNAMESE = "vietnamese"
    PUNJABI = "punjabi"
    TAMIL = "tamil"
    TELUGU = "telugu"
    MARATHI = "marathi"
    GUJARATI = "gujarati"
    MALAY = "malay"
    THAI = "thai"
    KANNADA = "kannada"
    MALAYALAM = "malayalam"
    NEPALI = "nepali"
    PASHTO = "pashto"
    AZERBAIJANI = "azerbaijani"
    KAZAKH = "kazakh"
    UZBEK = "uzbek"
    KURDISH = "kurdish"
    HEBREW = "hebrew"
    MONGOLIAN = "mongolian"
    GEORGIAN = "georgian"
    ARMENIAN = "armenian"
    BOSNIAN = "bosnian"
    CATALAN = "catalan"
    BASQUE = "basque"
    AMHARIC = "amharic"
    XHOSA = "xhosa"
    ZULU = "zulu"
    SWAHILI = "swahili"
    SOMALI = "somali"
    AFRIKAANS = "afrikaans"
    ICELANDIC = "icelandic"
    WELSH = "welsh"
    TATAR = "tatar"
    MACEDONIAN = "macedonian" 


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
    OPENAI_GPT_5                   = "openai_gpt_5"                    # openai/gpt-5
    OPENAI_GPT_5_MINI              = "openai_gpt_5_mini"              # openai/gpt-5-mini
    OPENAI_GPT_4O_MINI             = "openai_gpt_4o_mini"             # openai/gpt-4o-mini
    OPENAI_GPT_5_NANO              = "openai_gpt_5_nano"              # openai/gpt-5-nano
    ANTHROPIC_CLAUDE_SONNET_4      = "anthropic_claude_sonnet_4"      # anthropic/claude-sonnet-4
    ANTHROPIC_CLAUDE_3_5_HAIKU     = "anthropic_claude_3_5_haiku"     # anthropic/claude-3.5-haiku
    GOOGLE_GEMINI_2_5_PRO          = "google_gemini_2_5_pro"          # google/gemini-2.5-pro
    GOOGLE_GEMINI_2_5_FLASH        = "google_gemini_2_5_flash"        # google/gemini-2.5-flash
    GOOGLE_GEMINI_2_5_FLASH_LITE   = "google_gemini_2_5_flash_lite"   # google/gemini-2.5-flash-lite
    XAI_GROK_4                     = "xai_grok_4"                     # x-ai/grok-4
    PERPLEXITY_SONAR_DEEP_RESEARCH = "perplexity_sonar_deep_research" # perplexity/sonar-deep-research
    PERPLEXITY_SONAR               = "perplexity_sonar"               # perplexity/sonar
    MOONSHOTAI_KIMI_K2             = "moonshotai_kimi_k2"             # moonshotai/kimi-k2
    DEEPSEEK_R1                    = "deepseek_r1"                    # deepseek/deepseek-r1
    DEEPSEEK_R1_DISTILL_LLAMA      = "deepseek_r1_distill_llama"      # deepseek/deepseek-r1-distill-llama-70b
    DEEPSEEK_V3                    = "deepseek_v3"                    # deepseek/deepseek-chat-v3-0324
    QWEN3                          = "qwen3"                          # qwen/qwen3-235b-a22b-2507
    QWEN_TURBO                     = "qwen_turbo"                     # qwen/qwen-turbo
    MISTRAL_MEDIUM_3_1             = "mistral_medium_3_1"             # mistralai/mistral-medium-3.1
    MISTRAL_SMALL_3_2              = "mistral_small_3_2"              # mistralai/mistral-small-3.2-24b-instruct
    META_LLAMA_4_MAVERICK          = "meta_llama_4_maverick"          # meta-llama/llama-4-maverick
    META_LLAMA_4_SCOUT             = "meta_llama_4_scout"             # meta-llama/llama-4-scout
    META_LLAMA_3_3                 = "meta_llama_3_3"                 # meta-llama/llama-3.3-70b-instruct
    Z_AI_GLM_4_5                   = "z_ai_glm_4_5"                   # z-ai/glm-4.5
