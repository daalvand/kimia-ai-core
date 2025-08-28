from typing import Any, Dict, List
from langchain.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_core.language_models import BaseChatModel

from app.models.common import Language
from app.prompts.tagline_generator_prompts import TAGLINE_TEMPLATE
from app.services.llm import LLMClient
from app.services.logging.request_context import get_current_request_id
from app.utils.billing import TokenTracker, UsageExtractor
from app.utils.brand_model_formatter import BrandModelRenderer
from config import Config


class TaglineGenerator:
    def __init__(self, tracker: TokenTracker = None, llm_client: LLMClient = None):
        self.chat_model: BaseChatModel or None = None
        self.tracker = tracker or TokenTracker()
        self.llm_client: LLMClient = llm_client or LLMClient(Config())

    def generate_taglines(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))
        response = self._generate(input_data)

        return {
            "billing_info": self.tracker.billing_info,
            "taglines": response,
        }

    def _generate(self, input_data: Dict[str, Any]) -> List[str]:
        language = input_data.get("post_language", Language.ENGLISH.value)

        refine = input_data.get("refine")

        schema = ResponseSchema(name="taglines", description="A list of brand taglines for given brand")
        output_parser = StructuredOutputParser.from_response_schemas([schema])

        prompt = PromptTemplate(
            input_variables=[
                "brand_model",
                "refine",
                "number",
                "language",
                "format_instructions",
            ],
            template=TAGLINE_TEMPLATE,
        )

        formatted_brand_model = BrandModelRenderer.render_brand_model(input_data.get("brand_model") or {})
        format_instructions = output_parser.get_format_instructions()
        chain = prompt | self.chat_model

        response = chain.invoke(
            {
                "brand_model": formatted_brand_model,
                "refine": refine,
                "number": input_data["number"],
                "language": language,
                "format_instructions": format_instructions,
            }
        )

        parsed = output_parser.parse(response.content)
        if not isinstance(parsed.get("taglines", []), list):
            raise ValueError("Invalid response format. Expected a list of taglines.")

        usage = UsageExtractor.extract(response)
        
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
        return parsed["taglines"]
