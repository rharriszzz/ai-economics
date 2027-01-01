"""Numerical checks for the Earth–Moon timing and delivery comparisons."""
from dataclasses import replace
import unittest

from economics import Case, SITES
from latency import LUNAR_MS, added_time, exchange_seconds, required_mbps


class LunarTests(unittest.TestCase):
    def test_time_and_bandwidth(self):
        self.assertAlmostEqual(LUNAR_MS, 2564.44076388)
        self.assertAlmostEqual(exchange_seconds(0), .00096)
        self.assertAlmostEqual(exchange_seconds(LUNAR_MS) / .05, 51.30801528)
        self.assertAlmostEqual(exchange_seconds() / .05, .8192)
        self.assertEqual(added_time(10, 0, LUNAR_MS), 0)
        self.assertEqual(round(100 * added_time(3600, 1, LUNAR_MS), 2), .07)
        self.assertEqual(round(10 * added_time(10, 25, LUNAR_MS), 2), 64.14)
        saved = exchange_seconds(LUNAR_MS) - exchange_seconds(LUNAR_MS, mbps=1000)
        self.assertAlmostEqual(25 * saved, .0216)
        full = exchange_seconds(LUNAR_MS, kb=100_000)
        self.assertEqual(round(full, 2), 10.56)
        self.assertEqual(round(exchange_seconds(LUNAR_MS, 100_000, 622), 2), 3.85)
        self.assertEqual(round(required_mbps(3)/1000, 2), 1.84)
        self.assertAlmostEqual(exchange_seconds(LUNAR_MS, 100_000, required_mbps(3)), 3)
        self.assertIsNone(required_mbps(2))

    def test_rover_crop(self):
        full = exchange_seconds(LUNAR_MS, kb=100_000)
        crop = exchange_seconds(LUNAR_MS, kb=1_000)
        self.assertAlmostEqual(full - crop, 7.92)
        self.assertEqual(round(crop, 2), 2.64)
        self.assertGreater(3 - crop, 1 / 3)
        self.assertGreater(full, 3)

    def test_invalid_inputs(self):
        for args in ((0, 1), (1, -1), (1, 2.5), (1, True), (1, 1, -1),
                     (1, 2, 0, -3), (1, 2, 0, 4, 0), (float("nan"), 2),
                     (10, 3, float("inf"))):
            with self.assertRaises(ValueError):
                added_time(*args)

    def test_combined_budget(self):
        site = SITES["reference"]
        for loss, total, remaining in [(0, 1_453_372, 403_372), (.03, 1_138_767, 88_767)]:
            case = Case(loss=loss)
            limit = replace(case, launch=0).evaluate(site)["build_limit"]
            self.assertAlmostEqual(limit, case.evaluate(site)["build_limit"] + case.mass * case.launch)
            self.assertEqual(round(limit), total)
            self.assertEqual(round(limit - case.build), remaining)
            match = replace(case, build=limit, launch=0).evaluate(site)
            self.assertAlmostEqual(match["space"], match["ground"])
