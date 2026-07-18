from ember.plugins import (
    Plugin,
    PluginMetadata,
)


class PluginClass(Plugin):

    metadata = PluginMetadata(

        id="memory",

        name="Memory",

        version="1.0.0",

        description=(
            "Persistent memory storage"
        ),

        capabilities=(
            "remember",
            "recall",
        )
    )


    def initialize(self):

        self.logger.info(
            "Memory initialized"
        )


    def provided_services(self):

        return {
            "memory": self.create_memory_service()
        }


    def create_memory_service(self):
        """
        Temporary placeholder.

        We will replace this with the
        real MemoryService during the
        memory migration phase.
        """

        return MemoryService()



class MemoryService:
    """
    Temporary memory service.

    This will eventually become:

    - episodic memory
    - semantic memory
    - procedural memory
    - vector memory
    """

    def __init__(self):

        self.storage = {}



    def remember(
        self,
        key: str,
        value: str
    ):

        self.storage[key] = value



    def recall(
        self,
        key: str
    ):

        return self.storage.get(
            key
        )
