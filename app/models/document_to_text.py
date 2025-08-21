from pydantic import BaseModel, ConfigDict, Field

from app.models.common import AiModel, SuccessResponse, Tokens, PostConfig


class DocumentToTextRequest(BaseModel):
    """
    Request model for converting documents to text.
    """

    document: str = Field(
        ...,
        description="Document URL or local file path to convert",
        examples=["https://file-examples.com/storage/fef6248bef689f7bb9c274f/2017/10/file-sample_150kB.pdf"],
    )
    post_config: PostConfig = Field(None, description="Configuration for the post")
    ai_model: AiModel = Field(None, description="AI Model", examples=[AiModel.OPENAI_GPT_4O_MINI])
    model_config = ConfigDict(arbitrary_types_allowed=True)


class DocumentToTextMeta(BaseModel):
    """
    Metadata about a document-to-text conversion operation.
    """

    document: str = Field(..., description="Source identifier for the document", examples=["doc.pdf"])
    billing_info: Tokens = Field(..., description="Token usage and billing details")


class DocumentToTextData(BaseModel):
    """
    The actual converted text results.
    """

    text: str = Field(..., description="Converted text from the input document")


class DocumentToTextResponse(SuccessResponse[DocumentToTextData]):
    meta: DocumentToTextMeta
    data: DocumentToTextData
