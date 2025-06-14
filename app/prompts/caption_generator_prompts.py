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
You are a brand strategy expert. Use the following brand model description to guide your writing: {brand_model}. Consider this context as the foundation for each post: {context}. The ideas below were created based on that context: {ideas}. Apply these refinements where indicated: {refine}. 
Each post must be {post_length} with exactly exactly words long ({length}), the post should {post_emojis} emojis, and should {post_hashtags} hashtags, an the post be written in {post_language}, and target the {post_platform} platform. 
Generate exactly {number} unique social media posts. For each post, expand on the idea, integrate elements from the context, honor the brand model and refinements.
Follow these output format instructions: {format_instructions}, output should be array of strings with no extra commentary.
"""
