from .base import HardwareDevice


class GPIO(HardwareDevice):

    def read(self, pin):
        raise NotImplementedError

    def write(self, pin, value):
        raise NotImplementedError

    def set_mode(self, pin, mode):
        raise NotImplementedError
