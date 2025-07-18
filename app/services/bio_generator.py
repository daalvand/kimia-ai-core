from typing import Dict, Any
from langchain.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser
from langchain_community.callbacks import get_openai_callback
from langchain_core.language_models import BaseChatModel

from app.prompts.bio_generator_prompts import BIO_TEMPLATE, RESPONSE_SCHEMAS
from app.services.llm import LLMClient
from app.utils.billing import TokenTracker
from app.utils.inputs import get_language_from_input_brand_model
from config import Config


class BioGenerator:
    def __init__(self, tracker: TokenTracker = None, llm_client: LLMClient = None):
        self.chat_model: BaseChatModel or None = None
        self.tracker: TokenTracker = tracker or TokenTracker()
        self.llm_client: LLMClient = llm_client or LLMClient(Config())

    def generate_bio(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))
        output_parser = StructuredOutputParser.from_response_schemas(RESPONSE_SCHEMAS)
        format_instructions = output_parser.get_format_instructions()

        prompt = PromptTemplate(
            input_variables=["brand_model", "refine", "number", "language", "format_instructions"],
            template=BIO_TEMPLATE,
        )

        brand_model = input_data.get("brand_model") or {}

        language = get_language_from_input_brand_model(input_data)
        chain = prompt | self.chat_model

        with get_openai_callback() as cb:
            response = chain.invoke(
                {
                    "brand_model": brand_model,
                    "refine": input_data.get("refine", ""),
                    "number": input_data["number"],
                    "language": language,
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
