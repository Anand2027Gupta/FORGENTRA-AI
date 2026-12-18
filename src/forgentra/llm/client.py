
from openai import AsyncOpenAI
import openai

from forgentra.core.config import Settings, get_settings
from forgentra.llm.base import LLMProvider

class OpenAIProvider(LLMProvider):

    def __init__(self, settings: Settings | None = None):

        if settings is None:
            settings = get_settings()

        self.settings = settings

        if not settings.OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY is not configured. "
                "Please set it in the .env file."
            )

        self.client = AsyncOpenAI(
            api_key=settings.OPENAI_API_KEY
        )

    async def generate(
        self,
        prompt: str,
        model: str | None = None
    ) -> str:

        selected_model = (
            model if model is not None else self.settings.OPENAI_MODEL
        )

        try:
            response = await self.client.responses.create(
                model=selected_model,
                input=prompt
            )

            return response.output_text

        except openai.AuthenticationError as error:
            raise RuntimeError(
                "OpenAI authentication failed. Check your API key."
            ) from error

        except openai.RateLimitError as error:
            raise RuntimeError(
                "OpenAI rate limit exceeded. Try again later."
            ) from error

        except openai.APITimeoutError as error:
            raise RuntimeError(
                "OpenAI request timed out."
            ) from error

        except openai.APIConnectionError as error:
            raise RuntimeError(
                "Could not connect to OpenAI."
            ) from error

        except openai.APIStatusError as error:
            raise RuntimeError(
                f"OpenAI API returned an HTTP error: {error.status_code}"
            ) from error
    async def close(self) -> None:
      await self.client.close()



    