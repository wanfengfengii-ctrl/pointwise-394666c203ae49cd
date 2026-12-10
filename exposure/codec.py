"""63 格载体的读数编码。

七次读数占低 56 位，另 7 位（格 56 至 62）是校验位。第 63 位不承载信息，
必须为零。校验位既参与还原读数，也用来在落笔时消化至多两个固定格：
写台按固定格的格号和亮暗求解校验位，读台只凭扫描帧即可还原读数，
无需另传固定格的位置或亮暗，因此读数与辅助信息合计仍为 63 位。
"""

DATA_BITS = 56
PARITY_BITS = 7
CELLS = 63

# 7 维二进制向量，按位取非零值表示格 56 至 62 的校验列。
_UNITS = tuple(1 << k for k in range(PARITY_BITS))
_NON_UNITS = tuple(v for v in range(1, 1 << PARITY_BITS) if v not in _UNITS)

if len(_NON_UNITS) < DATA_BITS:  # pragma: no cover - 由常量保证
    raise AssertionError('not enough independent columns')

# 列 c_i 决定第 i 位读数与校验位的关系。数据列刻意不含单位向量，
# 这样任一数据列与任一校验列都线性无关，任意两个固定格都有解。
COLUMNS = _NON_UNITS[:DATA_BITS] + _UNITS
assert len(COLUMNS) == CELLS


def _parity(value):
    return bin(value).count('1') & 1


def _data_vector(parity_bits):
    """校验位对低 56 位读数的异或修正向量。"""
    correction = 0
    for pos, column in enumerate(COLUMNS[:DATA_BITS]):
        if _parity(column & parity_bits):
            correction |= 1 << pos
    return correction


def _constraints(points, fixed, bright):
    """把每个固定格化为一条关于校验位的线性方程 (mask, rhs)。"""
    equations = []
    stuck = fixed
    cell = 0
    while stuck:
        if stuck & 1:
            level = (bright >> cell) & 1
            if cell >= DATA_BITS:
                equations.append((1 << (cell - DATA_BITS), level))
            else:
                equations.append((COLUMNS[cell], level ^ ((points >> cell) & 1)))
        stuck >>= 1
        cell += 1
    return equations


def encode(points, fixed=0, bright=0):
    """按固定格约束编出 63 位格图。"""
    chosen = None
    for parity_bits in range(1 << PARITY_BITS):
        if all(_parity(mask & parity_bits) == rhs for mask, rhs in
               _constraints(points, fixed, bright)):
            chosen = parity_bits
            break
    if chosen is None:  # pragma: no cover - 两个固定格时恒有解
        raise ValueError('fixed cells cannot be satisfied')
    return (points ^ _data_vector(chosen)) | (chosen << DATA_BITS)


def decode(cells):
    """从 63 位格图还原 56 位读数。"""
    parity_bits = (cells >> DATA_BITS) & ((1 << PARITY_BITS) - 1)
    return (cells & ((1 << DATA_BITS) - 1)) ^ _data_vector(parity_bits)
