from pathlib import Path


class PluginManager:

    def __init__(
        self,
        event_bus
    ):

        self.event_bus = event_bus

        self.plugins = []



    def load_plugins(self):

        """
        Future:
        Automatically discover tools/plugins.
        """

        print(
            "[INFO] Plugin manager initialized"
        )
