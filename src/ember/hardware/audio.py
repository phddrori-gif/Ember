from .base import HardwareDevice


class Audio(HardwareDevice):

    def play(self, audio):
        raise NotImplementedError

    def record(self, seconds=None):
        raise NotImplementedError
