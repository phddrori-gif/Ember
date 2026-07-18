from ember.plugins import Plugin, PluginMetadata
from ember.commands import Command
from ember.services.ai import AIService

class AskCommand(Command):

    name = "ask"

    description = (
        "Ask Ember a question"
    )


    def __init__(
        self,
        ai
    ):

        self.ai = ai



    def execute(
        self,
        arguments=None
    ):

        prompt = " ".join(
            arguments
        )


        return self.ai.chat(
            prompt
        )



class PluginClass(Plugin):

    metadata = PluginMetadata(
        id="ai",
        name="AI",
        version="1.0.0",
        description="Ember intelligence",
        capabilities=(
            "chat",
        )
    )


    def commands(self):

        return (
            AskCommand(
                self.services.require(
                    AIService
                )
            ),
        )
