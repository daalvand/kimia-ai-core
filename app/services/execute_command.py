from typing import Any, Dict
from langchain.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser
from langchain_core.exceptions import OutputParserException
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import BaseMessage

from app.models.common import SuccessResponse
from app.prompts.command_prompts import Prompts, RESPONSE_SCHEMAS
from config import Config
from app.services.llm import LLMClient
from app.services.logging.request_context import get_current_request_id
from app.utils.billing import TokenTracker, UsageExtractor


class ExecuteCommand:
    """
    Central class orchestrating LLM interactions for various text commands.
    Each method corresponds to one endpoint and returns a dict with `output` list.
    Billing info is collected via TokenTracker.
    """

    def __init__(self, tracker: TokenTracker = None, llm_client: LLMClient = None):
        self.chat_model: BaseChatModel or None = None
        self.tracker: TokenTracker = tracker or TokenTracker()
        self.llm_client: LLMClient = llm_client or LLMClient(Config())

    COMMANDS = {
        "writing": {"needs_type": True},
        "edit_length": {"needs_type": True},
        "adjust_tone": {"needs_type": True},
        "reshape": {"needs_type": True},
        "point_of_view": {"needs_type": True},
        "vocab_level": {"needs_type": True},
        "fix_grammar": {"needs_type": False},
        "summarize": {"needs_type": True},
        "hashtags": {"needs_type": False},
        "emojis": {"needs_type": False},
        "cta": {"needs_type": True},
        "content_addons": {"needs_type": True},
        "hooks": {"needs_type": True},
        "translate": {"needs_type": False, "extra_vars": ["target_language"]},
        "user_defined_command": {"needs_type": False, "extra_vars": ["command"]},
    }

    COMMON_VARS = [
        "text",
        "number",
        "refine",
        "post_length",
        "post_emojis",
        "post_hashtags",
        "post_language",
        "post_platform",
        "format_instructions",
    ]

    def _build_prompt(self, key: str, input_type: str | None) -> PromptTemplate:
        template_data = Prompts.get_prompt(key)
        template = template_data[input_type] if input_type else template_data
        extra_vars = self.COMMANDS[key].get("extra_vars", [])
        return PromptTemplate(input_variables=(self.COMMON_VARS + extra_vars), template=template)

    @classmethod
    def _safe_parse_response(cls, raw: BaseMessage, parser: StructuredOutputParser) -> list:
        """
        Try to parse the raw LLM response safely.
        Falls back to stripping markdown/code block noise or using raw text if needed.
        """
        try:
            parsed = parser.parse(raw.text())["output"]
        except OutputParserException:
            parsed = raw

        return parsed if isinstance(parsed, list) else [parsed]

    def _call_llm(self, key: str, input_data: Dict[str, Any]) -> SuccessResponse:
        parser = StructuredOutputParser.from_response_schemas(RESPONSE_SCHEMAS)
        format_instructions = parser.get_format_instructions()
        cmd_cfg = self.COMMANDS[key]
        input_type = input_data.get("type") if cmd_cfg["needs_type"] else None
        prompt = self._build_prompt(key, input_type)

        chain = prompt | self.chat_model
        response = chain.invoke({**input_data, "format_instructions": format_instructions})
        parsed   = self._safe_parse_response(response, parser)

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
        meta = {
            "input_text": input_data.get("text"),
            "billing_info": self.tracker.billing_info,
        }
        return SuccessResponse(data=parsed, meta=meta)

    def execute_command(self, key: str, input_data: Dict[str, Any]) -> SuccessResponse:
        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))
        return self._call_llm(key, input_data)
