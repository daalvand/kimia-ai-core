from enum import Enum
from marshmallow import Schema, fields
from marshmallow.validate import OneOf, Range, Length
from app.dtos.common import PostConfigSchema, Language


# --- Enums for command types ---
class WritingType(Enum):
    REWRITE = "rewrite"
    EXPAND = "expand"


class EditLengthType(Enum):
    MAKE_SHORTER = "make_shorter"
    MAKE_LONGER = "make_longer"


class ToneType(Enum):
    FORMAL = "formal"
    INFORMAL = "informal"


class ReshapeType(Enum):
    LIST = "list"
    PARAGRAPH = "paragraph"


class POVType(Enum):
    FIRST_PERSON = "first_person"
    THIRD_PERSON = "third_person"


class VocabLevel(Enum):
    SIMPLE = "simple"
    ADVANCED = "advanced"


class SummarizeType(Enum):
    BRIEF = "brief"
    DETAILED = "detailed"


class CtaType(Enum):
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


class AddonsType(Enum):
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


class HookType(Enum):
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


class BaseCommandSchema(Schema):
    text = fields.Str(
        required=True,
        description="Text to process",
        example=(
            "Remote work has transformed how companies operate. Employees now "
            "collaborate across time zones, leverage digital tools, and enjoy "
            "greater flexibility in their schedules."
        ),
    )
    refine = fields.Str(
        missing=None,
        description="Refinement instructions",
        example="Make it more conversational and friendly.",
    )

    post_config = fields.Nested(
        PostConfigSchema, description="Additional post configuration"
    )
    number = fields.Int(
        missing=1,
        validate=Range(min=1),
        description="Number of results (min 1)",
        example=2,
    )


# --- Specific request schemas ---
class WritingRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in WritingType]),
        description="Type of writing command",
        example=WritingType.REWRITE.value,
    )


class EditLengthRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in EditLengthType]),
        description="Type of length edit",
        example=EditLengthType.MAKE_LONGER.value,
    )


class AdjustToneRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in ToneType]),
        description="Tone adjustment type",
        example=ToneType.FORMAL.value,
    )


class ReshapeRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in ReshapeType]),
        description="Reshape type",
        example=ReshapeType.LIST.value,
    )


class PointOfViewRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in POVType]),
        description="Point of view",
        example=POVType.FIRST_PERSON.value,
    )


class VocabLevelRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in VocabLevel]),
        description="Vocabulary level",
        example=VocabLevel.SIMPLE.value,
    )


class FixGrammarRequestSchema(BaseCommandSchema):
    pass


class SummarizeRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in SummarizeType]),
        description="Summarization style or depth",
        example=SummarizeType.BRIEF.value,
    )


class CtaRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in CtaType]),
        description="Call-to-Action type",
        example=CtaType.BOOST_ENGAGEMENT.value,
    )


class HashtagsRequestSchema(BaseCommandSchema):
    pass


class EmojisRequestSchema(BaseCommandSchema):
    pass


class AddonsRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in AddonsType]),
        description="Content addon type",
        example=AddonsType.ADD_DEFINITION.value,
    )


class HookRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in HookType]),
        description="Hook type",
        example=HookType.ADD_QUESTION.value,
    )


class TranslateRequestSchema(BaseCommandSchema):
    target_language = fields.Str(
        required=True,
        validate=OneOf([e.value for e in Language]),
        description="Target language for translation",
        example=Language.ENGLISH.value,
    )


class UserCommandRequestSchema(BaseCommandSchema):
    command = fields.Str(
        required=True,
        validate=Length(min=10),
        description="Custom command to execute (minimum 10 characters)",
        example="extract key takeaways",
    )


# --- Response schema ---
class CommandResponseSchema(Schema):
    data = fields.List(
        fields.Str(),
        required=True,
        description="Generated outputs",
        example=["Output 1", "Output 2"],
    )
    meta = fields.Dict(
        required=True,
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
