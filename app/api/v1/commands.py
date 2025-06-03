from flask_smorest import Blueprint, Api
from app.dtos.commands import (
    Language,
    CommandResponseSchema,
    WritingRequestSchema,
    EditLengthRequestSchema,
    AdjustToneRequestSchema,
    ReshapeRequestSchema,
    PointOfViewRequestSchema,
    VocabLevelRequestSchema,
    FixGrammarRequestSchema,
    SummarizeRequestSchema,
    HashtagsRequestSchema,
    EmojisRequestSchema,
    CtaRequestSchema,
    AddonsRequestSchema,
    HookRequestSchema,
    TranslateRequestSchema,
    UserCommandRequestSchema,
)
from app.middleware.auth import blueprint_auth_required
from app.services.execute_command import ExecuteCommand

bp = Blueprint("commands", __name__, url_prefix="/v1/commands")

blueprint_auth_required(bp)


def _handle_request(input_data, command_func):
    post = input_data.pop("post_config", {})
    flags = post.get("flags", {})
    input_data["post_length"] = post.get("length", "original")
    input_data["post_platform"] = post.get("platform", "general")
    input_data["post_emojis"] = "include" if flags.get("emojis") else "omit"
    input_data["post_hashtags"] = "include" if flags.get("hashtags") else "omit"
    input_data["post_language"] = post.get("language", Language.ENGLISH.value)

    response = command_func(input_data)

    return response


@bp.route("/writing", methods=["POST"])
@bp.arguments(WritingRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def writing(args):
    return _handle_request(args, ExecuteCommand.writing)


@bp.route("/edit_length", methods=["POST"])
@bp.arguments(EditLengthRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def edit_length(args):
    return _handle_request(args, ExecuteCommand.edit_length)


@bp.route("/adjust_tone", methods=["POST"])
@bp.arguments(AdjustToneRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def adjust_tone(args):
    return _handle_request(args, ExecuteCommand.adjust_tone)


@bp.route("/reshape", methods=["POST"])
@bp.arguments(ReshapeRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def reshape(args):
    return _handle_request(args, ExecuteCommand.reshape)


@bp.route("/point_of_view", methods=["POST"])
@bp.arguments(PointOfViewRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def point_of_view(args):
    return _handle_request(args, ExecuteCommand.point_of_view)


@bp.route("/vocabulary_level", methods=["POST"])
@bp.arguments(VocabLevelRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def vocabulary_level(args):
    return _handle_request(args, ExecuteCommand.vocab_level)


@bp.route("/fix_grammar", methods=["POST"])
@bp.arguments(FixGrammarRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def fix_grammar(args):
    return _handle_request(args, ExecuteCommand.fix_grammar)


@bp.route("/summarize", methods=["POST"])
@bp.arguments(SummarizeRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def summarize(args):
    return _handle_request(args, ExecuteCommand.summarize)


@bp.route("/create_hashtags", methods=["POST"])
@bp.arguments(HashtagsRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def create_hashtags(args):
    return _handle_request(args, ExecuteCommand.hashtags)


@bp.route("/create_emojis", methods=["POST"])
@bp.arguments(EmojisRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def create_emojis(args):
    return _handle_request(args, ExecuteCommand.emojis)


@bp.route("/create_cta", methods=["POST"])
@bp.arguments(CtaRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def create_cta(args):
    return _handle_request(args, ExecuteCommand.cta)


@bp.route("/content_addons", methods=["POST"])
@bp.arguments(AddonsRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def content_addons(args):
    return _handle_request(args, ExecuteCommand.content_addons)


@bp.route("/create_hook", methods=["POST"])
@bp.arguments(HookRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def create_hook(args):
    return _handle_request(args, ExecuteCommand.hooks)


@bp.route("/translate", methods=["POST"])
@bp.arguments(TranslateRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def translate(args):
    return _handle_request(args, ExecuteCommand.translate)


@bp.route("/user_defined_command", methods=["POST"])
@bp.arguments(UserCommandRequestSchema, location="json")
@bp.response(200, CommandResponseSchema)
def user_defined_command(args):
    return _handle_request(args, ExecuteCommand.user_defined_command)


def init_commands(api: Api):
    api.register_blueprint(bp)
