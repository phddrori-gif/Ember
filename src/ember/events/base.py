from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class Event:
    """
    Base Ember event.
    """

    timestamp: datetime = datetime.now()
