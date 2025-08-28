import logging
from typing import Dict, Any

from app.services.document_loader import DocumentLoader

logger = logging.getLogger(__name__)


class HtmlContentExtractor:
    """
    Service for extracting content from HTML files or URLs.
    """

    @staticmethod
    def extract_content(source: str) -> Dict[str, Any]:
        """
        Extract content from HTML files or URLs using DocumentLoader.
        
        Args:
            source (str): HTML file path or URL to extract content from
            
        Returns:
            Dict[str, Any]: Dictionary containing content and metadata
            
        Raises:
            Exception: If there is an error during content extraction
        """
        if not source or not source.strip():
            raise ValueError("Source cannot be empty")
            
        try:
            documents = DocumentLoader.load([source])
            
            if not documents:
                raise ValueError("No content could be extracted from the source")
            
            document = documents[0]
            content = document.page_content
            
            if not content or not content.strip():
                raise ValueError("Extracted content is empty")
                
            file_type = document.metadata.get("file_type", "UNKNOWN")
            
            return {
                "content": content,
                "file_type": file_type
            }
            
        except Exception as e:
            logger.error(f"Error during HTML content extraction: {str(e)}", exc_info=True)
            if isinstance(e, ValueError):
                raise e
            raise Exception(f"Error extracting HTML content from '{source}': {str(e)}")
