import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from benchmark import benchmark
from render import compare
from sync import fixture, inspect


class MediaTests(unittest.TestCase):
    def test_matrix(self):
        self.assertEqual(len(benchmark()), 10)

    def test_silent(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "silent.mkv"
            fixture(path, silent=True)
            with self.assertRaisesRegex(ValueError, "marker"):
                inspect(path)

    def test_other_rate(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.mkv"
            fixture(path, -50, fps=30)
            self.assertTrue(inspect(path, 50)["passed"])

    def test_invalid_limit(self):
        with self.assertRaises(ValueError):
            inspect("unused", -1)

    def test_dimensions(self):
        with self.assertRaises(ValueError):
            compare(np.zeros((2, 2, 3)), np.zeros((3, 2, 3)))

    def test_signed_subtraction(self):
        a = np.zeros((10, 20, 3), np.uint8)
        b = a.copy()
        b[2, 4, 0] = 255
        result, diff = compare(a, b)
        self.assertEqual(diff[2, 4], 255)
        self.assertEqual(result["bbox_xyxy"], [4, 2, 4, 2])
        self.assertTrue(result["passed"])  # exactly 0.5%
        b[2, 5, 0] = 9
        self.assertFalse(compare(a, b)[0]["passed"])

    def test_tolerance(self):
        a = np.zeros((4, 5, 3), np.uint8)
        self.assertTrue(compare(a, a+8)[0]["passed"])
        self.assertFalse(compare(a, a+9)[0]["passed"])
