from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class PluginMetadata:
    """
    Describes an Ember plugin.

    Metadata is available before the
    plugin is fully initialized.
    """

    id: str

    name: str

    version: str

    description: str = ""

    author: str = ""

    dependencies: tuple[str, ...] = ()

    capabilities: tuple[str, ...] = ()
