from pydantic import BaseModel, ConfigDict, Field

from app.models.common import SuccessResponse


class HtmlContentRequest(BaseModel):
    """
    Request model for extracting content from HTML files or URLs.
    """

    source: str = Field(
        ...,
        description="HTML file path or URL to extract content from",
        examples=["https://example.com", "/path/to/file.html"],
    )
    model_config = ConfigDict(arbitrary_types_allowed=True)


class HtmlContentMeta(BaseModel):
    """
    Metadata about an HTML content extraction operation.
    """

    source: str = Field(..., description="Source identifier for the HTML content")
    file_type: str = Field(..., description="Type of the processed file")


class HtmlContentData(BaseModel):
    """
    The extracted HTML content results.
    """

    content: str = Field(..., description="Extracted content from the HTML source")


class HtmlContentResponse(SuccessResponse[HtmlContentData]):
    meta: HtmlContentMeta
    data: HtmlContentData
