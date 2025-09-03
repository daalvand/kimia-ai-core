from typing import Any, Dict, Tuple, List
from langchain.output_parsers import ResponseSchema, StructuredOutputParser
from app.utils.brand_model_formatter import BrandModelRenderer

RESPONSE_SCHEMAS = [
    ResponseSchema(name="comments", description="A list of first comments for the given post", type="array")
]


def get_output_parser() -> StructuredOutputParser:
    return StructuredOutputParser.from_response_schemas(RESPONSE_SCHEMAS)


def _format_instructions() -> str:
    return get_output_parser().get_format_instructions()


def _txt(x: Any) -> str:
    return str(x).strip() if x is not None else ""


def _directive(v: Any, default_phrase: str = "include") -> str:
    if isinstance(v, bool):
        return "include" if v else "avoid"
    s = _txt(v)
    return s if s else default_phrase


def build_first_comment_template(inputs: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
    bm_raw = inputs.get("brand_model", inputs.get("formatted_brand_model"))
    if isinstance(bm_raw, dict):
        brand_model_text = _txt(BrandModelRenderer.render_brand_model(bm_raw) or "")
    else:
        brand_model_text = _txt(bm_raw)
    include_brand_model = bool(brand_model_text)

    post_text = _txt(inputs.get("post"))
    comment_length = _txt(inputs.get("post_length")) or "about 30–60 words"
    comment_emojis = _directive(inputs.get("post_emojis"))
    comment_hashtags = _directive(inputs.get("post_hashtags"))
    comment_language = _txt(inputs.get("post_language")) or "English"
    comment_platform = _txt(inputs.get("post_platform")) or "Instagram"
    try:
        number = int(inputs.get("number", 1))
    except Exception:
        number = 1
    if number <= 0:
        number = 1

    parts: List[str] = ["You are a brand social media manager."]
    if include_brand_model:
        parts.append("Use the following brand model description to guide your writing: {brand_model}.")
    parts.append("Consider this original post: {post}.")
    parts.append(
        "Generate exactly {number} unique first comments that the brand/company would post as their own first comment on this post."
    )
    parts.append(
        "These are official brand comments, not customer comments. They should be professional, informative, and add value to the original post."
    )
    parts.append("Each comment must match this length specification: {comment_length}.")
    parts.append(
        "The comment should {comment_emojis} emojis, {comment_hashtags} hashtags, be written in {comment_language}, and be suitable for the {comment_platform} platform."
    )
    parts.append(
        "Make the comments add context, provide additional information, or highlight key points from the original post in a professional brand voice."
    )
    parts.append(
        "Follow these output format instructions: {format_instructions}. Output should be an array of strings with no extra commentary."
    )

    template_text = "\n".join(parts)

    variables: Dict[str, Any] = {
        "post": post_text,
        "comment_length": comment_length,
        "comment_emojis": comment_emojis,
        "comment_hashtags": comment_hashtags,
        "comment_language": comment_language,
        "comment_platform": comment_platform,
        "number": number,
        "format_instructions": _format_instructions(),
    }
    if include_brand_model:
        variables["brand_model"] = brand_model_text

    return template_text, variables


def build_first_comment_prompt(inputs: Dict[str, Any]) -> str:
    template_text, variables = build_first_comment_template(inputs)
    return template_text.format(**variables)
