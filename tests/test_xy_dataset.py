import importlib.util
import os
import sys
import tempfile
import unittest
import uuid


def _load_xy_dataset():
    module_path = os.path.join(
        os.path.dirname(__file__), '..', 'notebooks', 'xy_dataset.py'
    )
    spec = importlib.util.spec_from_file_location('xy_dataset', module_path)
    module = importlib.util.module_from_spec(spec)
    sys.modules['xy_dataset'] = module
    spec.loader.exec_module(module)
    return module


xy_dataset = _load_xy_dataset()
XYDataset = xy_dataset.XYDataset


class TestXYDataset(unittest.TestCase):
    def test_image_loaded_in_rgb_order(self):
        import cv2
        import numpy as np

        with tempfile.TemporaryDirectory() as directory:
            category_dir = os.path.join(directory, 'test_cat')
            os.makedirs(category_dir)

            # cv2.imwrite treats arrays as BGR: [0, 0, 255] is the color red.
            bgr = np.zeros((10, 10, 3), dtype=np.uint8)
            bgr[:, :, 2] = 255

            image_path = os.path.join(
                category_dir, f'5_5_{uuid.uuid1()}.jpg'
            )
            cv2.imwrite(image_path, bgr)

            dataset = XYDataset(directory, categories=['test_cat'],
                                transform=None, random_hflip=False)
            pil_image, _, _ = dataset[0]
            arr = np.array(pil_image)

