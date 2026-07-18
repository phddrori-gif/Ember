class ConsoleRuntime:
    """
    Interactive Ember console.
    """


    def __init__(
        self,
        command_manager,
        logger
    ):

        self.command_manager = command_manager
        self.logger = logger



    def start(self):

        self.logger.info(
            "Console ready"
        )


        while True:

            try:

                text = input(
                    "ember> "
                )


                if not text.strip():
                    continue


                if text.lower() in (
                    "exit",
                    "quit",
                ):

                    break


                result = (
                    self.command_manager.execute(
                        text
                    )
                )


                if result is not None:

                    print(result)



            except KeyboardInterrupt:

                print()

                break



            except Exception:

                self.logger.exception(
                    "Command failed"
                )
