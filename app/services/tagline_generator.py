from typing import Any, Dict, List, Optional
from langchain.prompts import PromptTemplate
from langchain_core.language_models import BaseChatModel

from app.prompts.tagline_generator_prompts import build_tagline_template, get_output_parser
from app.services.llm import LLMClient
from app.services.logging import log_ai_call
from app.utils.billing import TokenTracker, UsageExtractor
from config import Config

class TaglineGenerator:
    def __init__(self, tracker: TokenTracker = None, llm_client: LLMClient = None):
        self.chat_model: Optional[BaseChatModel] = None
        self.tracker: TokenTracker = tracker or TokenTracker()
        self.llm_client: LLMClient = llm_client or LLMClient(Config())

    def generate_taglines(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))
        taglines = self._generate(input_data)
        return {"billing_info": self.tracker.billing_info, "taglines": taglines}

    def _generate(self, input_data: Dict[str, Any]) -> List[str]:
        template_text, prompt_vars = build_tagline_template(input_data)
        prompt = PromptTemplate.from_template(template_text)
        response = (prompt | self.chat_model).invoke(prompt_vars)

        output_parser = get_output_parser()
        parsed = output_parser.parse(response.content)
        taglines = parsed.get("taglines", [])
        if not isinstance(taglines, list):
            raise ValueError("Invalid response format. Expected a list of taglines.")

        usage = UsageExtractor.extract(response)
        self.tracker.update(
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            total_tokens=usage.total_tokens,
            total_cost=usage.total_cost,
        )

        try:
            rendered_prompt = prompt.format(**prompt_vars)
        except Exception:
            rendered_prompt = template_text

        log_ai_call(
            model=str(input_data.get("ai_model", "unknown")),
            prompt=rendered_prompt,
            response=response.content,
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            cost=usage.total_cost,
            brand_model=input_data.get("brand_model"),
            refine=input_data.get("refine"),
            number=input_data.get("number"),
            language=input_data.get("post_language"),
        )

        return taglines
