from ember.plugins import PluginMetadata
from ember.commands import Command



class PluginClass(Plugin):

    metadata = PluginMetadata(

        id="memory",

        name="Memory",

        version="1.0.0",

        description=(
            "Persistent memory storage"
        ),

        dependencies=(
            "memory",
        ),

        capabilities=(
            "remember",
            "recall",
        )
    )
