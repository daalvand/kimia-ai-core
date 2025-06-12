from langchain.output_parsers import ResponseSchema

RESPONSE_SCHEMAS = [ResponseSchema(name="ideas", description="List of ideas", type="array")]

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
# Target Language: {target}
# Output Format Instructions: {format_instructions}
Generate exactly {number} social post ideas as plain strings.
"""
