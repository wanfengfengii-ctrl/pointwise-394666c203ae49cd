def expose_pattern(readings, contacts):
    requested = int.from_bytes(bytes(readings.points), 'little')
    return (requested & ~contacts.fixed) | contacts.bright
