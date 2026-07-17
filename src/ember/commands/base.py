from abc import ABC, abstractmethod
from typing import Any


class Command(ABC):
    """
    A user-callable Ember command.
    """

    name = "unknown"

    description = ""


    @abstractmethod
    def execute(
        self,
        arguments: list[str]
    ) -> Any:

        raise NotImplementedError
