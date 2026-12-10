from .sampler import Sampler
from .writer import Writer


class WriteBench:
    def __init__(self, layer):
        self.layer = layer
        self.sampler = Sampler()
        self.finished = False

    def count(self, value):
        if self.finished:
            raise ValueError('exposure already finished')
        readings = self.sampler.observe(value)
        if readings is None:
            return None
        carrier = Writer().write(readings.points, self.layer).transport()
        self.finished = True
        return carrier
