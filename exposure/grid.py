CELLS = 63
FULL = (1 << CELLS) - 1


def cell_bit(cell):
    if type(cell) is not int or not 0 <= cell < CELLS:
        raise ValueError('invalid cell address')
    return 1 << cell


def grid_value(value):
    if type(value) is not int or not 0 <= value <= FULL:
        raise ValueError('invalid exposure pattern')
    return value
