BASE_PREFIX = "Output Format Instructions:\n{format_instructions}\n\n"

prompt_templates = {
    "writing": {
        "rewrite": (
                BASE_PREFIX + "Rewrite the following text with improvements: {text}\n"
                              "Generate up to {number} variations."
        ),
        "expand": (
                BASE_PREFIX + "Expand on the following text with additional detail: {text}\n"
                              "Generate up to {number} variations."
        ),
    },

    "edit_length": {
        "make_shorter": (
                BASE_PREFIX + "Shorten the following text to approximately {number} words: {text}"
        ),
        "make_longer": (
                BASE_PREFIX + "Lengthen the following text to approximately {number} words: {text}"
        ),
    },

    "adjust_tone": (
            BASE_PREFIX + "Change the tone of the following text to {type}: {text}"
    ),

    "reshape": {
        "list": (
                BASE_PREFIX + "Convert this text into a bullet-point list: {text}"
        ),
        "paragraph": (
                BASE_PREFIX + "Convert these bullet points into a coherent paragraph: {text}"
        ),
    },

    "point_of_view": {
        "first_person": (
                BASE_PREFIX + "Rewrite the text in first-person point of view: {text}"
        ),
        "third_person": (
                BASE_PREFIX + "Rewrite the text in third-person point of view: {text}"
        ),
    },

    "vocab_level": {
        "simple": (
                BASE_PREFIX + "Simplify the vocabulary of the following text: {text}"
        ),
        "advanced": (
                BASE_PREFIX + "Enhance the vocabulary of the following text to advanced level: {text}"
        ),
    },

    "fix_grammar": (
            BASE_PREFIX + "Fix any grammar and spelling mistakes in the following text: {text}"
    ),

    "summarize": {
        "brief": (
                BASE_PREFIX + "Provide a brief summary of the following text: {text}"
        ),
        "detailed": (
                BASE_PREFIX + "Provide a detailed summary of the following text: {text}"
        ),
    },

    "hashtags": (
            BASE_PREFIX + "Generate up to {number} relevant and creative hashtags for this text: {text}"
    ),

    "emojis": (
            BASE_PREFIX + "Generate up to {number} appropriate emojis for this text: {text}"
    ),

    "translate": (
            BASE_PREFIX + "Translate the following text into {target_language}: {text}"
    ),

    "cta": {
        "boost_engagement": (
                BASE_PREFIX + "Generate a concise (max 15 words), action-oriented call-to-action to boost engagement: {text}"
        ),
        "drive_conversions": (
                BASE_PREFIX + "Generate a conversion-focused call-to-action with clear next steps and urgency: {text}"
        ),
        "explore_content": (
                BASE_PREFIX + "Generate a call-to-action encouraging deeper content exploration: {text}"
        ),
        "encourage_sharing": (
                BASE_PREFIX + "Generate a share-friendly call-to-action that leverages social proof: {text}"
        ),
        "get_downloads": (
                BASE_PREFIX + "Generate a call-to-action for app downloads or resource downloads, highlighting ease and benefits: {text}"
        ),
        "promote_events": (
                BASE_PREFIX + "Generate an event-focused call-to-action with deadlines and excitement: {text}"
        ),
        "collect_feedback": (
                BASE_PREFIX + "Generate a call-to-action requesting feedback while stressing impact: {text}"
        ),
        "offer_exclusives": (
                BASE_PREFIX + "Generate a call-to-action for exclusive offers emphasizing scarcity: {text}"
        ),
        "send_reminders": (
                BASE_PREFIX + "Generate a reminder call-to-action mentioning deadlines: {text}"
        ),
        "gain_followers": (
                BASE_PREFIX + "Generate a follower-growth call-to-action using reciprocity or curiosity: {text}"
        ),
    },

    "addons": {
        "add_definition": (
                BASE_PREFIX + "Craft an engaging definition that breaks down jargon and highlights practical benefits: {text}"
        ),
        "add_example": (
                BASE_PREFIX + "Provide a vivid real-world example that connects emotionally and highlights unique aspects: {text}"
        ),
        "add_tutorial": (
                BASE_PREFIX + "Create a straightforward tutorial with actionable tips and visuals or links: {text}"
        ),
        "add_comparison": (
                BASE_PREFIX + "Develop a clear comparison contrasting two options and recommending one: {text}"
        ),
        "add_story": (
                BASE_PREFIX + "Craft a compelling narrative showcasing challenges overcome and successes: {text}"
        ),
        "add_faq": (
                BASE_PREFIX + "Compose a concise FAQ addressing common questions and encouraging feedback: {text}"
        ),
        "add_poll": (
                BASE_PREFIX + "Design a poll that engages participation and gathers insights: {text}"
        ),
        "add_guide": (
                BASE_PREFIX + "Create a step-by-step guide breaking down an industry tip into simple steps: {text}"
        ),
        "add_review": (
                BASE_PREFIX + "Write a relatable customer review highlighting key benefits: {text}"
        ),
        "add_howto": (
                BASE_PREFIX + "Develop a how-to guide offering a creative solution with actionable steps: {text}"
        ),
        "add_testimonial": (
                BASE_PREFIX + "Compose an authentic testimonial capturing a satisfied customer's voice: {text}"
        ),
        "add_pros_cons": (
                BASE_PREFIX + "Analyze pros and cons clearly articulating advantages and trade-offs: {text}"
        ),
    },

    "hooks": {
        "add_anecdote": (
                BASE_PREFIX + "Add an anecdote as a hook for the following text: {text}"
        ),
        "add_quote": (
                BASE_PREFIX + "Add a relevant quote as a hook for the following text: {text}"
        ),
        "add_question": (
                BASE_PREFIX + "Add an engaging question as a hook for the following text: {text}"
        ),
        "add_statistic": (
                BASE_PREFIX + "Add a compelling statistic as a hook for the following text: {text}"
        ),
        "add_fact": (
                BASE_PREFIX + "Add an informative fact as a hook for the following text: {text}"
        ),
        "bold_statement": (
                BASE_PREFIX + "Add a bold statement as a hook for the following text: {text}"
        ),
        "emotional_appeal": (
                BASE_PREFIX + "Add an emotional appeal as a hook for the following text: {text}"
        ),
        "personal_story": (
                BASE_PREFIX + "Add a personal story as a hook for the following text: {text}"
        ),
        "teaser_curiosity": (
                BASE_PREFIX + "Add a teaser curiosity as a hook for the following text: {text}"
        ),
        "tips_advice": (
                BASE_PREFIX + "Add tips and advice as a hook for the following text: {text}"
        ),
        "challenges_dares": (
                BASE_PREFIX + "Add challenges and dares as a hook for the following text: {text}"
        ),
        "howto_tutorial": (
                BASE_PREFIX + "Add a how-to tutorial as a hook for the following text: {text}"
        ),
        "add_humor": (
                BASE_PREFIX + "Add humor as a hook for the following text: {text}"
        ),
        "interactive_content": (
                BASE_PREFIX + "Add interactive content as a hook for the following text: {text}"
        ),
        "add_inspiration": (
                BASE_PREFIX + "Add an inspirational element as a hook for the following text: {text}"
        ),
    },

    "user_defined": (
            BASE_PREFIX + "Apply the following instruction: '{user_command}' to this text: {text}\n"
                          "Generate up to {number} variations."
    ),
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
