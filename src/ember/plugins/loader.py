import importlib
from pathlib import Path



class PluginLoader:


    def __init__(
        self,
        registry,
        services
    ):

        self.registry = registry

        self.services = services



    def load_plugins(self):

        directory = Path(
            "plugins"
        )


        if not directory.exists():

            return



        for folder in directory.iterdir():


            if not folder.is_dir():

                continue


            if folder.name.startswith("__"):

                continue



            module_name = (
                f"plugins."
                f"{folder.name}."
                f"plugin"
            )


            try:

                module = importlib.import_module(
                    module_name
                )


                plugin_class = (
                    module.PluginClass
                )


                plugin = plugin_class(
                    self.services
                )


                plugin.initialize()


                self.registry.register(
                    plugin
                )


                logger = self.services.get(
                    "logger"
                )


                logger.info(
                    "Loaded plugin: %s",
                    plugin.name
                )


            except Exception as error:


                logger = self.services.get(
                    "logger"
                )


                logger.error(
                    "Failed loading %s: %s",
                    folder.name,
                    error
                )
