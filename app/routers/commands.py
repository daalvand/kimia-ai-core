from typing import Callable

from fastapi import APIRouter, Depends

from app.middleware.auth import get_api_key
from app.models.commands import (
    WritingRequest,
    EditLengthRequest,
    AdjustToneRequest,
    ReshapeRequest,
    PointOfViewRequest,
    VocabLevelRequest,
    FixGrammarRequest,
    SummarizeRequest,
    HashtagsRequest,
    EmojisRequest,
    CtaRequest,
    AddonsRequest,
    HookRequest,
    TranslateRequest,
    BaseRequest,
    UserCommandRequest,
    CommandResponse,
)
from app.models.common import Language
from app.services.execute_command import ExecuteCommand

router = APIRouter(
    prefix="/v1/commands",
    tags=["commands"],
    dependencies=[Depends(get_api_key)],
)


def _handle_request(inputs: BaseRequest, callback: Callable):
    inputs = inputs.model_dump()
    post_config = inputs.pop("post_config", {})
    flags = post_config.get("flags", {})
    inputs["post_length"] = post_config.get("length", "original")
    inputs["post_platform"] = post_config.get("platform", "general")
    inputs["post_emojis"] = "include" if flags.get("emojis") else "omit"
    inputs["post_hashtags"] = "include" if flags.get("hashtags") else "omit"
    inputs["post_language"] = post_config.get("language", Language.ENGLISH.value)
    return callback(inputs)


@router.post("/writing", response_model=CommandResponse)
def writing(inputs: WritingRequest):
    return _handle_request(inputs, ExecuteCommand.writing)


@router.post("/edit_length", response_model=CommandResponse)
def edit_length(inputs: EditLengthRequest):
    return _handle_request(inputs, ExecuteCommand.edit_length)


@router.post("/adjust_tone", response_model=CommandResponse)
def adjust_tone(inputs: AdjustToneRequest):
    return _handle_request(inputs, ExecuteCommand.adjust_tone)


@router.post("/reshape", response_model=CommandResponse)
def reshape(inputs: ReshapeRequest):
    return _handle_request(inputs, ExecuteCommand.reshape)


@router.post("/point_of_view", response_model=CommandResponse)
def point_of_view(inputs: PointOfViewRequest):
    return _handle_request(inputs, ExecuteCommand.point_of_view)


@router.post("/vocabulary_level", response_model=CommandResponse)
def vocabulary_level(inputs: VocabLevelRequest):
    return _handle_request(inputs, ExecuteCommand.vocab_level)


@router.post("/fix_grammar", response_model=CommandResponse)
def fix_grammar(inputs: FixGrammarRequest):
    return _handle_request(inputs, ExecuteCommand.fix_grammar)


@router.post("/summarize", response_model=CommandResponse)
def summarize(inputs: SummarizeRequest):
    return _handle_request(inputs, ExecuteCommand.summarize)


@router.post("/create_hashtags", response_model=CommandResponse)
def create_hashtags(inputs: HashtagsRequest):
    return _handle_request(inputs, ExecuteCommand.hashtags)


@router.post("/create_emojis", response_model=CommandResponse)
def create_emojis(inputs: EmojisRequest):
    return _handle_request(inputs, ExecuteCommand.emojis)


@router.post("/create_cta", response_model=CommandResponse)
def create_cta(inputs: CtaRequest):
    return _handle_request(inputs, ExecuteCommand.cta)


@router.post("/content_addons", response_model=CommandResponse)
def content_addons(inputs: AddonsRequest):
    return _handle_request(inputs, ExecuteCommand.content_addons)


@router.post("/create_hook", response_model=CommandResponse)
def create_hook(inputs: HookRequest):
    return _handle_request(inputs, ExecuteCommand.hooks)


@router.post("/translate", response_model=CommandResponse)
def translate(inputs: TranslateRequest):
    return _handle_request(inputs, ExecuteCommand.translate)


@router.post("/user_defined_command", response_model=CommandResponse)
def user_defined_command(inputs: UserCommandRequest):
    return _handle_request(inputs, ExecuteCommand.user_defined_command)
