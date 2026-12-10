from .readings import Readings


class Sampler:
    def __init__(self):
        self.pending = []

    def observe(self, value):
        if type(value) is not int or not 0 <= value <= 255:
            raise ValueError('invalid counter')
        self.pending.append(value)
        if len(self.pending) == 7:
            result = Readings.acquire(self.pending)
            self.pending.clear()
            return result
        return None
