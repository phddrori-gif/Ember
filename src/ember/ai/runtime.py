from ember.ai.provider import AIProvider
from ember.ai.types import AIRequest


class AIRuntime:
    """
    Core Ember intelligence engine.
    """


    def __init__(
        self,
        provider: AIProvider
    ):

        self.provider = provider



    def chat(
        self,
        message: str
    ) -> str:

        request = AIRequest(
            prompt=message
        )


        response = self.provider.generate(
            request
        )


        return response.text
