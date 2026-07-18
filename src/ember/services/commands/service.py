from ember.commands.registry import CommandRegistry


class CommandManager:
    """
    Manages Ember commands.

    Plugins register commands here.
    Runtime systems execute commands here.
    """


    def __init__(self):

        self.registry = CommandRegistry()



    def register(
        self,
        command
    ):
        """
        Register a command.
        """

        self.registry.register(
            command
        )



    def execute(
        self,
        text: str
    ):
        """
        Execute a command string.
        """

        parts = text.split()

        if not parts:
            return None


        name = parts[0]

        arguments = parts[1:]


        command = self.registry.get(
            name
        )


        if command is None:

            return (
                f"Unknown command: {name}"
            )


        return command.execute(
            arguments
        )



    def available(self):

        return self.registry.commands()
