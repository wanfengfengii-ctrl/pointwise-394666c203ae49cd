import zlib

HEADER = b'PF\x3f'
SIZE = 15


def sealed(prefix):
    return prefix + zlib.crc32(prefix).to_bytes(4, 'little')


def image_bytes(frame):
    if len(frame) != SIZE or frame[:3] != HEADER:
        raise ValueError('invalid scan header or length')
    if sealed(frame[:-4]) != frame:
        raise ValueError('scan checksum mismatch')
    image = frame[3:11]
    if image[-1] & 1:
        raise ValueError('padding bit must be zero')
    return image
