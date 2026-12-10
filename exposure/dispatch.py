import json
import sys
from .bench import WriteBench
from .layer import Layer


def dispatch(source, sink):
    job = json.load(source)
    bench = WriteBench(Layer(job['fixed']))
    carrier = None
    for point in job['points']:
        carrier = bench.count(point)
    if carrier is None:
        raise ValueError('incomplete exposure')
    sink.write(carrier)


if __name__ == '__main__':
    dispatch(sys.stdin, sys.stdout.buffer)
