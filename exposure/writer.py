from .artwork import expose_pattern
from .mount import Mount
from .probe import inspect_layer
from .readings import Readings


class Writer:
    def write(self, points, layer):
        readings = Readings.acquire(points)
        contacts = inspect_layer(layer)
        layer.illuminate(expose_pattern(readings, contacts))
        return Mount(layer.measure())
