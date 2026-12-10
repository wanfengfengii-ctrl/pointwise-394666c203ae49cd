from dataclasses import dataclass


@dataclass(frozen=True)
class Readings:
    points: tuple

    def __post_init__(self):
        if len(self.points) != 7:
            raise ValueError('seven readings required')
        if any(type(n) is not int or not 0 <= n <= 255 for n in self.points):
            raise ValueError('reading outside 8-bit range')

    @classmethod
    def acquire(cls, source):
        return cls(tuple(source))
