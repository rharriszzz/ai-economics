"""Numerical checks for the Earth–Moon timing and delivery comparisons."""
from dataclasses import replace
import unittest

from economics import Case, SITES
from latency import LUNAR_MS, added_time, exchange_seconds, relay_contract, required_mbps


class LunarTests(unittest.TestCase):
    def test_university_and_relay_operator(self):
        dozen = relay_contract()
        self.assertEqual(dozen['ceiling'], 450000)
        self.assertEqual(dozen['benefit'], 50000)
        self.assertEqual(dozen['contribution'], 350000)
        self.assertEqual(dozen['balance'], -2800000)
        self.assertEqual(round(dozen['required_fee']), 633333)
        self.assertEqual(dozen['required_teams'], 20)
        self.assertLess(relay_contract(19)['balance'], 0)
        self.assertEqual(relay_contract(20)['balance'], 0)
        self.assertEqual(relay_contract(20)['required_fee'], 400000)
        self.assertLess(relay_contract(fee=dozen['ceiling'])['balance'], 0)
        self.assertEqual(relay_contract(fee=dozen['ceiling'])['required_teams'], 18)
        self.assertLess(relay_contract(science=100000)['benefit'], 0)
        self.assertEqual(relay_contract(science=500000)['ceiling'], 600000)
        self.assertIsNone(relay_contract(fee=50000)['required_teams'])
        self.assertEqual(relay_contract(annual=0, fee=0)['required_teams'], 0)
        for values in (dict(teams=0), dict(teams=1.5), dict(fee=-1), dict(extra=float('nan'))):
            with self.assertRaises(ValueError):
                relay_contract(**values)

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
