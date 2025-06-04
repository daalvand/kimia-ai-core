from http import HTTPStatus
from flask_smorest import Blueprint, Api
from app.dtos.ideas import GenerateIdeasResponseSchema, IdeasRequestSchema
from app.middleware.auth import blueprint_auth_required
from app.services.idea_generator import IdeaGenerator
from app.utils.response import success_response

bp = Blueprint(
    "ideas", __name__, url_prefix="/v1/ideas", description="Ideas generation"
)

blueprint_auth_required(bp)


@bp.route("/generate_ideas", methods=["POST"])
@bp.arguments(IdeasRequestSchema, location="json")
@bp.response(200, GenerateIdeasResponseSchema)
def generate_ideas(args):
    result = IdeaGenerator().generate_ideas(args)

    meta = {
        "context": args.get("context", ""),
        "user_query": args.get("user_query", ""),
        "knowledge_base_info": result.get("knowledge_base_info", ""),
        "billing_info": result.get("billing_info", {}),
    }
    return success_response(data=result.get("ideas", []), meta=meta), HTTPStatus.OK


def init_ideas(api: Api):
    api.register_blueprint(bp)
