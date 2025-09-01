from langchain.output_parsers import ResponseSchema
from app.models.common import PostLength

RESPONSE_SCHEMAS = [
    ResponseSchema(name="comments", description="A list of first comments for the given post", type="array")
]

# Length mapping for different comment lengths
LENGTH_MAPPING = {
    PostLength.SHORT.value: "10-30",
    PostLength.MEDIUM.value: "30-60",
    PostLength.LONG.value: "60-100",
}


def get_word_count_description(length: str) -> str:
    """Get word count description for the given length"""
    return LENGTH_MAPPING.get(length, "30-60")


FIRST_COMMENT_TEMPLATE = """
You are a brand social media manager. Use the following brand model description to guide your writing: {brand_model}. 
Consider this original post: {post}. 
Generate exactly {number} unique first comments that the brand/company would post as their own first comment on this post. 
These are official brand comments, not customer comments. They should be professional, informative, and add value to the original post.
Each comment must be {comment_length} words long ({length}). 
The comment should {comment_emojis} emojis, {comment_hashtags} hashtags, be written in {comment_language}, and be suitable for the {comment_platform} platform. 
Make the comments add context, provide additional information, or highlight key points from the original post in a professional brand voice.
Follow these output format instructions: {format_instructions}. Output should be an array of strings with no extra commentary.
"""
