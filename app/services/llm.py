from langchain.callbacks import FileCallbackHandler
from langchain_core.language_models import BaseChatModel
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from app.models.common import AiModel
from config import Config

_REAL_MODEL_NAME: dict[AiModel, str] = {
    # OpenAI
    AiModel.GPT4:           "gpt-4",
    AiModel.GPT4_TURBO:     "gpt-4-turbo",
    AiModel.GPT3_5:         "gpt-3.5",
    AiModel.GPT3_5_TURBO:   "gpt-3.5-turbo",

    # OpenRouter free‑tier
    AiModel.DEEPSEEK_R1:    "deepseek/deepseek-r1:free",
    AiModel.DEEPSEEK_V3:    "deepseek/deepseek-v3-0324:free",
    AiModel.LLAMA_3_3_70B:  "meta-llama/llama-3.3-70b-instruct:free",
    AiModel.MISTRAL_7B:     "mistralai/mistral-7b-instruct:free",
    AiModel.QWEN_2_7B:      "qwen/qwen-2-7b-instruct:free",
}


class LLMClient:
    _instance = None
    _openai_supported_models = {
        AiModel.GPT4.value,
        AiModel.GPT4_TURBO.value,
        AiModel.GPT3_5.value,
        AiModel.GPT3_5_TURBO.value,
    }

    def __new__(cls, config: Config):
        if not cls._instance:
            cls._instance = super().__new__(cls)
            cls._instance._config = config
            cls._instance._callback_handler = FileCallbackHandler(filename=config.AI_USAGE_LOG_DB)
        return cls._instance

    def get_llm(self, model: AiModel = None, temperature: float = None) -> BaseChatModel:
        selected_model_name = self._determine_model_name(model)
        selected_temperature = self._determine_temperature(temperature)
        params = self._assemble_parameters(selected_model_name, selected_temperature)
        return ChatOpenAI(**params)

    def _determine_model_name(self, model: AiModel | None) -> str:
        provider = self._config.LLM_PROVIDER
        if model is not None:
            return _REAL_MODEL_NAME[model]
        return self._config.OPENAI_MODEL_NAME if provider == "openai" else self._config.OPENROUTER_MODEL_NAME

    def _determine_temperature(self, temperature: float | None) -> float:
        provider = self._config.LLM_PROVIDER
        if temperature is not None:
            return temperature
        return self._config.OPENAI_TEMPERATURE if provider == "openai" else self._config.OPENROUTER_TEMPERATURE

    def _assemble_parameters(self, model_name: str, temperature: float) -> dict:
        use_openai = self._should_use_openai(model_name)
        api_key = self._config.OPENAI_API_KEY if use_openai else self._config.OPENROUTER_API_KEY
        params = {
            "model": model_name,
            "temperature": temperature,
            "callbacks": [self._callback_handler],
            "api_key": api_key,
        }
        if not use_openai:
            params["base_url"] = self._config.OPENROUTER_ENDPOINT
        return params
    def _should_use_openai(self, model_name: str) -> bool:
        return self._config.LLM_PROVIDER == "openai" and model_name in self._openai_supported_models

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

