from .codec import decode
from .readings import Readings


def read_exposure(cells):
    readings = decode(cells)
    points = tuple((readings >> (8 * channel)) & 255 for channel in range(7))
    return Readings(points)
