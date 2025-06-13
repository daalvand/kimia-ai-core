from langchain.output_parsers import ResponseSchema

RESPONSE_SCHEMAS = [ResponseSchema(name="bios", description="List of brand bios", type="array")]

BIO_TEMPLATE = """
You are a brand strategy expert. Use the following brand model as your guide: {brand_model}. Apply these refinements: {refine}.
Write exactly {number} brand bios in {language}. 
Each bio should embody the brand’s essence, reflect the refinements, and follow these output format instructions: {format_instructions}.
"""
