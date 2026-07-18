"""
ember.tools.base
================

Defines the base Tool interface used throughout Ember.

A Tool represents a capability that can be executed by
the console, the AI runtime, or any other client.

Unlike Commands, Tools are interface-independent.

Examples
--------
- GetTimeTool
- RememberTool
- CameraCaptureTool
- SearchMemoryTool
"""

from abc import ABC, abstractmethod


class Tool(ABC):
    """
    Base class for every Ember capability.

    Tools expose metadata describing what they do and
    implement a single execute() method.

    This intentionally mirrors the function-calling
    interfaces used by modern language models.
    """

    name: str = ""
    description: str = ""


    @abstractmethod
    def execute(self, **kwargs):
        """
        Execute the tool.

        Parameters
        ----------
        kwargs
            Arbitrary keyword arguments supplied by the
            caller (console, AI runtime, etc.).
        """
        raise NotImplementedError
