from ember.ai.provider import AIProvider
from ember.ai.types import AIRequest, AIResponse



class MockProvider(AIProvider):
    """
    Temporary AI provider.

    Used until we connect
    Ollama/llama.cpp.
    """


    def generate(
        self,
        request: AIRequest
    ) -> AIResponse:

        return AIResponse(
            text=(
                "Ember received: "
                + request.prompt
            ),
            model="mock"
        )
