from exposure.demo import scan, show
from exposure.link import deliver
from exposure.reader import Reader


def main():
    reader = Reader()
    wrong = scan([0] * 7, [(0, 1), (1, 1)])
    control = scan([3, 0, 0, 0, 0, 0, 0], [])
    first = deliver(reader, wrong, [1, 10])
    second = deliver(reader, control)
    show('fixed', first)
    show('control', second)
    print('identical_scans=' + str(wrong == control))
    if first.points == (3, 0, 0, 0, 0, 0, 0) and first.total == 3 and wrong == control:
        print('PF_ZERO_READ_AS_THREE')
        return 1
    return int(first.points != (0,) * 7 or first.total != 0 or
               second.points != (3, 0, 0, 0, 0, 0, 0) or second.total != 3)


if __name__ == '__main__':
    raise SystemExit(main())
