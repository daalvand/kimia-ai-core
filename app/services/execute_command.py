from typing import Any, Dict, Optional
from langchain.output_parsers import StructuredOutputParser
from langchain_core.language_models import BaseChatModel

from app.models.common import SuccessResponse
from app.prompts.command_prompts import get_output_parser, build_command_template, build_command_prompt
from config import Config
from app.services.llm import LLMClient
from app.services.logging import log_ai_call
from app.utils.billing import TokenTracker, UsageExtractor


class ExecuteCommand:
    def __init__(self, tracker: TokenTracker = None, llm_client: LLMClient = None):
        self.chat_model: Optional[BaseChatModel] = None
        self.tracker: TokenTracker = tracker or TokenTracker()
        self.llm_client: LLMClient = llm_client or LLMClient(Config())

    def _safe_parse_response(self, raw, parser: StructuredOutputParser) -> list:
        try:
            parsed = parser.parse(raw.content)["output"]
        except Exception:
            parsed = raw.content
        return parsed if isinstance(parsed, list) else [parsed]

    def _call_llm(self, category: str, input_data: Dict[str, Any]) -> SuccessResponse:
        prompt_text = build_command_prompt(category, input_data)
        response = self.chat_model.invoke(prompt_text)

        parser = get_output_parser()
        parsed = self._safe_parse_response(response, parser)

        usage = UsageExtractor.extract(response)
        self.tracker.update(
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            total_tokens=usage.total_tokens,
            total_cost=usage.total_cost,
        )

        log_ai_call(
            model=str(input_data.get("ai_model", "unknown")),
            prompt=prompt_text,
            response=response.content,
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            cost=usage.total_cost,
        )

        meta = {"input_text": input_data.get("text"), "billing_info": self.tracker.billing_info}
        return SuccessResponse(data=parsed, meta=meta)

    def execute_command(self, category: str, input_data: Dict[str, Any]) -> SuccessResponse:
        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))
        return self._call_llm(category, input_data)
