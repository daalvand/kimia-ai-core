from typing import Any, Dict, List, Optional
from langchain_core.language_models import BaseChatModel

from app.prompts.bio_generator_prompts import build_bio_prompt, get_output_parser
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
        prompt_text = build_bio_prompt(input_data)
        response = self.chat_model.invoke(prompt_text)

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

        log_ai_call(
            model=str(input_data.get("ai_model", "unknown")),
            prompt=prompt_text,
            response=response.content,
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            cost=usage.total_cost,
        )

        return bios
