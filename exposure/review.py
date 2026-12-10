import json
import sys
from .reader import Reader


def review(source, sink):
    station = Reader()
    for line in source:
        event = json.loads(line)
        if event is None:
            receipt = station.end()
            json.dump({'status': receipt.status, 'points': receipt.points,
                       'total': receipt.total}, sink)
            sink.write('\n')
            sink.flush()
        else:
            station.feed(bytes.fromhex(event))


if __name__ == '__main__':
    review(sys.stdin, sys.stdout)
