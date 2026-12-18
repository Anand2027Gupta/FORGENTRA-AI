
from forgentra.core.config import Settings
from forgentra.llm.factory import LLMProviderFactory
from forgentra.llm.client import OpenAIProvider


def test_factory_creates_openai_provider():

    settings = Settings(
        _env_file=None,
        OPENAI_API_KEY="test-key",
        LLM_PROVIDER="openai"
    )

    provider = LLMProviderFactory.create(settings)

    assert isinstance(provider, OpenAIProvider)


def test_factory_rejects_unimplemented_provider():

    settings = Settings(
        _env_file=None,
        OPENAI_API_KEY="test-key",
        LLM_PROVIDER="gemini"
    )

    try:
        LLMProviderFactory.create(settings)
        assert False, "Expected ValueError"

    except ValueError as error:
        assert "Unsupported LLM provider: gemini" in str(error)
