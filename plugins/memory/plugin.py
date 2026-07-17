from ember.plugins import (
    Plugin,
    PluginMetadata,
)

from ember.commands import Command


class RememberCommand(Command):

    name = "remember"

    description = "Store a memory"


    def __init__(
        self,
        memory
    ):
        self.memory = memory


    def execute(
        self,
        arguments
    ):

        if not arguments:
            return "Nothing to remember."

        content = " ".join(arguments)

        self.memory.remember(
            content
        )

        return "Memory saved."



class RecallCommand(Command):

    name = "recall"

    description = "Recall stored memories"


    def __init__(
        self,
        memory
    ):
        self.memory = memory


    def execute(
        self,
        arguments
    ):

        memories = self.memory.recall()

        if not memories:
            return "No memories found."

        return memories



class PluginClass(Plugin):

    metadata = PluginMetadata(

        id="memory",

        name="Memory",

        version="1.0.0",

        description=(
            "Persistent memory storage"
        ),

        capabilities=(
            "remember",
            "recall",
        )
    )


    def initialize(self):

        logger = self.services.get(
            "logger"
        )

        logger.info(
            "Memory initialized"
        )


    def commands(self):

        memory = self.services.get(
            "memory"
        )

        return (
            RememberCommand(memory),
            RecallCommand(memory),
        )
