
import asyncio
import openai

from types import SimpleNamespace
from unittest.mock import AsyncMock
from openai._exceptions import httpx2

from forgentra.core.config import Settings
# from forgentra.llm.client import OpenAIProvider
from forgentra.llm.client import OpenAIProvider

def test_generate_returns_model_output():
    settings = Settings(
    _env_file=None,
    OPENAI_API_KEY="test-key",
    OPENAI_MODEL="test-default-model"
   )

    llm_client = OpenAIProvider(settings=settings)

    fake_response = SimpleNamespace(
        output_text="Hello from FORGENTRA!"
    )

    create_mock = AsyncMock(return_value=fake_response)

    llm_client.client.responses.create = create_mock

    result = asyncio.run(
        llm_client.generate(
            prompt="Say hello",
            model="test-model"
        )
    )

    assert result == "Hello from FORGENTRA!"

    create_mock.assert_awaited_once_with(
        model="test-model",
        input="Say hello"
    )




def test_generate_uses_default_model():
    settings = Settings(
        _env_file=None,
        OPENAI_API_KEY="test-key",
        OPENAI_MODEL="test-default-model"
    )

    llm_client = OpenAIProvider(settings=settings)

    fake_response = SimpleNamespace(
        output_text="Hello from FORGENTRA!"
    )

    create_mock = AsyncMock(return_value=fake_response)

    llm_client.client.responses.create = create_mock

    result = asyncio.run(
        llm_client.generate(prompt="Say hello")
    )

    assert result == "Hello from FORGENTRA!"

    create_mock.assert_awaited_once_with(
        model="test-default-model",
        input="Say hello"
    )
def test_generate_handles_authentication_error():
    settings = Settings(
        _env_file=None,
        OPENAI_API_KEY="test-key"
    )

    llm_client = OpenAIProvider(settings=settings)

    request = httpx2.Request(
        "POST",
        "https://api.openai.com/v1/responses"
    )

    response = httpx2.Response(
        status_code=401,
        request=request
    )

    auth_error = openai.AuthenticationError(
        message="Invalid API key",
        response=response,
        body=None
    )

    create_mock = AsyncMock(side_effect=auth_error)

    llm_client.client.responses.create = create_mock

    try:
        asyncio.run(
            llm_client.generate(
                prompt="Say hello",
                model="test-model"
            )
        )

        assert False, "Expected RuntimeError was not raised"

    except RuntimeError as error:
        assert str(error) == (
            "OpenAI authentication failed. Check your API key."
        )

    create_mock.assert_awaited_once_with(
        model="test-model",
        input="Say hello"
    )




def test_generate_handles_rate_limit_error():
    settings = Settings(
        _env_file=None,
        OPENAI_API_KEY="test-key"
    )

    llm_client = OpenAIProvider(settings=settings)

    request = httpx2.Request(
        "POST",
        "https://api.openai.com/v1/responses"
    )

    response = httpx2.Response(
        status_code=429,
        request=request
    )

    rate_limit_error = openai.RateLimitError(
        message="Rate limit exceeded",
        response=response,
        body=None
    )

    create_mock = AsyncMock(side_effect=rate_limit_error)

    llm_client.client.responses.create = create_mock

    try:
        asyncio.run(
            llm_client.generate(
                prompt="Say hello",
                model="test-model"
            )
        )

        assert False, "Expected RuntimeError was not raised"

    except RuntimeError as error:
        assert str(error) == (
            "OpenAI rate limit exceeded. Try again later."
        )

    create_mock.assert_awaited_once_with(
        model="test-model",
        input="Say hello"
    )



def test_generate_handles_timeout_error():
    settings = Settings(
        _env_file=None,
        OPENAI_API_KEY="test-key"
    )

    llm_client = OpenAIProvider(settings=settings)

    timeout_error = openai.APITimeoutError(
        request=httpx2.Request(
            "POST",
            "https://api.openai.com/v1/responses"
        )
    )

    create_mock = AsyncMock(side_effect=timeout_error)

    llm_client.client.responses.create = create_mock

    try:
        asyncio.run(
            llm_client.generate(
                prompt="Say hello",
                model="test-model"
            )
        )

        assert False, "Expected RuntimeError was not raised"

    except RuntimeError as error:
        assert str(error) == "OpenAI request timed out."

    create_mock.assert_awaited_once_with(
        model="test-model",
        input="Say hello"
    )




def test_generate_handles_connection_error():
    settings = Settings(
        _env_file=None,
        OPENAI_API_KEY="test-key"
    )

    llm_client = OpenAIProvider(settings=settings)

    connection_error = openai.APIConnectionError(
        request=httpx2.Request(
            "POST",
            "https://api.openai.com/v1/responses"
        )
    )

    create_mock = AsyncMock(side_effect=connection_error)

    llm_client.client.responses.create = create_mock

    try:
        asyncio.run(
            llm_client.generate(
                prompt="Say hello",
                model="test-model"
            )
        )

        assert False, "Expected RuntimeError was not raised"

    except RuntimeError as error:
        assert str(error) == "Could not connect to OpenAI."

    create_mock.assert_awaited_once_with(
        model="test-model",
        input="Say hello"
    )




def test_generate_handles_api_status_error():
    settings = Settings(
        _env_file=None,
        OPENAI_API_KEY="test-key"
    )

    llm_client = OpenAIProvider(settings=settings)

    request = httpx2.Request(
        "POST",
        "https://api.openai.com/v1/responses"
    )

    response = httpx2.Response(
        status_code=500,
        request=request
    )

    api_error = openai.APIStatusError(
        message="Internal server error",
        response=response,
        body=None
    )

    create_mock = AsyncMock(side_effect=api_error)

    llm_client.client.responses.create = create_mock

    try:
        asyncio.run(
            llm_client.generate(
                prompt="Say hello",
                model="test-model"
            )
        )

        assert False, "Expected RuntimeError was not raised"

    except RuntimeError as error:
        assert str(error) == (
            "OpenAI API returned an HTTP error: 500"
        )

    create_mock.assert_awaited_once_with(
        model="test-model",
        input="Say hello"
    )




def test_close_closes_openai_client():
    settings = Settings(
        _env_file=None,
        OPENAI_API_KEY="test-key"
    )

    llm_client = OpenAIProvider(settings=settings)

    close_mock = AsyncMock()
    llm_client.client.close = close_mock

    asyncio.run(llm_client.close())

    close_mock.assert_awaited_once()