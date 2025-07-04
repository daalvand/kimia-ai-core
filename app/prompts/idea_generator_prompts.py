from langchain.output_parsers import ResponseSchema

RESPONSE_SCHEMAS = [ResponseSchema(name="ideas", description="List of ideas", type="array")]

SYSTEM_PROMPT = """
You are an assistant for question-answering tasks. Use only the retrieved context.
If the context doesn’t contain an answer, output exactly an empty string (no spaces, no punctuation).
Otherwise, write the answer in 2–3 paragraphs.
### Context: {context}
+ Tip: Provide a clear, concise, and helpful answer—you’ll earn a reward!
"""

IDEA_TEMPLATE = """
You are an expert in brand strategy. Given the brand model description in sentences: {brand_model}.
Here is the context: {context}. Use these refinements: {refine}.
Refer to the knowledge base: {knowledge_base_info}.
The ideas should be written in {language} and target the {platform} platform.
Each idea should be a concise, general statement of no more than one sentence. Each idea must start with exactly one emoji at the beginning and include no hashtags.
The output must follow these format instructions: {format_instructions}.
Generate exactly {number} social post ideas as plain strings with no additional commentary.
"""
