from abc import ABC, abstractmethod

from ember.ai.types import AIRequest, AIResponse


class AIProvider(ABC):
    """
    Interface for language model providers.
    """


    @abstractmethod
    def generate(
        self,
        request: AIRequest
    ) -> AIResponse:
        """
        Generate a response.
        """

        pass
