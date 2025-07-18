from typing import List, Dict, Any, Optional
from enum import Enum
from pydantic import BaseModel, Field, ConfigDict

from app.models.common import Language, SuccessResponse, AiModel


class OutputFormat(str, Enum):
    PLAIN = "plain"
    STRUCTURED = "structured"
    DETAILED = "detailed"


class DocumentToTextRequest(BaseModel):
    """
    Request model for document to text conversion.
    """
    documents: List[str] = Field(
        ..., 
        description="List of document URLs or local file paths to convert to text",
        examples=[["https://example.com/document.pdf", "/path/to/local/file.txt"]]
    )
    output_format: OutputFormat = Field(
        OutputFormat.PLAIN,
        description="Format of the output text",
        examples=[OutputFormat.PLAIN]
    )
    language: Language = Field(
        Language.ENGLISH,
        description="Language for the text conversion",
        examples=[Language.ENGLISH]
    )
    include_metadata: bool = Field(
        True,
        description="Whether to include document metadata in the output",
        examples=[True]
    )
    ai_model: AiModel = Field(None, description="AI Model")

    model_config = ConfigDict(arbitrary_types_allowed=True)


class DocumentToTextData(BaseModel):
    """
    Data model for document to text response.
    """
    text: str = Field(
        ..., 
        description="The converted text from the document(s)",
        examples=["This document discusses the importance of sustainable practices in modern business operations..."]
    )
    document_count: int = Field(
        ..., 
        description="Number of documents that were processed",
        examples=[2]
    )
    document_sources: List[str] = Field(
        ..., 
        description="List of document source names",
        examples=[["document.pdf", "report.txt"]]
    )
    output_format: str = Field(
        ..., 
        description="The format setting used for the text conversion",
        examples=["plain"]
    )
    language: str = Field(
        ..., 
        description="The language of the converted text",
        examples=["english"]
    )
    include_metadata: bool = Field(
        ..., 
        description="Whether metadata was included in the output",
        examples=[True]
    )
    billing_info: Dict[str, Any] = Field(
        default_factory=dict,
        description="Token usage and billing information",
        examples=[{"input_tokens": 1500, "output_tokens": 300, "total_tokens": 1800}]
    )
    
    model_config = ConfigDict(arbitrary_types_allowed=True)


class DocumentToTextResponse(SuccessResponse[DocumentToTextData]):
    """
    Response model for document to text conversion.
    """
    pass 