from chromadb.config import Settings
from chromadb import Client, HttpClient


class ChromaService:
    def __init__(self, config):
        if config.CHROMA_USE_HTTP:
            self.client = HttpClient(host=config.CHROMA_URL)
        else:
            self.client = Client(
                Settings(
                    is_persistent=True,
                    persist_directory=config.CHROMA_PERSIST_DIR,
                )
            )
        self.coll = self.client.get_or_create_collection(config.CHROMA_COLLECTION_NAME)

    def upsert(self, ids, embeddings, metadatas):
        self.coll.add(ids=ids, embeddings=embeddings, metadatas=metadatas)

    def query(self, embedding, n=5):
        return self.coll.query(query_embeddings=[embedding], n_results=n)
