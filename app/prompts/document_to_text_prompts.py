from langchain.output_parsers import ResponseSchema

DOCUMENT_TO_TEXT_TEMPLATE = """
You are an AI assistant specialized in converting documents into plain text.
Brand context: {brand_model}
Documents to convert: {documents}
Output format: {output_format}
Language: {language}
Include metadata: {include_metadata}
Please convert each document into the specified format. If metadata inclusion is requested, prepend each converted text with its metadata (title, author, date, etc.) where available.
Return your answer strictly as a JSON object following these instructions:
{format_instructions}
"""


RESPONSE_SCHEMAS = [ResponseSchema(name="texts", description="A list of converted document texts, in the same order as input documents.", type="array")]
