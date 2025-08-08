import threading
from dataclasses import dataclass
from typing import Literal

from langchain.callbacks import FileCallbackHandler
from langchain_core.language_models import BaseChatModel
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from app.models.common import AiModel
from config import Config


@dataclass(frozen=True)
class AiModelMeta:
    real_name: str
    provider: Literal["openai", "openrouter"]


MODEL_REGISTRY: dict[AiModel, AiModelMeta] = {
    # OpenAI
    AiModel.GPT4: AiModelMeta("openai/gpt-4", "openrouter"),
    AiModel.GPT4_TURBO: AiModelMeta("openai/gpt-4-turbo", "openrouter"),
    AiModel.GPT3_5: AiModelMeta("openai/gpt-3.5", "openrouter"),
    AiModel.GPT3_5_TURBO: AiModelMeta("openai/gpt-3.5-turbo", "openrouter"),
    AiModel.GPT4O: AiModelMeta("openai/gpt-4o", "openrouter"),
    AiModel.GPT4O_2024_08_06: AiModelMeta("openai/gpt-4o-2024-08-06", "openrouter"),
    AiModel.GPT4O_MINI: AiModelMeta("openai/gpt-4o-mini", "openrouter"),
    AiModel.GPT4O_MINI_2024_07_18: AiModelMeta("openai/gpt-4o-mini-2024-07-18", "openrouter"),

    # OpenRouter paid
    AiModel.DS_V3_BASE: AiModelMeta("deepseek/deepseek-v3-base", "openrouter"),
    AiModel.DS_V3_CHAT: AiModelMeta("deepseek/deepseek-chat-v3-0324", "openrouter"),
    AiModel.DS_R1: AiModelMeta("deepseek/deepseek-r1", "openrouter"),
    AiModel.DS_R1_0528: AiModelMeta("deepseek/deepseek-r1-0528", "openrouter"),
    AiModel.LLAMA3_8B: AiModelMeta("meta-llama/llama-3-8b-instruct", "openrouter"),
    AiModel.LLAMA3_70B: AiModelMeta("meta-llama/llama-3-70b-instruct", "openrouter"),
    AiModel.LLAMA4_MAVERICK: AiModelMeta("meta-llama/llama-4-maverick", "openrouter"),
    AiModel.LLAMA4_SCOUT: AiModelMeta("meta-llama/llama-4-scout", "openrouter"),
    AiModel.PHI_3_5: AiModelMeta("microsoft/phi-3.5-mini-128k-instruct", "openrouter"),
    AiModel.QWEN_2_5: AiModelMeta("qwen/qwen-2.5-72b-instruct", "openrouter"),
    AiModel.QWEN_CODER_32B: AiModelMeta("qwen/qwen-2.5-coder-32b-instruct", "openrouter"),
    AiModel.MISTRAL_7B: AiModelMeta("mistralai/mistral-7b-instruct", "openrouter"),
    AiModel.MISTRAL_LARGE: AiModelMeta("mistralai/mistral-large", "openrouter"),
    AiModel.PERPLEXITY: AiModelMeta("perplexity/r1-1776", "openrouter"),

    # OpenRouter free
    AiModel.DS_V3_CHAT_FREE: AiModelMeta("deepseek/deepseek-chat-v3-0324:free", "openrouter"),
    AiModel.DS_R1_FREE: AiModelMeta("deepseek/deepseek-r1:free", "openrouter"),
    AiModel.DS_R1_LLAMA_FREE: AiModelMeta('deepseek/deepseek-r1-distill-llama-70b:free', 'openrouter'),
    AiModel.DS_R1_0528_FREE: AiModelMeta("deepseek/deepseek-r1-0528:free", "openrouter"),
    AiModel.LLAMA3_FREE: AiModelMeta("meta-llama/llama-3.1-405b-instruct:free", "openrouter"),
    AiModel.QWEN_2_5_FREE: AiModelMeta("qwen/qwen-2.5-72b-instruct:free", "openrouter"),
    AiModel.QWEN_CODER_32B_FREE: AiModelMeta("qwen/qwen-2.5-coder-32b-instruct:free", "openrouter"),
    AiModel.MISTRAL_NEMO_FREE: AiModelMeta("mistralai/mistral-nemo:free", "openrouter"),
    AiModel.MISTRAL_SMALL_24B_FREE: AiModelMeta("mistralai/mistral-small-24b-instruct:free", "openrouter"),
}


class LLMClient:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls, config: Config) -> "LLMClient":
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    instance = super().__new__(cls)
                    instance._config = config
                    instance._validate_config()
                    instance._callback_handler = FileCallbackHandler(
                        filename=config.AI_USAGE_LOG_DB
                    )
                    cls._instance = instance
        return cls._instance

    def _validate_config(self) -> None:
        if not getattr(self._config, "OPENAI_API_KEY", None):
            raise ValueError("Missing or invalid OPENAI_API_KEY in configuration.")
        if not getattr(self._config, "OPENROUTER_API_KEY", None):
            raise ValueError("Missing or invalid OPENROUTER_API_KEY in configuration.")

    def get_llm(self, model: AiModel = None, temperature: float = None) -> BaseChatModel:
        if model is not None and model not in MODEL_REGISTRY:
            raise ValueError(f"Unknown model: {model!r}")

        provider = self._determine_provider(model)
        selected_model_name = self._determine_model_name(provider, model)
        selected_temperature = self._determine_temperature(provider, temperature)
        params = self._assemble_parameters(provider, selected_model_name, selected_temperature)
        return ChatOpenAI(**params)

    def _determine_provider(self, model: AiModel | None) -> str:
        if model:
            return MODEL_REGISTRY[model].provider
        return self._config.LLM_PROVIDER

    def _determine_model_name(self, provider: str, model: AiModel | None) -> str:
        if model:
            return MODEL_REGISTRY[model].real_name
        return self._config.OPENAI_MODEL_NAME if provider == "openai" else self._config.OPENROUTER_MODEL_NAME

    def _determine_temperature(self, provider: str, temperature: float | None) -> float:
        if temperature is not None:
            return temperature
        return self._config.OPENAI_TEMPERATURE if provider == "openai" else self._config.OPENROUTER_TEMPERATURE

    def _assemble_parameters(self, provider: str, model: str, temperature: float) -> dict:
        params = {
            "model": model,
            "temperature": temperature,
            "callbacks": [self._callback_handler],
        }
        if provider == "openai":
            params["api_key"] = self._config.OPENAI_API_KEY
        else:
            params["api_key"] = self._config.OPENROUTER_API_KEY
            params["base_url"] = self._config.OPENROUTER_ENDPOINT
        return params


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
