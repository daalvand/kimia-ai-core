import threading
from dataclasses import dataclass
from typing import Any, Literal

from langchain.callbacks import FileCallbackHandler
from langchain_core.language_models import BaseChatModel
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from app.models.common import AiModel
from app.services.logging.ai_logger import ai_logger
from config import Config


@dataclass(frozen=True)
class AiModelMeta:
    real_name: str
    provider: Literal["openai", "openrouter"]


MODEL_REGISTRY: dict[AiModel, AiModelMeta] = {
    AiModel.OPENAI_GPT_5: AiModelMeta("openai/gpt-5", "openrouter"),
    AiModel.OPENAI_GPT_5_MINI: AiModelMeta("openai/gpt-5-mini", "openrouter"),
    AiModel.OPENAI_GPT_4O_MINI: AiModelMeta("openai/gpt-4o-mini", "openrouter"),
    AiModel.OPENAI_GPT_5_NANO: AiModelMeta("openai/gpt-5-nano", "openrouter"),
    AiModel.ANTHROPIC_CLAUDE_SONNET_4: AiModelMeta("anthropic/claude-sonnet-4", "openrouter"),
    AiModel.ANTHROPIC_CLAUDE_3_5_HAIKU: AiModelMeta("anthropic/claude-3.5-haiku", "openrouter"),
    AiModel.GOOGLE_GEMINI_2_5_PRO: AiModelMeta("google/gemini-2.5-pro", "openrouter"),
    AiModel.GOOGLE_GEMINI_2_5_FLASH: AiModelMeta("google/gemini-2.5-flash", "openrouter"),
    AiModel.GOOGLE_GEMINI_2_5_FLASH_LITE: AiModelMeta("google/gemini-2.5-flash-lite", "openrouter"),
    AiModel.XAI_GROK_4: AiModelMeta("x-ai/grok-4", "openrouter"),
    AiModel.PERPLEXITY_SONAR_DEEP_RESEARCH: AiModelMeta("perplexity/sonar-deep-research", "openrouter"),
    AiModel.PERPLEXITY_SONAR: AiModelMeta("perplexity/sonar", "openrouter"),
    AiModel.MOONSHOTAI_KIMI_K2: AiModelMeta("moonshotai/kimi-k2", "openrouter"),
    AiModel.DEEPSEEK_R1: AiModelMeta("deepseek/deepseek-r1", "openrouter"),
    AiModel.DEEPSEEK_R1_DISTILL_LLAMA: AiModelMeta("deepseek/deepseek-r1-distill-llama-70b", "openrouter"),
    AiModel.DEEPSEEK_V3: AiModelMeta("deepseek/deepseek-chat-v3-0324", "openrouter"),
    AiModel.QWEN3: AiModelMeta("qwen/qwen3-235b-a22b-2507", "openrouter"),
    AiModel.QWEN_TURBO: AiModelMeta("qwen/qwen-turbo", "openrouter"),
    AiModel.MISTRAL_MEDIUM_3_1: AiModelMeta("mistralai/mistral-medium-3.1", "openrouter"),
    AiModel.MISTRAL_SMALL_3_2: AiModelMeta("mistralai/mistral-small-3.2-24b-instruct", "openrouter"),
    AiModel.META_LLAMA_4_MAVERICK: AiModelMeta("meta-llama/llama-4-maverick", "openrouter"),
    AiModel.META_LLAMA_4_SCOUT: AiModelMeta("meta-llama/llama-4-scout", "openrouter"),
    AiModel.META_LLAMA_3_3: AiModelMeta("meta-llama/llama-3.3-70b-instruct", "openrouter"),
    AiModel.Z_AI_GLM_4_5: AiModelMeta("z-ai/glm-4.5", "openrouter"),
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
                    instance._callback_handler = FileCallbackHandler(filename=config.AI_USAGE_LOG_DB)
                    # Add simple logger
                    instance._ai_logger = ai_logger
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
        params: dict[str, Any] = {
            "model": model,
            "temperature": temperature,
            "callbacks": [self._callback_handler, self._ai_logger],
        }
        if provider == "openai":
            params["api_key"] = self._config.OPENAI_API_KEY
        else:
            params["api_key"] = self._config.OPENROUTER_API_KEY
            params["base_url"] = self._config.OPENROUTER_ENDPOINT
            params["extra_body"] = {"usage": {"include": True}}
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
