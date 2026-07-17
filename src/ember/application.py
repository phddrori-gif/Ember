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
