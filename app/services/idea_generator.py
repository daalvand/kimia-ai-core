from typing import Any, Dict, List
from langchain.prompts import PromptTemplate, ChatPromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_community.callbacks import get_openai_callback
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_core.retrievers import BaseRetriever

from app.models.common import Language
from app.prompts.idea_generator_prompts import SYSTEM_PROMPT, IDEA_TEMPLATE
from app.services.document_vector_generator import DocumentVectorGenerator
from app.services.llm import LLMClient
from app.utils.billing import TokenTracker
from app.utils.brand_model_formatter import render_brand_model
from config import Config


class IdeaGenerator:
    tracker: TokenTracker = None
    llm = LLMClient(Config()).get_llm()

    @classmethod
    def _ensure_tracker(cls):
        if not cls.tracker:
            cls.tracker = TokenTracker()

    @classmethod
    def generate_ideas(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        cls._ensure_tracker()
        proceed_knowledge_base = cls._get_proceed_knowledge_base(input_data)
        response = cls._generate(input_data, proceed_knowledge_base)
        return {
            "knowledge_base_info": proceed_knowledge_base,
            "billing_info": cls.tracker.billing_info,
            "ideas": response,
        }

    @classmethod
    def _get_proceed_knowledge_base(cls, input_data: Dict[str, Any]) -> str:
        brand_model = input_data.get("brand_model") or {}
        raw_knowledge_base = cls._get_raw_knowledge_bases(brand_model)
        knowledge_query = input_data.get("user_query", input_data.get("context"))

        proceed_knowledge_base = ""
        if knowledge_query.strip() and raw_knowledge_base:
            retriever = cls._create_knowledge_base_retriever(raw_knowledge_base)
            proceed_knowledge_base = cls._proceed_knowledge_base(knowledge_query, retriever)
        return proceed_knowledge_base

    @classmethod
    def _get_raw_knowledge_bases(cls, brand_model: Dict[str, Any]) -> List[str]:
        knowledge_bases = brand_model.get("knowledge_base") or {}
        documents = knowledge_bases.get("documents", [])
        landing_pages = knowledge_bases.get("landing_pages", [])
        social_media = knowledge_bases.get("social_media", [])

        return documents + landing_pages + social_media

    @staticmethod
    def _create_knowledge_base_retriever(
        knowladge_base_data: List[str],
    ) -> BaseRetriever:
        doc_gen = DocumentVectorGenerator(Config())
        doc_gen.insert_or_fetch_documents(knowladge_base_data)
        return doc_gen.get_retriever()

    @classmethod
    def _proceed_knowledge_base(cls, query: str, retriever) -> str:
        if not query.strip():
            return ""

        prompt = ChatPromptTemplate.from_messages([("system", SYSTEM_PROMPT), ("human", "{input}")])

        chain = create_retrieval_chain(retriever, create_stuff_documents_chain(cls.llm, prompt))
        with get_openai_callback() as cb:
            results = chain.invoke({"input": query})
        cls.tracker.update(
            input_tokens=cb.prompt_tokens,
            output_tokens=cb.completion_tokens,
            total_tokens=cb.total_tokens,
            total_cost=cb.total_cost,
        )
        return results["answer"]

    @classmethod
    def _generate(cls, input_data: Dict[str, Any], knowledge_info: str) -> List[str]:
        brand_model = input_data.get("brand_model") or {}
        target_audience = brand_model.get("target_audience") or {}
        demographics = target_audience.get("demographics") or {}
        language = demographics.get("language") or Language.ENGLISH.value

        schema = ResponseSchema(name="ideas", description="List of ideas", type="array")
        output_parser = StructuredOutputParser.from_response_schemas([schema])
        prompt = PromptTemplate(
            input_variables=[
                "brand_model",
                "context",
                "knowledge_base_info",
                "refine",
                "number",
                "target",
                "format_instructions",
            ],
            template=IDEA_TEMPLATE,
        )

        formatted_brand_model = render_brand_model(brand_model)
        format_instructions = output_parser.get_format_instructions()
        chain = prompt | cls.llm
        with get_openai_callback() as cb:
            response = chain.invoke(
                {
                    "context": input_data["context"],
                    "knowledge_base_info": knowledge_info,
                    "refine": input_data["refine"],
                    "number": input_data["number"],
                    "brand_model": formatted_brand_model,
                    "target": language,
                    "format_instructions": format_instructions,
                }
            )
        parsed = output_parser.parse(response.content)
        if not isinstance(parsed.get("ideas", []), list):
            raise ValueError("Invalid response format")
        cls.tracker.update(
            input_tokens=cb.prompt_tokens,
            output_tokens=cb.completion_tokens,
            total_tokens=cb.total_tokens,
            total_cost=cb.total_cost,
        )
        return parsed["ideas"]
