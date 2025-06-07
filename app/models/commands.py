from enum import Enum
from typing import Dict, Any, Optional

from pydantic import BaseModel, Field, ConfigDict

from app.models.common import PostConfig, Language


class WritingType(str, Enum):
    REWRITE = "rewrite"
    EXPAND = "expand"


class EditLengthType(str, Enum):
    MAKE_SHORTER = "make_shorter"
    MAKE_LONGER = "make_longer"


class ToneType(str, Enum):
    FORMAL = "formal"
    INFORMAL = "informal"


class ReshapeType(str, Enum):
    LIST = "list"
    PARAGRAPH = "paragraph"


class POVType(str, Enum):
    FIRST_PERSON = "first_person"
    THIRD_PERSON = "third_person"


class VocabLevel(str, Enum):
    SIMPLE = "simple"
    ADVANCED = "advanced"


class SummarizeType(str, Enum):
    BRIEF = "brief"
    DETAILED = "detailed"


class CtaType(str, Enum):
    BOOST_ENGAGEMENT = "boost_engagement"
    DRIVE_CONVERSIONS = "drive_conversions"
    EXPLORE_CONTENT = "explore_content"
    ENCOURAGE_SHARING = "encourage_sharing"
    GET_DOWNLOADS = "get_downloads"
    PROMOTE_EVENTS = "promote_events"
    COLLECT_FEEDBACK = "collect_feedback"
    OFFER_EXCLUSIVES = "offer_exclusives"
    SEND_REMINDERS = "send_reminders"
    GAIN_FOLLOWERS = "gain_followers"


class AddonsType(str, Enum):
    ADD_DEFINITION = "add_definition"
    ADD_EXAMPLE = "add_example"
    ADD_TUTORIAL = "add_tutorial"
    ADD_COMPARISON = "add_comparison"
    ADD_STORY = "add_story"
    ADD_FAQ = "add_faq"
    ADD_POLL = "add_poll"
    ADD_GUIDE = "add_guide"
    ADD_REVIEW = "add_review"
    ADD_HOWTO = "add_howto"
    ADD_TESTIMONIAL = "add_testimonial"
    ADD_PROS_CONS = "add_pros_cons"


class HookType(str, Enum):
    ADD_ANECDOTE = "add_anecdote"
    ADD_QUOTE = "add_quote"
    ADD_QUESTION = "add_question"
    ADD_STATISTIC = "add_statistic"
    ADD_FACT = "add_fact"
    BOLD_STATEMENT = "bold_statement"
    EMOTIONAL_APPEAL = "emotional_appeal"
    PERSONAL_STORY = "personal_story"
    TEASER_CURIOSITY = "teaser_curiosity"
    TIPS_ADVICE = "tips_advice"
    CHALLENGES_DARES = "challenges_dares"
    ADD_HUMOR = "add_humor"
    HOWTO_TUTORIAL = "howto_tutorial"
    INTERACTIVE_CONTENT = "interactive_content"
    ADD_INSPIRATION = "add_inspiration"


# --- Base Command Schema ---
class BaseRequest(BaseModel):
    text: str = Field(
        ...,
        description="Text to process",
        example=(
            "Remote work has transformed how companies operate. "
            "Employees now collaborate across time zones, leverage digital tools, and enjoy greater flexibility in their schedules."
        ),
    )
    refine: Optional[str] = Field(
        None,
        description="Refinement instructions",
        example="Make it more conversational and friendly.",
    )
    post_config: PostConfig = Field(..., description="Additional post configuration")
    number: int = Field(1, ge=1, description="Number of results (min 1)", example=2)

    model_config = ConfigDict(arbitrary_types_allowed=True)


# --- Specific Request Schemas ---
class WritingRequest(BaseRequest):
    type: WritingType = Field(..., description="Type of writing command", example=WritingType.REWRITE)


class EditLengthRequest(BaseRequest):
    type: EditLengthType = Field(..., description="Type of length edit", example=EditLengthType.MAKE_LONGER)


class AdjustToneRequest(BaseRequest):
    type: ToneType = Field(..., description="Tone adjustment type", example=ToneType.FORMAL)


class ReshapeRequest(BaseRequest):
    type: ReshapeType = Field(..., description="Reshape type", example=ReshapeType.LIST)


class PointOfViewRequest(BaseRequest):
    type: POVType = Field(..., description="Point of view", example=POVType.FIRST_PERSON)


class VocabLevelRequest(BaseRequest):
    type: VocabLevel = Field(..., description="Vocabulary level", example=VocabLevel.SIMPLE)


class FixGrammarRequest(BaseRequest):
    pass


class SummarizeRequest(BaseRequest):
    type: SummarizeType = Field(..., description="Summarization style or depth", example=SummarizeType.BRIEF)


class CtaRequest(BaseRequest):
    type: CtaType = Field(..., description="Call-to-Action type", example=CtaType.BOOST_ENGAGEMENT)


class HashtagsRequest(BaseRequest):
    pass


class EmojisRequest(BaseRequest):
    pass


class AddonsRequest(BaseRequest):
    type: AddonsType = Field(..., description="Content addon type", example=AddonsType.ADD_DEFINITION)


class HookRequest(BaseRequest):
    type: HookType = Field(..., description="Hook type", example=HookType.ADD_QUESTION)


class TranslateRequest(BaseRequest):
    target_language: Language = Field(..., description="Target language for translation", example=Language.ENGLISH)


class UserCommandRequest(BaseRequest):
    command: str = Field(
        ...,
        min_length=10,
        description="Custom command to execute (minimum 10 characters)",
        example="extract key takeaways",
    )


# --- Response Schema ---
class CommandResponse(BaseModel):
    data: list[str] = Field(..., description="Generated outputs", example=["Output 1", "Output 2"])
    meta: Dict[str, Any] = Field(
        ...,
        description="Metadata including input text and billing info",
        example={
            "input_text": "Hello world!",
            "billing_info": {
                "input_tokens": 10,
                "output_tokens": 50,
                "total_tokens": 60,
                "total_cost": 0.012,
            },
        },
    )

    model_config = ConfigDict(arbitrary_types_allowed=True)
