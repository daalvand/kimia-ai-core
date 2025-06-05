from pathlib import Path
from typing import List
from langchain_core.documents import Document
from langchain_community.document_transformers import html2text
from app.services.reader import FileReader


class DocumentLoader:

    @staticmethod
    def load_documents(input_docs: List[str]) -> list[Document]:
        docs: list[Document] = []

        for path_str in input_docs:
            path = Path(path_str)
            if not path.is_file():
                continue

            read_file = FileReader.read_file(str(path))
            metadata = {"source": path.name, "file_type": read_file[1].upper()}
            doc = Document(page_content=read_file[0], metadata=metadata)
            if metadata["file_type"].lower() == "html":
                doc = html2text.Document(doc.page_content)
            docs.append(doc)

        return docs
