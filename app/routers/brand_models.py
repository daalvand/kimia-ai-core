from fastapi import APIRouter, Depends, status

from app.middleware.auth import get_api_key
from app.models.taglines import GenerateTaglinesResponse, TaglinesRequest
from app.services.tagline_generator import TaglineGenerator
from app.utils.response import success_response
from app.models.bio import BioRequest, BioResponse
from app.services.bio_generator import BioGenerator

router = APIRouter(prefix="/brand_models", tags=["BrandModels"], dependencies=[Depends(get_api_key)])


@router.post("/generate_taglines", response_model=GenerateTaglinesResponse, status_code=status.HTTP_200_OK)
def generate_taglines(payload: TaglinesRequest):
    result = TaglineGenerator().generate_taglines(payload.model_dump())
    meta = {
        "refine": payload.refine,
        "billing_info": result["billing_info"],
    }
    return success_response(data=result["taglines"], meta=meta)


@router.post("/generate_bio", response_model=BioResponse, status_code=status.HTTP_200_OK)
def generate_bio(payload: BioRequest):
    """Generate brand bio for the given brand model."""
    result = BioGenerator().generate_bio(payload.model_dump())
    meta = {
        "billing_info": result["billing_info"],
    }
    return success_response(data=result.get("brand_bio", []), meta=meta)
