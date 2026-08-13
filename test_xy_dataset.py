import os
import shutil
import tempfile
import unittest

import numpy as np

from notebooks.xy_dataset import XYDataset


class TestXYDataset(unittest.TestCase):
    def test_save_entry_creates_directory_without_subprocess(self):
        tmpdir = tempfile.mkdtemp()
        try:
            dataset = XYDataset(tmpdir, categories=['cat_a'])
            image = np.zeros((10, 10, 3), dtype=np.uint8)

            dataset.save_entry('cat_a', image, x=1, y=2)

            expected_dir = os.path.join(tmpdir, 'cat_a')
            self.assertTrue(os.path.isdir(expected_dir))
            files = [f for f in os.listdir(expected_dir) if f.endswith('.jpg')]
            self.assertEqual(len(files), 1)
            self.assertTrue(files[0].startswith('1_2_'))
