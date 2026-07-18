from ember.ai.provider import AIProvider
from ember.ai.providers.mock import MockProvider
from ember.ai.providers.local import LocalLLMProvider
from ember.config.settings import Settings


class AIProviderFactory:
    """
    Creates AI providers from Ember configuration.

    Keeping provider selection here prevents
    application.py from knowing about specific
    AI backends.
    """


    @staticmethod
    def create(
        settings: Settings
    ) -> AIProvider:

        provider = settings.llm_provider.lower()


        if provider == "mock":

            return MockProvider()


        if provider == "local":

            return LocalLLMProvider(
                model_path=settings.llm_model
            )


        raise ValueError(
            f"Unknown AI provider: {provider}"
        )
