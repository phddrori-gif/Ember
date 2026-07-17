from datetime import datetime

from ember.plugins import Plugin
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


    name = "clock"

    version = "1.0.0"

    description = (
        "Clock utilities"
    )


    def initialize(self):

        logger = self.services.get(
            "logger"
        )

        logger.info(
            "Clock initialized"
        )



    def commands(self):

        return [
            TimeCommand()
        ]



    def execute(self, **kwargs):

        pass
