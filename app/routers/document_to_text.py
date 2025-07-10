from fastapi import APIRouter, Depends, status

from app.middleware.auth import get_api_key
from app.models.document_to_text import DocumentToTextRequest, DocumentToTextResponse
from app.services.document_to_text import DocumentToText
from app.utils.response import success_response
from config import Config

router = APIRouter(prefix="/documents", tags=["Documents"], dependencies=[Depends(get_api_key)])


@router.post("/to-text", response_model=DocumentToTextResponse, status_code=status.HTTP_200_OK)
def convert_documents_to_text(payload: DocumentToTextRequest):
    """
    Convert one or more documents from URLs or local file paths to text.
    
    This endpoint accepts a list of document URLs or local file paths and converts
    them to text using AI. The text can be customized by format, language, and
    whether to include metadata.
    """
    config = Config()
    converter = DocumentToText(config)
    
    result = converter.convert_documents_to_text(
        input_docs=payload.documents,
        output_format=payload.output_format.value,
        language=payload.language.value,
        include_metadata=payload.include_metadata
    )
    
    meta = {
        "document_count": result["document_count"],
        "document_sources": result["document_sources"],
        "output_format": result["output_format"],
        "language": result["language"],
        "include_metadata": result["include_metadata"],
        "billing_info": result["billing_info"]
    }
    
    return success_response(data=result, meta=meta) 