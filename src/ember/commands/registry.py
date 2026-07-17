class CommandRegistry:


    def __init__(self):

        self._commands = {}



    def register(
        self,
        command
    ):

        self._commands[
            command.name
        ] = command



    def get(
        self,
        name
    ):

        return self._commands.get(
            name
        )



    def list(self):

        return list(
            self._commands.keys()
        )
