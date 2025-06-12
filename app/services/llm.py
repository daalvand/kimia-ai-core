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
        self.openai_api_key = config.OPENAI_API_KEY
        self.openai_model_name = config.OPENAI_MODEL_NAME
        self.openai_temperature = config.OPENAI_TEMPERATURE
        self.openrouter_api_key = config.OPENROUTER_API_KEY
        self.openrouter_endpoint = config.OPENROUTER_ENDPOINT
        self.openrouter_model_name = config.OPENROUTER_MODEL_NAME
        self.openrouter_temperature = config.OPENROUTER_TEMPERATURE

    def get_llm(self, model_name: str = None, temperature: float = None, is_open_router: bool = False) -> ChatOpenAI:
        if is_open_router:
            return ChatOpenAI(
                api_key=self.openrouter_api_key,
                base_url=self.openrouter_endpoint,
                model=model_name or self.openrouter_model_name,
                temperature=temperature or self.openrouter_temperature,
            )
        return ChatOpenAI(
            model=model_name or self.openai_model_name,
            temperature=temperature or self.openai_temperature,
            api_key=self.openai_api_key,
        )


class LLMService:
    def __init__(self, config: Config):
        client = LLMClient(config)
        self.llm = client.get_llm()
        self.emb = OpenAIEmbeddings()

    def embed(self, texts):
        return self.emb.embed_documents(texts)

    def chat_complete(self, messages):
        return self.llm(messages)
