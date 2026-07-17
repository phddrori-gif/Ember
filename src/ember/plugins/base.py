from abc import ABC, abstractmethod
from typing import Any


class Plugin(ABC):
    """
    Base class for all Ember plugins.
    """


    name = "unknown"

    version = "0.1.0"

    description = ""


    def __init__(
        self,
        services
    ):

        self.services = services



    def initialize(self):
        """
        Called when plugin starts.
        """

        pass



    @abstractmethod
    def execute(
        self,
        **kwargs
    ) -> Any:
        """
        Main plugin functionality.
        """

        raise NotImplementedError


    def commands(self):
        """
        Returns commands provided by plugin.
        """

        return[]


    def shutdown(self):
        """
        Cleanup.
        """

        pass

