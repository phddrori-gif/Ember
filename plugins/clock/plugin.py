from datetime import datetime

from ember.plugins import Plugin



class PluginClass(Plugin):


    name = "clock"

    version = "1.0.0"

    description = (
        "Provides current time"
    )



    def initialize(self):

        logger = self.services.get(
            "logger"
        )

        logger.info(
            "Clock plugin initialized"
        )



    def execute(
        self,
        **kwargs
    ):

        return datetime.now()



    def shutdown(self):

        pass
