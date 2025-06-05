from typing import Any, Dict, List
from langchain.prompts import PromptTemplate, ChatPromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_community.callbacks import get_openai_callback
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain

from app.services.document_ventor_generator import DocumentVectorGenerator
from app.services.llm import LLMClient
from app.utils.billing import TokenTracker
from config import Config


class IdeaGenerator:
    tracker: TokenTracker = None
    RESPONSE_SCHEMAS = [ResponseSchema(name="ideas", description="List of ideas")]
    SYSTEM_PROMPT = """
        You are an assistant for question-answering tasks. Use only the retrieved context.
        If you don't know, say you don't know.
        Write the answer in 2-3 paragraphs.
        
        ### Context: {context}
    """
    IDEA_TEMPLATE = """
        You are an expert in brand strategy. Given:
        # Brand Model: {brand_model}
        # Context: {context}
        # Knowledge Base: {knowledge_base_info}
        # Refine: {refine}
        Write exactly {number} social post ideas with icon (ideas only) in {target} language.
        {format_instructions}
    """

    @classmethod
    def _ensure_tracker(cls):
        if not cls.tracker:
            cls.tracker = TokenTracker()

    @staticmethod
    def _create_retriever(knowladge_base_data: Dict[str, Any]):
        documents = knowladge_base_data.get("documents", [])
        landing_pages = knowladge_base_data.get("landing_pages", [])
        social_media = knowladge_base_data.get("social_media", [])

        all_documents = documents + landing_pages + social_media

        doc_gen = DocumentVectorGenerator(Config())
        doc_gen.insert_or_fetch_documents(all_documents)
        return doc_gen.get_session_retriever()

    @classmethod
    def _proceed_knowledge_base(cls, user_query: str, retriever) -> str:
        if not user_query.strip():
            return ""

        prompt = ChatPromptTemplate.from_messages([
            ("system", cls.SYSTEM_PROMPT),
            ("human", "{input}")
        ])

        chain = create_retrieval_chain(
            retriever, create_stuff_documents_chain(cls.llm, prompt)
        )
        with get_openai_callback() as cb:
            results = chain.invoke({"input": user_query})
        cls.tracker.update(
            input_tokens=cb.prompt_tokens,
            output_tokens=cb.completion_tokens,
            total_tokens=cb.total_tokens,
            total_cost=cb.total_cost,
        )
        return results["answer"]

    @classmethod
    def _generate(cls, input_data: Dict[str, Any], knowledge_info: str) -> List[str]:
        output_parser = StructuredOutputParser.from_response_schemas(
            cls.RESPONSE_SCHEMAS
        )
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
            template=cls.IDEA_TEMPLATE,
        )
        format_instructions = output_parser.get_format_instructions()
        chain = prompt | cls.llm
        with get_openai_callback() as cb:
            response = chain.invoke(
                {
                    "context": input_data["context"],
                    "knowledge_base_info": knowledge_info,
                    "refine": input_data["refine"],
                    "number": input_data["number"],
                    "brand_model": input_data["brand_model"],
                    "target": input_data["brand_model"]["target_audience"][
                        "demographics"
                    ]["language"],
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

    @classmethod
    def generate_ideas(cls, input_data: Dict[str, Any]) -> Dict[str, Any]:
        cls._ensure_tracker()
        brand_model = input_data.get("brand_model", {})
        retriever = cls._create_retriever(brand_model.get("knowledge_base"))
        proceed_knowledge_base = cls._proceed_knowledge_base(
            input_data.get("user_query", ""), retriever
        )
        response = cls._generate(input_data, proceed_knowledge_base)
        return {
            "knowledge_base_info": proceed_knowledge_base,
            "billing_info": cls.tracker.billing_info,
            "ideas": response,
        }

    @classmethod
    def setup_llm(cls, llm_client: LLMClient):
        cls.llm = llm_client.get_llm()
