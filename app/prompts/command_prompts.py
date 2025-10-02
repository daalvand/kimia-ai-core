from typing import Any, Dict, Tuple, List, Optional
from langchain.output_parsers import ResponseSchema, StructuredOutputParser

RESPONSE_SCHEMAS = [ResponseSchema(name="output", description="Array of strings - each string should be a complete post/content piece", type="array")]


def get_output_parser() -> StructuredOutputParser:
    return StructuredOutputParser.from_response_schemas(RESPONSE_SCHEMAS)


def _format_instructions() -> str:
    return get_output_parser().get_format_instructions()


def _txt(x: Any) -> str:
    return str(x).strip() if x is not None else ""


def _directive(v: Any, default_phrase: str = "include") -> str:
    if isinstance(v, bool):
        return "include" if v else "avoid"
    s = _txt(v)
    return s if s else default_phrase


def _is_element_generation(category: str) -> bool:
    return category in {"hashtags", "emojis", "cta"}


_ACTIONS: Dict[str, Any] = {
    "writing": {
        "rewrite": "Rewrite the following text with improvements: {text}",
        "expand": "Expand on the following text with additional detail: {text}",
    },
    "edit_length": {
        "make_shorter": "Shorten the following text: {text}",
        "make_longer": "Lengthen the following text: {text}",
    },
    "adjust_tone": {
        "formal": "Change the tone of the following text to formal: {text}",
        "informal": "Change the tone of the following text to informal: {text}",
    },
    "reshape": {
        "list": "Convert this text into a bullet-point list: {text}",
        "paragraph": "Convert these bullet points into a coherent paragraph: {text}",
    },
    "point_of_view": {
        "first_person": "Rewrite the text in first-person point of view: {text}",
        "third_person": "Rewrite the text in third-person point of view: {text}",
    },
    "vocab_level": {
        "simple": "Simplify the vocabulary of the following text: {text}",
        "advanced": "Enhance the vocabulary of the following text to advanced level: {text}",
    },
    "summarize": {
        "brief": "Provide brief summaries of the following text: {text}",
        "detailed": "Provide detailed summaries of the following text: {text}",
    },
    "hashtags": "Generate only relevant hashtags (starting with #) for this text. Each variation should be a set of hashtags separated by spaces. Return only hashtags, no sentences or explanations: {text}",
    "emojis": "Generate appropriate emoji combinations for this text. Each variation should be a single string of related emojis (2-5 emojis per variation). Return only emojis, no text or explanations: {text}",
    "translate": "Translate the following text into {target_language}: {text}",
    "fix_grammar": "Fix any grammar and spelling mistakes in the following text: {text}",
    "cta": {
        "boost_engagement": "Generate a concise (max 15 words), action-oriented call-to-action to boost engagement: {text}",
        "drive_conversions": "Generate a conversion-focused call-to-action with clear next steps and urgency: {text}",
        "explore_content": "Generate a call-to-action encouraging deeper content exploration: {text}",
        "encourage_sharing": "Generate a share-friendly call-to-action that leverages social proof: {text}",
        "get_downloads": "Generate a call-to-action for app downloads or resource downloads, highlighting ease and benefits: {text}",
        "promote_events": "Generate an event-focused call-to-action with deadlines and excitement: {text}",
        "collect_feedback": "Generate a call-to-action requesting feedback while stressing impact: {text}",
        "offer_exclusives": "Generate a call-to-action for exclusive offers emphasizing scarcity: {text}",
        "send_reminders": "Generate a reminder call-to-action mentioning deadlines: {text}",
        "gain_followers": "Generate a follower-growth call-to-action using reciprocity or curiosity: {text}",
    },
    "content_addons": {
        "add_definition": "Craft an engaging definition that breaks down jargon and highlights practical benefits: {text}",
        "add_example": "Provide a vivid real-world example that connects emotionally and highlights unique aspects: {text}",
        "add_tutorial": "Create a straightforward tutorial with actionable tips and visuals or links: {text}",
        "add_comparison": "Develop a clear comparison contrasting two options and recommending one: {text}",
        "add_story": "Craft a compelling narrative showcasing challenges overcome and successes: {text}",
        "add_faq": "Compose a concise FAQ addressing common questions and encouraging feedback: {text}",
        "add_poll": "Design a poll that engages participation and gathers insights: {text}",
        "add_guide": "Create a step-by-step guide breaking down an industry tip into simple steps: {text}",
        "add_review": "Write a relatable customer review highlighting key benefits: {text}",
        "add_howto": "Develop a how-to guide offering a creative solution with actionable steps: {text}",
        "add_testimonial": "Compose an authentic testimonial capturing a satisfied customer's voice: {text}",
        "add_pros_cons": "Analyze pros and cons clearly articulating advantages and trade-offs: {text}",
    },
    "hooks": {
        "add_anecdote": "Add an anecdote as a hook for the following text: {text}",
        "add_quote": "Add a relevant quote as a hook for the following text: {text}",
        "add_question": "Add an engaging question as a hook for the following text: {text}",
        "add_statistic": "Add a compelling statistic as a hook for the following text: {text}",
        "add_fact": "Add an informative fact as a hook for the following text: {text}",
        "bold_statement": "Add a bold statement as a hook for the following text: {text}",
        "emotional_appeal": "Add an emotional appeal as a hook for the following text: {text}",
        "personal_story": "Add a personal story as a hook for the following text: {text}",
        "teaser_curiosity": "Add a teaser curiosity as a hook for the following text: {text}",
        "tips_advice": "Add tips and advice as a hook for the following text: {text}",
        "challenges_dares": "Add challenges and dares as a hook for the following text: {text}",
        "howto_tutorial": "Add a how-to tutorial as a hook for the following text: {text}",
        "add_humor": "Add humor as a hook for the following text: {text}",
        "interactive_content": "Add interactive content as a hook for the following text: {text}",
        "add_inspiration": "Add an inspirational element as a hook for the following text: {text}",
    },
    "user_defined_command": "Apply the following instruction: '{command}' to this text: {text}",
}


