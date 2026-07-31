import inspect
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'notebooks'))

import xy_dataset


class TestHeatmapGenerator(unittest.TestCase):
    def test_std_assigned_once(self):
        src = inspect.getsource(xy_dataset.HeatmapGenerator.__init__)
        self.assertEqual(src.count('self.std = std'), 1)


if __name__ == '__main__':
