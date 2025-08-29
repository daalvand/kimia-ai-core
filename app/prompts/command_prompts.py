from langchain.output_parsers import ResponseSchema

RESPONSE_SCHEMAS = [ResponseSchema(name="output", description="List of output texts", type="array")]

# برای کامندهای پست کامل
CONTENT_CREATION_PREFIX = (
    "Output Format Instructions: {format_instructions}, with no extra commentary. "
    "You should consider the following refinements: `{refine}`. "
    "The post should be {post_length} long, emojis should be {post_emojis}, hashtags should be {post_hashtags}, "
    "it should be written in {post_language}, and the target platform is {post_platform}."
)

# برای کامندهای عنصر خاص (hashtag, emoji, etc.)
ELEMENT_GENERATION_PREFIX = (
    "Output Format Instructions: {format_instructions}, with no extra commentary. "
    "You should consider the following refinements: `{refine}`. "
    "Generate in {post_language} language."
)

# برای کامندهای پست کامل
CONTENT_VARIANTS_HEADER = "Generate exactly {number} distinct variations of complete posts."

# برای کامندهای عنصر خاص
ELEMENT_VARIANTS_HEADER = "Generate exactly {number} distinct variations. Return each variation as a separate item in the array, not individual elements."

# fmt: off
prompt_templates = {
    "writing": {
        "rewrite": CONTENT_CREATION_PREFIX + "Rewrite the following text with improvements: {text}\n" + CONTENT_VARIANTS_HEADER,
        "expand": CONTENT_CREATION_PREFIX + "Expand on the following text with additional detail: {text}\n" + CONTENT_VARIANTS_HEADER,
    },
    "edit_length": {
        "make_shorter": CONTENT_CREATION_PREFIX + "Shorten the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "make_longer": CONTENT_CREATION_PREFIX + "Lengthen the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
    },
    "adjust_tone": {
        "formal": CONTENT_CREATION_PREFIX + "Change the tone of the following text to formal: {text}\n" + CONTENT_VARIANTS_HEADER,
        "informal": CONTENT_CREATION_PREFIX + "Change the tone of the following text to informal: {text}\n" + CONTENT_VARIANTS_HEADER,
    },
    "reshape": {
        "list": CONTENT_CREATION_PREFIX + "Convert this text into a bullet-point list: {text}\n" + CONTENT_VARIANTS_HEADER,
        "paragraph": CONTENT_CREATION_PREFIX + "Convert these bullet points into a coherent paragraph: {text}\n" + CONTENT_VARIANTS_HEADER,
    },
    "point_of_view": {
        "first_person": CONTENT_CREATION_PREFIX + "Rewrite the text in first-person point of view: {text}\n" + CONTENT_VARIANTS_HEADER,
        "third_person": CONTENT_CREATION_PREFIX + "Rewrite the text in third-person point of view: {text}\n" + CONTENT_VARIANTS_HEADER,
    },
    "vocab_level": {
        "simple": CONTENT_CREATION_PREFIX + "Simplify the vocabulary of the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "advanced": CONTENT_CREATION_PREFIX + "Enhance the vocabulary of the following text to advanced level: {text}\n" + CONTENT_VARIANTS_HEADER,
    },
    "summarize": {
        "brief": CONTENT_CREATION_PREFIX + "Provide brief summaries of the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "detailed": CONTENT_CREATION_PREFIX + "Provide detailed summaries of the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
    },
    
    "hashtags": ELEMENT_GENERATION_PREFIX + "Generate only relevant hashtags (starting with #) for this text. Each variation should be a set of hashtags separated by spaces. Return only hashtags, no sentences or explanations: {text}\n" + ELEMENT_VARIANTS_HEADER,
    "emojis": ELEMENT_GENERATION_PREFIX + "Generate appropriate emoji combinations for this text. Each variation should be a single string of related emojis (2-5 emojis per variation). Return only emojis, no text or explanations: {text}\n" + ELEMENT_VARIANTS_HEADER,
    
    "translate": ELEMENT_GENERATION_PREFIX + "Translate the following text into {target_language}: {text}" + ELEMENT_VARIANTS_HEADER,
    "fix_grammar": CONTENT_CREATION_PREFIX + "Fix any grammar and spelling mistakes in the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
    
    "cta": {
        "boost_engagement": ELEMENT_GENERATION_PREFIX + "Generate a concise (max 15 words), action-oriented call-to-action to boost engagement: {text}\n" + ELEMENT_VARIANTS_HEADER,
        "drive_conversions": ELEMENT_GENERATION_PREFIX + "Generate a conversion-focused call-to-action with clear next steps and urgency: {text}\n" + ELEMENT_VARIANTS_HEADER,
        "explore_content": ELEMENT_GENERATION_PREFIX + "Generate a call-to-action encouraging deeper content exploration: {text}\n" + ELEMENT_VARIANTS_HEADER,
        "encourage_sharing": ELEMENT_GENERATION_PREFIX + "Generate a share-friendly call-to-action that leverages social proof: {text}\n" + ELEMENT_VARIANTS_HEADER,
        "get_downloads": ELEMENT_GENERATION_PREFIX + "Generate a call-to-action for app downloads or resource downloads, highlighting ease and benefits: {text}\n" + ELEMENT_VARIANTS_HEADER,
        "promote_events": ELEMENT_GENERATION_PREFIX + "Generate an event-focused call-to-action with deadlines and excitement: {text}\n" + ELEMENT_VARIANTS_HEADER,
        "collect_feedback": ELEMENT_GENERATION_PREFIX + "Generate a call-to-action requesting feedback while stressing impact: {text}\n" + ELEMENT_VARIANTS_HEADER,
        "offer_exclusives": ELEMENT_GENERATION_PREFIX + "Generate a call-to-action for exclusive offers emphasizing scarcity: {text}\n" + ELEMENT_VARIANTS_HEADER,
        "send_reminders": ELEMENT_GENERATION_PREFIX + "Generate a reminder call-to-action mentioning deadlines: {text}\n" + ELEMENT_VARIANTS_HEADER,
        "gain_followers": ELEMENT_GENERATION_PREFIX + "Generate a follower-growth call-to-action using reciprocity or curiosity: {text}\n" + ELEMENT_VARIANTS_HEADER,
    },
    "content_addons": {
        "add_definition": CONTENT_CREATION_PREFIX + "Craft an engaging definition that breaks down jargon and highlights practical benefits: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_example": CONTENT_CREATION_PREFIX + "Provide a vivid real-world example that connects emotionally and highlights unique aspects: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_tutorial": CONTENT_CREATION_PREFIX + "Create a straightforward tutorial with actionable tips and visuals or links: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_comparison": CONTENT_CREATION_PREFIX + "Develop a clear comparison contrasting two options and recommending one: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_story": CONTENT_CREATION_PREFIX + "Craft a compelling narrative showcasing challenges overcome and successes: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_faq": CONTENT_CREATION_PREFIX + "Compose a concise FAQ addressing common questions and encouraging feedback: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_poll": CONTENT_CREATION_PREFIX + "Design a poll that engages participation and gathers insights: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_guide": CONTENT_CREATION_PREFIX + "Create a step-by-step guide breaking down an industry tip into simple steps: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_review": CONTENT_CREATION_PREFIX + "Write a relatable customer review highlighting key benefits: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_howto": CONTENT_CREATION_PREFIX + "Develop a how-to guide offering a creative solution with actionable steps: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_testimonial": CONTENT_CREATION_PREFIX + "Compose an authentic testimonial capturing a satisfied customer's voice: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_pros_cons": CONTENT_CREATION_PREFIX + "Analyze pros and cons clearly articulating advantages and trade-offs: {text}\n" + CONTENT_VARIANTS_HEADER,
    },
    "hooks": {
        "add_anecdote": CONTENT_CREATION_PREFIX + "Add an anecdote as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_quote": CONTENT_CREATION_PREFIX + "Add a relevant quote as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_question": CONTENT_CREATION_PREFIX + "Add an engaging question as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_statistic": CONTENT_CREATION_PREFIX + "Add a compelling statistic as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_fact": CONTENT_CREATION_PREFIX + "Add an informative fact as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "bold_statement": CONTENT_CREATION_PREFIX + "Add a bold statement as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "emotional_appeal": CONTENT_CREATION_PREFIX + "Add an emotional appeal as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "personal_story": CONTENT_CREATION_PREFIX + "Add a personal story as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "teaser_curiosity": CONTENT_CREATION_PREFIX + "Add a teaser curiosity as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "tips_advice": CONTENT_CREATION_PREFIX + "Add tips and advice as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "challenges_dares": CONTENT_CREATION_PREFIX + "Add challenges and dares as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "howto_tutorial": CONTENT_CREATION_PREFIX + "Add a how-to tutorial as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_humor": CONTENT_CREATION_PREFIX + "Add humor as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "interactive_content": CONTENT_CREATION_PREFIX + "Add interactive content as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
        "add_inspiration": CONTENT_CREATION_PREFIX + "Add an inspirational element as a hook for the following text: {text}\n" + CONTENT_VARIANTS_HEADER,
    },
    "user_defined_command": CONTENT_CREATION_PREFIX + "Apply the following instruction: '{command}' to this text: {text}\n" + CONTENT_VARIANTS_HEADER,
}


class Prompts:
    @staticmethod
    def get_prompt(category: str, key: str = None):
        tpl = prompt_templates.get(category)
        return tpl[key] if key and isinstance(tpl, dict) else tpl
    
    @staticmethod
    def is_element_generation_command(category: str, key: str = None):
        """تشخیص اینکه آیا این کامند برای تولید عنصر خاص است یا پست کامل"""
        element_commands = ["hashtags", "emojis", "cta"]
        if category in element_commands:
            return True
        return False