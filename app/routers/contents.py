from fastapi import APIRouter, Depends, status

from app.middleware.auth import get_api_key
from app.models.document_to_text import DocumentToTextRequest, DocumentToTextResponse
from app.models.ideas import GenerateIdeasResponse, IdeasRequest
from app.services.document_to_text import DocumentToText
from app.services.idea_generator import IdeaGenerator
from app.utils.inputs import convert_input_post_config
from app.utils.response import success_response
from app.models.captions import GenerateCaptionsResponse, CaptionsRequest
from app.services.caption_generator import CaptionGenerator


router = APIRouter(prefix="/contents", tags=["Contents"], dependencies=[Depends(get_api_key)])


@router.post("/generate_ideas", response_model=GenerateIdeasResponse, status_code=status.HTTP_200_OK)
def generate_ideas(payload: IdeasRequest):
    inputs = convert_input_post_config(payload.model_dump())
    result = IdeaGenerator().generate_ideas(inputs)
    meta = {
        "context": payload.context,
        "user_query": payload.user_query,
        "knowledge_base_info": result["knowledge_base_info"],
        "billing_info": result["billing_info"],
    }
    return success_response(data=result["ideas"], meta=meta)


@router.post("/generate_captions", response_model=GenerateCaptionsResponse, status_code=status.HTTP_200_OK)
def generate_captions(payload: CaptionsRequest):
    inputs = convert_input_post_config(payload.model_dump())
    result = CaptionGenerator().generate_captions(inputs)
    meta = {
        "context": payload.context,
        "ideas": payload.ideas,
        "journey_type": payload.journey_type,
        "billing_info": result["billing_info"],
    }
    return success_response(data=result["captions"], meta=meta)

@router.post("/doc-to-text",response_model=DocumentToTextResponse, status_code=status.HTTP_200_OK)
def generate_document_texts(payload: DocumentToTextRequest):
    """
    Convert one or more documents to text with optional formatting and metadata.
    """
    inputs = convert_input_post_config(payload.model_dump())
    result = DocumentToText().generate_texts(inputs)

    meta = {
        "document_count": len(payload.documents),
        "output_format": payload.output_format.value,
        "language": payload.language.value,
        "include_metadata": payload.include_metadata,
        "billing_info": result["billing_info"],
    }

    return success_response(data=result["texts"], meta=meta)
