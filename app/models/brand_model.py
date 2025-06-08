from typing import Optional, List
from pydantic import BaseModel, Field
from app.models.common import Language


class BrandOverview(BaseModel):
    name: Optional[str] = Field(None, description="Name of the brand", examples=["Bean & Leaf Café"])
    bio: Optional[str] = Field(
        None,
        description="Short biography of the brand",
        examples=["Bean & Leaf Café is your go-to destination for fresh coffee and a sustainable planet."],
    )
    tagline: Optional[str] = Field(
        None,
        description="Tagline or slogan of the brand",
        examples=["Brewing Community, One Cup at a Time"],
    )
    business_model: Optional[str] = Field(None, description="Business model or strategy of the brand", examples=["b2c"])


class VisualDesign(BaseModel):
    colors: Optional[List[str]] = Field(
        None,
        description="Primary brand color palette",
        examples=[["#A52A2A", "#8B4513"]],
    )
    typography: Optional[str] = Field("Calibri", description="Primary font used by the brand", examples=["Montserrat"])


class BrandValues(BaseModel):
    vision: Optional[str] = Field(
        None,
        description="Long-term vision of the brand",
        examples=["To become the leading sustainable coffee retailer"],
    )
    mission: Optional[str] = Field(
        None,
        description="Core mission statement of the brand",
        examples=["To source ethically and reduce waste"],
    )
    core_values: Optional[List[str]] = Field(
        None,
        description="Core principles and values upheld by the brand",
        examples=[["quality", "sustainability", "community"]],
    )


class BrandInformation(BaseModel):
    brand_overview: Optional[BrandOverview] = Field(None, description="Overview details of the brand")
    visual_design: Optional[VisualDesign] = Field(None, description="Visual style guidelines for the brand")
    brand_values: Optional[BrandValues] = Field(None, description="Values and guiding principles of the brand")


class KnowledgeBase(BaseModel):
    documents: Optional[List[str]] = Field(
        None,
        description="List of file paths or URLs to knowledge documents",
        examples=[["https://orangutan.coffee/wp-content/uploads/2020/12/oucoffee-CD-guide-EN-web.pdf"]],
    )
    landing_pages: Optional[List[str]] = Field(
        None,
        description="List of URLs to landing pages",
        examples=[
            [
                "https://orangutan.coffee/en/",
                "https://orangutan.coffee/en/about-us/socp/",
            ]
        ],
    )
    social_media: Optional[List[str]] = Field(
        None,
        description="List of social media profile URLs",
        examples=[["https://instagram.com/orangutancoffee"]],
    )


class BrandVoice(BaseModel):
    characteristics: Optional[List[str]] = Field(
        None,
        description="Key characteristics of the brand’s voice",
        examples=[["smart", "approachable"]],
    )
    writing_style: Optional[List[str]] = Field(
        None,
        description="Preferred writing style",
        examples=[["conversational", "friendly"]],
    )
    tone_of_voice: Optional[List[str]] = Field(
        None, description="Preferred tone of voice", examples=[["warm", "upbeat"]]
    )
    point_of_view: Optional[str] = Field(
        None,
        description="Grammatical POV used in brand content",
        examples=["second person"],
    )
    length: Optional[str] = Field(None, description="Preferred length of written content", examples=["concise"])
    vocabulary_level: Optional[str] = Field(None, description="Target vocabulary level", examples=["intermediate"])


