import io
import itertools
import json
import random
import unittest
import zlib

from exposure.demo import scan
from exposure.dispatch import dispatch
from exposure.layer import Layer
from exposure.link import deliver
from exposure.probe import inspect_layer
from exposure.reader import Reader
from exposure.review import review
from exposure.scanhead import ScanHead
from exposure.writer import Writer


class Ordinary(unittest.TestCase):
    def test_separate_instruments(self):
        points = [4, 8, 15, 16, 23, 42, 255]
        out = io.BytesIO()
        dispatch(io.StringIO(json.dumps({'fixed': [], 'points': points})), out)
        carrier = out.getvalue()
        self.assertEqual(len(carrier), 8)
        self.assertLess(int.from_bytes(carrier, 'little'), 1 << 63)
        frame = ScanHead().scan(carrier)
        inbox = io.StringIO('\n'.join(map(json.dumps, [frame[:4].hex(), frame[4:].hex(), None])))
        receipt = io.StringIO()
        review(inbox, receipt)
        self.assertEqual(json.loads(receipt.getvalue()),
                         {'status': 'OK', 'points': points, 'total': sum(points)})

    def test_optics(self):
        layer = Layer([(0, 1), (62, 0)])
        contacts = inspect_layer(layer)
        self.assertEqual((contacts.fixed, contacts.bright), ((1 << 62) | 1, 1))
        carrier = ((1 << 62) | 1).to_bytes(8, 'little')
        image = bytes.fromhex('80 00 00 00 00 00 00 02')
        prefix = b'PF?' + image
        expected = prefix + zlib.crc32(prefix).to_bytes(4, 'little')
        self.assertEqual(ScanHead().scan(carrier), expected)

    def test_bad_item_then_good(self):
        points = (0, 255, 19, 37, 42, 128, 1)
        good = scan(points, [])
        invalid = [good[:-1] + bytes([good[-1] ^ 1]), good + b'!', *[good[:i] for i in range(15)]]
        for offset, mask in [(0, 1), (2, 1), (10, 1)]:
            prefix = bytearray(good[:-4])
            prefix[offset] ^= mask
            invalid.append(bytes(prefix) + zlib.crc32(prefix).to_bytes(4, 'little'))
        reader = Reader()
        for packet in invalid:
            for cut in range(len(packet) + 1):
                result = deliver(reader, packet, [cut])
                self.assertEqual((result.status, result.points, result.total), ('BAD_FRAME', (), None))
                for i in range(len(good)):
                    self.assertIsNone(reader.feed(good[i:i + 1]))
                result = reader.end()
                self.assertEqual((result.status, result.points, result.total), ('OK', points, sum(points)))
                self.assertEqual(reader.end().status, 'BAD_FRAME')

    def test_format_violations_with_valid_crc(self):
        points = (11, 22, 33, 44, 55, 66, 77)
        good = scan(points, [])
        prefix = bytearray(good[:-4])
        bad_magic = bytearray(prefix)
        bad_magic[1] ^= 0xFF
        pad_set = bytearray(prefix)
        pad_set[10] |= 1
        invalid = [bytes(bad_magic) + good[-4:], bytes(pad_set) + good[-4:], good + b'\x00']
        reader = Reader()
        for packet in invalid:
            self.assertEqual(deliver(reader, packet).status, 'BAD_FRAME')
            result = deliver(reader, good)
            self.assertEqual((result.status, result.points, result.total),
                             ('OK', points, sum(points)))

    def test_zero_readings_on_fixed_layer(self):
        # 事故片：七次计数全零而第 0、1 格固定亮。
        frame = scan([0] * 7, [(0, 1), (1, 1)])
        control = scan([3, 0, 0, 0, 0, 0, 0], [])
        self.assertNotEqual(frame, control)
        receipt = deliver(Reader(), frame, [6])
        self.assertEqual((receipt.status, receipt.points, receipt.total),
                         ('OK', (0,) * 7, 0))


def configurations():
    yield ()
    for n in (1, 2):
        for indexes in itertools.combinations(range(63), n):
            for levels in itertools.product((0, 1), repeat=n):
                yield tuple(zip(indexes, levels))


class ExposureRoundTrip(unittest.TestCase):
    def test_physical_plates(self):
        rng = random.Random(63)
        records = [(0,) * 7, (255,) * 7, (0, 255, 0, 255, 0, 255, 0),
                   tuple(rng.randrange(256) for _ in range(7))]
        reader = Reader()
        for points in records:
            for fixed in configurations():
                layer = Layer(fixed)
                carrier = Writer().write(points, layer).transport()
                measured = layer.measure()
                self.assertEqual(len(carrier), 8)
                self.assertLess(measured, 1 << 63)
                self.assertEqual(int.from_bytes(carrier, 'little'), measured)
                for cell, level in fixed:
                    self.assertEqual((measured >> cell) & 1, level)
                raw = measured.to_bytes(8, 'little')
                frame = ScanHead().scan(raw)
                self.assertEqual(frame[10] & 1, 0)
                result = deliver(reader, frame, [3, 8])
                self.assertEqual((result.status, result.points, result.total),
                                 ('OK', points, sum(points)), (points, fixed))
