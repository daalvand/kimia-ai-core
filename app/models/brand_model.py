from typing import Optional, List
from pydantic import BaseModel, Field
from app.models.common import Language

class BrandOverview(BaseModel):
    name:        Optional[str]       = Field(None, description="Name of the brand", example="Bean & Leaf Café")
    bio:         Optional[str]       = Field(None, description="Short biography of the brand", example="Bean & Leaf Café is your go-to destination for fresh coffee and a sustainable planet.")
    tagline:     Optional[str]       = Field(None, description="Tagline or slogan of the brand", example="Brewing Community, One Cup at a Time")
    business_model: Optional[str]    = Field(None, description="Business model or strategy of the brand", example="b2c")

class VisualDesign(BaseModel):
    colors:     Optional[List[str]]  = Field(None, description="Primary brand color palette", example=["#A52A2A", "#8B4513"])
    typography: Optional[str]        = Field("Calibri", description="Primary font used by the brand", example="Montserrat")

class BrandValues(BaseModel):
    vision:      Optional[str]      = Field(None, description="Long-term vision of the brand", example="To become the leading sustainable coffee retailer")
    mission:     Optional[str]      = Field(None, description="Core mission statement of the brand", example="To source ethically and reduce waste")
    core_values: Optional[List[str]] = Field(None, description="Core principles and values upheld by the brand", example=["quality", "sustainability", "community"])

class BrandInformation(BaseModel):
    brand_overview: Optional[BrandOverview]   = Field(None, description="Overview details of the brand")
    visual_design:  Optional[VisualDesign]    = Field(None, description="Visual style guidelines for the brand")
    brand_values:   Optional[BrandValues]     = Field(None, description="Values and guiding principles of the brand")

class KnowledgeBase(BaseModel):
    documents:     Optional[List[str]] = Field(None, description="List of file paths or URLs to knowledge documents", example=["https://orangutan.coffee/wp-content/uploads/2020/12/oucoffee-CD-guide-EN-web.pdf"])
    landing_pages: Optional[List[str]] = Field(None, description="List of URLs to landing pages", example=["https://orangutan.coffee/en/", "https://orangutan.coffee/en/about-us/socp/"])
    social_media:  Optional[List[str]] = Field(None, description="List of social media profile URLs", example=["https://instagram.com/orangutancoffee"])

class BrandVoice(BaseModel):
    characteristics: Optional[List[str]] = Field(None, description="Key characteristics of the brand’s voice", example=["smart", "approachable"])
    writing_style:   Optional[List[str]] = Field(None, description="Preferred writing style", example=["conversational", "friendly"])
    tone_of_voice:   Optional[List[str]] = Field(None, description="Preferred tone of voice", example=["warm", "upbeat"])
    point_of_view:   Optional[str]       = Field(None, description="Grammatical POV used in brand content", example="second person")
    length:          Optional[str]       = Field(None, description="Preferred length of written content", example="concise")
    vocabulary_level:Optional[str]       = Field(None, description="Target vocabulary level", example="intermediate")

class AudienceDemographics(BaseModel):
    age_range:               Optional[List[str]] = Field(None, description="Target audience age ranges", example=["25-34", "35-44"])
    gender:                  Optional[List[str]] = Field(None, description="Target audience genders", example=["female", "non-binary"])
    educational_background:  Optional[List[str]] = Field(None, description="Educational levels", example=["bachelor's", "master's"])
    geographic_distribution: Optional[List[str]] = Field(None, description="Geographical distribution", example=["regional", "national"])
    marital_status:          Optional[List[str]] = Field(None, description="Marital status", example=["married", "divorced"])
    occupation:              Optional[List[str]] = Field(None, description="Common occupations", example=["professionals", "entrepreneurs"])
    ethnicity:               Optional[List[str]] = Field(None, description="Ethnic backgrounds", example=["Asian", "Hispanic"])
    religion:                Optional[List[str]] = Field(None, description="Religious affiliations", example=["Muslim", "Jewish"])
    language:                Optional[List[Language]] = Field(None, description="Languages spoken", example=[Language.ENGLISH.value, Language.FRENCH.value])
    income_class:            Optional[List[str]] = Field(None, description="Income brackets", example=["upper-middle class", "lower-middle class"])

class AudiencePsychographics(BaseModel):
    interests_and_hobbies: Optional[List[str]] = Field(None, description="Interests and hobbies", example=["reading", "traveling"])
    lifestyle_choices:     Optional[List[str]] = Field(None, description="Lifestyle characteristics", example=["eco-friendly", "minimalist"])
    values_and_beliefs:    Optional[List[str]] = Field(None, description="Values and beliefs", example=["innovation", "community"])
    emotional_triggers:     Optional[List[str]] = Field(None, description="Emotional triggers", example=["nostalgia", "trust"])
    brand_preferences:     Optional[List[str]] = Field(None, description="Brand preferences", example=["luxury", "budget-friendly"])
    information_impact:    Optional[List[str]] = Field(None, description="Impact level of information", example=["high", "low"])
    personality_traits:    Optional[List[str]] = Field(None, description="Personality traits", example=["analytical", "empathetic"])

class AudienceBehavioral(BaseModel):
    purchasing_behavior:     Optional[List[str]] = Field(None, description="Purchasing behavior", example=["repeat buyer", "impulse buyer"])
    buying_frequency:        Optional[List[str]] = Field(None, description="Buying frequency", example=["weekly", "quarterly"])
    brand_loyalty:           Optional[List[str]] = Field(None, description="Brand loyalty", example=["very loyal", "not loyal"])
    shopping_preferences:    Optional[List[str]] = Field(None, description="Shopping channels", example=["online", "mobile app"])
    decision_making_process: Optional[List[str]] = Field(None, description="Decision factors", example=["price-driven", "peer recommendations"])
    pain_points_and_challenges: Optional[List[str]] = Field(None, description="Pain points", example=["lack of time", "limited choices"])
    preferred_payment_method:   Optional[List[str]] = Field(None, description="Payment methods", example=["credit card", "mobile wallet"])
    product_usage:              Optional[List[str]] = Field(None, description="Product usage frequency", example=["occasionally", "daily"])

class AudienceSegments(BaseModel):
    audience_segment: Optional[List[str]] = Field(None, description="Audience segments", example=["freelancers", "students"])

class TargetAudience(BaseModel):
    demographics: Optional[AudienceDemographics] = Field(None)
    psychographics: Optional[AudiencePsychographics] = Field(None)
    behavioral: Optional[AudienceBehavioral] = Field(None)
    segments: Optional[AudienceSegments] = Field(None)

class BrandModel(BaseModel):
    brand_model_id:   Optional[str] = Field(None, description="Unique identifier", example="1234")
    brand_model_name: Optional[str] = Field(None, description="Brand model name", example="Bean & Leaf Café")
    brand_information: Optional[BrandInformation] = Field(None)
    knowledge_base:    Optional[KnowledgeBase]   = Field(None)
    brand_voice:       Optional[BrandVoice]      = Field(None)
    target_audience:   Optional[TargetAudience]  = Field(None)
