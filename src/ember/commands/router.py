class CommandRouter:


    def __init__(
        self,
        registry,
        logger
    ):

        self.registry = registry

        self.logger = logger



    def execute(
        self,
        command_text: str
    ):

        parts = command_text.split()


        if not parts:

            return None


        command_name = parts[0]

        arguments = parts[1:]


        command = self.registry.get(
            command_name
        )


        if command is None:

            return (
                f"Unknown command: "
                f"{command_name}"
            )


        try:

            return command.execute(
                arguments
            )


        except Exception as error:

            self.logger.exception(
                "Command failed"
            )

            return str(error)
