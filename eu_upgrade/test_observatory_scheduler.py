import unittest

from eu_upgrade.observatory_scheduler import airmass, plan_windows


class TestObservatoryScheduler(unittest.TestCase):
    def test_airmass_zenith(self):
        self.assertAlmostEqual(airmass(90.0), 1.0)

    def test_airmass_30_deg(self):
        self.assertAlmostEqual(airmass(30.0), 2.0, places=6)

    def test_airmass_rejects_horizon(self):
        with self.assertRaises(ValueError):
            airmass(0.0)

    def test_plan_windows_splits_blocks(self):
        samples = [(0, 20), (10, 40), (20, 55), (30, 25), (40, 35)]
        self.assertEqual(plan_windows(samples), [[10, 20], [40, 40]])

    def test_plan_windows_includes_boundary(self):
        samples = [(0, 30), (10, 29.9)]
        self.assertEqual(plan_windows(samples, 30.0), [[0, 0]])

    def test_plan_windows_empty(self):
        self.assertEqual(plan_windows([], 30.0), [])


if __name__ == "__main__":
    unittest.main()
