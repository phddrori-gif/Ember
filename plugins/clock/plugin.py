from datetime import datetime

from ember.plugins import (
    Plugin,
    PluginMetadata,
)

from ember.commands import Command

from plugins.clock.tool import TimeTool


class TimeCommand(Command):
    """
    Returns the current system time.
    """

    name = "time"

    description = (
        "Returns the current time"
    )


    def execute(
        self,
        arguments=None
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
            "Provides time-related functionality"
        ),

        capabilities=(
            "time",
        )
    )


    def initialize(self):

        self.logger.info(
            "Clock initialized"
        )


    def commands(self):

        return (
            TimeCommand(),
        )


    def tools(self):

        return (
            TimeTool(),
        )
