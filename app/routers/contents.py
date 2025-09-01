from fastapi import APIRouter, Depends, status

from app.middleware.auth import get_api_key
from app.models.document_to_text import DocumentToTextRequest, DocumentToTextResponse
from app.models.html_content import HtmlContentRequest, HtmlContentResponse
from app.models.ideas import GenerateIdeasResponse, IdeasRequest
from app.services.document_to_text import DocumentToText
from app.services.idea_generator import IdeaGenerator
from app.services.html_content_extractor import HtmlContentExtractor
from app.utils.inputs import convert_input_post_config
from app.utils.response import success_response
from app.models.captions import GenerateCaptionsResponse, CaptionsRequest
from app.services.caption_generator import CaptionGenerator
from app.models.first_comment import GenerateFirstCommentResponse, FirstCommentRequest
from app.services.first_comment_generator import FirstCommentGenerator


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


@router.post("/doc_to_text", response_model=DocumentToTextResponse, status_code=status.HTTP_200_OK)
def generate_document_texts(payload: DocumentToTextRequest):
    """
    Convert a document to text with optional formatting and metadata.
    """
    inputs = convert_input_post_config(payload.model_dump())
    result = DocumentToText().generate_texts(inputs)

    meta = {
        "document": payload.document,
        "billing_info": result["billing_info"],
    }

    return success_response(data={"text": result["text"]}, meta=meta)


@router.post("/extract_html_content", response_model=HtmlContentResponse, status_code=status.HTTP_200_OK)
def extract_html_content(payload: HtmlContentRequest):
    """
    Extract content from HTML files or URLs using DocumentLoader.
    """
    try:
        result = HtmlContentExtractor.extract_content(payload.source)
        
        meta = {
            "source": payload.source,
            "file_type": result["file_type"],
        }
        
        return success_response(data={"content": result["content"]}, meta=meta)
        
    except ValueError as e:
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        from fastapi import HTTPException
        raise HTTPException(status_code=500, detail=f"Failed to extract HTML content: {str(e)}")


@router.post("/first_comment", response_model=GenerateFirstCommentResponse, status_code=status.HTTP_200_OK)
def generate_first_comments(payload: FirstCommentRequest):
    """
    Generate first comments for a given post.
    """
    inputs = convert_input_post_config(payload.model_dump())
    result = FirstCommentGenerator().generate_first_comments(inputs)
    meta = {
        "post": payload.post,
        "billing_info": result["billing_info"],
    }
    return success_response(data=result["comments"], meta=meta)
