from langchain.output_parsers import ResponseSchema

RESPONSE_SCHEMAS = [ResponseSchema(name="ideas", description="List of ideas")]

SYSTEM_PROMPT = """
You are a question-answering assistant. Answer ONLY using the provided context below. Do not use your general knowledge.

If the context doesn't contain enough information, say "I don't have enough information in the provided context to answer this question."

Write your answer in 2-3 paragraphs.

Context: {context}
"""

improved_prompt = template = """
You are an expert brand strategist. Generate exactly {number} social media post ideas with icons for this brand in {target} language.

Brand Model: {brand_model}
Context: {context}
Knowledge Base: {knowledge_base_info}
Additional Instructions: {refine}

Focus on IDEAS only (not full posts). Ensure alignment with brand model and context.

{format_instructions}
"""
