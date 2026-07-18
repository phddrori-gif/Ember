from ember.plugins.manager import PluginManager
from ember.services import ServiceContainer


class FakePlugin:

    class Metadata:

        id = "test_plugin"


    metadata = Metadata()


    def initialize(self):
        pass


    def shutdown(self):
        pass


    def commands(self):

        return ()


    def event_handlers(self):

        return {}


    def provided_services(self):

        return {}



def test_plugin_manager_register():

    services = ServiceContainer()

    manager = PluginManager(
        services
    )


    plugin = FakePlugin()


    manager.register(
        plugin
    )


    assert manager.get(
        "test_plugin"
    ) == plugin



def test_plugin_manager_names():

    services = ServiceContainer()

    manager = PluginManager(
        services
    )


    manager.register(
        FakePlugin()
    )


    assert "test_plugin" in (
        manager.names()
    )



def test_plugin_manager_all():

    services = ServiceContainer()

    manager = PluginManager(
        services
    )


    manager.register(
        FakePlugin()
    )


    assert len(
        manager.all()
    ) == 1
