from .codec import encode


def expose_pattern(readings, contacts):
    points = int.from_bytes(bytes(readings.points), 'little')
    return encode(points, contacts.fixed, contacts.bright)
