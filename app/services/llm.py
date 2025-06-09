from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from config import Config


class LLMClient:
    _instance = None

    def __new__(cls, config: Config):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize(config)
        return cls._instance

    def _initialize(self, config: Config):
        self.open_router = False
        self.openai_api_key = config.OPENAI_API_KEY
        self.openrouter_api_key = config.OPENROUTER_API_KEY
        self.openrouter_endpoint = config.OPENROUTER_ENDPOINT
        self.model_name = config.MODEL_NAME or "gpt-4"

    def get_llm(self, model_name: str = None, temperature: float = 0) -> ChatOpenAI:
        if self.open_router:
            return ChatOpenAI(
                api_key=self.openrouter_api_key,
                base_url=self.openrouter_endpoint,
                model=model_name or self.model_name,
                temperature=temperature,
            )
        return ChatOpenAI(model=model_name or self.model_name, temperature=temperature)


class LLMService:
    def __init__(self, config: Config):
        client = LLMClient(config)
        self.llm = client.get_llm()
        self.emb = OpenAIEmbeddings()

    def embed(self, texts):
        return self.emb.embed_documents(texts)

    def chat_complete(self, messages):
        return self.llm(messages)
