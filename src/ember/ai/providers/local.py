from ember.ai.provider import AIProvider
from ember.ai.types import AIRequest, AIResponse


class LocalLLMProvider(AIProvider):
    """
    Local language model provider.

    This provider will eventually connect
    Ember to a local inference engine such
    as llama.cpp.

    The provider interface remains independent
    from the backend implementation.
    """


    def __init__(
        self,
        model_path: str | None = None
    ):

        self.model_path = model_path



    def generate(
        self,
        request: AIRequest
    ) -> AIResponse:
        """
        Generate text from a local model.

        This is currently a placeholder.
        The llama.cpp backend will be added later.
        """


        return AIResponse(
            text=(
                "[Local LLM unavailable] "
                + request.prompt
            ),
            model="local-placeholder"
        )
