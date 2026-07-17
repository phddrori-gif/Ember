from pathlib import Path


class PluginDiscovery:
    """
    Finds available Ember plugins.
    """


    def __init__(
        self,
        directory="plugins"
    ):

        self.directory = Path(directory)



    def discover(self):
        """
        Returns plugin module paths.
        """

        if not self.directory.exists():
            return []


        plugins = []


        for folder in self.directory.iterdir():

            if not folder.is_dir():
                continue


            if folder.name.startswith("_"):
                continue


            plugins.append(
                f"plugins.{folder.name}.plugin"
            )


        return plugins
