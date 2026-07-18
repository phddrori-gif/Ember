"""
ember.plugins.base
==================

Defines the base Plugin interface used by Ember.

Plugins are Ember's primary extension mechanism. A plugin can provide:

- Commands
    User-facing actions triggered through the console.

- Tools
    Capabilities exposed to the AI runtime and other systems.

- Services
    Long-lived components that other parts of Ember can consume.

- Event handlers
    Reactions to events published through the EventBus.

The plugin system intentionally separates capabilities from interfaces.

Example:

    Time capability
          |
          |
    +-----+------+
    |            |
 Command      Tool
(console)    (AI)

Both interfaces can use the same underlying capability.
"""

from ember.plugins.metadata import PluginMetadata
from ember.services.logging import LoggerService


class Plugin:
    """
    Base class for all Ember plugins.

    Plugins should inherit from this class and override
    the methods corresponding to the capabilities they provide.

    A plugin should avoid containing application logic directly.
    Instead, it should expose tools, commands, services, or
    event handlers that other Ember systems can use.
    """


    metadata: PluginMetadata


    def __init__(
        self,
        services
    ):
        """
        Initialize the plugin.

        Parameters
        ----------
        services:
            Ember's ServiceContainer.

        Plugins receive the container so they can request
        dependencies without creating global state.
        """

        self.services = services



    @property
    def logger(self):
        """
        Return this plugin's logger instance.

        Plugins should use this instead of creating their own
        logging objects so all Ember logging follows the same
        configuration.
        """

        return self.services.require(
            LoggerService
        )



    def initialize(self):
        """
        Startup lifecycle hook.

        Called after the plugin is created and dependencies
        have been provided.

        Override this when the plugin needs to perform
        initialization work.
        """

        pass



    def shutdown(self):
        """
        Shutdown lifecycle hook.

        Called before Ember exits.

        Plugins should release resources here:

        - Close files
        - Disconnect hardware
        - Stop background tasks
        """

        pass



    def commands(self):
        """
        Return commands provided by this plugin.

        Commands are user-facing interfaces.

        Example:

            "time"

        Commands should normally be thin wrappers around
        Tools rather than implementing capability logic.

        Returns
        -------
        tuple
            Collection of Command objects.
        """

        return ()



    def tools(self):
        """
        Return tools provided by this plugin.

        Tools represent actual Ember capabilities.

        The AI runtime will eventually use these tools
        when deciding how to respond to requests.

        Examples:

            CameraTool
            MemoryTool
            TimeTool
            GPIOControlTool

        Returns
        -------
        tuple
            Collection of Tool objects.
        """

        return ()



    def event_handlers(self):
        """
        Return event subscriptions provided by this plugin.

        Example:

            {
                "camera.frame": handler_function
            }

        Returns
        -------
        dict
            Mapping of event names to handlers.
        """

        return {}



    def provided_services(self):
        """
        Return services created by this plugin.

        Plugins may expose reusable services to the
        rest of Ember.

        Example:

            {
                CameraService: CameraService(...)
            }

        Returns
        -------
        dict
            Mapping of service types to instances.
        """

        return {}



    def capabilities(self):
        """
        Return a list of human-readable capabilities.

        Used for discovery, diagnostics, and eventually
        allowing the AI runtime to understand what Ember
        can do.

        Example:

            (
                "vision",
                "camera",
                "storage"
            )

        """

        return ()
