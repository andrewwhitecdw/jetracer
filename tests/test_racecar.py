import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from jetracer.racecar import Racecar


class TestRacecar(unittest.TestCase):
    def test_steering_and_throttle_clipped_to_unit_range(self):
        car = Racecar()
        car.steering = 2.0
        car.throttle = -3.0
        self.assertEqual(car.steering, 1.0)
        self.assertEqual(car.throttle, -1.0)

    def test_values_inside_range_preserved(self):
        car = Racecar()
        car.steering = 0.5
        car.throttle = -0.25
        self.assertEqual(car.steering, 0.5)
        self.assertEqual(car.throttle, -0.25)


