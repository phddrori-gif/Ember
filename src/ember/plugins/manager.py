from ember.plugins.loader import PluginLoader
from ember.services.logging import LoggerService
from ember.services.commands import CommandManager
from ember.events import EventBus
from ember.tools import ToolRegistry

class PluginManager:
    """
    Controls plugin discovery, loading,
    lifecycle, and registration.
    """


    def __init__(
        self,
        services
    ):

        self.services = services

        self.plugins = {}

        self.loader = PluginLoader(
            services
        )



    def load(self):
        """
        Discover and load plugins.
        """

        logger = self.services.require(
            LoggerService
        )


        for module_name in self.loader.discover():

            try:

                plugin = self.loader.load(
                    module_name
                )


                plugin.initialize()


                self.register(
                    plugin
                )



                logger.info(
                    "Loaded plugin: %s",
                    plugin.metadata.id
                )


            except Exception:

                logger.exception(
                    "Failed loading %s",
                    module_name
                )



    def register(
        self,
        plugin
    ):
        """
        Register a loaded plugin
        and its capabilities.
        """

        plugin_id = (
            plugin.metadata.id
        )


        self.plugins[
            plugin_id
        ] = plugin


        self.register_commands(
            plugin
        )


        self.register_events(
            plugin
        )

        self.register_services(
            plugin
        )

        self.register_tools(
            plugin
        )

    def register_services(
        self,
        plugin
    ):
        """
        Register services provided by plugin
        """

        provided = plugin.provided_services()

        if not provided:
            return

        for service in provided.values():
            self.services.add(service)

    def register_commands(
        self,
        plugin
    ):
        """
        Register plugin commands.
        """

        if not plugin.commands():

            return


        command_manager = self.services.require(
            CommandManager
        )


        for command in plugin.commands():

            command_manager.register(
                command
            )



    def register_events(
        self,
        plugin
    ):
        """
        Register plugin event handlers.
        """

        handlers = (
            plugin.event_handlers()
        )


        if not handlers:

            return


        event_bus = self.services.require(
            EventBus
        )


        for event_type, handler in (
            handlers.items()
        ):

            event_bus.subscribe(
                event_type,
                handler
            )



    def get(
        self,
        plugin_id: str
    ):
        """
        Retrieve a loaded plugin.
        """

        return self.plugins.get(
            plugin_id
        )



    def all(self):
        """
        Return all loaded plugins.
        """

        return list(
            self.plugins.values()
        )



    def names(self):
        """
        Return plugin identifiers.
        """

        return list(
            self.plugins.keys()
        )



    def shutdown(self):
        """
        Shutdown all plugins.
        """

        for plugin in self.plugins.values():

            try:

                plugin.shutdown()

            except Exception:

                logger = self.services.require(
                    LoggerService
                )

                logger.exception(
                    "Failed shutting down plugin: %s",
                    plugin.metadata.id
                )



    def register_tools(self, plugin):
        """
        Register tools provided by a plugin.

        Tools are stored globally so they can be accessed
        by the AI runtime and other Ember subsystems.
        """

        registry = self.services.get(
            ToolRegistry
        )


        for tool in getattr(plugin, "tools", lambda: ())():

            registry.register(
                tool
            )

        if registry is None:
            registry = ToolRegistry()

            self.services.add(
                registry
            )
