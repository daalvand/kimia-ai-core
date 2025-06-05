from marshmallow import Schema, fields
from marshmallow.validate import OneOf

from app.dtos.common import Language


class BrandOverviewSchema(Schema):
    name = fields.String(description="Name of the brand", example="Bean & Leaf Café")
    bio = fields.String(
        description="Short biography of the brand",
        example="Bean & Leaf Café is your go-to destination for fresh coffee and a sustainable planet.",
    )
    tagline = fields.String(
        description="Tagline or slogan of the brand",
        example="Brewing Community, One Cup at a Time",
    )
    business_model = fields.String(
        description="Business model or strategy of the brand",
        example="b2c",
    )


class VisualDesignSchema(Schema):
    colors = fields.List(
        fields.String(),
        description="Primary brand color palette",
        example=["#A52A2A", "#8B4513"],
    )
    typography = fields.String(
        load_default="Calibri",
        description="Primary font used by the brand",
        example="Montserrat",
    )


class BrandValuesSchema(Schema):
    vision = fields.String(
        description="Long-term vision of the brand",
        example="To become the leading sustainable coffee retailer",
    )
    mission = fields.String(
        description="Core mission statement of the brand",
        example="To source ethically and reduce waste",
    )
    core_values = fields.List(
        fields.String(),
        description="Core principles and values upheld by the brand",
        example=["quality", "sustainability", "community"],
    )


class BrandInformationSchema(Schema):
    brand_overview = fields.Nested(
        BrandOverviewSchema, description="Overview details of the brand"
    )
    visual_design = fields.Nested(
        VisualDesignSchema, description="Visual style guidelines for the brand"
    )
    brand_values = fields.Nested(
        BrandValuesSchema, description="Values and guiding principles of the brand"
    )


class KnowledgeBaseSchema(Schema):
    documents = fields.List(
        fields.String(),
        description="List of file paths or URLs to knowledge documents",
        example=[
            "https://kimia.social/docs/brand-guidelines.pdf",
            "https://kimia.social/docs/coffees-sourcing.pdf",
        ],
    )
    landing_pages = fields.List(
        fields.String(),
        description="List of URLs to landing pages",
        example=["https://beanandleaf.com/home", "https://beanandleaf.com/about"],
    )
    social_media = fields.List(
        fields.String(),
        description="List of social media profile URLs",
        example=[
            "https://instagram.com/beanandleaf",
            "https://twitter.com/beanandleaf",
        ],
    )


class BrandVoiceSchema(Schema):
    characteristics = fields.List(
        fields.String(),
        description="Key characteristics of the brand’s voice",
        example=["smart", "approachable"],
    )
    writing_style = fields.List(
        fields.String(),
        description="Preferred writing style for brand communication",
        example=["conversational", "friendly"],
    )
    tone_of_voice = fields.List(
        fields.String(),
        description="Preferred tone of voice for messaging",
        example=["warm", "upbeat"],
    )
    point_of_view = fields.String(
        description="Grammatical point of view used in brand content",
        example="second person",
    )
    length = fields.String(
        description="Preferred length of written content", example="concise"
    )
    vocabulary_level = fields.String(
        description="Target vocabulary level for brand messaging",
        example="intermediate",
    )


class AudienceDemographicsSchema(Schema):
    age_range = fields.List(
        fields.String(),
        description="Target audience age ranges",
        example=["25-34", "35-44"],
    )
    gender = fields.List(
        fields.String(),
        description="Target audience genders",
        example=["female", "non-binary"],
    )
    educational_background = fields.List(
        fields.String(),
        description="Educational levels of the audience",
        example=["bachelor's degree", "master's degree"],
    )
    geographic_distribution = fields.List(
        fields.String(),
        description="Geographical distribution of the audience",
        example=["regional", "national"],
    )
    marital_status = fields.List(
        fields.String(),
        description="Marital status of the audience",
        example=["married", "divorced"],
    )
    occupation = fields.List(
        fields.String(),
        description="Common occupations within the target audience",
        example=["professionals", "entrepreneurs"],
    )
    ethinicity = fields.List(
        fields.String(),
        description="Ethnic backgrounds represented in the audience",
        example=["Asian", "Hispanic"],
    )
    religion = fields.List(
        fields.String(),
        description="Religious affiliations of the audience",
        example=["Muslim", "Jewish"],
    )
    language = fields.List(
        fields.String(validate=OneOf([e.value for e in Language])),
        description="Languages spoken by the audience",
        example=[Language.ENGLISH.value, Language.FRENCH.value],
    )
    income_class = fields.List(
        fields.String(),
        description="Income brackets of the audience",
        example=["upper-middle class", "lower-middle class"],
    )


