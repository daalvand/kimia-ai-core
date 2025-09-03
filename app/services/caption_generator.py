from typing import Any, Dict, List, Optional
from langchain_core.language_models import BaseChatModel

from app.prompts.caption_generator_prompts import build_caption_prompt, get_output_parser
from app.services.llm import LLMClient
from app.services.logging.helpers import log_ai_call
from app.utils.billing import TokenTracker, UsageExtractor
from config import Config

class CaptionGenerator:
    def __init__(self, tracker: TokenTracker = None, llm_client: LLMClient = None):
        self.chat_model: Optional[BaseChatModel] = None
        self.tracker: TokenTracker = tracker or TokenTracker()
        self.llm_client: LLMClient = llm_client or LLMClient(Config())

    def generate_captions(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))
        posts = self._generate(input_data)
        return {"billing_info": self.tracker.billing_info, "captions": posts}

    def _generate(self, input_data: Dict[str, Any]) -> List[str]:
        prompt_text = build_caption_prompt(input_data)
        response    = self.chat_model.invoke(prompt_text)

        output_parser = get_output_parser()
        parsed = output_parser.parse(response.content)
        posts = parsed.get("posts", [])
        if not isinstance(posts, list):
            raise ValueError("Invalid response format. Expected a list of captions under 'posts'.")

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
            cost=usage.total_cost
        )

        return posts
