from fastapi import APIRouter, Depends, status

from app.middleware.auth import get_api_key
from app.models.taglines import GenerateTaglinesResponse, TaglinesRequest
from app.services.tagline_generator import TaglineGenerator
from app.utils.response import success_response

router = APIRouter(prefix="/v1/taglines", tags=["taglines"], dependencies=[Depends(get_api_key)])


@router.post("/generate_taglines", response_model=GenerateTaglinesResponse, status_code=status.HTTP_200_OK)
def generate_taglines(payload: TaglinesRequest):
    result = TaglineGenerator().generate_taglines(payload.model_dump())
    meta = {
        "refine": payload.refine,
        "billing_info": result["billing_info"],
    }
    return success_response(data=result["taglines"], meta=meta)
