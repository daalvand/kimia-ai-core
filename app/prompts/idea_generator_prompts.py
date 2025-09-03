from typing import Any, Dict, Tuple, List
from langchain.output_parsers import ResponseSchema, StructuredOutputParser
from app.utils.brand_model_formatter import BrandModelRenderer

RESPONSE_SCHEMAS = [ResponseSchema(name="ideas", description="List of social post ideas as strings")]

SYSTEM_PROMPT = """
You are an assistant for question-answering tasks. Use only the retrieved context.
If the context doesn’t contain an answer, output exactly an empty string (no spaces, no punctuation).
Otherwise, write the answer in 2–3 paragraphs.

### Context:
{context}

### Question:
{question}
"""


def get_output_parser() -> StructuredOutputParser:
    return StructuredOutputParser.from_response_schemas(RESPONSE_SCHEMAS)


def _format_instructions() -> str:
    return get_output_parser().get_format_instructions()


def _txt(x: Any) -> str:
    return str(x).strip() if x is not None else ""


def _render_brand_model(brand_model: Any) -> str:
    if isinstance(brand_model, dict):
        return _txt(BrandModelRenderer.render_brand_model(brand_model) or "")
    return _txt(brand_model)


def build_idea_template(inputs: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
    brand_model_text = _render_brand_model(inputs.get("brand_model") or inputs.get("formatted_brand_model"))
    refine_text = _txt(inputs.get("refine"))
    knowledge_text = _txt(inputs.get("knowledge_base_info"))
    include_brand_model = bool(brand_model_text)
    include_refine = bool(refine_text)
    include_knowledge = bool(knowledge_text)

    language = _txt(inputs.get("post_language")) or "English"
    platform = _txt(inputs.get("post_platform")) or "Instagram"
    context_text = _txt(inputs.get("context"))
    try:
        number = int(inputs.get("number", 1))
    except Exception:
        number = 1
    if number <= 0:
        number = 1

    parts: List[str] = ["You are an expert in brand strategy."]
    if include_brand_model:
        parts.append("Given the brand model description in sentences: {brand_model}.")
    parts.append("Here is the context: {context}.")
    if include_refine:
        parts.append("Use these refinements: {refine}.")
    if include_knowledge:
        parts.append("Refer to the knowledge base: {knowledge_base_info}.")
    parts.append("The ideas should be written in {language} and target the {platform} platform.")
    parts.append(
        "Each idea should be a concise, general statement of no more than one sentence. Each idea must start with exactly one emoji at the beginning and include no hashtags."
    )
    parts.append("The output must follow these format instructions: {format_instructions}.")
    parts.append("Generate exactly {number} social post ideas as plain strings with no additional commentary.")

    template_text = "\n".join(parts)

    variables: Dict[str, Any] = {
        "context": context_text,
        "language": language,
        "platform": platform,
        "number": number,
        "format_instructions": _format_instructions(),
    }
    if include_brand_model:
        variables["brand_model"] = brand_model_text
    if include_refine:
        variables["refine"] = refine_text
    if include_knowledge:
        variables["knowledge_base_info"] = knowledge_text

    return template_text, variables


def build_idea_prompt(inputs: Dict[str, Any]) -> str:
    template_text, variables = build_idea_template(inputs)
    return template_text.format(**variables)


def build_idea_qa_prompt(context: str, query: str) -> str:
    ctx = _txt(context)
    q = _txt(query)
    return SYSTEM_PROMPT.format(context=ctx, question=q)
