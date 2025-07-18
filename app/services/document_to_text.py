from typing import Any, Dict, List
from langchain.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser
from langchain_community.callbacks import get_openai_callback
from langchain_core.language_models import BaseChatModel

from app.prompts.document_to_text_prompts import DOCUMENT_TO_TEXT_TEMPLATE, RESPONSE_SCHEMAS
from app.services.llm import LLMClient
from app.utils.billing import TokenTracker
from app.utils.brand_model_formatter import BrandModelRenderer
from config import Config


class DocumentToText:
    def __init__(self,tracker: TokenTracker = None,llm_client: LLMClient = None):
        self.chat_model: BaseChatModel or None = None
        self.tracker = tracker or TokenTracker()
        self.llm_client = llm_client or LLMClient(Config())

    def generate_texts(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        input_data keys:
          - brand_model: dict
          - documents: List[str]
          - output_format: str
          - language: str
          - include_metadata: bool
        """
        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))

        results = self._convert(input_data)

        return {
            "billing_info": self.tracker.billing_info,
            "texts": results,
        }

    def _convert(self, input_data: Dict[str, Any]) -> List[str]:
        output_parser = StructuredOutputParser.from_response_schemas(RESPONSE_SCHEMAS)
        format_instructions = output_parser.get_format_instructions()

        brand_model = input_data.get("brand_model") or {}
        formatted_brand = BrandModelRenderer.render_brand_model(brand_model)

        # Build prompt template
        prompt = PromptTemplate(
            input_variables=[
                "brand_model",
                "documents",
                "output_format",
                "language",
                "include_metadata",
                "format_instructions",
            ],
            template=DOCUMENT_TO_TEXT_TEMPLATE,
        )

        chain = prompt | self.chat_model

        with get_openai_callback() as cb:
            response = chain.invoke(
                {
                    "brand_model": formatted_brand,
                    "documents": input_data["documents"],
                    "output_format": input_data["output_format"],
                    "language": input_data["language"],
                    "include_metadata": input_data["include_metadata"],
                    "format_instructions": format_instructions,
                }
            )

        parsed = output_parser.parse(response.content)
        texts = parsed.get("texts")
        if not isinstance(texts, list):
            raise ValueError("Invalid response format. Expected a list of texts.")

        self.tracker.update(
            input_tokens=cb.prompt_tokens,
            output_tokens=cb.completion_tokens,
            total_tokens=cb.total_tokens,
            total_cost=cb.total_cost,
        )

        return texts