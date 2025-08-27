from fastapi import APIRouter, Depends

from app.middleware.auth import get_api_key
from app.services.logging import api_logger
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
from app.services.execute_command import ExecuteCommand
from app.utils.inputs import convert_input_post_config

router = APIRouter(prefix="/commands", tags=["Commands"], dependencies=[Depends(get_api_key)])


def _handle_request(inputs: BaseRequest, command: str):
    inputs = convert_input_post_config(inputs.model_dump())
    return ExecuteCommand().execute_command(command, inputs)


@router.post("/writing", response_model=CommandResponse)
def writing(inputs: WritingRequest):
    # Log API call
    api_logger.log_api_call(
        endpoint="/api/v1/commands/writing",
        method="POST",
        input_data=inputs.model_dump(),
        output_data={"status": "processing"},
        user_id="api_user"
    )
    
    result = _handle_request(inputs, "writing")
    
    # Update log with result
    api_logger.log_api_call(
        endpoint="/api/v1/commands/writing",
        method="POST",
        input_data=inputs.model_dump(),
        output_data={"status": "completed", "result": result},
        user_id="api_user"
    )
    
    return result


@router.post("/edit_length", response_model=CommandResponse)
def edit_length(inputs: EditLengthRequest):
    return _handle_request(inputs, "edit_length")


@router.post("/adjust_tone", response_model=CommandResponse)
def adjust_tone(inputs: AdjustToneRequest):
    return _handle_request(inputs, "adjust_tone")


@router.post("/reshape", response_model=CommandResponse)
def reshape(inputs: ReshapeRequest):
    return _handle_request(inputs, "reshape")


@router.post("/point_of_view", response_model=CommandResponse)
def point_of_view(inputs: PointOfViewRequest):
    return _handle_request(inputs, "point_of_view")


@router.post("/vocabulary_level", response_model=CommandResponse)
def vocabulary_level(inputs: VocabLevelRequest):
    return _handle_request(inputs, "vocab_level")


@router.post("/fix_grammar", response_model=CommandResponse)
def fix_grammar(inputs: FixGrammarRequest):
    return _handle_request(inputs, "fix_grammar")


@router.post("/summarize", response_model=CommandResponse)
def summarize(inputs: SummarizeRequest):
    return _handle_request(inputs, "summarize")


@router.post("/create_hashtags", response_model=CommandResponse)
def create_hashtags(inputs: HashtagsRequest):
    return _handle_request(inputs, "hashtags")


@router.post("/create_emojis", response_model=CommandResponse)
def create_emojis(inputs: EmojisRequest):
    return _handle_request(inputs, "emojis")


@router.post("/create_cta", response_model=CommandResponse)
def create_cta(inputs: CtaRequest):
    return _handle_request(inputs, "cta")


@router.post("/content_addons", response_model=CommandResponse)
def content_addons(inputs: AddonsRequest):
    return _handle_request(inputs, "content_addons")


@router.post("/create_hook", response_model=CommandResponse)
def create_hook(inputs: HookRequest):
    return _handle_request(inputs, "hooks")


@router.post("/translate", response_model=CommandResponse)
def translate(inputs: TranslateRequest):
    return _handle_request(inputs, "translate")


@router.post("/user_defined_command", response_model=CommandResponse)
def user_defined_command(inputs: UserCommandRequest):
    return _handle_request(inputs, "user_defined_command")
