from langchain.output_parsers import ResponseSchema

RESPONSE_SCHEMAS = [
    ResponseSchema(name="taglines", description="A list of brand taglines for the given brand", type="array")
]

TAGLINE_TEMPLATE = """
You’re a brand strategy expert. Using the client’s Brand Model and any refinements, write exactly {number} brand taglines in {target}.

Brand Model: {brand_model}
Refine Command: {refine}

Each tagline should:
1. Capture the essence of the Brand Model.
2. Reflect any refinements.
3. Be concise and memorable.

Output Format Instructions: {format_instructions}
"""