def _action_line(category: str, variant: Optional[str]) -> str:
    base = _ACTIONS.get(category)
    if isinstance(base, dict):
        return base.get(variant, "")
    return str(base)


def build_command_template(category: str, inputs: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
    t = _txt(inputs.get("type"))
    try:
        number = int(inputs.get("number", 1))
    except Exception:
        number = 1
    if number <= 0:
        number = 1

    is_element = _is_element_generation(category)

    prefix: List[str] = [
        "Output Format Instructions: {format_instructions}, with no extra commentary.",
        "IMPORTANT: Return only an array of strings. Each string should be a complete post/content piece. Do not wrap strings in objects or add any extra fields like 'text', 'post', or 'content'."
    ]
    refine = _txt(inputs.get("refine"))
    if refine:
        prefix.append("You should consider the following refinements: `{refine}`.")
    if is_element:
        lang = _txt(inputs.get("post_language"))
        if lang:
            prefix.append("Generate in {post_language} language.")
    else:
        pl = _txt(inputs.get("post_length"))
        pe = _directive(inputs.get("post_emojis"))
        ph = _directive(inputs.get("post_hashtags"))
        lang = _txt(inputs.get("post_language"))
        plat = _txt(inputs.get("post_platform"))
        details = []
        if pl:
            details.append("The post should be {post_length} long")
        if lang:
            details.append("written in {post_language}")
        if plat:
            details.append("for the {post_platform} platform")
        if pe:
            details.append("emojis should be {post_emojis}")
        if ph:
            details.append("hashtags should be {post_hashtags}")
        if details:
            prefix.append(", ".join(details) + ".")

    action = _action_line(category, t)
    header = (
        "Generate exactly {number} distinct variations of complete posts. Return each variation as a plain string in the output array - do not wrap in objects or add extra fields."
        if not is_element
        else "Generate exactly {number} distinct variations. Return each variation as a plain string in the output array - do not wrap in objects or add extra fields."
    )
    template_text = "\n".join(prefix + [action, header])

    variables: Dict[str, Any] = {"format_instructions": _format_instructions(), "number": number}
    text = _txt(inputs.get("text"))
    if "{text}" in action:
        variables["text"] = text
    if refine:
        variables["refine"] = refine
    if is_element:
        if _txt(inputs.get("post_language")):
            variables["post_language"] = _txt(inputs.get("post_language"))
    else:
        if _txt(inputs.get("post_length")):
            variables["post_length"] = _txt(inputs.get("post_length"))
        if _txt(inputs.get("post_language")):
            variables["post_language"] = _txt(inputs.get("post_language"))
        if _txt(inputs.get("post_platform")):
            variables["post_platform"] = _txt(inputs.get("post_platform"))
        pe_raw = inputs.get("post_emojis")
        ph_raw = inputs.get("post_hashtags")
        if isinstance(pe_raw, bool) or _txt(pe_raw):
            variables["post_emojis"] = _directive(pe_raw)
        if isinstance(ph_raw, bool) or _txt(ph_raw):
            variables["post_hashtags"] = _directive(ph_raw)
    if category == "translate" and _txt(inputs.get("target_language")):
        variables["target_language"] = _txt(inputs.get("target_language"))
    if category == "user_defined_command" and _txt(inputs.get("command")):
        variables["command"] = _txt(inputs.get("command"))

    return template_text, variables


def build_command_prompt(category: str, inputs: Dict[str, Any]) -> str:
    template_text, variables = build_command_template(category, inputs)
    return template_text.format(**variables)
