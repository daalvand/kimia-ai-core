from enum import Enum
from typing import TypeVar, Generic, Dict
from marshmallow import Schema, fields
from marshmallow.validate import OneOf
from pydantic.v1.generics import GenericModel

T = TypeVar("T")


class SuccessResponse(GenericModel, Generic[T]):
    meta: Dict = {}
    data: T


class MetaSchema(Schema):
    pass


class ErrorSchema(Schema):
    message = fields.String()
    errors = fields.Dict()
    code = fields.Integer()


class Language(Enum):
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


class Platform(Enum):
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


class PostLength(Enum):
    SHORT = "short"
    MEDIUM = "medium"
    LONG = "long"


# --- Shared nested schemas ---
class FlagsSchema(Schema):
    emojis = fields.Bool(description="Whether the post includes emojis", example=True)
    hashtags = fields.Bool(
        description="Whether the post includes hashtags", example=False
    )


class PostConfigSchema(Schema):
    length = fields.Str(
        validate=OneOf([e.value for e in PostLength]),
        description="The length of the post content",
        example="medium",
    )
    flags = fields.Nested(
        FlagsSchema, description="Flags indicating specific post characteristics"
    )
    language = fields.Str(
        validate=OneOf([e.value for e in Language]),
        description="The language of the post",
        example=Language.ENGLISH.value,
    )
    platform = fields.Str(
        validate=OneOf([e.value for e in Platform]),
        description="The platform on which the post is made",
        example="twitter",
    )
