from ember.commands.registry import CommandRegistry
from ember.commands.router import CommandRouter



class CommandManager:


    def __init__(
        self,
        logger
    ):

        self.registry = CommandRegistry()

        self.router = CommandRouter(
            self.registry,
            logger
        )



    def register_plugin(
        self,
        plugin
    ):

        for command in plugin.commands():

            self.registry.register(
                command
            )



    def execute(
        self,
        text
    ):

        return self.router.execute(
            text
        )
