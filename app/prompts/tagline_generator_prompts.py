from langchain.output_parsers import ResponseSchema

RESPONSE_SCHEMAS = [ResponseSchema(name="taglines", description="A list of brand taglines for given brand")]

TAGLINE_TEMPLATE = """
You are a expert in brand strategy and you are helping a client to create brand taglines for their brand. The client has provided you with the brand model as following:

# Brand Model: {brand_model}
# Refine Command: {refine}

Please write exactly {number} brand taglines for the brand in {target} language.
The client also given refine command, if it not none, please incorporate the refine command in creating brand taglines.
Output Format Instructions: {format_instructions}
"""
