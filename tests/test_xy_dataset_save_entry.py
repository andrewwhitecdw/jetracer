import os
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'notebooks'))

import xy_dataset


class TestXYDatasetSaveEntry(unittest.TestCase):
    def test_save_entry_uses_os_makedirs_not_subprocess(self):
        with tempfile.TemporaryDirectory() as d, \
             patch('subprocess.call') as mock_call, \
             patch.object(xy_dataset.cv2, 'imwrite', return_value=True):
            ds = xy_dataset.XYDataset(d, categories=['cat'])
            ds.save_entry('cat', [[[0, 0, 0]] * 10] * 10, x=5, y=7)
            self.assertTrue(os.path.isdir(os.path.join(d, 'cat')))
            mock_call.assert_not_called()


