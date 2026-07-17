from ember.config.settings import get_settings
from ember.logging import (
    setup_logging,
    get_logger,
)


class EmberApplication:
    """
    Main Ember application controller.
    """


    def __init__(self):

        setup_logging()

        self.logger = get_logger(
            "application"
        )

        self.settings = get_settings()



    def start(self):

        self.logger.info(
            "Starting %s",
            self.settings.ember_name
        )


        self.logger.info(
            "Configuration loaded"
        )


        self.logger.info(
            "LLM: %s/%s",
            self.settings.llm_provider,
            self.settings.llm_model
        )


        self.logger.info(
            "Ember online"
        )
