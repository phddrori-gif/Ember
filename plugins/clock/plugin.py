from datetime import datetime

from ember.plugins import (
    Plugin,
    PluginMetadata,
)

from ember.commands import Command



class TimeCommand(Command):

    name = "time"

    description = (
        "Returns current time"
    )


    def execute(
        self,
        arguments
    ):

        return datetime.now().strftime(
            "%H:%M:%S"
        )



class PluginClass(Plugin):


    metadata = PluginMetadata(

        id="clock",

        name="Clock",

        version="1.0.0",

        description=(
            "Provides clock commands"
        ),

        capabilities=(
            "time",
        )
    )



    def initialize(self):

        logger = self.services.get(
            "logger"
        )

        logger.info(
            "Clock initialized"
        )



    def commands(self):

        return (
            TimeCommand(),
        )
