import hashlib
from pathlib import Path
from typing import List

from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
# from langchain.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from app.services.document_loader import DocumentLoader
from config import Config


class DocumentVectorGenerator:
    def __init__(self, config: Config):
        base = config.CHROMA_PERSIST_DIR
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.CHUNK_SIZE,
            chunk_overlap=config.CHUNK_OVERLAP
        )
        self._set_embedding_model(config)
        self.base_persist_dir = Path(base) / "model_documents"
        self.base_persist_dir.mkdir(parents=True, exist_ok=True)
        self.persist_directory = str(base)
        self.collection_name = config.CHROMA_COLLECTION_NAME
        self.current_session_db = None

    def _set_embedding_model(self, config: Config):
        self.embedding_model = OpenAIEmbeddings(model=config.EMBEDDING_MODEL)
        # self.embedding_model = HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL)

    def insert_or_fetch_documents(self, doc_list: List[str]) -> Chroma:
        # Step 1: Compute hashes and identify new paths
        path_hashes = self._compute_path_hashes(doc_list)
        new_paths = self._find_unseen_paths(path_hashes)

        # Step 2: Initialize or connect to persistent Chroma DB
        persistent_db = self._get_persistent_db()

        # Step 3: Add new documents to persistent storage if any
        if new_paths:
            self._add_new_documents_to_persistent(new_paths, path_hashes, persistent_db)

        # Step 4: Load all documents (existing + newly added) into a session database
        all_session_docs = self._prepare_session_documents(doc_list, path_hashes)
        if all_session_docs:
            self._build_session_db(all_session_docs)

        return persistent_db

    def _compute_path_hashes(self, paths: List[str]) -> dict[str, str]:
        """Generate MD5 hash for each document path."""
        result = {}
        for path_str in paths:
            md5_hash = hashlib.md5(path_str.encode()).hexdigest()
            result[path_str] = md5_hash
        return result

    def _find_unseen_paths(self, path_hashes: dict[str, str]) -> List[str]:
        """Check which document paths have not been persisted yet."""
        unseen = []
        for path_str, md5_hash in path_hashes.items():
            fp = self.base_persist_dir / f"{md5_hash}.txt"
            if not fp.exists():
                unseen.append(path_str)
        return unseen

    def _get_persistent_db(self) -> Chroma:
        """Initialize or retrieve the persistent Chroma database."""
        return Chroma(
            persist_directory=self.persist_directory,
            embedding_function=self.embedding_model,
            collection_name=self.collection_name,
        )

    def _add_new_documents_to_persistent(
            self,
            new_paths: List[str],
            path_hashes: dict[str, str],
            persistent_db: Chroma
    ) -> None:
        """Load, split, and add new documents to persistent storage."""
        loaded_docs = DocumentLoader.load_documents(input_docs=new_paths)
        split_docs: List[Document] = []

        for doc, original_path in zip(loaded_docs, new_paths):
            md5_hash = path_hashes[original_path]
            fp = self.base_persist_dir / f"{md5_hash}.txt"
            fp.write_text(doc.page_content.strip(), encoding="utf-8")
            split_docs.extend(self.text_splitter.split_documents([doc]))

        if split_docs:
            persistent_db.add_documents(split_docs)

    def _prepare_session_documents(self, doc_list: List[str], path_hashes: dict[str, str]) -> List[Document]:
        """Load all persisted documents for this session and split them."""
        session_docs: List[Document] = []

        for path_str in doc_list:
            md5_hash = path_hashes[path_str]
            fp = self.base_persist_dir / f"{md5_hash}.txt"
            if fp.exists():
                content = fp.read_text(encoding="utf-8")
                doc = Document(page_content=content, metadata={"source": path_str})
                session_docs.extend(self.text_splitter.split_documents([doc]))

        return session_docs

    def _build_session_db(self, documents: List[Document]) -> None:
        """Create a temporary session Chroma database from provided documents."""
        self.current_session_db = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding_model,
            collection_name=f"{self.collection_name}_session_temp"
        )

    def get_session_retriever(self, k: int = 4):
        if not self.current_session_db:
            raise ValueError("No current session documents loaded")
        return self.current_session_db.as_retriever(search_kwargs={"k": k})

    def get_persistent_retriever(self, k: int = 4):
        db = Chroma(
            persist_directory=self.persist_directory,
            embedding_function=self.embedding_model,
            collection_name=self.collection_name,
        )
        return db.as_retriever(search_kwargs={"k": k})
