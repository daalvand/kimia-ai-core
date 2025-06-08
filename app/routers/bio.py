from fastapi import APIRouter, Depends, status

from app.middleware.auth import get_api_key
from app.models.bio import BioRequest, BioResponse
from app.services.bio_generator import BioGenerator
from app.utils.response import success_response

router = APIRouter(
    prefix="/v1/bio",
    tags=["bio"],
    dependencies=[Depends(get_api_key)],
)


@router.post(
    "/generate_bio",
    response_model=BioResponse,
    status_code=status.HTTP_200_OK,
)
def generate_bio(payload: BioRequest):
    """Generate brand bio for the given brand model."""
    result = BioGenerator.generate_bio(payload.model_dump())
    meta = {
        "billing_info": result.get("billing_info", {}),
    }
    return success_response(data=result.get("brand_bio", []), meta=meta)
