class HardwareManager:

    def __init__(self):
        self.devices = {}

    def register(self, name, device):
        self.devices[name] = device

    def get(self, name):
        return self.devices.get(name)

    def initialize(self):
        for device in self.devices.values():
            device.initialize()

    def shutdown(self):
        for device in self.devices.values():
            device.shutdown()
