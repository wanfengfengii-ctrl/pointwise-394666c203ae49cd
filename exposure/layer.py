from .grid import FULL, cell_bit, grid_value


class Layer:
    def __init__(self, fixed=()):
        self._bright = 0
        self._dark = 0
        for cell, level in fixed:
            bit = cell_bit(cell)
            if bit & (self._bright | self._dark) or level not in (0, 1):
                raise ValueError('invalid coating specification')
            if level:
                self._bright |= bit
            else:
                self._dark |= bit
        if bin(self._bright | self._dark).count('1') > 2:
            raise ValueError('outside manufacturing tolerance')
        self._image = self._bright

    def illuminate(self, pattern):
        self._image = (grid_value(pattern) | self._bright) & (FULL ^ self._dark)

    def measure(self):
        return self._image
