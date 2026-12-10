from .mount import Mount
from .raster import scan_octets
from .wire import HEADER, sealed


class ScanHead:
    def scan(self, carrier):
        mounted = Mount.unpack(carrier)
        image = scan_octets(mounted.cells)
        return sealed(HEADER + image)


if __name__ == '__main__':
    import sys
    sys.stdout.buffer.write(ScanHead().scan(sys.stdin.buffer.read(9)))
