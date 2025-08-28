from typing import Dict, Any
from langchain.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser
from langchain_core.language_models import BaseChatModel

from app.prompts.bio_generator_prompts import BIO_TEMPLATE, RESPONSE_SCHEMAS
from app.services.llm import LLMClient
from app.services.logging.request_context import get_current_request_id
from app.utils.billing import TokenTracker, UsageExtractor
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

        response = chain.invoke(
            {
                "brand_model": brand_model,
                "refine": input_data.get("refine", ""),
                "number": input_data["number"],
                "language": language,
                "format_instructions": format_instructions,
            }
        )

        usage = UsageExtractor.extract(response)

        # Get request_id from context and add AI call to log
        request_id = get_current_request_id()
        if request_id:
            from app.services.logging import request_logger
            request_logger.add_ai_call(
                request_id=request_id,
                model=str(input_data.get("ai_model", "unknown")),
                prompt=str(prompt),
                response=response.content,
                input_tokens=usage.input_tokens,
                output_tokens=usage.output_tokens,
                cost=usage.total_cost
            )

        self.tracker.update(
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            total_tokens=usage.total_tokens,
            total_cost=usage.total_cost,
        )

        parsed = output_parser.parse(response.content)
        bios = parsed.get("bios", [])
        if not isinstance(bios, list):
            raise ValueError("Invalid bios format")

        return {"brand_bio": bios, "billing_info": self.tracker.billing_info}
