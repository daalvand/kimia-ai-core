from typing import Dict, Any

from app.models.common import Language


def convert_post_config_payload(payload: Dict[str, Any]):
    post_config = payload.pop("post_config", {})
    flags = post_config.get("flags", {})
    payload["post_length"] = post_config.get("length", "original")
    payload["post_platform"] = post_config.get("platform", "general")
    payload["post_emojis"] = "include" if flags.get("emojis") else "omit"
    payload["post_hashtags"] = "include" if flags.get("hashtags") else "omit"
    payload["post_language"] = post_config.get("language", Language.ENGLISH.value)
    return payload
