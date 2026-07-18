from .base import HardwareDevice


class AIAccelerator(HardwareDevice):

    def infer(self, model, inputs):
        raise NotImplementedError

    def load_model(self, path):
        raise NotImplementedError
