from langchain.output_parsers import ResponseSchema
from app.models.common import PostLength

RESPONSE_SCHEMAS = [ResponseSchema(name="posts", description="A list of social media posts for given idea and topic")]

LENGTH_MAPPING = {
    PostLength.SHORT.value: "50-100",
    PostLength.MEDIUM.value: "100-200",
    PostLength.LONG.value: "200-300",
}


def get_word_count_description(length: str) -> str:
    return LENGTH_MAPPING.get(length, "100-200")


SYSTEM_PROMPT = """
You are an assistant for question-answering tasks. Use only the retrieved context.
If you don't know, say you don't know.
Write the answer in 2-3 paragraphs.
### Context: {context}
"""

CAPTION_TEMPLATE = """
You are a expert in brand strategy and you are helping a client to create social media post for their brand. The client has provided you with the brand model, post context, post idea and the post configuration as following:

# Brand Model: {brand_model}
# Post context: {context}
# Post Idea: {ideas}

Refinements: {refine}
Post Configuration:
  Length: {post_length}
  Emojis: {post_emojis}
  Hashtags: {post_hashtags}
  Language: {post_language}
  Platform: {post_platform}

Please write exactly {number} different social media posts for the given post idea, ensuring that each caption explicitly incorporates elements from {context}
Ensure that each post idea in {length} words with suitable emojis at suitable position for the brand in {target} language.
The post should be extended version of the post idea and follow the post configuration and should use Brand profile.
keep the post context in mind during the post captions generation.
The client also given refine command, if it not none, please incorporate the refine command in creating post captions.
Output Format Instructions: {format_instructions}
"""
