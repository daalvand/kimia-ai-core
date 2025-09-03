from typing import Any, Dict, List, Optional
from langchain.prompts import PromptTemplate
from langchain_core.language_models import BaseChatModel

from app.prompts.bio_generator_prompts import build_bio_template, get_output_parser
from app.services.llm import LLMClient
from app.services.logging import log_ai_call
from app.utils.billing import TokenTracker, UsageExtractor
from config import Config

class BioGenerator:
    def __init__(self, tracker: TokenTracker = None, llm_client: LLMClient = None):
        self.chat_model: Optional[BaseChatModel] = None
        self.tracker: TokenTracker = tracker or TokenTracker()
        self.llm_client: LLMClient = llm_client or LLMClient(Config())

    def generate_bio(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))
        bios = self._generate(input_data)
        return {"brand_bio": bios, "billing_info": self.tracker.billing_info}

    def _generate(self, input_data: Dict[str, Any]) -> List[str]:
        template_text, prompt_vars = build_bio_template(input_data)
        prompt = PromptTemplate.from_template(template_text)
        response = (prompt | self.chat_model).invoke(prompt_vars)

        output_parser = get_output_parser()
        parsed = output_parser.parse(response.content)
        bios = parsed.get("bios", [])
        if not isinstance(bios, list):
            raise ValueError("Invalid bios format")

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
            language=input_data.get("language") or input_data.get("post_language"),
        )

        return bios
