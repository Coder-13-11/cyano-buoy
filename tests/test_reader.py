"""Run against a fake ADC so the CSV and error paths can be checked on a laptop."""
import sys
import types
import runpy
import unittest
from unittest.mock import patch
from pathlib import Path
from itertools import count

clock = count(0, 2)
modules = {
    'machine': types.SimpleNamespace(Pin=None, SoftI2C=None),
    'time': types.SimpleNamespace(sleep_ms=lambda x: None, ticks_ms=lambda: next(clock),
                                  ticks_diff=lambda a, b: a - b),
}
with patch.dict(sys.modules, modules):
    reader = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'firmware' / 'main.py'))


class Device:
    def __init__(self):
        self.on = 0
        self.stuck = False
        self.bad = False
        self.counts = [-10, 30]
        self.n = 0

    def value(self, state):
        self.on = state

    def writeto_mem(self, addr, reg, data):
        assert (addr, reg, data) == (72, 1, bytes([0x85, 0x83]))
        self.n += 1

    def readfrom_mem(self, addr, reg, size):
        assert addr == 72 and size == 2
        if self.bad and self.on:
            raise OSError('disconnect')
        if reg == 1:
            return bytes([0 if self.stuck else 128, 0])
        return int(self.counts[self.on]).to_bytes(2, 'big', signed=True)


class TestReader(unittest.TestCase):
    def setUp(self):
        self.d = Device()

    def run_one(self, name='water_01'):
        rows = []
        reader['capture'](self.d, self.d, name, rows.append)
        return [row.split(',') for row in rows]

    def test_signed_delta(self):
        rows = self.run_one()
        self.assertEqual(len(rows), 12)
        self.assertEqual(self.d.n, 96)
        self.assertEqual(rows[-1][3:], ['-10.00', '30.00', '40.00', '2.500000', '0'])
        self.assertEqual(self.d.on, 0)

    def test_clip(self):
        self.d.counts = [-32768, 32767]
        self.assertEqual(self.run_one()[0][-1], '1')

    def test_timeout(self):
        self.d.stuck = True
        with self.assertRaises(OSError):
            self.run_one()
        self.assertEqual(self.d.on, 0)

    def test_disconnect(self):
        self.d.bad = True
        with self.assertRaises(OSError):
            self.run_one()
        self.assertEqual(self.d.on, 0)

    def test_name(self):
        with self.assertRaises(ValueError):
            self.run_one('two,fields')


if __name__ == '__main__':
    unittest.main()
