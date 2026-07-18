from ember.ai.runtime import AIRuntime


class AIService:
    """
    Ember AI service.

    Provides access to the intelligence layer.
    """


    def __init__(
        self,
        runtime: AIRuntime
    ):

        self.runtime = runtime



    def chat(
        self,
        message: str
    ) -> str:

        return self.runtime.chat(
            message
        )
