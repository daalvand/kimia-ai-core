import asyncio
from pathlib import Path
from typing import List, Tuple, Any
from urllib.parse import urlparse

from langchain_core.documents import Document
from langchain_community.document_transformers import html2text

from app.services.downloader import Downloader
from app.services.reader import FileReader


class DocumentLoader:
    """
    A utility class for loading documents from URLs and local file paths.
    """

    @staticmethod
    def load(input_docs: List[str]) -> List[Document]:
        """
        Loads documents from a list of URLs and local file paths.

        Args:
            input_docs (List[str]): A list of URLs and local file paths.

        Returns:
            List[Document]: A list of loaded documents.

        Raises:
            Exception: If there is an error during download or file reading.
        """
        urls = [d for d in input_docs if urlparse(d).scheme in ("http", "https")]
        locals_ = [Path(d) for d in input_docs if urlparse(d).scheme not in ("http", "https")]
        try:
            downloaded = asyncio.run(Downloader.fetch_many(urls))
        except Exception as e:
            raise Exception(f"Error downloading documents: {e}")

        paths = locals_ + downloaded
        docs: List[Document] = []
        for path in paths:
            if not path.is_file():
                continue
            try:
                content, ftype = FileReader.read_file(str(path))
                meta = {"source": path.name, "file_type": ftype.upper()}
                if ftype.lower() == "html":
                    docs.append(html2text.Document(content))
                else:
                    docs.append(Document(page_content=content, metadata=meta))
            except Exception as e:
                raise Exception(f"Error reading file {path}: {e}")
        return docs
