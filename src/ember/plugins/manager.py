import importlib

from ember.plugins.discovery import PluginDiscovery



class PluginManager:
    """
    Controls the entire plugin lifecycle.
    """


    def __init__(
        self,
        services
    ):

        self.services = services

        self.plugins = {}

        self.discovery = PluginDiscovery()



    def load(self):

        modules = (
            self.discovery.discover()
        )


        for module_name in modules:

            try:

                self.load_plugin(
                    module_name
                )


            except Exception as error:

                logger = self.services.get(
                    "logger"
                )

                logger.exception(
                    "Plugin failed: %s",
                    module_name
                )



    def load_plugin(
        self,
        module_name
    ):

        module = importlib.import_module(
            module_name
        )


        plugin_class = (
            module.PluginClass
        )


        metadata = (
            plugin_class.metadata
        )


        self.validate_dependencies(
            metadata
        )


        plugin = plugin_class(
            self.services
        )


        self.register_services(
            plugin
        )


        self.register_commands(
            plugin
        )


        self.register_events(
            plugin
        )


        plugin.initialize()


        self.plugins[
            metadata.id
        ] = plugin


        logger = self.services.get(
            "logger"
        )

        logger.info(
            "Loaded plugin: %s",
            metadata.id
        )



    def validate_dependencies(
        self,
        metadata
    ):

        for dependency in metadata.dependencies:

            if self.services.get(dependency) is None:

                raise RuntimeError(
                    f"Missing dependency: {dependency}"
                )



    def register_services(
        self,
        plugin
    ):

        for name, service in (
            plugin.provided_services()
            .items()
        ):

            self.services.register(
                name,
                service
            )



    def register_commands(
        self,
        plugin
    ):

        command_manager = (
            self.services.get(
                "command_manager"
            )
        )


        if command_manager:

            for command in plugin.commands():

                command_manager.registry.register(
                    command
                )



    def register_events(
        self,
        plugin
    ):

        event_bus = (
            self.services.get(
                "event_bus"
            )
        )


        if event_bus:

            for event, handler in (
                plugin.event_handlers()
                .items()
            ):

                event_bus.subscribe(
                    event,
                    handler
                )



    def shutdown(self):

        for plugin in self.plugins.values():

            plugin.shutdown()



    def available(self):

        return list(
            self.plugins.keys()
        )
