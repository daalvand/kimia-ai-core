import asyncio
from pathlib import Path
from typing import List
from urllib.parse import urlparse

from langchain_core.documents import Document
from langchain_community.document_transformers import html2text

from app.services.downloader import Downloader
from app.services.reader import FileReader


class DocumentLoader:
    @staticmethod
    def load(input_docs: List[str]) -> List[Document]:

        urls = [d for d in input_docs if urlparse(d).scheme in ("http", "https")]
        locals_ = [Path(d) for d in input_docs if urlparse(d).scheme not in ("http", "https")]
        downloaded = asyncio.run(Downloader.fetch_many(urls))

        paths = locals_ + downloaded
        docs: List[Document] = []
        for path in paths:
            if not path.is_file():
                continue
            content, ftype = FileReader.read_file(str(path))
            meta = {"source": path.name, "file_type": ftype.upper()}
            if ftype.lower() == "html":
                docs.append(html2text.Document(content))
            else:
                docs.append(Document(page_content=content, metadata=meta))
        return docs
