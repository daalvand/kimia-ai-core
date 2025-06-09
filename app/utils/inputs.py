from typing import Dict, Any

from app.models.common import Language


def convert_input_post_config(inputs: Dict[str, Any]):
    post_config = inputs.pop("post_config", {})
    flags = post_config.get("flags", {})
    inputs["post_length"] = post_config.get("length", "original")
    inputs["post_platform"] = post_config.get("platform", "general")
    inputs["post_emojis"] = "include" if flags.get("emojis") else "omit"
    inputs["post_hashtags"] = "include" if flags.get("hashtags") else "omit"
    inputs["post_language"] = post_config.get("language", Language.ENGLISH.value)
    return inputs


def get_language_from_input_brand_model(inputs: Dict[str, Any]):
    brand_model = inputs.get("brand_model") or {}
    target_audience = brand_model.get("target_audience") or {}
    demographics = target_audience.get("demographics") or {}
    return demographics.get("language") or Language.ENGLISH.value
