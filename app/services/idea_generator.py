from typing import Any, Dict, List, Optional
from langchain.prompts import PromptTemplate, ChatPromptTemplate
from langchain.output_parsers import StructuredOutputParser
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_core.language_models import BaseChatModel
from langchain_core.retrievers import BaseRetriever

from app.prompts.idea_generator_prompts import SYSTEM_PROMPT, IDEA_TEMPLATE, RESPONSE_SCHEMAS
from app.services.document_vector_generator import DocumentVectorGenerator
from app.services.llm import LLMClient
from app.services.logging import log_ai_call

from app.utils.billing import TokenTracker, UsageExtractor
from app.utils.brand_model_formatter import BrandModelRenderer
from config import Config


class IdeaGenerator:
    def __init__(self, tracker: TokenTracker = None, llm_client: LLMClient = None):
        self.chat_model: Optional[BaseChatModel] = None
        self.tracker: TokenTracker = tracker or TokenTracker()
        self.llm_client: LLMClient = llm_client or LLMClient(Config())

    def generate_ideas(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))

        proceed_knowledge_base = self._get_proceed_knowledge_base(input_data)
        response = self._generate(input_data, proceed_knowledge_base)
        return {
            "knowledge_base_info": proceed_knowledge_base,
            "billing_info": self.tracker.billing_info,
            "ideas": response,
        }

    def _get_proceed_knowledge_base(self, input_data: Dict[str, Any]) -> str:
        brand_model = input_data.get("brand_model") or {}
        raw_knowledge_base = self._get_raw_knowledge_bases(brand_model)
        knowledge_query = input_data.get("user_query") or input_data.get("context") or ""

        proceed_knowledge_base = ""
        if knowledge_query.strip() and raw_knowledge_base:
            metas = {
                "brand_model_id": brand_model.get("brand_model_id"),
                "brand_model_name": brand_model.get("brand_model_name"),
            }
            retriever = self._create_knowledge_base_retriever(raw_knowledge_base, metas)
            proceed_knowledge_base = self._proceed_knowledge_base(knowledge_query, retriever)
        return proceed_knowledge_base

    def _get_raw_knowledge_bases(self, brand_model: Dict[str, Any]) -> List[str]:
        knowledge_bases = brand_model.get("knowledge_base") or {}
        documents = knowledge_bases.get("documents") or []
        landing_pages = knowledge_bases.get("landing_pages") or []
        social_media = knowledge_bases.get("social_media") or []

        return documents + landing_pages + social_media

    @staticmethod
    def _create_knowledge_base_retriever(knowladge_base_data: List[str], metas: Dict[str, Any]) -> BaseRetriever:
        doc_gen = DocumentVectorGenerator(Config())
        doc_gen.insert_or_fetch_documents(knowladge_base_data, metas)
        return doc_gen.get_retriever()

    def _proceed_knowledge_base(self, query: str, retriever) -> str:
        if not query.strip():
            return ""

        prompt = ChatPromptTemplate.from_messages([("system", SYSTEM_PROMPT), ("human", "{input}")])

        chain = create_retrieval_chain(retriever, create_stuff_documents_chain(self.chat_model, prompt))
        results = chain.invoke({"input": query})
        usage = UsageExtractor.extract(results)

        formatted_messages = prompt.format_messages(context=results.get("context", ""), input=query)
        formatted_prompt = "\n\n".join([m.content for m in formatted_messages])

        log_ai_call(
            model="knowledge_base_retrieval",
            prompt=formatted_prompt,
            response=results["answer"],
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            cost=usage.total_cost,
            input=query,
        )

        self.tracker.update(
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            total_tokens=usage.total_tokens,
            total_cost=usage.total_cost,
        )
        answer = results["answer"].strip()
        if "The context does not provide information" in answer or "The context provided does not contain" in answer:
            return ""
        return answer

    def _generate(self, input_data: Dict[str, Any], knowledge_info: str) -> List[str]:
        brand_model = input_data.get("brand_model") or {}

        output_parser = StructuredOutputParser.from_response_schemas(RESPONSE_SCHEMAS)
        prompt = PromptTemplate(
            input_variables=[
                "brand_model",
                "context",
                "knowledge_base_info",
                "refine",
                "number",
                "language",
                "platform",
                "format_instructions",
            ],
            template=IDEA_TEMPLATE,
        )

        formatted_brand_model = BrandModelRenderer.render_brand_model(brand_model)
        format_instructions = output_parser.get_format_instructions()
        chain = prompt | self.chat_model

        input_values = {
            "context": input_data["context"],
            "knowledge_base_info": knowledge_info,
            "refine": input_data["refine"],
            "number": input_data["number"],
            "brand_model": formatted_brand_model,
            "language": input_data["post_language"],
            "platform": input_data["post_platform"],
            "format_instructions": format_instructions,
        }

        formatted_prompt = prompt.format(**input_values)
        response = chain.invoke(input_values)
        parsed = output_parser.parse(response.content)
        if not isinstance(parsed.get("ideas", []), list):
            raise ValueError("Invalid response format")

        usage = UsageExtractor.extract(response)

        log_ai_call(
            model=str(input_data.get("ai_model", "unknown")),
            prompt=formatted_prompt,
            response=response.content,
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            cost=usage.total_cost,
            context=input_data["context"],
            knowledge_base_info=knowledge_info,
            refine=input_data["refine"],
            number=input_data["number"],
            brand_model=formatted_brand_model,
            language=input_data["post_language"],
            platform=input_data["post_platform"],
            format_instructions=format_instructions,
        )

        self.tracker.update(
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            total_tokens=usage.total_tokens,
            total_cost=usage.total_cost,
        )
        return parsed["ideas"]
