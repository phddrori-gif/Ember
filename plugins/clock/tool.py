"""
Clock tool.

Provides the current system time as an Ember capability.
"""

from datetime import datetime

from ember.tools import Tool


class TimeTool(Tool):

    name = "time"

    description = (
        "Returns the current system time"
    )


    def execute(self, **kwargs):

        return datetime.now().strftime(
            "%H:%M:%S"
        )
