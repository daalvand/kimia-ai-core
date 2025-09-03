from typing import Dict, Any

from app.models.common import Language, PostLength, Platform


def convert_input_post_config(inputs: Dict[str, Any]) -> Dict[str, Any]:
    """
    Converts input post configuration into a standardized format.

    Args:
        inputs (Dict[str, Any]): The input data containing post configuration.

    Returns:
        Dict[str, Any]: The converted input data with standardized post configuration.
    """
    post_config = inputs.get("post_config") or {}
    flags = post_config.get("flags", {})
    inputs["post_length"] = (post_config.get("length") or PostLength.MEDIUM).value
    inputs["post_platform"] = (post_config.get("platform") or Platform.TWITTER).value
    inputs["post_emojis"] = "included" if flags.get("emojis") else "not included"
    inputs["post_hashtags"] = "included" if flags.get("hashtags") else "not included"
    inputs["post_language"] = (post_config.get("language") or Language.ENGLISH).value
    return inputs


def get_language_from_input_brand_model(inputs: Dict[str, Any]) -> str:
    """
    Extracts the language from the input brand model.

    Args:
        inputs (Dict[str, Any]): The input data containing brand model information.

    Returns:
        str: The extracted language or default language if not found.
    """
    brand_model = inputs.get("brand_model") or {}
    target_audience = brand_model.get("target_audience") or {}
    demographics = target_audience.get("demographics") or {}
    return demographics.get("language") or Language.ENGLISH.value
