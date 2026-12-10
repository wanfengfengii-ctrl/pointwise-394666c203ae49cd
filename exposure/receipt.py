from dataclasses import dataclass


@dataclass(frozen=True)
class Receipt:
    status: str
    points: tuple
    total: object

    @classmethod
    def accepted(cls, readings):
        return cls('OK', readings.points, sum(readings.points))

    @classmethod
    def rejected(cls):
        return cls('BAD_FRAME', (), None)