class AudienceDemographics(BaseModel):
    age_range: Optional[List[str]] = Field(
        None, description="Target audience age ranges", examples=[["25-34", "35-44"]]
    )
    gender: Optional[List[str]] = Field(
        None, description="Target audience genders", examples=[["female", "non-binary"]]
    )
    educational_background: Optional[List[str]] = Field(
        None, description="Educational levels", examples=[["bachelor's", "master's"]]
    )
    geographic_distribution: Optional[List[str]] = Field(
        None,
        description="Geographical distribution",
        examples=[["regional", "national"]],
    )
    marital_status: Optional[List[str]] = Field(None, description="Marital status", examples=[["married", "divorced"]])
    occupation: Optional[List[str]] = Field(
        None,
        description="Common occupations",
        examples=[["professionals", "entrepreneurs"]],
    )
    ethnicity: Optional[List[str]] = Field(None, description="Ethnic backgrounds", examples=[["Asian", "Hispanic"]])
    religion: Optional[List[str]] = Field(None, description="Religious affiliations", examples=[["Muslim", "Jewish"]])
    language: Optional[List[Language]] = Field(
        None,
        description="Languages spoken",
        examples=[[Language.ENGLISH.value, Language.FRENCH.value]],
    )
    income_class: Optional[List[str]] = Field(
        None,
        description="Income brackets",
        examples=[["upper-middle class", "lower-middle class"]],
    )


class AudiencePsychographics(BaseModel):
    interests_and_hobbies: Optional[List[str]] = Field(
        None, description="Interests and hobbies", examples=[["reading", "traveling"]]
    )
    lifestyle_choices: Optional[List[str]] = Field(
        None,
        description="Lifestyle characteristics",
        examples=[["eco-friendly", "minimalist"]],
    )
    values_and_beliefs: Optional[List[str]] = Field(
        None, description="Values and beliefs", examples=[["innovation", "community"]]
    )
    emotional_triggers: Optional[List[str]] = Field(
        None, description="Emotional triggers", examples=[["nostalgia", "trust"]]
    )
    brand_preferences: Optional[List[str]] = Field(
        None, description="Brand preferences", examples=[["luxury", "budget-friendly"]]
    )
    information_impact: Optional[List[str]] = Field(
        None, description="Impact level of information", examples=[["high", "low"]]
    )
    personality_traits: Optional[List[str]] = Field(
        None, description="Personality traits", examples=[["analytical", "empathetic"]]
    )


class AudienceBehavioral(BaseModel):
    purchasing_behavior: Optional[List[str]] = Field(
        None,
        description="Purchasing behavior",
        examples=[["repeat buyer", "impulse buyer"]],
    )
    buying_frequency: Optional[List[str]] = Field(
        None, description="Buying frequency", examples=[["weekly", "quarterly"]]
    )
    brand_loyalty: Optional[List[str]] = Field(
        None, description="Brand loyalty", examples=[["very loyal", "not loyal"]]
    )
    shopping_preferences: Optional[List[str]] = Field(
        None, description="Shopping channels", examples=[["online", "mobile app"]]
    )
    decision_making_process: Optional[List[str]] = Field(
        None,
        description="Decision factors",
        examples=[["price-driven", "peer recommendations"]],
    )
    pain_points_and_challenges: Optional[List[str]] = Field(
        None, description="Pain points", examples=[["lack of time", "limited choices"]]
    )
    preferred_payment_method: Optional[List[str]] = Field(
        None, description="Payment methods", examples=[["credit card", "mobile wallet"]]
    )
    product_usage: Optional[List[str]] = Field(
        None,
        description="Product usage frequency",
        examples=[["occasionally", "daily"]],
    )


class AudienceSegments(BaseModel):
    audience_segment: Optional[List[str]] = Field(
        None, description="Audience segments", examples=[["freelancers", "students"]]
    )


class TargetAudience(BaseModel):
    demographics: Optional[AudienceDemographics] = Field(None)
    psychographics: Optional[AudiencePsychographics] = Field(None)
    behavioral: Optional[AudienceBehavioral] = Field(None)
    segments: Optional[AudienceSegments] = Field(None)


class BrandModel(BaseModel):
    brand_model_id: Optional[str] = Field(None, description="Unique identifier", examples=["1234"])
    brand_model_name: Optional[str] = Field(None, description="Brand model name", examples=["Bean & Leaf Café"])
    brand_information: Optional[BrandInformation] = Field(None)
    knowledge_base: Optional[KnowledgeBase] = Field(None)
    brand_voice: Optional[BrandVoice] = Field(None)
    target_audience: Optional[TargetAudience] = Field(None)
