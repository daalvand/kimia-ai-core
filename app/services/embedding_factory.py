from langchain_openai import OpenAIEmbeddings
from langchain_community.embeddings import HuggingFaceEmbeddings

def get_embedding_model(config):
    provider = config.EMBEDDING_PROVIDER.lower()
    model = config.EMBEDDING_MODEL

    if provider == "openai":
        return OpenAIEmbeddings(
            model=model,
            openai_api_key=config.OPENAI_API_KEY
        )
    elif provider == "openrouter":
        return OpenAIEmbeddings(
            model=model,
            openai_api_key=config.OPENROUTER_API_KEY,
            openai_api_base="https://openrouter.ai/api/v1"
        )
    elif provider == "huggingface":
        return HuggingFaceEmbeddings(model_name=model)
    else:
        raise ValueError(f"Unknown embedding provider: {provider}") 