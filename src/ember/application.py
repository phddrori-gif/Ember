from ember.config.settings import get_settings


class EmberApplication:
    """
    Main application controller.
    """

    def __init__(self):

        self.settings = get_settings()


    def start(self):

        print(
            f"{self.settings.ember_name} starting..."
        )

        print(
            f"Debug mode: {self.settings.debug}"
        )

        print(
            f"LLM: {self.settings.llm_provider}/"
            f"{self.settings.llm_model}"
        )
