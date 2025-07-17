from langchain_openai import OpenAIEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings


class EmbeddingFactory:
    PROVIDERS = {
        "text-embedding-3-small": "openai",
        "text-embedding-3-large": "openai",
        "sentence-transformers/all-MiniLM-L6-v2": "huggingface",
        "intfloat/multilingual-e5-small": "huggingface",
    }

    @classmethod
    def get(cls, model: str):
        provider = cls.PROVIDERS.get(model)
        if provider == "openai":
            return OpenAIEmbeddings(model=model)
        if provider == "huggingface":
            # noinspection Pydantic,PyArgumentList
            return HuggingFaceEmbeddings(model_name=model, model_kwargs={"device": "cpu"})
        raise ValueError(f"Unknown provider for model: {model}")

