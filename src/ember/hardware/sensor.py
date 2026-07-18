from .base import HardwareDevice


class Sensor(HardwareDevice):

    def read(self):
        raise NotImplementedError
