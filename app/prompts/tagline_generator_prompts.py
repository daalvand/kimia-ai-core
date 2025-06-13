from langchain.output_parsers import ResponseSchema

RESPONSE_SCHEMAS = [
    ResponseSchema(name="taglines", description="A list of brand taglines for the given brand", type="array")
]

TAGLINE_TEMPLATE = """
You are a brand strategy expert. Use the following brand model information as your guide: {brand_model}. 
Apply these refinements: {refine}. Write exactly {number} concise and memorable brand taglines in {language}. 
Each tagline must capture the essence of the brand model, reflect the refinements, and adhere to these format instructions: {format_instructions}.
"""
