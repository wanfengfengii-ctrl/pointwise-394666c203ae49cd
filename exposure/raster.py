from .grid import CELLS, cell_bit


def scan_octets(cells):
    image = bytearray(8)
    for pos in range(CELLS):
        if cells & cell_bit(pos):
            image[pos // 8] |= 128 >> (pos % 8)
    return bytes(image)


def measured_cells(image):
    if len(image) != 8 or image[-1] & 1:
        raise ValueError('invalid raster')
    cells = 0
    for pos in range(CELLS):
        if image[pos // 8] & (128 >> (pos % 8)):
            cells |= cell_bit(pos)
    return cells
