def fragments(packet, cuts):
    start = 0
    for stop in cuts:
        if not start <= stop <= len(packet):
            raise ValueError('cut outside packet')
        yield packet[start:stop]
        start = stop
    yield packet[start:]


def deliver(reader, packet, cuts=()):
    for part in fragments(packet, cuts):
        if reader.feed(part) is not None:
            raise RuntimeError('delivery before end of item')
    return reader.end()
