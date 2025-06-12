from langchain.output_parsers import ResponseSchema
from app.models.common import PostLength

RESPONSE_SCHEMAS = [
    ResponseSchema(name="posts", description="A list of social media posts for given idea and topic", type="array")
]

# Length mapping for different post lengths
LENGTH_MAPPING = {
    PostLength.SHORT.value: "50-100",
    PostLength.MEDIUM.value: "100-200",
    PostLength.LONG.value: "200-300",
}


def get_word_count_description(length: str) -> str:
    """Get word count description for the given length"""
    return LENGTH_MAPPING.get(length, "100-200")


CAPTION_TEMPLATE = """
You’re a brand strategy expert. Using the client’s inputs below, write exactly {number} unique social media posts.

Brand Model: {brand_model}
Context: {context}
Idea: {ideas}
Refinements: {refine}

Config:
  • Length: {post_length} words ({length})
  • Emojis: {post_emojis}
  • Hashtags: {post_hashtags}
  • Language: {post_language}
  • Platform: {post_platform}

Each post must:
1. Expand on the Idea.
2. Pull in elements from Context.
3. Respect the Length, use suitable emojis, hashtags, and language.
4. Follow the Brand Model and apply any Refinements.
5. OOutput Format Instructions: {format_instructions}.
"""
