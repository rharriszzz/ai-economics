"""Independent checks of the worked examples, boundaries and SVGs."""

import unittest
from dataclasses import replace
from math import asin, pi
from pathlib import Path
from xml.etree import ElementTree

from figure import bandwidth, sunlight
from economics import Case, SITES, factor
from power import RADIUS, Satellite, blackbody, eclipse_fraction, upgrade_budgets, upgrade_value
from workloads import Training, accepted_share, cache_bytes, cost_with_pauses, max_pause, request_mbps


class PowerTests(unittest.TestCase):
    def test_shadow_geometry(self):
        cutoff = asin(RADIUS / (RADIUS + 575))
        self.assertAlmostEqual(eclipse_fraction(575, 0), cutoff / pi)
        self.assertEqual(eclipse_fraction(575, cutoff + .001), 0)
        self.assertEqual(eclipse_fraction(575, pi / 2), 0)
        sat = Satellite()
        self.assertAlmostEqual(sat.period_minutes, 96.17, places=2)
        self.assertAlmostEqual(sat.balance()["eclipse_minutes"], 21.18, places=2)
        self.assertEqual(sat.balance(pi)["shadow"], 0)
        self.assertEqual(sat.balance(pi)["required_solar_kw"], 190)

    def test_energy_conserved_through_storage(self):
        sat = Satellite()
        row = sat.balance()
        sun_hours = (sat.period_minutes - row["eclipse_minutes"]) / 60
        self.assertAlmostEqual(row["battery_kwh"], 67.08, places=2)
        self.assertAlmostEqual((row["required_solar_kw"] - 190) * sun_hours * .9,
                               row["battery_kwh"])
        self.assertAlmostEqual(row["required_heat_kw"] * sun_hours + row["battery_kwh"],
                               row["required_solar_kw"] * sun_hours)
        ideal = replace(sat, auxiliary_kw=0, efficiency=1).balance()
        self.assertAlmostEqual(ideal["required_solar_kw"], 224.43, places=2)
        self.assertEqual(ideal["required_heat_kw"], 175)

    def test_daylight_priority(self):
        sat = Satellite()
        row = sat.favor_sunlight()
        self.assertEqual(round(row["average_it_kw"], 1), 147.2)
        self.assertEqual(round(row["eclipse_it_kw"], 1), 48.7)
        self.assertEqual(round(row["battery_kwh"], 1), 22.5)
        self.assertEqual(round(sat.balance()["it_kw"], 1), 144.8)
        f = sat.balance()["shadow"]
        self.assertAlmostEqual((row["eclipse_it_kw"] + 15)*f, 20*.9*(1-f))
        ideal = replace(sat, efficiency=1)
        self.assertAlmostEqual(ideal.balance()["it_kw"], ideal.favor_sunlight()["average_it_kw"])
        self.assertAlmostEqual(replace(sat, solar_kw=250).favor_sunlight()["average_it_kw"], 175)
        self.assertIsNone(replace(sat, solar_kw=190).favor_sunlight())
        self.assertIsNone(replace(sat, faces=1).favor_sunlight())
        self.assertEqual(sat.favor_sunlight(pi)["average_it_kw"], 175)

    def test_faces_and_absorbed_heat(self):
        self.assertAlmostEqual(blackbody(50), 618.34, places=2)
        sat = Satellite()
        for c, net, area in [(50, 913, 215), (60, 1057, 185), (70, 1215, 161),
                             (75, 1300, 151), (80, 1388, 141)]:
            panel = replace(sat, panel_c=c)
            self.assertEqual(round(panel.rejection_wm2), net)
            self.assertEqual(round(196000 / panel.rejection_wm2), area)
        for faces, expected in [(1, 135.6), (2, 70.6)]:
            panel = replace(sat, faces=faces)
            temp = panel.balance()["required_c"]
            self.assertAlmostEqual(temp, expected, places=1)
            self.assertAlmostEqual(replace(panel, panel_c=temp).balance()["rejection_kw"],
                                   panel.balance()["required_heat_kw"])

    def test_limiting_subsystem(self):
        sat = Satellite()
        self.assertAlmostEqual(sat.balance()["it_kw"], 144.834, places=3)
        self.assertEqual(replace(sat, solar_kw=250).balance()["it_kw"], 175)
        self.assertLess(replace(sat, solar_kw=420, panel_c=60).balance()["it_kw"], 150)
        self.assertFalse(replace(sat, solar_kw=10).balance()["auxiliary_met"])

    def test_seasonal_energy_deficit(self):
        sat = Satellite()
        year = sat.year()
        self.assertEqual(round(year["average_solar_kw"], 1), 200.3)
        self.assertEqual(round(year["deficit_kwh"]), 43763)
        self.assertAlmostEqual(year["deficit_kwh"], sat.year(14600)["deficit_kwh"], delta=1)
        self.assertEqual(replace(sat, solar_kw=250).year()["deficit_kwh"], 0)
        self.assertEqual(replace(sat, solar_kw=0).year()["deficit_kwh"], 190 * 8766)
        # One sample puts every orbit at the longest eclipse.
        daily = (sat.balance()["battery_kwh"] - sat.favor_sunlight()["battery_kwh"])
        self.assertAlmostEqual(sat.year(1)["deficit_kwh"], daily * 60 * 8766 / sat.period_minutes)

    def test_seasonal_average_and_upgrade_budgets(self):
        sat = Satellite()
        year = sat.year()
        self.assertAlmostEqual(year["it_fraction"], .968985, places=6)
        self.assertAlmostEqual(year["it_fraction"], sat.year(14600)["it_fraction"], places=5)
        self.assertEqual(round(year["shortfall_days"]), 89)
        budget = upgrade_budgets(year["it_fraction"])
        self.assertAlmostEqual(budget["hourly"], 3.357, places=3)
        self.assertEqual(round(budget["vs_curtailed"]), 199172)
        self.assertEqual(round(budget["vs_ground"]), 160757)
        self.assertEqual(upgrade_budgets(1)["vs_curtailed"], 0)

    def test_same_price_different_investment_decisions(self):
        f = Satellite().year()["it_fraction"]
        costs = Case(ground_capacity_kw=250).evaluate(SITES["reference"])
        price = costs['ground']
        v = upgrade_value(f, price)
        self.assertEqual(round(v['extra_hours']), 15649)
        self.assertEqual(round(v['extra_hours']*price), 52227)
        self.assertEqual(round(v['receipts']), 197980)
        self.assertEqual(round(v['gain']), 17980)
        self.assertEqual(round(v['before']), -37224)
        self.assertEqual(round(v['after']), -19243)
        self.assertAlmostEqual(v['gain'], v['after']-v['before'])
        # The old customers get the discount as well as the new ones.
        b = upgrade_budgets(f)
        self.assertAlmostEqual((price - b['hourly'])*504576*f*factor(5,.1), v['before'])
        self.assertAlmostEqual(upgrade_value(f, b['hourly'])['receipts'], b['vs_curtailed'])
        self.assertAlmostEqual(upgrade_value(f, price, cost=b['vs_ground'])['after'], 0)
        self.assertAlmostEqual(upgrade_value(f, price, cost=v['receipts'])['gain'], 0)
        cheaper = upgrade_value(f, Case().evaluate(SITES['reference'])['ground'])
        self.assertGreater(cheaper['gain'], 0)
        self.assertLess(cheaper['after'], v['after'])

    def test_documents_can_wait_only_if_capacity_remains(self):
        f = Satellite().year()["it_fraction"]
        price = Case(ground_capacity_kw=250).evaluate(SITES["reference"])['ground']
        flexible = upgrade_value(f, price, deferred=1)
        self.assertEqual(flexible['receipts'], 0)
        self.assertEqual(round(flexible['before']), 160757)
        self.assertEqual(round(upgrade_value(f, price, deferred=.1)['receipts']), 178182)
        self.assertAlmostEqual(upgrade_value(f, price, deferred=.1)['after'], flexible['after'])
        self.assertAlmostEqual(upgrade_value(.7, price, deferred=1)['extra_hours'], .1*72*8760)
        for args in ((1.01, 2), (.9, -1), (.9, 1, -2), (.9, 1, 0, 2)):
            with self.assertRaises(ValueError):
                upgrade_value(*args)

    def test_invalid_inputs(self):
        for values in (dict(faces=3), dict(emissivity=0), dict(efficiency=1.1),
                       dict(area_m2=-1), dict(panel_c=-300), dict(solar_kw=float("nan"))):
            with self.assertRaises(ValueError):
                Satellite(**values)


