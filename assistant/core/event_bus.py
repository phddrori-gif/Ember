from collections import defaultdict
from typing import Callable


class EventBus:
    """
    Internal communication system.

    Components communicate through events
    instead of directly depending on each other.
    """

    def __init__(self):

        self.listeners = defaultdict(list)


    def subscribe(
        self,
        event_name: str,
        callback: Callable
    ):

        self.listeners[event_name].append(callback)



    def publish(
        self,
        event_name: str,
        data=None
    ):

        for callback in self.listeners[event_name]:

            callback(data)
