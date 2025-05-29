from enum import Enum
from marshmallow import Schema, fields
from marshmallow.validate import OneOf, Range


# Enum definitions for command types
class WritingType(Enum):
    REWRITE = 'rewrite'
    EXPAND = 'expand'


class EditLengthType(Enum):
    MAKE_SHORTER = 'make_shorter'
    MAKE_LONGER = 'make_longer'


class ToneType(Enum):
    FORMAL = 'formal'
    INFORMAL = 'informal'


class ReshapeType(Enum):
    LIST = 'list'
    PARAGRAPH = 'paragraph'


class POVType(Enum):
    FIRST_PERSON = 'first_person'
    THIRD_PERSON = 'third_person'


class VocabLevel(Enum):
    SIMPLE = 'simple'
    ADVANCED = 'advanced'


class SummarizeType(Enum):
    BRIEF = 'brief'
    DETAILED = 'detailed'


class TranslateLanguage(Enum):
    FRENCH = 'french'
    SPANISH = 'spanish'
    GERMAN = 'german'


class CtaType(Enum):
    BOOST_ENGAGEMENT = "boost_engagement"
    DRIVE_CONVERSATIONS = "drive_conversations"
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
        example="Optimize your content marketing strategy for small businesses."
    )
    number = fields.Int(
        missing=1,
        validate=Range(min=1, max=20),
        description="Number of results (min 1, max 20)",
        example=3
    )
    refine = fields.Str(
        missing=None,
        description="Refinement instructions",
        example="Use a more conversational tone."
    )


class WritingRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in WritingType]),
        description="Type of writing command",
        example=WritingType.REWRITE.value
    )


class EditLengthRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in EditLengthType]),
        description="Type of length edit",
        example=EditLengthType.MAKE_SHORTER.value
    )


class AdjustToneRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in ToneType]),
        description="Tone adjustment type",
        example=ToneType.FORMAL.value
    )


class ReshapeRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in ReshapeType]),
        description="Reshape type",
        example=ReshapeType.LIST.value
    )


class PointOfViewRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in POVType]),
        description="Point of view",
        example=POVType.FIRST_PERSON.value
    )


class VocabLevelRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in VocabLevel]),
        description="Vocabulary level",
        example=VocabLevel.SIMPLE.value
    )


class FixGrammarRequestSchema(Schema):
    text = fields.Str(
        required=True,
        description="Text to correct grammar for",
        example="Ths sentense has errrors."
    )
    refine = fields.Str(
        missing=None,
        description="Refinement instructions",
        example="Keep technical terms intact."
    )
    number = fields.Int(
        missing=1,
        validate=Range(min=1, max=20),
        description="Number of results (min 1, max 20)",
        example=1
    )


class SummarizeRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in SummarizeType]),
        description="Summarization style or depth",
        example=SummarizeType.BRIEF.value
    )


class HashtagsRequestSchema(BaseCommandSchema):
    type = fields.Str(
        missing=None,
        description="Hashtags command type, if applicable",
        example=None
    )


class EmojisRequestSchema(BaseCommandSchema):
    type = fields.Str(
        missing=None,
        description="Emojis command type, if applicable",
        example=None
    )


class CTARequestSchema(BaseCommandSchema):
    type = fields.Str(
        validate=OneOf([e.value for e in CtaType]),
        required=True,
        description="Call-to-Action type",
        example='boost_engagement'
    )


class AddonsRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in AddonsType]),
        description="Content addon type",
        example=AddonsType.ADD_DEFINITION.value
    )


class HookRequestSchema(BaseCommandSchema):
    type = fields.Str(
        required=True,
        validate=OneOf([e.value for e in HookType]),
        description="Hook type",
        example=HookType.ADD_QUESTION.value
    )


class TranslateRequestSchema(Schema):
    text = fields.Str(
        required=True,
        description="Text to translate",
        example="Boost your SEO with these tips."
    )
    target_language = fields.Str(
        required=True,
        validate=OneOf([e.value for e in TranslateLanguage]),
        description="Target language for translation",
        example=TranslateLanguage.FRENCH.value
    )
    refine = fields.Str(
        missing=None,
        description="Refinement instructions",
        example="Maintain formal tone."
    )
    number = fields.Int(
        missing=1,
        validate=Range(min=1, max=20),
        description="Number of results (min 1, max 20)",
        example=1
    )


class UserCommandRequestSchema(Schema):
    text = fields.Str(
        required=True,
        description="Text to process",
        example="Optimize conversion rates for landing pages."
    )
    command = fields.Str(
        required=True,
        description="Custom command to execute",
        example="extract key takeaways"
    )
    refine = fields.Str(
        missing=None,
        description="Refinement instructions",
        example="List bullet points."
    )
    number = fields.Int(
        missing=1,
        validate=Range(min=1, max=20),
        description="Number of results (min 1, max 20)",
        example=2
    )


# Response schemas
class CommandResponseSchema(Schema):
    data = fields.List(
        fields.Str(),
        required=True,
        description="List of generated outputs",
        example=["Rewrite 1", "Rewrite 2"]
    )
    meta = fields.Dict(
        required=True,
        description="Metadata including input text and billing info",
        example={
            "input_text": "Optimize conversion rates for landing pages.",
            "billing_info": {
                "input_tokens": 10,
                "output_tokens": 50,
                "total_tokens": 60,
                "total_cost": 0.012
            }
        }
    )
