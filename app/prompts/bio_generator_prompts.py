from langchain.output_parsers import ResponseSchema

RESPONSE_SCHEMAS = [ResponseSchema(name="bios", description="List of brand bios", type="array")]

BIO_TEMPLATE = """
You are an expert in brand strategy. Given:
# Brand Model: {brand_model}
# Refine: {refine}
# Target Language: {target}
# Output Format Instructions: {format_instructions}
Generate exactly {number} brand bios as plain strings.
"""
