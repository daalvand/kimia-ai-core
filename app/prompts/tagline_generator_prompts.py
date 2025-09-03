from typing import Any, Dict, Tuple, List
from langchain.output_parsers import ResponseSchema, StructuredOutputParser
from app.utils.brand_model_formatter import BrandModelRenderer

RESPONSE_SCHEMAS = [
    ResponseSchema(name="taglines", description="A list of brand taglines for the given brand", type="array")
]


def get_output_parser() -> StructuredOutputParser:
    return StructuredOutputParser.from_response_schemas(RESPONSE_SCHEMAS)


def _format_instructions() -> str:
    return get_output_parser().get_format_instructions()


def _txt(x: Any) -> str:
    return str(x).strip() if x is not None else ""


def build_tagline_template(inputs: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
    bm_raw = inputs.get("brand_model", inputs.get("formatted_brand_model"))
    if isinstance(bm_raw, dict):
        brand_model_text = _txt(BrandModelRenderer.render_brand_model(bm_raw) or "")
    else:
        brand_model_text = _txt(bm_raw)
    refine_text = _txt(inputs.get("refine"))
    include_brand_model = bool(brand_model_text)
    include_refine = bool(refine_text)

    language = _txt(inputs.get("post_language")) or "English"
    try:
        number = int(inputs.get("number", 5))
    except Exception:
        number = 5

    parts: List[str] = ["You are a brand strategy expert."]
    if include_brand_model:
        parts.append("Use the following brand model as your guide: {brand_model}.")
    if include_refine:
        parts.append("Apply these refinements: {refine}.")
    parts.append("Write exactly {number} concise, memorable brand taglines in {language}.")
    if include_brand_model or include_refine:
        need = []
        if include_brand_model:
            need.append("the brand model")
        if include_refine:
            need.append("the refinements")
        parts.append("Each tagline must reflect " + " and ".join(need) + ".")
    parts.append(
        "Follow these output format instructions: {format_instructions}. Output should be an array of strings with no extra commentary."
    )
    template_text = "\n".join(parts)

    variables: Dict[str, Any] = {
        "number": number,
        "language": language,
        "format_instructions": _format_instructions(),
    }
    if include_brand_model:
        variables["brand_model"] = brand_model_text
    if include_refine:
        variables["refine"] = refine_text

    return template_text, variables


def build_tagline_prompt(inputs: Dict[str, Any]) -> str:
    template_text, variables = build_tagline_template(inputs)
    return template_text.format(**variables)
