from collections import defaultdict
from typing import Callable, Type


class EventBus:
    """
    Ember event dispatcher.

    Supports:
    - new typed events
    - legacy string events during migration
    """


    def __init__(self):

        self._handlers = defaultdict(list)



    def subscribe(
        self,
        event_type,
        handler: Callable
    ):
        """
        Subscribe to an event.

        New:
            subscribe(CameraEvent, handler)

        Legacy:
            subscribe("camera.frame", handler)
        """

        self._handlers[event_type].append(
            handler
        )



    def publish(
        self,
        event,
        data=None
    ):
        """
        Publish an event.

        New:
            publish(Event())

        Legacy:
            publish("event.name", data)
        """


        # Legacy string event
        if isinstance(event, str):

            event_key = event


            class LegacyEvent:

                def __init__(self, data):

                    self.data = data


            payload = LegacyEvent(
                data
            )


        else:

            event_key = type(event)

            payload = event



        for handler in self._handlers.get(
            event_key,
            []
        ):

            handler(payload)



    def listener_count(
        self,
        event_type
    ):

        return len(
            self._handlers.get(
                event_type,
                []
            )
        )



    def clear(self):

        self._handlers.clear()
