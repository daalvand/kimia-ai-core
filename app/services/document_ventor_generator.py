import hashlib
from pathlib import Path
from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain.vectorstores import Chroma
from langchain_community.vectorstores import FAISS
from app.services.document_loader import load_documents
from config import Config

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100
EMBEDDING_MODEL = OpenAIEmbeddings(model="text-embedding-3-small")
TEXT_SPLITTER = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)


class DocumentVectorGenerator:
    def __init__(self, config: Config):
        base = config.CHROMA_PERSIST_DIR
        self.base_persist_dir = Path(base) / "model_documents"
        self.base_persist_dir.mkdir(parents=True, exist_ok=True)
        self.persist_directory = str(base)
        self.collection_name = config.CHROMA_COLLECTION_NAME
        self.current_session_db = None

    def insert_or_fetch_documents(self, doc_list: List[str]) -> Chroma:
        path_hashes: dict[str, str] = {}
        new_paths: List[str] = []
        all_documents_for_session: List[Document] = []

        for path_str in doc_list:
            md5_hash = hashlib.md5(path_str.encode()).hexdigest()
            path_hashes[path_str] = md5_hash
            file_path = self.base_persist_dir / f"{md5_hash}.txt"
            if not file_path.exists():
                new_paths.append(path_str)

        # Always maintain the persistent DB for caching
        persistent_db = Chroma(
            persist_directory=self.persist_directory,
            embedding_function=EMBEDDING_MODEL,
            collection_name=self.collection_name
        )

        # Process new documents if any
        if new_paths:
            new_docs = load_documents(input_docs=new_paths)
            splits: List[Document] = []

            for doc, original_path in zip(new_docs, new_paths):
                md5_hash = path_hashes[original_path]
                file_path = self.base_persist_dir / f"{md5_hash}.txt"
                file_path.write_text(doc.page_content.strip(), encoding="utf-8")
                splits.extend(TEXT_SPLITTER.split_documents([doc]))

            persistent_db.add_documents(splits)
            persistent_db.persist()

        # Load all documents for current session (both new and existing)
        for path_str in doc_list:
            md5_hash = path_hashes[path_str]
            file_path = self.base_persist_dir / f"{md5_hash}.txt"
            if file_path.exists():
                content = file_path.read_text(encoding="utf-8")
                doc = Document(page_content=content, metadata={"source": path_str})
                all_documents_for_session.extend(TEXT_SPLITTER.split_documents([doc]))

        # Create in-memory vector store for current session
        if all_documents_for_session:
            self.current_session_db = FAISS.from_documents(
                all_documents_for_session,
                EMBEDDING_MODEL
            )
        else:
            self.current_session_db = None

        return persistent_db  # Return persistent DB for backward compatibility

    def get_session_retriever(self, k: int = 4):
        """Get a retriever that only searches current session documents"""
        if not self.current_session_db:
            raise ValueError("No current session documents loaded")

        return self.current_session_db.as_retriever(search_kwargs={"k": k})

    def get_persistent_retriever(self, k: int = 4):
        """Get a retriever that searches all persistent documents"""
        db = Chroma(
            persist_directory=self.persist_directory,
            embedding_function=EMBEDDING_MODEL,
            collection_name=self.collection_name
        )
        return db.as_retriever(search_kwargs={"k": k})
