from ember.tools import ToolRegistry
from plugins.clock.tool import TimeTool



def test_tool_registry():

    registry = ToolRegistry()

    registry.register(
        TimeTool()
    )


    assert "time" in registry.names()
