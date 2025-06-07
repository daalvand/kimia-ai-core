import hashlib
from pathlib import Path
from typing import List, Dict, Optional
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings

# from langchain.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever
from app.services.document_loader import DocumentLoader
from config import Config


class DocumentVectorGenerator:
    persist_dir: Path
    persist_directory: str
    collection_name: str
    text_splitter: RecursiveCharacterTextSplitter
    embedding_model: OpenAIEmbeddings
    db: Chroma
    last_doc_list: List[str]

    def __init__(self, config: Config) -> None:
        self.persist_dir = Path(config.CHROMA_PERSIST_DIR) / "model_documents"
        self.persist_dir.mkdir(parents=True, exist_ok=True)

        self.collection_name = config.CHROMA_COLLECTION_NAME
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.CHUNK_SIZE, chunk_overlap=config.CHUNK_OVERLAP
        )

        self.embedding_model = OpenAIEmbeddings(model=config.EMBEDDING_MODEL)
        # self.embedding_model = HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL)

        self.db = Chroma(
            persist_directory=str(self.persist_dir),
            embedding_function=self.embedding_model,
            collection_name=self.collection_name,
        )
        self.last_doc_list = []

    def insert_or_fetch_documents(self, doc_list: List[str]) -> "DocumentVectorGenerator":
        self.last_doc_list = doc_list
        path_hashes: Dict[str, str] = {
            p: hashlib.md5(p.encode()).hexdigest() for p in doc_list
        }

        new_paths = []
        for p, h in path_hashes.items():
            if not (self.persist_dir / f"{h}.txt").exists():
                new_paths.append(p)

        if new_paths:
            loaded: List[Document] = DocumentLoader.load(input_docs=new_paths)

            chunks: List[Document] = []
            for doc, path in zip(loaded, new_paths):
                h: str = path_hashes[path]
                (self.persist_dir / f"{h}.txt").write_text(
                    doc.page_content.strip(), encoding="utf-8"
                )
                for chunk in self.text_splitter.split_documents([doc]):
                    chunk.metadata = {"source": path}
                    chunks.append(chunk)
            if chunks:
                self.db.add_documents(chunks)
        return self

    def get_retriever(self, k: int = 4) -> BaseRetriever:
        filter_arg: Optional[Dict[str, List[str]]] = (
            {"source": self.last_doc_list} if self.last_doc_list else None
        )
        return self.db.as_retriever(search_kwargs={"k": k}, filter=filter_arg)
