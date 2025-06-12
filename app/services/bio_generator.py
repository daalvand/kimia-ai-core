from typing import Dict, Any
from langchain.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_community.callbacks import get_openai_callback

from app.prompts.bio_generator_prompts import BIO_TEMPLATE
from app.services.llm import LLMClient
from app.utils.billing import TokenTracker
from app.utils.inputs import get_language_from_input_brand_model
from config import Config


class BioGenerator:
    def __init__(self, tracker: TokenTracker = None, llm: LLMClient = None):
        self.tracker = tracker or TokenTracker()
        self.llm = llm or LLMClient(Config()).get_llm()

    def generate_bio(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        schema = ResponseSchema(name="bios", description="List of brand bios", type="array")
        output_parser = StructuredOutputParser.from_response_schemas([schema])
        format_instructions = output_parser.get_format_instructions()

        prompt = PromptTemplate(
            input_variables=["brand_model", "refine", "number", "target", "format_instructions"],
            template=BIO_TEMPLATE,
        )

        brand_model = input_data.get("brand_model") or {}

        language = get_language_from_input_brand_model(input_data)
        chain = prompt | self.llm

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

        self.tracker.update(
            input_tokens=cb.prompt_tokens,
            output_tokens=cb.completion_tokens,
            total_tokens=cb.total_tokens,
            total_cost=cb.total_cost,
        )

        parsed = output_parser.parse(response.content)
        bios = parsed.get("bios", [])
        if not isinstance(bios, list):
            raise ValueError("Invalid bios format")

        return {"brand_bio": bios, "billing_info": self.tracker.billing_info}
