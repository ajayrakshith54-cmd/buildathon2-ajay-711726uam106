import math
import unittest

from bmi_calculator.calculations import (
    bmi_category,
    calculate_bmi,
    healthy_weight_range,
)


class BmiCalculationsTests(unittest.TestCase):
    def test_calculates_bmi_from_metric_measurements(self):
        self.assertAlmostEqual(calculate_bmi(65, 170), 22.4913, places=3)

    def test_adult_bmi_category_boundaries(self):
        self.assertEqual(bmi_category(18.49), "Underweight")
        self.assertEqual(bmi_category(18.5), "Healthy range")
        self.assertEqual(bmi_category(25), "Overweight")
        self.assertEqual(bmi_category(30), "Obesity")

    def test_returns_healthy_weight_range_for_height(self):
        low, high = healthy_weight_range(170)
        self.assertAlmostEqual(low, 53.465)
        self.assertAlmostEqual(high, 71.961)

    def test_rejects_non_positive_measurements(self):
        with self.assertRaises(ValueError):
            calculate_bmi(0, 170)
        with self.assertRaises(ValueError):
            calculate_bmi(65, -1)

    def test_rejects_non_finite_measurements(self):
        with self.assertRaises(ValueError):
            calculate_bmi(math.inf, 170)
        with self.assertRaises(ValueError):
            healthy_weight_range(math.nan)


if __name__ == "__main__":
    unittest.main()
