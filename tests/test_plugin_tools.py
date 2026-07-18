from ember.plugins.manager import PluginManager
from ember.services.container import ServiceContainer
from ember.services.commands import CommandManager
from ember.events import EventBus
from ember.tools import ToolRegistry

from plugins.clock.plugin import PluginClass



def test_clock_plugin_registers_tools():

    services = ServiceContainer()


    # Minimal Ember runtime dependencies required
    # for plugin registration.
    services.add(
        CommandManager()
    )

    services.add(
        EventBus()
    )

    services.add(
        ToolRegistry()
    )


    manager = PluginManager(
        services
    )


    manager.register(
        PluginClass(
            services
        )
    )


    registry = services.get(
        ToolRegistry
    )


    assert registry is not None


    assert "time" in registry.names()
