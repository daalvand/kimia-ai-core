from typing import Any, Dict, List, Optional
from langchain_core.language_models import BaseChatModel
from langchain_core.retrievers import BaseRetriever

from app.prompts.idea_generator_prompts import (
    build_idea_prompt,
    build_idea_template,
    build_idea_qa_prompt,
    get_output_parser,
)
from app.services.document_vector_generator import DocumentVectorGenerator
from app.services.llm import LLMClient
from app.services.logging import log_ai_call
from app.utils.billing import TokenTracker, UsageExtractor
from config import Config


class IdeaGenerator:
    def __init__(self, tracker: TokenTracker = None, llm_client: LLMClient = None):
        self.chat_model: Optional[BaseChatModel] = None
        self.tracker: TokenTracker = tracker or TokenTracker()
        self.llm_client: LLMClient = llm_client or LLMClient(Config())

    def generate(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.chat_model = self.llm_client.get_llm(input_data.get("ai_model"))
        knowledge_base_info = self._build_knowledge_base_answer(input_data)
        ideas = self._generate_ideas_with_prompt(input_data, knowledge_base_info)
        return {
            "knowledge_base_info": knowledge_base_info,
            "ideas": ideas,
            "billing_info": self.tracker.billing_info,
        }

    def _build_knowledge_base_answer(self, input_data: Dict[str, Any]) -> str:
        brand_model = input_data.get("brand_model") or {}
        raw_sources = self._collect_knowledge_sources(brand_model)
        query = (input_data.get("user_query") or input_data.get("context") or "").strip()
        if not query or not raw_sources:
            return ""
        metas = {
            "brand_model_id": brand_model.get("brand_model_id"),
            "brand_model_name": brand_model.get("brand_model_name"),
        }
        retriever = self._create_retriever(raw_sources, metas)
        return self._answer_with_context(query, retriever)

    def _collect_knowledge_sources(self, brand_model: Dict[str, Any]) -> List[str]:
        kb = brand_model.get("knowledge_base") or {}
        docs = kb.get("documents") or []
        landings = kb.get("landing_pages") or []
        socials = kb.get("social_media") or []
        return docs + landings + socials

    @staticmethod
    def _create_retriever(data: List[str], metas: Dict[str, Any]) -> BaseRetriever:
        doc_gen = DocumentVectorGenerator(Config())
        doc_gen.insert_or_fetch_documents(data, metas)
        return doc_gen.get_retriever()

    def _answer_with_context(self, query: str, retriever: BaseRetriever) -> str:
        docs = retriever.invoke(query)
        if docs:
            context = "\n\n".join([d.page_content for d in docs])
        else:
            return ""

        qa_prompt = build_idea_qa_prompt(context, query)
        response = self.chat_model.invoke(qa_prompt)

        usage = UsageExtractor.extract(response)
        self.tracker.update(
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            total_tokens=usage.total_tokens,
            total_cost=usage.total_cost,
        )

        log_ai_call(
            model="knowledge_base_qa",
            prompt=qa_prompt,
            response=getattr(response, "content", "") or "",
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            cost=usage.total_cost,
        )

        answer = (getattr(response, "content", "") or "").strip()
        return "" if answer == "" else answer

    def _generate_ideas_with_prompt(self, input_data: Dict[str, Any], knowledge_info: str) -> List[str]:
        payload = dict(input_data)
        payload["knowledge_base_info"] = knowledge_info

        prompt_text = build_idea_prompt(payload)
        response = self.chat_model.invoke(prompt_text)

        output_parser = get_output_parser()
        parsed = output_parser.parse(response.content)
        ideas = parsed.get("ideas", [])
        if not isinstance(ideas, list):
            raise ValueError("Invalid response format for ideas")

        usage = UsageExtractor.extract(response)
        self.tracker.update(
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            total_tokens=usage.total_tokens,
            total_cost=usage.total_cost,
        )

        template_text, prompt_vars = build_idea_template(payload)
        try:
            rendered_prompt = template_text.format(**prompt_vars)
        except Exception:
            rendered_prompt = prompt_text

        log_ai_call(
            model=str(input_data.get("ai_model", "unknown")),
            prompt=rendered_prompt,
            response=response.content,
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            cost=usage.total_cost,
        )
        return ideas
