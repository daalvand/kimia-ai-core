from typing import Dict, Any

from jinja2 import Environment, FileSystemLoader, select_autoescape

from config import Config

env = Environment(
    loader=FileSystemLoader(Config.ROOT_PATH / "app/prompts"),
    autoescape=select_autoescape(),
)
template = env.get_template("brand_model_template.j2")


def render_brand_model(brand_model: Dict[str, Any]) -> str:
    return template.render(
        brand_information=brand_model.get("brand_information", {}),
        knowledge_base=brand_model.get("knowledge_base", {}),
        brand_voice=brand_model.get("brand_voice", {}),
        target_audience=brand_model.get("target_audience", {}),
    )