class AudiencePsychographicsSchema(Schema):
    interests_and_hobbies = fields.List(
        fields.String(),
        description="Common interests and hobbies of the audience",
        example=["reading", "traveling"],
    )
    lifestyle_choices = fields.List(
        fields.String(),
        description="Lifestyle characteristics of the audience",
        example=["eco-friendly", "minimalist"],
    )
    values_and_beliefs = fields.List(
        fields.String(),
        description="Core values and beliefs held by the audience",
        example=["innovation", "community"],
    )
    emotional_triggers = fields.List(
        fields.String(),
        description="Emotional triggers that influence the audience",
        example=["nostalgia", "trust"],
    )
    brand_preferences = fields.List(
        fields.String(),
        description="Types of brands preferred by the audience",
        example=["luxury", "budget-friendly"],
    )
    information_impact = fields.List(
        fields.String(),
        description="Level of impact information has on the audience",
        example=["high", "low"],
    )
    personality_traits = fields.List(
        fields.String(),
        description="Common personality traits of the audience",
        example=["analytical", "empathetic"],
    )


class AudienceBehavioralSchema(Schema):
    purchasing_behavior = fields.List(
        fields.String(),
        description="Typical purchasing behavior of the audience",
        example=["repeat buyer", "impulse buyer"],
    )
    buying_frequency = fields.List(
        fields.String(),
        description="How often the audience makes purchases",
        example=["weekly", "quarterly"],
    )
    brand_loyalty = fields.List(
        fields.String(),
        description="Level of loyalty the audience has to brands",
        example=["very loyal", "not loyal"],
    )
    shopping_preferences = fields.List(
        fields.String(),
        description="Preferred shopping channels for the audience",
        example=["online", "mobile app"],
    )
    decision_making_process = fields.List(
        fields.String(),
        description="Factors that influence the audience’s decision-making",
        example=["price-driven", "peer recommendations"],
    )
    pain_points_and_challenges = fields.List(
        fields.String(),
        description="Common pain points faced by the audience",
        example=["lack of time", "limited choices"],
    )
    prefered_payment_method = fields.List(
        fields.String(),
        description="Preferred payment methods of the audience",
        example=["credit card", "mobile wallet"],
    )
    product_usage = fields.List(
        fields.String(),
        description="How often the audience uses the brand’s products",
        example=["occasionally", "daily"],
    )


class AudienceSegmentsSchema(Schema):
    audience_segment = fields.List(
        fields.String(),
        description="Primary audience segments",
        example=["freelancers", "students"],
    )


class TargetAudienceSchema(Schema):
    demographics = fields.Nested(
        AudienceDemographicsSchema,
        description="Demographic profile of the target audience",
    )
    psychographics = fields.Nested(
        AudiencePsychographicsSchema,
        description="Psychographic profile of the target audience",
    )
    behavioral = fields.Nested(
        AudienceBehavioralSchema,
        description="Behavioral profile of the target audience",
    )
    segments = fields.Nested(
        AudienceSegmentsSchema, description="Defined audience segments"
    )


class BrandModelSchema(Schema):
    brand_model_id = fields.String(
        description="Unique identifier for the brand model", example="1234"
    )
    brand_model_name = fields.String(
        description="Name of the brand model", example="Bean & Leaf Café"
    )
    brand_information = fields.Nested(
        BrandInformationSchema, description="Complete brand information object"
    )
    knowledge_base = fields.Nested(
        KnowledgeBaseSchema, description="Knowledge base resources related to the brand"
    )
    brand_voice = fields.Nested(
        BrandVoiceSchema, description="Voice and tone specifications for the brand"
    )
    target_audience = fields.Nested(
        TargetAudienceSchema, description="Target audience profile for the brand"
    )
