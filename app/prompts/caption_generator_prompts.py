from typing import Any, Dict, Tuple, List
from langchain.output_parsers import ResponseSchema, StructuredOutputParser
from app.utils.brand_model_formatter import BrandModelRenderer

RESPONSE_SCHEMAS: List[ResponseSchema] = [
    ResponseSchema(
        name="posts",
        description="A list of social media posts for the given idea and context",
        type="array",
    )
]


def get_output_parser() -> StructuredOutputParser:
    return StructuredOutputParser.from_response_schemas(RESPONSE_SCHEMAS)


def _format_instructions() -> str:
    return get_output_parser().get_format_instructions()


def _txt(x: Any) -> str:
    return str(x).strip() if x is not None else ""


def _ideas_to_bullets(ideas: Any) -> str:
    if isinstance(ideas, (list, tuple, set)):
        items = [str(i).strip() for i in ideas if _txt(i)]
        if not items:
            return ""
        return "- " + "\n- ".join(items)
    return _txt(ideas)


def _directive(val: Any, default_phrase: str = "include") -> str:
    if isinstance(val, bool):
        return "include" if val else "avoid"
    s = _txt(val)
    return s if s else default_phrase


def build_caption_template(inputs: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
    brand_model_raw = inputs.get("brand_model", inputs.get("formatted_brand_model"))
    if isinstance(brand_model_raw, dict):
        brand_model_text = _txt(BrandModelRenderer.render_brand_model(brand_model_raw) or "")
    else:
        brand_model_text = _txt(brand_model_raw)

    refine_text = _txt(inputs.get("refine"))
    include_brand_model = bool(brand_model_text)
    include_refine = bool(refine_text)

    ideas_text = _ideas_to_bullets(inputs.get("ideas"))
    context_text = _txt(inputs.get("context"))
    post_emojis = _directive(inputs.get("post_emojis"))
    post_hashtags = _directive(inputs.get("post_hashtags"))
    post_length = _txt(inputs.get("post_length")) or "about 100 words"
    post_language = _txt(inputs.get("post_language")) or "English"
    post_platform = _txt(inputs.get("post_platform")) or "Instagram"
    try:
        number = int(inputs.get("number", 1))
    except Exception:
        number = 1
    if number <= 0:
        number = 1

    parts: List[str] = ["You are a brand strategy expert."]
    if include_brand_model:
        parts.append("Use the following brand model description to guide your writing: {brand_model}.")
    parts.append(
        "Consider this context as the foundation for each post: {context}.\nThe ideas below were created based on that context:\n{ideas}"
    )
    if include_refine:
        parts.append("Apply these refinements where indicated: {refine}.")
    parts.append("Each post must match this length specification: {post_length}.")
    parts.append(
        "The post should {post_emojis} emojis, {post_hashtags} hashtags, be written in {post_language}, and target the {post_platform} platform."
    )
    honors = []
    if include_brand_model:
        honors.append("the brand model")
    if include_refine:
        honors.append("the refinements")
    if honors:
        parts.append(
            "Generate exactly {number} unique social media posts. For each post, expand on the idea, integrate elements from the context, and honor "
            + " and ".join(honors)
            + "."
        )
    else:
        parts.append(
            "Generate exactly {number} unique social media posts. For each post, expand on the idea and integrate elements from the context."
        )
    parts.append(
        "Follow these output format instructions: {format_instructions}. Output should be an array of strings with no extra commentary."
    )
    template_text = "\n".join(parts)

    variables: Dict[str, Any] = {
        "context": context_text,
        "ideas": ideas_text,
        "post_length": post_length,
        "post_emojis": post_emojis,
        "post_hashtags": post_hashtags,
        "post_language": post_language,
        "post_platform": post_platform,
        "number": number,
        "format_instructions": _format_instructions(),
    }
    if include_brand_model:
        variables["brand_model"] = brand_model_text
    if include_refine:
        variables["refine"] = refine_text

    return template_text, variables


def build_caption_prompt(inputs: Dict[str, Any]) -> str:
    template_text, variables = build_caption_template(inputs)
    return template_text.format(**variables)
