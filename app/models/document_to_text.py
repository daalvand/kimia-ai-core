from enum import Enum
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field

from app.models.common import AiModel, Language, SuccessResponse, Tokens


class OutputFormat(str, Enum):
    PLAIN = "plain"
    STRUCTURED = "structured"
    DETAILED = "detailed"


class DocumentToTextRequest(BaseModel):
    """
    Request model for converting documents to text.
    """

    documents: List[str] = Field(
        ...,
        description="List of document URLs or local file paths to convert",
        examples=[["https://example.com/doc.pdf", "/path/to/file.txt"]],
    )
    output_format: OutputFormat = Field(
        OutputFormat.PLAIN, description="Desired format of the converted text", examples=[OutputFormat.STRUCTURED]
    )
    language: Language = Field(
        Language.ENGLISH, description="Language for text conversion", examples=[Language.ENGLISH]
    )
    include_metadata: bool = Field(
        True, description="Whether to include document metadata in the output", examples=[False]
    )
    ai_model: Optional[AiModel] = Field(None, description="Optional AI model override for this operation")

    model_config = ConfigDict(arbitrary_types_allowed=True)


class DocumentToTextMeta(BaseModel):
    """
    Metadata about a document-to-text conversion operation.
    """

    document_count: int = Field(..., description="Number of documents processed", examples=[2])
    document_sources: List[str] = Field(
        ..., description="Source identifiers for each document", examples=[["doc.pdf", "file.txt"]]
    )
    output_format: str = Field(..., description="Format applied to output text", examples=["structured"])
    language: str = Field(..., description="Language of the converted text", examples=["english"])
    include_metadata: bool = Field(..., description="Whether metadata was included", examples=[True])
    billing_info: Tokens = Field(..., description="Token usage and billing details")


class DocumentToTextData(BaseModel):
    """
    The actual converted text results.
    """

    texts: List[str] = Field(..., description="List of converted text for each input document")


class DocumentToTextResponse(SuccessResponse[DocumentToTextData]):
    meta: DocumentToTextMeta
    data: DocumentToTextData
