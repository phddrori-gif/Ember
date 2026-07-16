from assistant.core.event_bus import EventBus
from assistant.core.plugin_manager import PluginManager
from assistant.core.lifecycle import Lifecycle


class Assistant:
    """
    Main application controller.

    This class should remain small.
    It coordinates systems but does not contain
    specific functionality.
    """

    def __init__(self):

        self.event_bus = EventBus()

        self.plugin_manager = PluginManager(
            event_bus=self.event_bus
        )

        self.lifecycle = Lifecycle()


    def start(self):

        self.lifecycle.start()

        print("[INFO] Starting EdgeAssistant")

        print("[INFO] Loading plugins")

        self.plugin_manager.load_plugins()

        print("[INFO] Event bus online")

        print("[INFO] Assistant ready")
