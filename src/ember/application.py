from ember.services import ServiceContainer
from ember.services.logging import LoggerService
from ember.services.commands import CommandManager
from ember.events import EventBus
from ember.hardware.manager import HardwareManager
from ember.plugins import PluginManager
from ember.runtime.console import ConsoleRuntime
from ember.ai.runtime import AIRuntime
from ember.ai.factory import AIProviderFactory
from ember.config.settings import get_settings
from ember.services.ai import AIService
from ember.tools import ToolRegistry


class EmberApplication:
    """
    Main Ember application coordinator.
    """


    def __init__(self):

        self.services = ServiceContainer()

        self.register_core_services()

        self.plugin_manager = PluginManager(
            self.services
        )

        self.services.add(
            self.plugin_manager
        )


    def register_core_services(self):
        """
        Register Ember core services.
        """

        logger_service = LoggerService()

        self.services.add(
            logger_service
        )


        command_manager = CommandManager()

        self.services.add(
            command_manager
        )


        event_bus = EventBus()

        self.services.add(
            event_bus
        )


        hardware_manager = HardwareManager()

        self.services.add(
            hardware_manager
        )


        settings = get_settings()

        provider = AIProviderFactory.create(
            settings
        )

        ai_runtime = AIRuntime(
            provider
        )

        ai_service = AIService(
            ai_runtime
        )

        self.services.add(
            ai_service
        )


        self.services.add(
            ToolRegistry()
        )

    def start(self):

        logger = self.services.require(
            LoggerService
        )

        logger.info(
            "Starting Ember"
        )


        hardware = self.services.require(
            HardwareManager
        )

        hardware.initialize()

        self.plugin_manager.load()


        logger.info(
            "Ember online"
        )


        console = ConsoleRuntime(
            self.services.require(
                CommandManager
            ),
            logger
        )


        console.start()



    def shutdown(self):

        logger = self.services.require(
            LoggerService
        )

        logger.info(
            "Shutting down Ember"
        )


        self.plugin_manager.shutdown()


        hardware = self.services.require(
            HardwareManager
        )

        hardware.shutdown()
