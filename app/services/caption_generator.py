from typing import Any, Dict, List
from langchain.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_community.callbacks import get_openai_callback

from app.prompts.caption_generator_prompts import CAPTION_TEMPLATE
from app.services.llm import LLMClient
from app.utils.billing import TokenTracker
from app.utils.brand_model_formatter import render_brand_model
from config import Config


class CaptionGenerator:
    tracker: TokenTracker = TokenTracker()
    llm = LLMClient(Config()).get_llm()

    @classmethod
    def generate_captions(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        response = cls._generate(input_data)

        return {
            "billing_info": cls.tracker.billing_info,
            "captions": response,
        }

    @classmethod
    def _generate(cls, input_data: Dict[str, Any]) -> List[str]:
        schema = ResponseSchema(
            name="posts", description="A list of social media posts for given idea and topic", type="array"
        )
        output_parser = StructuredOutputParser.from_response_schemas([schema])

        language = input_data["post_language"]
        format_instructions = output_parser.get_format_instructions()
        post_length = input_data["post_length"]
        post_emojis = input_data["post_emojis"]
        post_hashtags = input_data["post_hashtags"]
        post_language = input_data["post_language"]
        post_platform = input_data["post_platform"]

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

        formatted_brand_model = render_brand_model(input_data.get("brand_model") or {})
        chain = prompt | cls.llm

        with get_openai_callback() as cb:
            response = chain.invoke(
                {
                    "brand_model": formatted_brand_model,
                    "context": input_data["context"],
                    "ideas": input_data["ideas"],
                    "refine": input_data["refine"],
                    "post_length": post_length,
                    "post_emojis": post_emojis,
                    "post_hashtags": post_hashtags,
                    "post_language": post_language,
                    "post_platform": post_platform,
                    "number": input_data["number"],
                    "target": language,
                    "format_instructions": format_instructions,
                }
            )

        parsed = output_parser.parse(response.content)
        if not isinstance(parsed.get("posts", []), list):
            raise ValueError("Invalid response format. Expected a list of captions.")

        cls.tracker.update(
            input_tokens=cb.prompt_tokens,
            output_tokens=cb.completion_tokens,
            total_tokens=cb.total_tokens,
            total_cost=cb.total_cost,
        )
        return parsed["posts"]
