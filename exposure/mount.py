from dataclasses import dataclass
from .grid import grid_value


@dataclass(frozen=True)
class Mount:
    cells: int

    def __post_init__(self):
        grid_value(self.cells)

    def transport(self):
        return self.cells.to_bytes(8, 'little')

    @classmethod
    def unpack(cls, raw):
        if len(raw) != 8:
            raise ValueError('wrong carrier size')
        return cls(int.from_bytes(raw, 'little'))
