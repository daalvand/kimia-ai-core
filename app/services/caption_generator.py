from typing import Any, Dict, List
from langchain.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser
from langchain_core.language_models import BaseChatModel

from app.prompts.caption_generator_prompts import CAPTION_TEMPLATE, RESPONSE_SCHEMAS, get_word_count_description
from app.services.llm import LLMClient
from app.services.logging import log_ai_call

from app.utils.billing import TokenTracker, UsageExtractor
from app.utils.brand_model_formatter import BrandModelRenderer
from config import Config


class CaptionGenerator:
    def __init__(self, tracker: TokenTracker = None, llm_client: LLMClient = None):
        self.chat_model: BaseChatModel or None = None
        self.tracker: TokenTracker = tracker or TokenTracker()
        self.llm_client: LLMClient = llm_client or LLMClient(Config())

    def generate_captions(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))
        response = self._generate(input_data)

        return {
            "billing_info": self.tracker.billing_info,
            "captions": response,
        }

    def _generate(self, input_data: Dict[str, Any]) -> List[str]:
        output_parser = StructuredOutputParser.from_response_schemas(RESPONSE_SCHEMAS)

        format_instructions = output_parser.get_format_instructions()
        prompt = PromptTemplate(
            input_variables=[
                "brand_model",
                "context",
                "ideas",
                "refine",
                "post_length",
                "post_emojis",
                "post_hashtags",
                "post_language",
                "post_platform",
                "number",
                "length",
                "target",
                "format_instructions",
            ],
            template=CAPTION_TEMPLATE,
        )

        brand_model = input_data.get("brand_model") or {}
        formatted_brand_model = BrandModelRenderer.render_brand_model(brand_model)

        chain = prompt | self.chat_model

        response = chain.invoke(
            {
                "brand_model": formatted_brand_model,
                "context": input_data["context"],
                "ideas": input_data["ideas"],
                "refine": input_data["refine"],
                "post_length": input_data["post_length"],
                "post_emojis": input_data["post_emojis"],
                "post_hashtags": input_data["post_hashtags"],
                "post_language": input_data["post_language"],
                "post_platform": input_data["post_platform"],
                "number": input_data["number"],
                "target": input_data["post_language"],
                "length": get_word_count_description(input_data["post_length"]),
                "format_instructions": format_instructions,
            }
        )

        parsed = output_parser.parse(response.content)
        if not isinstance(parsed.get("posts", []), list):
            raise ValueError("Invalid response format. Expected a list of captions.")

        usage = UsageExtractor.extract(response)
        
        log_ai_call(
            model=str(input_data.get("ai_model", "unknown")),
            prompt=prompt,
            response=response.content,
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            cost=usage.total_cost,
            brand_model=formatted_brand_model,
            context=input_data["context"],
            ideas=input_data["ideas"],
            refine=input_data["refine"],
            post_length=input_data["post_length"],
            post_emojis=input_data["post_emojis"],
            post_hashtags=input_data["post_hashtags"],
            post_language=input_data["post_language"],
            post_platform=input_data["post_platform"],
            number=input_data["number"],
            length=get_word_count_description(input_data["post_length"]),
            target=input_data["post_language"],
            format_instructions=format_instructions
        )
        
        self.tracker.update(
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            total_tokens=usage.total_tokens,
            total_cost=usage.total_cost,
        )
        return parsed["posts"]
