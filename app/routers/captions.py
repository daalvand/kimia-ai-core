from fastapi import APIRouter, Depends, status

from app.middleware.auth import get_api_key
from app.models.captions import GenerateCaptionsResponse, CaptionsRequest
from app.services.caption_generator import CaptionGenerator
from app.utils.post_config import convert_post_config_payload
from app.utils.response import success_response

router = APIRouter(prefix="/v1/captions", tags=["captions"], dependencies=[Depends(get_api_key)])


@router.post("/generate_captions", response_model=GenerateCaptionsResponse, status_code=status.HTTP_200_OK)
def generate_captions(payload: CaptionsRequest):
    payload = convert_post_config_payload(payload.model_dump())
    result = CaptionGenerator.generate_captions(payload)
    meta = {
        "context": payload.context,
        "ideas": payload.ideas,
        "journey_type": payload.journey_type,
        "billing_info": result["billing_info"],
    }
    return success_response(data=result["captions"], meta=meta)
