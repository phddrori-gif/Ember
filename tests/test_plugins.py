from ember.plugins.registry import PluginRegistry


class FakePlugin:

    name = "test"



def test_registry():

    registry = PluginRegistry()

    registry.register(
        FakePlugin()
    )

    assert "test" in registry.names()
