from forgentra.core.config import Settings, get_settings
from forgentra.llm.base import LLMProvider
from forgentra.llm.client import OpenAIProvider



class LLMProviderFactory:

    @staticmethod
    def create(settings: Settings | None = None) -> LLMProvider:

        if settings is None:
            settings = get_settings()

        if settings.LLM_PROVIDER == "openai":
            return OpenAIProvider(settings=settings)

        raise ValueError(
            f"Unsupported LLM provider: {settings.LLM_PROVIDER}"
        )