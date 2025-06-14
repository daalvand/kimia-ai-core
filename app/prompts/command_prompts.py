from langchain.output_parsers import ResponseSchema

RESPONSE_SCHEMAS = [ResponseSchema(name="output", description="List of output texts", type="array")]

PROMPT_PREFIX = (
    "Output Format Instructions: {format_instructions}, with no extra commentary. "
    "You should consider the following refinements: `{refine}`. "
    "The post should be {post_length} long, emojis should be {post_emojis}, hashtags should be {post_hashtags}, "
    "it should be written in {post_language}, and the target platform is {post_platform}."
)

VARIANTS_HEADER = "Generate exactly {number} distinct variations."

# fmt: off
prompt_templates = {
    "writing": {
        "rewrite": PROMPT_PREFIX + "Rewrite the following text with improvements: {text}\n" + VARIANTS_HEADER,
        "expand": PROMPT_PREFIX + "Expand on the following text with additional detail: {text}\n" + VARIANTS_HEADER,
    },
    "edit_length": {
        "make_shorter": PROMPT_PREFIX + "Shorten the following text: {text}\n" + VARIANTS_HEADER,
        "make_longer": PROMPT_PREFIX + "Lengthen the following text: {text}\n" + VARIANTS_HEADER,
    },
    "adjust_tone": {
        "formal": PROMPT_PREFIX + "Change the tone of the following text to formal: {text}\n" + VARIANTS_HEADER,
        "informal": PROMPT_PREFIX + "Change the tone of the following text to informal: {text}\n" + VARIANTS_HEADER,
    },
    "reshape": {
        "list": PROMPT_PREFIX + "Convert this text into a bullet-point list: {text}\n" + VARIANTS_HEADER,
        "paragraph": PROMPT_PREFIX + "Convert these bullet points into a coherent paragraph: {text}\n" + VARIANTS_HEADER,
    },
    "point_of_view": {
        "first_person": PROMPT_PREFIX + "Rewrite the text in first-person point of view: {text}\n" + VARIANTS_HEADER,
        "third_person": PROMPT_PREFIX + "Rewrite the text in third-person point of view: {text}\n" + VARIANTS_HEADER,
    },
    "vocab_level": {
        "simple": PROMPT_PREFIX + "Simplify the vocabulary of the following text: {text}\n" + VARIANTS_HEADER,
        "advanced": PROMPT_PREFIX + "Enhance the vocabulary of the following text to advanced level: {text}\n" + VARIANTS_HEADER,
    },
    "summarize": {
        "brief": PROMPT_PREFIX + "Provide brief summaries of the following text: {text}\n" + VARIANTS_HEADER,
        "detailed": PROMPT_PREFIX + "Provide detailed summaries of the following text: {text}\n" + VARIANTS_HEADER,
    },
    "hashtags": PROMPT_PREFIX + "Generate relevant and creative hashtags for this text: {text}\n" + VARIANTS_HEADER,
    "emojis": PROMPT_PREFIX + "Generate up appropriate emojis for this text: {text}\n" + VARIANTS_HEADER,
    "translate": PROMPT_PREFIX + "Translate the following text into {target_language}: {text}" + VARIANTS_HEADER,
    "fix_grammar": PROMPT_PREFIX + "Fix any grammar and spelling mistakes in the following text: {text}\n" + VARIANTS_HEADER,
    "cta": {
        "boost_engagement": PROMPT_PREFIX + "Generate a concise (max 15 words), action-oriented call-to-action to boost engagement: {text}\n" + VARIANTS_HEADER,
        "drive_conversions": PROMPT_PREFIX + "Generate a conversion-focused call-to-action with clear next steps and urgency: {text}\n" + VARIANTS_HEADER,
        "explore_content": PROMPT_PREFIX + "Generate a call-to-action encouraging deeper content exploration: {text}\n" + VARIANTS_HEADER,
        "encourage_sharing": PROMPT_PREFIX + "Generate a share-friendly call-to-action that leverages social proof: {text}\n" + VARIANTS_HEADER,
        "get_downloads": PROMPT_PREFIX + "Generate a call-to-action for app downloads or resource downloads, highlighting ease and benefits: {text}\n" + VARIANTS_HEADER,
        "promote_events": PROMPT_PREFIX + "Generate an event-focused call-to-action with deadlines and excitement: {text}\n" + VARIANTS_HEADER,
        "collect_feedback": PROMPT_PREFIX + "Generate a call-to-action requesting feedback while stressing impact: {text}\n" + VARIANTS_HEADER,
        "offer_exclusives": PROMPT_PREFIX + "Generate a call-to-action for exclusive offers emphasizing scarcity: {text}\n" + VARIANTS_HEADER,
        "send_reminders": PROMPT_PREFIX + "Generate a reminder call-to-action mentioning deadlines: {text}\n" + VARIANTS_HEADER,
        "gain_followers": PROMPT_PREFIX + "Generate a follower-growth call-to-action using reciprocity or curiosity: {text}\n" + VARIANTS_HEADER,
    },
    "content_addons": {
        "add_definition": PROMPT_PREFIX + "Craft an engaging definition that breaks down jargon and highlights practical benefits: {text}\n" + VARIANTS_HEADER,
        "add_example": PROMPT_PREFIX + "Provide a vivid real-world example that connects emotionally and highlights unique aspects: {text}\n" + VARIANTS_HEADER,
        "add_tutorial": PROMPT_PREFIX + "Create a straightforward tutorial with actionable tips and visuals or links: {text}\n" + VARIANTS_HEADER,
        "add_comparison": PROMPT_PREFIX + "Develop a clear comparison contrasting two options and recommending one: {text}\n" + VARIANTS_HEADER,
        "add_story": PROMPT_PREFIX + "Craft a compelling narrative showcasing challenges overcome and successes: {text}\n" + VARIANTS_HEADER,
        "add_faq": PROMPT_PREFIX + "Compose a concise FAQ addressing common questions and encouraging feedback: {text}\n" + VARIANTS_HEADER,
        "add_poll": PROMPT_PREFIX + "Design a poll that engages participation and gathers insights: {text}\n" + VARIANTS_HEADER,
        "add_guide": PROMPT_PREFIX + "Create a step-by-step guide breaking down an industry tip into simple steps: {text}\n" + VARIANTS_HEADER,
        "add_review": PROMPT_PREFIX + "Write a relatable customer review highlighting key benefits: {text}\n" + VARIANTS_HEADER,
        "add_howto": PROMPT_PREFIX + "Develop a how-to guide offering a creative solution with actionable steps: {text}\n" + VARIANTS_HEADER,
        "add_testimonial": PROMPT_PREFIX + "Compose an authentic testimonial capturing a satisfied customer's voice: {text}\n" + VARIANTS_HEADER,
        "add_pros_cons": PROMPT_PREFIX + "Analyze pros and cons clearly articulating advantages and trade-offs: {text}\n" + VARIANTS_HEADER,
    },
    "hooks": {
        "add_anecdote": PROMPT_PREFIX + "Add an anecdote as a hook for the following text: {text}\n" + VARIANTS_HEADER,
        "add_quote": PROMPT_PREFIX + "Add a relevant quote as a hook for the following text: {text}\n" + VARIANTS_HEADER,
        "add_question": PROMPT_PREFIX + "Add an engaging question as a hook for the following text: {text}\n" + VARIANTS_HEADER,
        "add_statistic": PROMPT_PREFIX + "Add a compelling statistic as a hook for the following text: {text}\n" + VARIANTS_HEADER,
        "add_fact": PROMPT_PREFIX + "Add an informative fact as a hook for the following text: {text}\n" + VARIANTS_HEADER,
        "bold_statement": PROMPT_PREFIX + "Add a bold statement as a hook for the following text: {text}\n" + VARIANTS_HEADER,
        "emotional_appeal": PROMPT_PREFIX + "Add an emotional appeal as a hook for the following text: {text}\n" + VARIANTS_HEADER,
        "personal_story": PROMPT_PREFIX + "Add a personal story as a hook for the following text: {text}\n" + VARIANTS_HEADER,
        "teaser_curiosity": PROMPT_PREFIX + "Add a teaser curiosity as a hook for the following text: {text}\n" + VARIANTS_HEADER,
        "tips_advice": PROMPT_PREFIX + "Add tips and advice as a hook for the following text: {text}\n" + VARIANTS_HEADER,
        "challenges_dares": PROMPT_PREFIX + "Add challenges and dares as a hook for the following text: {text}\n" + VARIANTS_HEADER,
        "howto_tutorial": PROMPT_PREFIX + "Add a how-to tutorial as a hook for the following text: {text}\n" + VARIANTS_HEADER,
        "add_humor": PROMPT_PREFIX + "Add humor as a hook for the following text: {text}\n" + VARIANTS_HEADER,
        "interactive_content": PROMPT_PREFIX + "Add interactive content as a hook for the following text: {text}\n" + VARIANTS_HEADER,
        "add_inspiration": PROMPT_PREFIX + "Add an inspirational element as a hook for the following text: {text}\n" + VARIANTS_HEADER,
    },
    "user_defined_command": PROMPT_PREFIX + "Apply the following instruction: '{command}' to this text: {text}\n" + VARIANTS_HEADER,
}


class Prompts:
    @staticmethod
    def get_prompt(category: str, key: str = None):
        tpl = prompt_templates.get(category)
        return tpl[key] if key and isinstance(tpl, dict) else tpl
