from typing import Any, Dict, List, Optional
from langchain_core.language_models import BaseChatModel

from app.prompts.first_comment_generator_prompts import (
    build_first_comment_prompt,
    get_output_parser as get_comment_parser,
)
from app.services.llm import LLMClient
from app.services.logging import log_ai_call
from app.utils.billing import TokenTracker, UsageExtractor
from config import Config


class FirstCommentGenerator:
    def __init__(self, tracker: TokenTracker = None, llm_client: LLMClient = None):
        self.chat_model: Optional[BaseChatModel] = None
        self.tracker: TokenTracker = tracker or TokenTracker()
        self.llm_client: LLMClient = llm_client or LLMClient(Config())

    def generate(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))
        comments = self._generate(input_data)
        return {"comments": comments, "billing_info": self.tracker.billing_info}

    def _generate(self, input_data: Dict[str, Any]) -> List[str]:
        prompt_text = build_first_comment_prompt(input_data)
        response = self.chat_model.invoke(prompt_text)

        output_parser = get_comment_parser()
        parsed = output_parser.parse(response.content)
        comments = parsed.get("comments", [])
        if not isinstance(comments, list):
            raise ValueError("Invalid comments format")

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

        return comments
