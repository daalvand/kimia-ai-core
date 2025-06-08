from typing import Dict, Any
from langchain.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_community.callbacks import get_openai_callback

from app.models.common import Language
from app.prompts.bio_generator_prompts import BIO_TEMPLATE
from app.services.llm import LLMClient
from app.utils.billing import TokenTracker
from config import Config


class BioGenerator:
    tracker: TokenTracker = TokenTracker()
    llm = LLMClient(Config()).get_llm()

    @classmethod
    def _ensure_tracker(cls):
        if not cls.tracker:
            cls.tracker = TokenTracker()

    @classmethod
    def generate_bio(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        cls._ensure_tracker()

        schema = ResponseSchema(name="bios", description="List of brand bios", type="array")
        output_parser = StructuredOutputParser.from_response_schemas([schema])
        format_instructions = output_parser.get_format_instructions()

        prompt = PromptTemplate(
            input_variables=["brand_model", "refine", "number", "target", "format_instructions"],
            template=BIO_TEMPLATE,
        )

        brand_model = input_data.get("brand_model") or {}
        target_audience = brand_model.get("target_audience") or {}
        demographics = target_audience.get("demographics") or {}
        language = demographics.get("language") or Language.ENGLISH.value

        chain = prompt | cls.llm

        with get_openai_callback() as cb:
            response = chain.invoke(
                {
                    "brand_model": brand_model,
                    "refine": input_data.get("refine", ""),
                    "number": input_data["number"],
                    "target": language,
                    "format_instructions": format_instructions,
                }
            )

        cls.tracker.update(
            input_tokens=cb.prompt_tokens,
            output_tokens=cb.completion_tokens,
            total_tokens=cb.total_tokens,
            total_cost=cb.total_cost,
        )

        parsed = output_parser.parse(response.content)
        bios = parsed.get("bios", [])
        if not isinstance(bios, list):
            raise ValueError("Invalid bios format")

        return {"brand_bio": bios, "billing_info": cls.tracker.billing_info}
