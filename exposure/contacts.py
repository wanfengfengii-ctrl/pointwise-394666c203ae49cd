from dataclasses import dataclass
from .grid import FULL, grid_value


@dataclass(frozen=True)
class Contacts:
    fixed: int
    bright: int

    @classmethod
    def from_exposures(cls, dark_read, light_read):
        grid_value(dark_read)
        grid_value(light_read)
        if dark_read & ~light_read:
            raise ValueError('inconsistent probe readings')
        fixed = dark_read | (FULL ^ light_read)
        if bin(fixed).count('1') > 2:
            raise ValueError('unusable coating')
        return cls(fixed, dark_read)
