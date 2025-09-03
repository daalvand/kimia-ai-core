from typing import Any, Dict, Optional
from langchain.output_parsers import StructuredOutputParser
from langchain_core.language_models import BaseChatModel

from app.prompts.document_to_text_prompts import (
    build_document_to_text_prompt,
    build_document_to_text_template,
    get_output_parser,
)
from app.services.document_loader import DocumentLoader
from app.services.llm import LLMClient
from app.services.logging import log_ai_call
from app.utils.billing import TokenTracker, UsageExtractor
from app.utils.inputs import convert_input_post_config
from config import Config


class DocumentToText:
    def __init__(self, tracker: TokenTracker = None, llm_client: LLMClient = None):
        self.chat_model: Optional[BaseChatModel] = None
        self.tracker = tracker or TokenTracker()
        self.llm_client = llm_client or LLMClient(Config())

    def generate_texts(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        input_data = convert_input_post_config(input_data)

        documents = DocumentLoader.load([input_data["document"]])
        if not documents or not (documents[0].page_content or "").strip():
            return {"billing_info": self.tracker.billing_info, "text": ""}

        document = documents[0]
        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))

        payload = dict(input_data)
        payload["document"] = document.page_content

        text = self._convert(payload)
        return {"billing_info": self.tracker.billing_info, "text": text}

    def _convert(self, input_data: Dict[str, Any]) -> str:
        prompt_text = build_document_to_text_prompt(input_data)
        response = self.chat_model.invoke(prompt_text)

        output_parser: StructuredOutputParser = get_output_parser()
        parsed = output_parser.parse(response.content)
        text = parsed.get("text")
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Invalid response format. Expected a non-empty 'text' string.")

        usage = UsageExtractor.extract(response)
        self.tracker.update(
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            total_tokens=usage.total_tokens,
            total_cost=usage.total_cost,
        )

        try:
            template_text, prompt_vars = build_document_to_text_template(input_data)
            rendered_prompt = template_text.format(**prompt_vars)
        except Exception:
            rendered_prompt = prompt_text

        post_config = input_data.get("post_config") or {}
        flags = post_config.get("flags") or {}
        log_ai_call(
            model=str(input_data.get("ai_model", "unknown")),
            prompt=rendered_prompt,
            response=response.content,
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            cost=usage.total_cost,
        )

        return text
