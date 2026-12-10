from .layer import Layer
from .link import deliver
from .reader import Reader
from .scanhead import ScanHead
from .writer import Writer


def scan(points, fixed):
    carrier = Writer().write(points, Layer(fixed)).transport()
    return ScanHead().scan(carrier)


def show(label, receipt):
    values = ','.join(map(str, receipt.points)) or '[]'
    print(f'{label} status={receipt.status} points={values} total={receipt.total}')


def main():
    frame = scan([0] * 7, [(0, 1), (1, 1)])
    broken = frame[:-1] + bytes([frame[-1] ^ 1])
    reader = Reader()
    show('damaged', deliver(reader, broken, [3, 12]))
    control = scan([3, 0, 0, 0, 0, 0, 0], [])
    show('control', deliver(reader, control, [2]))
    show('exposure', deliver(reader, frame, [1, 7, 11]))


if __name__ == '__main__':
    main()
