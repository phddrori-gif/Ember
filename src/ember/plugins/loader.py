import importlib
from pathlib import Path


class PluginLoader:
    """
    Discovers and creates plugin instances.

    Plugin lifecycle ownership belongs
    to PluginManager.
    """


    def __init__(
        self,
        services
    ):

        self.services = services



    def discover(self):

        directory = Path(
            "plugins"
        )


        if not directory.exists():

            return []



        plugins = []


        for folder in directory.iterdir():

            if not folder.is_dir():

                continue


            if folder.name.startswith("__"):

                continue


            plugins.append(
                f"plugins.{folder.name}.plugin"
            )


        return plugins



    def load(
        self,
        module_name: str
    ):

        module = importlib.import_module(
            module_name
        )


        plugin_class = (
            module.PluginClass
        )


        return plugin_class(
            self.services
        )
