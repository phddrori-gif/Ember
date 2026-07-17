from ember.plugins.registry import PluginRegistry
from ember.plugins.loader import PluginLoader



class PluginManager:


    def __init__(
        self,
        services
    ):

        self.registry = PluginRegistry()


        self.loader = PluginLoader(
            self.registry,
            services
        )



    def load(self):

        self.loader.load_plugins()



    def get(
        self,
        name
    ):

        return self.registry.get(
            name
        )



    def available(self):

        return self.registry.names()
