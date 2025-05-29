prompt_templates = {
    "writing": {
        "rewrite": (
            "Rewrite the following text with improvements: {text}\n"
            "Generate up to {number} variations.\n"
            "{format_instructions}"
        ),
        "expand": (
            "Expand on the following text with additional detail: {text}\n"
            "Generate up to {number} variations.\n"
            "{format_instructions}"
        ),
    },

    "edit_length": {
        "make_shorter": (
            "Shorten the following text to approximately {number} words: {text}\n"
            "{format_instructions}"
        ),
        "make_longer": (
            "Lengthen the following text to approximately {number} words: {text}\n"
            "{format_instructions}"
        ),
    },

    "adjust_tone": {
        "formal": (
            "Change the tone of the following text to formal: {text}\n"
            "{format_instructions}"
        ),
        "informal": (
            "Change the tone of the following text to informal: {text}\n"
            "{format_instructions}"
        ),
    },

    "reshape": {
        "list": (
            "Convert this text into a bullet-point list: {text}\n"
            "{format_instructions}"
        ),
        "paragraph": (
            "Convert these bullet points into a coherent paragraph: {text}\n"
            "{format_instructions}"
        ),
    },

    "point_of_view": {
        "first_person": (
            "Rewrite the text in first-person point of view: {text}\n"
            "{format_instructions}"
        ),
        "third_person": (
            "Rewrite the text in third-person point of view: {text}\n"
            "{format_instructions}"
        ),
    },

    "vocab_level": {
        "simple": (
            "Simplify the vocabulary of the following text: {text}\n"
            "{format_instructions}"
        ),
        "advanced": (
            "Enhance the vocabulary of the following text to advanced level: {text}\n"
            "{format_instructions}"
        ),
    },

    "fix_grammar": (
        "Fix any grammar and spelling mistakes in the following text: {text}\n"
        "{format_instructions}"
    ),

    "summarize": {
        "brief": (
            "Provide a brief summary of the following text: {text}\n"
            "{format_instructions}"
        ),
        "detailed": (
            "Provide a detailed summary of the following text: {text}\n"
            "{format_instructions}"
        ),
    },

    "hashtags": (
        "Generate up to {number} relevant and creative hashtags for this text: {text}\n"
        "{format_instructions}"
    ),

    "emojis": (
        "Generate up to {number} appropriate emojis for this text: {text}\n"
        "{format_instructions}"
    ),

    "translate": {
        "french": (
            "Translate the following text into French: {text}\n"
            "{format_instructions}"
        ),
        "spanish": (
            "Translate the following text into Spanish: {text}\n"
            "{format_instructions}"
        ),
        "german": (
            "Translate the following text into German: {text}\n"
            "{format_instructions}"
        ),
    },

    "cta": {
        "boost_engagement": (
            "Generate a concise (max 15 words), action-oriented call-to-action to boost engagement: {text}\n"
            "{format_instructions}"
        ),
        "drive_conversions": (
            "Generate a conversion-focused call-to-action with clear next steps and urgency: {text}\n"
            "{format_instructions}"
        ),
        "explore_content": (
            "Generate a call-to-action encouraging deeper content exploration: {text}\n"
            "{format_instructions}"
        ),
        "encourage_sharing": (
            "Generate a share-friendly call-to-action that leverages social proof: {text}\n"
            "{format_instructions}"
        ),
        "get_downloads": (
            "Generate a call-to-action for app downloads or resource downloads, highlighting ease and benefits: {text}\n"
            "{format_instructions}"
        ),
        "promote_events": (
            "Generate an event-focused call-to-action with deadlines and excitement: {text}\n"
            "{format_instructions}"
        ),
        "collect_feedback": (
            "Generate a call-to-action requesting feedback while stressing impact: {text}\n"
            "{format_instructions}"
        ),
        "offer_exclusives": (
            "Generate a call-to-action for exclusive offers emphasizing scarcity: {text}\n"
            "{format_instructions}"
        ),
        "send_reminders": (
            "Generate a reminder call-to-action mentioning deadlines: {text}\n"
            "{format_instructions}"
        ),
        "gain_followers": (
            "Generate a follower-growth call-to-action using reciprocity or curiosity: {text}\n"
            "{format_instructions}"
        ),
    },

    "addons": {
        "add_definition": (
            "Craft an engaging definition that breaks down jargon and highlights practical benefits: {text}\n"
            "{format_instructions}"
        ),
        "add_example": (
            "Provide a vivid real-world example that connects emotionally and highlights unique aspects: {text}\n"
            "{format_instructions}"
        ),
        "add_tutorial": (
            "Create a straightforward tutorial with actionable tips and visuals or links: {text}\n"
            "{format_instructions}"
        ),
        "add_comparison": (
            "Develop a clear comparison contrasting two options and recommending one: {text}\n"
            "{format_instructions}"
        ),
        "add_story": (
            "Craft a compelling narrative showcasing challenges overcome and successes: {text}\n"
            "{format_instructions}"
        ),
        "add_faq": (
            "Compose a concise FAQ addressing common questions and encouraging feedback: {text}\n"
            "{format_instructions}"
        ),
        "add_poll": (
            "Design a poll that engages participation and gathers insights: {text}\n"
            "{format_instructions}"
        ),
        "add_guide": (
            "Create a step-by-step guide breaking down an industry tip into simple steps: {text}\n"
            "{format_instructions}"
        ),
        "add_review": (
            "Write a relatable customer review highlighting key benefits: {text}\n"
            "{format_instructions}"
        ),
        "add_howto": (
            "Develop a how-to guide offering a creative solution with actionable steps: {text}\n"
            "{format_instructions}"
        ),
        "add_testimonial": (
            "Compose an authentic testimonial capturing a satisfied customer's voice: {text}\n"
            "{format_instructions}"
        ),
        "add_pros_cons": (
            "Analyze pros and cons clearly articulating advantages and trade-offs: {text}\n"
            "{format_instructions}"
        ),
    },

    "hooks": {
        "add_anecdote": (
            "Add an anecdote as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
        "add_quote": (
            "Add a relevant quote as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
        "add_question": (
            "Add an engaging question as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
        "add_statistic": (
            "Add a compelling statistic as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
        "add_fact": (
            "Add an informative fact as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
        "bold_statement": (
            "Add a bold statement as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
        "emotional_appeal": (
            "Add an emotional appeal as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
        "personal_story": (
            "Add a personal story as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
        "teaser_curiosity": (
            "Add a teaser curiosity as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
        "tips_advice": (
            "Add tips and advice as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
        "challenges_dares": (
            "Add challenges and dares as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
        "howto_tutorial": (
            "Add a how-to tutorial as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
        "add_humor": (
            "Add humor as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
        "interactive_content": (
            "Add interactive content as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
        "add_inspiration": (
            "Add an inspirational element as a hook for the following text: {text}\n"
            "{format_instructions}"
        ),
    },
}


class Prompts:
    """
    Retrieve prompt templates by type and subtype.
    """

    @staticmethod
    def get_prompt(category: str, key: str = None):
        """
        :param category: Top-level category (e.g., 'writing', 'cta').
        :param key: Specific subtype key for nested templates.
        :return: The prompt string or nested dict if key is omitted.
        """
        templates = prompt_templates.get(category)
        if key:
            return templates.get(key)
        return templates
