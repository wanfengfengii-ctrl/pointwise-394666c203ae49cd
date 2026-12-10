from .contacts import Contacts
from .grid import FULL


def inspect_layer(layer):
    layer.illuminate(0)
    dark_read = layer.measure()
    layer.illuminate(FULL)
    return Contacts.from_exposures(dark_read, layer.measure())
