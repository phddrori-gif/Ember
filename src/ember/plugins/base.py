from ember.plugins.metadata import PluginMetadata


class Plugin:
    """
    Base Ember plugin.

    Plugins are capability providers.
    All methods are optional.
    """

    metadata: PluginMetadata


    def __init__(
        self,
        services
    ):

        self.services = services



    def initialize(self):
        """
        Called after registration.
        """

        pass



    def shutdown(self):
        """
        Cleanup before shutdown.
        """

        pass



    def commands(self):
        """
        Commands provided by plugin.
        """

        return ()



    def event_handlers(self):
        """
        Event subscriptions.

        Example:

        {
            EventType: handler
        }
        """

        return {}



    def provided_services(self):
        """
        Services exposed by plugin.
        """

        return {}



    def capabilities(self):
        """
        Capabilities exposed.
        """

        return ()
