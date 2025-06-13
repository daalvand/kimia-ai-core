from typing import Any, Dict, List
from langchain.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_community.callbacks import get_openai_callback

from app.models.common import Language
from app.prompts.tagline_generator_prompts import TAGLINE_TEMPLATE
from app.services.llm import LLMClient
from app.utils.billing import TokenTracker
from app.utils.brand_model_formatter import BrandModelRenderer
from config import Config


class TaglineGenerator:
    def __init__(self, tracker: TokenTracker = None, llm: LLMClient = None):
        self.tracker = tracker or TokenTracker()
        self.llm = llm or LLMClient(Config()).get_llm()

    def generate_taglines(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        response = self._generate(input_data)

        return {
            "billing_info": self.tracker.billing_info,
            "taglines": response,
        }

    def _generate(self, input_data: Dict[str, Any]) -> List[str]:
        language = input_data.get("post_language", Language.ENGLISH.value)

        refine = input_data.get("refine")

        schema = ResponseSchema(name="taglines", description="A list of brand taglines for given brand")
        output_parser = StructuredOutputParser.from_response_schemas([schema])

        prompt = PromptTemplate(
            input_variables=[
                "brand_model",
                "refine",
                "number",
                "language",
                "format_instructions",
            ],
            template=TAGLINE_TEMPLATE,
        )

        formatted_brand_model = BrandModelRenderer.render_brand_model(input_data.get("brand_model") or {})
        format_instructions = output_parser.get_format_instructions()
        chain = prompt | self.llm

        with get_openai_callback() as cb:
            response = chain.invoke(
                {
                    "brand_model": formatted_brand_model,
                    "refine": refine,
                    "number": input_data["number"],
                    "language": language,
                    "format_instructions": format_instructions,
                }
            )

        parsed = output_parser.parse(response.content)
        if not isinstance(parsed.get("taglines", []), list):
            raise ValueError("Invalid response format. Expected a list of taglines.")

        self.tracker.update(
            input_tokens=cb.prompt_tokens,
            output_tokens=cb.completion_tokens,
            total_tokens=cb.total_tokens,
            total_cost=cb.total_cost,
        )
        return parsed["taglines"]
