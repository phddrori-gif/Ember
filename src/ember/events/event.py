from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass
class Event:
    """
    Represents something that happened
    inside Ember.
    """

    name: str

    data: Any = None

    timestamp: datetime = field(
        default_factory=datetime.now
    )

    metadata: dict[str, Any] = field(
        default_factory=dict
    )
