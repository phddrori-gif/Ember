import logging

from assistant.core.event_bus import EventBus
from assistant.core.plugin_manager import PluginManager
from assistant.core.lifecycle import Lifecycle

from assistant.config.settings import get_settings
from assistant.config.logging import setup_logging



class Assistant:


    def __init__(self):

        setup_logging()

        self.logger = logging.getLogger(
            "EdgeAssistant"
        )


        self.settings = get_settings()


        self.event_bus = EventBus()


        self.plugin_manager = PluginManager(
            event_bus=self.event_bus
        )


        self.lifecycle = Lifecycle()



    def start(self):

        self.lifecycle.start()


        self.logger.info(
            "Starting %s",
            self.settings.assistant_name
        )


        self.logger.info(
            "Loading plugins"
        )


        self.plugin_manager.load_plugins()


        self.logger.info(
            "Event bus online"
        )


        self.logger.info(
            "Assistant ready"
        )
