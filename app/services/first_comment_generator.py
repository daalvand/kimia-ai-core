from typing import Any, Dict, List, Optional
from langchain.prompts import PromptTemplate
from langchain_core.language_models import BaseChatModel

from app.prompts.first_comment_generator_prompts import build_first_comment_template, get_output_parser
from app.services.llm import LLMClient
from app.services.logging import log_ai_call
from app.utils.billing import TokenTracker, UsageExtractor
from config import Config

class FirstCommentGenerator:
    def __init__(self, tracker: TokenTracker = None, llm_client: LLMClient = None):
        self.chat_model: Optional[BaseChatModel] = None
        self.tracker: TokenTracker = tracker or TokenTracker()
        self.llm_client: LLMClient = llm_client or LLMClient(Config())

    def generate_first_comments(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))
        comments = self._generate(input_data)
        return {"billing_info": self.tracker.billing_info, "comments": comments}

    def _generate(self, input_data: Dict[str, Any]) -> List[str]:
        template_text, prompt_vars = build_first_comment_template(input_data)
        prompt = PromptTemplate.from_template(template_text)
        response = (prompt | self.chat_model).invoke(prompt_vars)

        output_parser = get_output_parser()
        parsed = output_parser.parse(response.content)
        comments = parsed.get("comments", [])
        if not isinstance(comments, list):
            raise ValueError("Invalid response format. Expected a list of comments.")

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
            post=input_data.get("post"),
            comment_length=input_data.get("post_length"),
            comment_emojis=input_data.get("post_emojis"),
            comment_hashtags=input_data.get("post_hashtags"),
            comment_language=input_data.get("post_language"),
            comment_platform=input_data.get("post_platform"),
            number=input_data.get("number"),
        )

        return comments