class WorkloadTests(unittest.TestCase):
    def test_conversation_handoff(self):
        self.assertEqual(cache_bytes(1), 327_680)
        self.assertEqual(cache_bytes(), 2_684_354_560)
        self.assertEqual(round(cache_bytes()*8/100e9, 3), .215)
        self.assertEqual(round(cache_bytes()*8/100e6), 215)
        self.assertEqual(cache_bytes(0), 0)
        with self.assertRaises(ValueError):
            cache_bytes(-1)

    def test_request_payload(self):
        self.assertEqual(request_mbps(100, 8), 6.4)
        self.assertEqual(request_mbps(100, 4), 3.2)

    def test_refresh_and_price(self):
        seconds = Training().refresh_s(100)
        self.assertEqual(seconds, 11.2)
        self.assertAlmostEqual(max_pause(250, 600), 15.11, places=2)
        self.assertLess(max_pause(175, 600), 0)
        self.assertAlmostEqual(cost_with_pauses(seconds, 600), 3.32, places=2)
        self.assertAlmostEqual(cost_with_pauses(seconds, 60), 4, places=2)
        interval = seconds / max_pause(250, 1)
        self.assertEqual(round(interval), 445)
        self.assertAlmostEqual(cost_with_pauses(seconds, interval), 3.337325, places=6)
        with self.assertRaises(ValueError):
            cost_with_pauses(60, 60)

    def test_price_per_accepted_solution(self):
        refresh = Training().refresh_s(100)
        costs = Case(ground_capacity_kw=250).evaluate(SITES['reference'])
        stop = cost_with_pauses(refresh, 600)
        both = cost_with_pauses(refresh, 600, .01)
        self.assertAlmostEqual(accepted_share(refresh, 600, .01), .97152)
        self.assertAlmostEqual(accepted_share(refresh, 600, .01) * 600, 588.8 - 5.888)
        self.assertAlmostEqual(both * 971.52, costs['space'] * 1000)
        self.assertTrue(stop < costs['ground'] < both)
        self.assertEqual([round(v*1000) for v in (stop, costs['ground'], both)], [3315, 3337, 3349])
        limit = 1 - stop / costs['ground']
        self.assertEqual(round(100*limit, 3), .664)
        self.assertAlmostEqual(cost_with_pauses(refresh, 600, limit), costs['ground'])
        self.assertLess(cost_with_pauses(0, 600, .01), costs['ground'])
        for args in ((0, 600, 1), (12, 11, .05)):
            self.assertEqual(accepted_share(*args), 0)
            with self.assertRaises(ValueError):
                cost_with_pauses(*args)
        for args in ((-1, 600), (0, 0), (5, 10, 1.1), (0, 600, float('nan'))):
            with self.assertRaises(ValueError):
                accepted_share(*args)

    def test_serial_copies_and_rounds(self):
        ring = Training()
        self.assertEqual(ring.separate_copies_s(100), 37*60 + 20)
        self.assertAlmostEqual(ring.ring_light_s(100), 39800/299792.458)
        self.assertEqual(round(ring.ring_light_s(.2)*1000, 2), .27)
        self.assertEqual(round(ring.ring_light_s(100)*1000), 133)
        self.assertAlmostEqual(replace(ring, replicas=2).ring_light_s(1), 2/299792.458)
        with self.assertRaises(ValueError):
            ring.ring_light_s(-5)

    def test_ring_traffic_and_compute(self):
        ring = Training()
        self.assertAlmostEqual(ring.sent_gb, 278.6)
        self.assertAlmostEqual(ring.compute_s, 6 * 70e9 * 20000 / 36e15)
        self.assertAlmostEqual(ring.step(1)["send_s"], 2.2288)
        self.assertAlmostEqual(ring.step(10)["serial_fraction"], .51146, places=5)
        self.assertAlmostEqual(ring.step(1)["ideal_fraction"], .10469, places=5)
        self.assertAlmostEqual(ring.equal_time_tbps, 9.552)
        self.assertAlmostEqual(replace(ring, million_tokens=8).equal_time_tbps, 4.776)
        self.assertEqual(replace(ring, replicas=2).sent_gb, ring.model_gb)

    def test_equal_time_boundary(self):
        ring = Training()
        at_limit = ring.step(ring.equal_time_tbps)
        self.assertAlmostEqual(at_limit["serial_fraction"], .5)
        self.assertAlmostEqual(at_limit["ideal_fraction"], 1)
        with self.assertRaises(ValueError):
            ring.step(0)
        with self.assertRaises(ValueError):
            Training(replicas=1)


class FigureTests(unittest.TestCase):
    def test_article_charts(self):
        for filename, generator in (("sunlight.svg", sunlight), ("bandwidth.svg", bandwidth)):
            svg = Path(__file__).with_name(filename).read_text(encoding="utf-8")
            self.assertEqual(ElementTree.fromstring(svg).tag, "{http://www.w3.org/2000/svg}svg")
            self.assertEqual(svg, generator())
