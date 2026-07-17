from ember.core.container import (
    ServiceContainer
)

from ember.config.settings import (
    get_settings
)

from ember.logging import (
    setup_logging,
    get_logger,
)

from ember.events import (
    EventBus
)

from ember.plugins import (
    PluginManager
)

class EmberApplication:
    """
    Main Ember application controller.
    """



    def __init__(self):

        setup_logging()


        self.services = (
            ServiceContainer()
        )


        self.register_core_services()



        self.logger = (
            self.services.get(
                "logger"
            )
        )



    def register_core_services(self):

        settings = (
            get_settings()
        )


        logger = (
            get_logger(
                "application"
            )
        )

        event_bus = (
            EventBus
        )

        plugin_manager = (
            PluginManager(
                self.services
        )
        )

        self.services.register(
            "settings",
            settings
        )


        self.services.register(
            "logger",
            logger
        )

        self.services.register(
            "event_bus",
            event_bus
        )

        self.services.register(
            "plugin_manager",
            plugin_manager
        )

    def start(self):

        settings = (
            self.services.get(
                "settings"
            )
        )


        self.logger.info(
            "Starting %s",
            settings.ember_name
        )


        self.logger.info(
            "Registered services: %s",
            self.services.list_services()
        )


        self.logger.info(
            "Ember online"
        )

        plugin_manager = self.services.get(
            "plugin_manager"
        )

        plugin_manager.load()

        self.logger.info(
            "Plugins: %s",
            plugin_manager.available()
        )
