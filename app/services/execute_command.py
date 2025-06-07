from typing import Any, Dict
from langchain.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_community.callbacks import get_openai_callback
from langchain_core.exceptions import OutputParserException
from langchain_core.messages import BaseMessage

from app.models.common import SuccessResponse
from app.prompts.command_prompts import Prompts
from config import Config
from app.services.llm import LLMClient
from app.utils.billing import TokenTracker

cfg = Config()
llm_service = LLMClient(cfg)


class ExecuteCommand:
    """
    Central class orchestrating LLM interactions for various text commands.
    Each method corresponds to one endpoint and returns a dict with `output` list.
    Billing info is collected via TokenTracker.
    """

    tracker: TokenTracker = None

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

    @classmethod
    def _ensure_tracker(cls) -> None:
        if not cls.tracker:
            cls.tracker = TokenTracker()

    @classmethod
    def _build_prompt(cls, key: str, input_type: str | None) -> PromptTemplate:
        template_data = Prompts.get_prompt(key)
        template = template_data[input_type] if input_type else template_data

        extra_vars = cls.COMMANDS[key].get("extra_vars", [])

        return PromptTemplate(
            input_variables=(cls.COMMON_VARS + extra_vars), template=template
        )

    @classmethod
    def _safe_parse_response(
        cls, raw: BaseMessage, parser: StructuredOutputParser
    ) -> list:
        """
        Try to parse the raw LLM response safely.
        Falls back to stripping markdown/code block noise or using raw text if needed.
        """
        try:
            parsed = parser.parse(raw.text())["output"]
        except OutputParserException:
            parsed = raw

        return parsed if isinstance(parsed, list) else [parsed]

    @classmethod
    def _call_llm(cls, key: str, input_data: Dict[str, Any]) -> SuccessResponse:
        cls._ensure_tracker()

        schema = ResponseSchema(
            name="output",
            description="List of output texts",
            type="array",
        )
        parser = StructuredOutputParser.from_response_schemas([schema])
        format_instructions = parser.get_format_instructions()

        cmd_cfg = cls.COMMANDS[key]

        input_type = input_data.get("type") if cmd_cfg["needs_type"] else None
        prompt = cls._build_prompt(key, input_type)

        chain = prompt | llm_service.get_llm()

        with get_openai_callback() as cb:
            raw = chain.invoke(
                {**input_data, "format_instructions": format_instructions}
            )

        parsed = cls._safe_parse_response(raw, parser)

        cls.tracker.update(
            input_tokens=cb.prompt_tokens,
            output_tokens=cb.completion_tokens,
            total_tokens=cb.total_tokens,
            total_cost=cb.total_cost,
        )

        meta = {
            "input_text": input_data.get("text"),
            "billing_info": cls.tracker.billing_info,
        }
        return SuccessResponse(data=parsed, meta=meta)

    @classmethod
    def writing(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("writing", input_data)

    @classmethod
    def edit_length(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("edit_length", input_data)

    @classmethod
    def adjust_tone(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("adjust_tone", input_data)

    @classmethod
    def reshape(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("reshape", input_data)

    @classmethod
    def point_of_view(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("point_of_view", input_data)

    @classmethod
    def vocab_level(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("vocab_level", input_data)

    @classmethod
    def fix_grammar(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("fix_grammar", input_data)

    @classmethod
    def summarize(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("summarize", input_data)

    @classmethod
    def hashtags(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("hashtags", input_data)

    @classmethod
    def emojis(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("emojis", input_data)

    @classmethod
    def cta(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("cta", input_data)

    @classmethod
    def content_addons(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("content_addons", input_data)

    @classmethod
    def hooks(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("hooks", input_data)

    @classmethod
    def translate(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("translate", input_data)

    @classmethod
    def user_defined_command(cls, input_data: Dict[str, Any]) -> SuccessResponse:
        return cls._call_llm("user_defined_command", input_data)
