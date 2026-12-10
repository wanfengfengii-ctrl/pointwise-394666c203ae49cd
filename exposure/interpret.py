from .readings import Readings


def read_exposure(cells):
    points = tuple((cells >> (8 * channel)) & 255 for channel in range(7))
    return Readings(points)
