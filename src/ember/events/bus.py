from collections import defaultdict
from typing import Callable

from ember.events.event import Event



class EventBus:
    """
    Internal message system for Ember.
    """

    def __init__(self):

        self._listeners = defaultdict(list)



    def subscribe(
        self,
        event_name: str,
        callback: Callable
    ):
        """
        Listen for an event.
        """

        self._listeners[event_name].append(
            callback
        )



    def publish(
        self,
        event_name: str,
        data=None,
        metadata=None
    ):
        """
        Send an event.
        """

        event = Event(
            name=event_name,
            data=data,
            metadata=metadata or {}
        )


        listeners = self._listeners.get(
            event_name,
            []
        )


        for callback in listeners:

            try:

                callback(event)


            except Exception as error:

                print(
                    f"Event handler failed: "
                    f"{error}"
                )



    def listener_count(
        self,
        event_name: str
    ):

        return len(
            self._listeners[event_name]
        )
