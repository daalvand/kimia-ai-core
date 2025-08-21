from langchain.output_parsers import ResponseSchema

DOCUMENT_TO_TEXT_TEMPLATE = """
You are an AI assistant specialized in converting documents into plain text while maintaining the original content structure and meaning.

Document to convert: {document}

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

RESPONSE_SCHEMAS = [
    ResponseSchema(
        name="text", 
        description="The converted document text as a single string", 
        type="string"
    )
]
