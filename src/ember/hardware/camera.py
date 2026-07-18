from .base import HardwareDevice


class Camera(HardwareDevice):

    def capture(self):
        """
        Returns an image.
        """
        raise NotImplementedError
