from typing import Any, Dict, Tuple
from langchain.output_parsers import ResponseSchema, StructuredOutputParser

DOCUMENT_TO_TEXT_TEMPLATE = """
You are an AI assistant specialized in converting documents into plain text while maintaining the original content structure and meaning.

Document to convert:
{document}

Post configuration:
- Desired length: {post_length}
- Emojis: {post_emojis}
- Hashtags: {post_hashtags}
- Language: {post_language}
- Platform: {post_platform}

Please convert the provided document into clean, readable plain text. Follow these guidelines:

1. Preserve the original meaning and structure of the content
2. Remove any formatting artifacts but keep important structural elements like headings, lists, and paragraphs
3. Maintain the document's logical flow and organization
4. If the document contains tables, convert them to a readable text format
5. Preserve any important metadata like titles, dates, or author information if present
6. Consider the post configuration above when choosing tone, brevity, and inclusion of emojis/hashtags where appropriate

Return your answer strictly as a JSON object following these instructions:
{format_instructions}
"""

RESPONSE_SCHEMAS = [ResponseSchema(name="text", description="The converted document text as a single string")]


def get_output_parser() -> StructuredOutputParser:
    return StructuredOutputParser.from_response_schemas(RESPONSE_SCHEMAS)


def _format_instructions() -> str:
    return get_output_parser().get_format_instructions()


def _txt(x: Any) -> str:
    return str(x).strip() if x is not None else ""


def build_document_to_text_template(inputs: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
    post = inputs.get("post_config") or {}
    flags = post.get("flags") or {}
    variables: Dict[str, Any] = {
        "document": _txt(inputs.get("document")),
        "post_length": _txt(post.get("length")),
        "post_emojis": _txt(flags.get("emojis")),
        "post_hashtags": _txt(flags.get("hashtags")),
        "post_language": _txt(post.get("language")),
        "post_platform": _txt(post.get("platform")),
        "format_instructions": _format_instructions(),
    }
    return DOCUMENT_TO_TEXT_TEMPLATE, variables


def build_document_to_text_prompt(inputs: Dict[str, Any]) -> str:
    template_text, variables = build_document_to_text_template(inputs)
    return template_text.format(**variables)
