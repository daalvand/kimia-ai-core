import json
import hashlib
from pathlib import Path
from typing import List, Dict, Optional, Any

from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever

from app.services.document_loader import DocumentLoader
from config import Config
from app.services.embedding_factory import EmbeddingFactory


class DocumentVectorGenerator:
    def __init__(self, config: Config) -> None:
        self.persist_dir = Path(config.CHROMA_PERSIST_DIR) / "model_documents"
        self.persist_dir.mkdir(parents=True, exist_ok=True)
        self.collection_name = config.CHROMA_COLLECTION_NAME
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.CHUNK_SIZE,
            chunk_overlap=config.CHUNK_OVERLAP,
        )
        self.embedding_model = EmbeddingFactory.get(config.EMBEDDING_MODEL)

        # add tokens price and cost to output
        self.db = Chroma(
            persist_directory=str(self.persist_dir),
            embedding_function=self.embedding_model,
            collection_name=self.collection_name,
        )
        self.last_doc_list: List[str] = []

    def insert_or_fetch_documents(self, doc_list: List[str], meta: Optional[Dict[str, Any]] = None) -> None:
        meta = meta or {}
        self.last_doc_list = doc_list
        hashes = self._compute_hashes(doc_list)
        new_paths = self._identify_new_paths(hashes)

        if new_paths:
            self._add_new_documents(new_paths, meta, hashes)

        # if meta:
        #     self._merge_and_update_meta(doc_list, meta)

    def get_retriever(self, k: int = 4) -> BaseRetriever:
        filters = {"source": self.last_doc_list} if self.last_doc_list else None
        return self.db.as_retriever(search_kwargs={"k": k}, filter=filters)

    def _compute_hashes(self, paths: List[str]) -> Dict[str, str]:
        model_name = self.embedding_model.model_name
        return {p: hashlib.md5(f"{model_name}:{p}".encode()).hexdigest() for p in paths}

    def _identify_new_paths(self, hashes: Dict[str, str]) -> List[str]:
        return [path for path, doc_id in hashes.items() if not (self.persist_dir / f"{doc_id}.txt").exists()]

    def _add_new_documents(self, new_paths: List[str], meta: Dict[str, Any], hashes: Dict[str, str]) -> None:
        loaded_docs = DocumentLoader.load(input_docs=new_paths)
        chunks: List[Document] = []
        created_files: List[Path] = []
        try:
            for doc, path in zip(loaded_docs, new_paths):
                doc_id = hashes[path]
                out = self.persist_dir / f"{doc_id}.txt"
                out.write_text(doc.page_content.strip(), encoding="utf-8")
                created_files.append(out)
                for chunk in self.text_splitter.split_documents([doc]):
                    chunk.metadata = {"source": path, **meta}
                    chunks.append(chunk)
            if chunks:
                self.db.add_documents(chunks)
        except:
            for f in created_files:
                if f.exists():
                    f.unlink()
            raise

    # def _merge_and_update_meta(self, doc_list: List[str], meta: Dict[str, Any]) -> None:
    #     for path in doc_list:
    #         result = self.db._collection.get(where={"source": path}, include=["metadatas"])
    #         chunk_ids = result["ids"]
    #         metadatas = result["metadatas"]
    #         updated = [self._merge_doc_meta(existing, meta) for existing in metadatas]
    #         self.db._collection.update(ids=chunk_ids, metadatas=updated)

    # def _merge_doc_meta(self, existing: Dict[str, Any], meta: Dict[str, Any]) -> Dict[str, Any]:
    #     merged = existing.copy()
    #     for key, val in meta.items():
    #         merged[key] = json.dumps(self._accumulate(merged.get(key), val), ensure_ascii=False)
    #     return merged

    def _accumulate(self, old_json: Optional[str], val: Any) -> List[Any]:
        if old_json is None:
            return [val]
        try:
            old_val = json.loads(old_json)
        except Exception:
            old_val = old_json
        old_list = old_val if isinstance(old_val, list) else [old_val]
        new_list = val if isinstance(val, list) else [val]
        return old_list + [v for v in new_list if v not in old_list]
