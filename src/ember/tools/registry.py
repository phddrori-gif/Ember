"""
ember.tools.registry
====================

Central registry for all available tools.

The registry allows Ember to discover capabilities at
runtime without hardcoding dependencies.
"""

from ember.tools.base import Tool


class ToolRegistry:
    """
    Stores and retrieves registered tools.
    """

    def __init__(self):
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        """
        Register a tool instance.
        """
        self._tools[tool.name] = tool

    def get(self, name: str) -> Tool | None:
        """
        Retrieve a tool by name.
        """
        return self._tools.get(name)

    def all(self) -> list[Tool]:
        """
        Return all registered tools.
        """
        return list(self._tools.values())

    def names(self) -> list[str]:
        """
        Return registered tool names.
        """
        return list(self._tools.keys())
