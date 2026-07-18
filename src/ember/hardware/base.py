from abc import ABC


class HardwareDevice(ABC):
    """
    Base class for all hardware devices.
    """

    def initialize(self):
        pass

    def shutdown(self):
        pass
