from langchain_core.language_models import BaseChatModel
from langchain_openai import ChatOpenAI
from langchain.callbacks import FileCallbackHandler
from app.services.embedding_factory import EmbeddingFactory
from config import Config

class LLMClient:
    _instance = None

    def __new__(cls, config: Config):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize(config)
        return cls._instance

    def _initialize(self, config: Config):
        self.openai_api_key = config.OPENAI_API_KEY
        self.openai_model_name = config.OPENAI_MODEL_NAME
        self.openai_temperature = config.OPENAI_TEMPERATURE
        self.openrouter_api_key = config.OPENROUTER_API_KEY
        self.openrouter_endpoint = config.OPENROUTER_ENDPOINT
        self.openrouter_model_name = config.OPENROUTER_MODEL_NAME
        self.openrouter_temperature = config.OPENROUTER_TEMPERATURE
        self.llm_provider = config.LLM_PROVIDER
        self.callback_handler = FileCallbackHandler(filename=config.AI_USAGE_LOG_DB)

    def get_llm(self, model_name: str = None, temperature: float = None) -> BaseChatModel:
        params = {
            "model": model_name or (self.openrouter_model_name if self.llm_provider == "openrouter" else self.openai_model_name),
            "temperature": temperature or (self.openrouter_temperature if self.llm_provider == "openrouter" else self.openai_temperature),
            "callbacks": [self.callback_handler],
            "api_key": self.openai_api_key,
        }
        if self.llm_provider == "openrouter":
            params.update({
                "api_key": self.openrouter_api_key,
                "base_url": self.openrouter_endpoint,
            })

        return ChatOpenAI(**params)

class LLMService:
    def __init__(self, config: Config):
        client = LLMClient(config)
        self.llm = client.get_llm()
        self.emb = EmbeddingFactory.get(config.EMBEDDING_MODEL)

    def embed(self, texts):
        return self.emb.embed_documents(texts)

    def chat_complete(self, messages):
        return self.llm(messages)
