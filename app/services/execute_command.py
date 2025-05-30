from typing import Any, Dict
import re

from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_community.callbacks import get_openai_callback
from langchain_core.exceptions import OutputParserException

from config import Config
from app.services.llm import LLMClient
from app.utils.prompts import Prompts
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

    @staticmethod
    def _build_prompt(template: str, variables: list[str]) -> PromptTemplate:
        return PromptTemplate(input_variables=variables, template=template)

    @classmethod
    def _ensure_tracker(cls) -> None:
        """Ensure the class has a tracker initialized."""
        cls.tracker = cls.tracker or TokenTracker()

    @classmethod
    def _safe_parse_response(cls, raw: str, parser: StructuredOutputParser) -> list:
        """
        Try to parse the raw LLM response safely.
        Falls back to stripping markdown/code block noise or using raw text if needed.
        """
        try:
            parsed = parser.parse(raw)["results"]
        except OutputParserException:
            parsed = raw

        if not isinstance(parsed, list):
            parsed = [parsed]

        return parsed

    @classmethod
    def _call_llm(
            cls,
            prompt: PromptTemplate,
            input_data: Dict[str, Any],
            schema: ResponseSchema
    ) -> Dict[str, Any]:
        cls._ensure_tracker()

        parser = StructuredOutputParser.from_response_schemas([schema])
        format_instructions = parser.get_format_instructions()
        chain = LLMChain(llm=llm_service.get_llm(), prompt=prompt)

        with get_openai_callback() as cb:
            raw = chain.run({**input_data, "format_instructions": format_instructions})

        parsed = cls._safe_parse_response(raw, parser)

        cls.tracker.update(
            input_tokens=cb.prompt_tokens,
            output_tokens=cb.completion_tokens,
            total_tokens=cb.total_tokens,
            total_cost=cb.total_cost
        )

        meta = {"input_text": input_data.get("text"), "billing_info": cls.tracker.billing_info}
        return {"data": parsed, "meta": meta}

    @classmethod
    def writing(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("writing")[input_data["type"]]
        schema = ResponseSchema(name="results", description="List of texts")
        prompt = cls._build_prompt(tpl, ["text", "number", "refine", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)

    @classmethod
    def edit_length(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("edit_length")[input_data["type"]]
        schema = ResponseSchema(name="results", description="List of texts")
        prompt = cls._build_prompt(tpl, ["text", "number", "refine", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)

    @classmethod
    def adjust_tone(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("adjust_tone")
        schema = ResponseSchema(name="results", description="List of texts")
        prompt = cls._build_prompt(tpl, ["text", "type", "refine", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)

    @classmethod
    def reshape(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("reshape")[input_data["type"]]
        schema = ResponseSchema(name="results", description="List of texts")
        prompt = cls._build_prompt(tpl, ["text", "number", "refine", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)

    @classmethod
    def point_of_view(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("point_of_view")[input_data["type"]]
        schema = ResponseSchema(name="results", description="List of texts")
        prompt = cls._build_prompt(tpl, ["text", "number", "refine", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)

    @classmethod
    def vocab_level(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("vocab_level")[input_data["type"]]
        schema = ResponseSchema(name="results", description="List of texts")
        prompt = cls._build_prompt(tpl, ["text", "number", "refine", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)

    @classmethod
    def fix_grammar(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("fix_grammar")
        schema = ResponseSchema(name="results", description="List of texts")
        prompt = cls._build_prompt(tpl, ["text", "refine", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)

    @classmethod
    def summarize(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("summarize")[input_data["type"]]
        schema = ResponseSchema(name="results", description="List of texts")
        prompt = cls._build_prompt(tpl, ["text", "number", "refine", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)

    @classmethod
    def hashtags(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("hashtags")
        schema = ResponseSchema(name="results", description="List of hashtags")
        prompt = cls._build_prompt(tpl, ["text", "number", "refine", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)

    @classmethod
    def emojis(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("emojis")
        schema = ResponseSchema(name="results", description="List of emojis")
        prompt = cls._build_prompt(tpl, ["text", "number", "refine", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)

    @classmethod
    def cta(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("cta")[input_data["type"]]
        schema = ResponseSchema(name="results", description="List of CTAs")
        prompt = cls._build_prompt(tpl, ["text", "number", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)

    @classmethod
    def content_addons(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("addons")[input_data["type"]]
        schema = ResponseSchema(name="results", description="List of content addons")
        prompt = cls._build_prompt(tpl, ["text", "number", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)

    @classmethod
    def hooks(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("hooks")[input_data["type"]]
        schema = ResponseSchema(name="results", description="List of hooks")
        prompt = cls._build_prompt(tpl, ["text", "number", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)

    @classmethod
    def translate(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("translate")
        schema = ResponseSchema(name="results", description="Translated text")
        prompt = cls._build_prompt(tpl, ["text", "target_language", "refine", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)

    @classmethod
    def user_defined_command(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        tpl = Prompts.get_prompt("user_defined")
        schema = ResponseSchema(name="results", description="Custom command results")
        prompt = cls._build_prompt(tpl, ["text", "number", "command", "format_instructions"])
        return cls._call_llm(prompt, input_data, schema)
