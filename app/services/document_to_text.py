from typing import Any, Dict

from langchain.output_parsers import StructuredOutputParser
from langchain.prompts import PromptTemplate
from langchain_core.language_models import BaseChatModel

from app.prompts.document_to_text_prompts import DOCUMENT_TO_TEXT_TEMPLATE, RESPONSE_SCHEMAS
from app.services.document_loader import DocumentLoader
from app.services.llm import LLMClient
from app.services.logging import log_ai_call

from app.utils.billing import TokenTracker, UsageExtractor
from app.utils.inputs import convert_input_post_config
from config import Config


class DocumentToText:
    def __init__(self, tracker: TokenTracker = None, llm_client: LLMClient = None):
        self.chat_model: BaseChatModel or None = None
        self.tracker = tracker or TokenTracker()
        self.llm_client = llm_client or LLMClient(Config())

    def generate_texts(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        input_data keys:
          - brand_model: dict
          - document: str
          - post_config: PostConfig (optional)
          - ai_model: AiModel (optional)
        """
        # Convert input data to standardized format
        input_data = convert_input_post_config(input_data)

        documents = DocumentLoader.load([input_data["document"]])
        if not documents or not documents[0].page_content.strip():
            return {
                "billing_info": self.tracker.billing_info,
                "text": "",
            }

        document = documents[0]

        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))
        input_data["document"] = document.page_content
        result = self._convert(input_data)

        return {
            "billing_info": self.tracker.billing_info,
            "text": result,
        }

    def _convert(self, input_data: Dict[str, Any]) -> str:
        output_parser = StructuredOutputParser.from_response_schemas(RESPONSE_SCHEMAS)
        format_instructions = output_parser.get_format_instructions()

        prompt = PromptTemplate(
            input_variables=[
                "document",
                "post_length",
                "post_emojis",
                "post_hashtags",
                "post_language",
                "post_platform",
                "format_instructions",
            ],
            template=DOCUMENT_TO_TEXT_TEMPLATE,
        )

        chain = prompt | self.chat_model

        post_config = input_data.get("post_config") or {}
        response = chain.invoke(
            {
                "document": input_data.get("document"),
                "post_length": post_config.get("length"),
                "post_emojis": post_config.get("flags", {}).get("emojis"),
                "post_hashtags": post_config.get("flags", {}).get("hashtags"),
                "post_language": post_config.get("language"),
                "post_platform": post_config.get("platform"),
                "format_instructions": format_instructions,
            }
        )

        parsed = output_parser.parse(response.content)
        text = parsed.get("text")
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Invalid response format. Expected a non-empty text string.")

        usage = UsageExtractor.extract(response)
        
        log_ai_call(
            model=str(input_data.get("ai_model", "unknown")),
            prompt=prompt,
            response=response.content,
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            cost=usage.total_cost,
            document=input_data.get("document"),
            post_length=post_config.get("length"),
            post_emojis=post_config.get("flags", {}).get("emojis"),
            post_hashtags=post_config.get("flags", {}).get("hashtags"),
            post_language=post_config.get("language"),
            post_platform=post_config.get("platform"),
            format_instructions=format_instructions
        )
        
        self.tracker.update(
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            total_tokens=usage.total_tokens,
            total_cost=usage.total_cost,
        )

        return text
