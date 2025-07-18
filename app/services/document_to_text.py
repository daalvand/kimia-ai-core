from typing import Any, Dict, List

from langchain_core.messages import HumanMessage, SystemMessage

from app.services.document_loader import DocumentLoader
from config import Config


class DocumentToText:
    """
    A service for converting documents to text using LLM.
    """

    def __init__(self, config: Config):
        self.llm_service = LLMService(config)
        self.config = config

    def convert_documents_to_text(
            self,
                                  input_docs: List[str],
                                  output_format: str = "plain",
                                language: str = "english",
                                  include_metadata: bool = True
                                  ) -> Dict[str, Any]:
        """
        Converts documents from URLs or local file paths to text.

        Args:
            input_docs (List[str]): List of document URLs or local file paths
            output_format (str): Format of output - "plain", "structured", or "detailed"
            language (str): Language for the text conversion
            include_metadata (bool): Whether to include document metadata

        Returns:
            Dict[str, Any]: Text conversion results with metadata
        """
        try:
            # Load documents
            documents = DocumentLoader.load(input_docs)
            
            if not documents:
                raise Exception("No valid documents found to convert")

            # Combine all document content
            combined_content = "\n\n".join([doc.page_content for doc in documents])
            
            # Create conversion prompt
            conversion_prompt = self._create_conversion_prompt(
                combined_content, output_format, language, include_metadata
            )
            
            # Generate text using LLM
            messages = [
                SystemMessage(content="You are an expert document processor. Convert documents to clear, well-structured text."),
                HumanMessage(content=conversion_prompt)
            ]
            
            response = self.llm_service.chat_complete(messages)
            converted_text = response.content
            
            # Extract billing information if available
            billing_info = self._extract_billing_info(response)
            
            return {
                "text": converted_text,
                "document_count": len(documents),
                "document_sources": [doc.metadata.get("source", "unknown") for doc in documents],
                "output_format": output_format,
                "language": language,
                "include_metadata": include_metadata,
                "billing_info": billing_info
            }
            
        except Exception as e:
            raise Exception(f"Error converting documents to text: {str(e)}")

    def _create_conversion_prompt(self, content: str, output_format: str, language: str, include_metadata: bool) -> str:
        """Creates a prompt for document to text conversion."""
        
        format_instructions = {
            "plain": "Convert the document to plain text, maintaining the original structure and content.",
            "structured": "Convert the document to well-structured text with clear headings, paragraphs, and formatting.",
            "detailed": "Convert the document to detailed text with enhanced formatting, clear sections, and improved readability."
        }
        
        metadata_instruction = ""
        if include_metadata:
            metadata_instruction = "\n\nInclude relevant metadata such as document structure, key sections, and important formatting elements."
        
        prompt = f"""
Please convert the following document to text in {language}. {format_instructions.get(output_format, format_instructions["plain"])}.

{metadata_instruction}

Document content:
{content}

Please provide a well-structured text conversion that maintains the document's meaning and structure while ensuring clarity and readability.
"""
        return prompt

    def _extract_billing_info(self, response) -> Dict[str, Any]:
        """Extract billing information from LLM response if available."""
        try:
            # Check if response has usage information
            if hasattr(response, 'usage') and response.usage:
                return {
                    "input_tokens": response.usage.prompt_tokens,
                    "output_tokens": response.usage.completion_tokens,
                    "total_tokens": response.usage.total_tokens
                }
        except:
            pass
        
        return {} 