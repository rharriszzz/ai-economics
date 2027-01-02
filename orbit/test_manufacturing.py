"""Cross-check the cost model, production article, chart and observation note."""
from dataclasses import replace
from math import log, log2
from pathlib import Path
import unittest
from xml.etree import ElementTree

from check_papers import power_and_cooling
from economics import Case
from figure import scale
from manufacturing import Run
from observation_power import alert_times, compare, mean_wait, timely_share
from power import Satellite


class ManufacturingTests(unittest.TestCase):
    def test_prices_from_table_iv(self):
        for temperature, total in [(60, 1278432), (75, 1133350), (80, 1093175)]:
            prices = power_and_cooling(temperature)
            self.assertEqual(prices["solar"], 500000)
            self.assertEqual(prices["panel"] + prices["loop"], 4200)
            self.assertAlmostEqual(prices["mass"], 4.2)
            self.assertEqual(round(prices["total"]), total)

    def test_last_average_and_cost_per_hour(self):
        cases = [(0, 1278432, 1278432, 3.5295), (.05, 931605, 1004635, 3.3864),
                 (.10, 667349, 783788, 3.2709), (.15, 469020, 607231, 3.1786),
                 (.20, 322657, 467415, 3.1055)]
        for rate, end, mean, hourly in cases:
            with self.subTest(rate=rate):
                run = Run(reduction=rate)
                self.assertEqual(round(run.components(False)), end)
                self.assertEqual(round(run.components()), mean)
                self.assertEqual(round(run.economics()["space"], 4), hourly)
                self.assertLessEqual(run.components(False), run.components())
                self.assertLessEqual(run.components(), run.subtotal)

    def test_compare_integral_to_individual_units(self):
        for rate in (.05, .10, .15, .20):
            run = Run(reduction=rate)
            total = run.start + sum((1-rate)**log2(i/run.start)
                                    for i in range(run.start+1, run.units+1))
            exact = run.subtotal * total / run.units
            self.assertLess(abs(run.components() - exact), 1.0)

    def test_parity_thresholds_and_reversal(self):
        for kw, launch, loss, budget, pct in [
                (175, 200, 0, 788372, 19.17), (250, 200, 0, 1210757, 6.99),
                (175, 100, 0, 1120872, 9.08), (175, 200, .03, 473767, 38.26)]:
            case = Case(ground_capacity_kw=kw, launch=launch, loss=loss)
            limit = Run().economics(case)["build_limit"]
            self.assertEqual(round(limit), budget)
            rate = Run().required_reduction(limit)
            self.assertEqual(round(rate*100, 2), pct)
            tie = Run(reduction=rate).economics(case)
            self.assertAlmostEqual(tie["ground"], tie["space"])
        self.assertEqual(round(Run().economics()["launch_limit"], 2), 111.15)

    def test_floor_short_runs_and_development(self):
        self.assertEqual(Run(units=1000).components(), Run().subtotal)
        self.assertEqual(Run(fixed_share=1).components(), Run().subtotal)
        self.assertEqual(round(Run(fixed_share=.25).required_reduction(788372)*100, 2), 33.52)
        self.assertIsNone(Run(fixed_share=.25).required_reduction(473767))
        self.assertIsNone(Run(units=1000).required_reduction(1000000))
        self.assertEqual(Run().required_reduction(2000000), 0)
        self.assertAlmostEqual(Run(development=1e9).build() - Run().build(), 1000)
        run = Run(reduction=.50, units=27776)
        self.assertAlmostEqual(run.components(), run.subtotal * (1+log(2))/2)
        self.assertAlmostEqual(run.components(False), run.subtotal/2)

    def test_output_needed_from_second_design(self):
        run = Run()
        gains = run.redesign_gain(1)
        self.assertEqual(round(gains["second_half_extra"]), 168_517)
        self.assertEqual(round(100*gains["vs_earth"], 2), 1.58)
        self.assertEqual(round(100*gains["vs_old"], 2), 2.89)
        base = run.economics(Case(launch=100))
        half = replace(run, units=500_000).economics(Case(launch=100))
        self.assertAlmostEqual(half["space"] / (1 + gains["vs_earth"]/2), base["ground"])
        self.assertAlmostEqual(half["space"] / (1 + gains["vs_old"]),
                               2*base["space"] - half["space"])
        self.assertEqual(run.redesign_gain(0)["vs_old"], 0)
        # Sunk development changes the full-program comparison only.
        sunk = replace(run, development=1e9).redesign_gain(1)
        self.assertAlmostEqual(sunk["vs_old"], gains["vs_old"])
        self.assertGreater(sunk["vs_earth"], gains["vs_earth"])
        self.assertAlmostEqual(run.redesign_gain(.5)["vs_old"], gains["vs_old"]/2)
        with self.assertRaises(ValueError):
            run.redesign_gain(1, launch=-1)

    def test_two_percent_is_better_than_earth_but_worse_than_continuing(self):
        run = Run()
        comparison = run.redesign_gain(1)
        old = comparison['remaining_old']
        new = comparison['remaining_new']
        earth = comparison['ground_value']
        program = comparison['revised_average']
        self.assertEqual([round(v) for v in (earth, program/1.01, old, new/1.02)],
                         [5961050, 5948737, 5839707, 5890416])
        self.assertTrue(old < new/1.02 < program/1.01 < earth)
        self.assertLess(new/1.03, old)
        self.assertAlmostEqual(program/(1+comparison['vs_earth']/2), earth)
        self.assertAlmostEqual(new/(1+comparison['vs_old']), old)
        self.assertAlmostEqual(earth*comparison['vs_fixed_price'], new-old)
        self.assertEqual(round(100*comparison['vs_fixed_price'], 2), 2.83)
        self.assertEqual(round(.02*earth), 119221)
        self.assertEqual(round((new-old)-.02*earth), 49296)
        # At 2.85%, a fixed number of vehicles earns more but costs more per answer.
        self.assertLess(new-old, .0285*earth)
        self.assertGreater(new/1.0285, old)

    def test_redesign(self):
        run = Run()
        first = replace(run, units=500_000).build()
        self.assertAlmostEqual(run.redesign(1), first)
        self.assertEqual(round(first), 1_168_047)
        self.assertEqual(round(2*run.build() - first), 999_530)
        self.assertEqual(round(first - run.build()), 84_259)
        self.assertEqual(run.redesign(0), run.build())
        limit = run.economics(Case(launch=100))["build_limit"]
        share = (limit-run.build()) / (first-run.build())
        self.assertEqual(round(share*100, 2), 44.01)
        self.assertAlmostEqual(run.redesign(share), limit)
        solar = power_and_cooling()["solar"] / run.subtotal
        self.assertEqual(round(run.redesign(solar)), 1_116_742)
        self.assertEqual(round(run.redesign(1-solar)), 1_135_093)
        self.assertAlmostEqual(replace(run, development=1e9).redesign(1), first+1000)
        self.assertEqual(replace(run, reduction=0).redesign(.5), run.subtotal+run.other)
        with self.assertRaises(ValueError):
            replace(run, units=5).redesign(.5)

    def test_sales(self):
        for case, npv in [(Case(), 438124), (Case(utilization=.7), -398700),
                          (Case(decline=.1), -663916)]:
            result = Run().economics(case)
            self.assertEqual(round(result["net_present_value"]), npv)
            sold = result["first_price"] * case.utilization / case.price
            tie = Run().economics(replace(case, utilization=sold))
            self.assertAlmostEqual(tie["net_present_value"], 0)

    def test_slow_sales_can_erase_factory_savings(self):
        run = Run()
        early, flat, late = (.5, .8, .8, .8, .8), (.74,)*5, (.8, .8, .8, .8, .5)
        for calendar in (early, flat, late):
            self.assertAlmostEqual(sum(calendar)*72*8760, 2333664)
        self.assertEqual([round(run.sales_value(v)) for v in (early, flat, late)],
                         [-163927, -63970, 26915])
        normal = run.economics()['net_present_value']
        missing = (504576 - .50*8760*72)*3.50
        self.assertAlmostEqual(normal-run.sales_value(early), missing/1.1)
        self.assertAlmostEqual(normal-run.sales_value(late), missing/1.1**5)
        for case in (Case(), Case(loss=.03), Case(years=3, decline=.1, premium=50000)):
            self.assertAlmostEqual(run.sales_value([case.utilization]*case.years, case),
                                   run.economics(case)['net_present_value'])
        for values in ([.8]*4, [1.1]*5, [float('nan')]*5):
            with self.assertRaises(ValueError):
                run.sales_value(values)

    def test_inputs(self):
        for inputs in (dict(units=0), dict(start=-1), dict(units=1.5), dict(reduction=1),
                       dict(fixed_share=2), dict(other=-5), dict(subtotal=float("nan"))):
            with self.assertRaises(ValueError):
                Run(**inputs)

    def test_scale_chart(self):
        svg = scale()
        ElementTree.fromstring(svg)
        self.assertEqual(Path(__file__).with_name("scale.svg").read_text(encoding="utf-8"), svg)


class MissionTests(unittest.TestCase):
    def test_message_before_a_decision(self):
        for gaps, process, minutes in [((60,), 17, 13), ((60,), 10.2, 19.8),
                                       ((30, 30), 17, 26), ((5, 55), 17, 18)]:
            self.assertAlmostEqual(timely_share(30, process, *gaps), minutes/60)
            # Replay one hour at 6-second resolution, ignitions at bin midpoints.
            successes = 0
            for gap in gaps:
                successes += sum((i+.5)/10 + process <= 30 for i in range(10*gap))
            self.assertAlmostEqual(successes/600, minutes/60)
        self.assertEqual(timely_share(15, 17, 30, 30), 0)
        self.assertAlmostEqual(timely_share(15, 10.2, 60), .08)
        self.assertEqual(timely_share(30, 17, 0, 60), 13/60)
        self.assertEqual(timely_share(100, 17, 60), 1)
        for args in ((-1, 17, 60), (30, 17), (30, 17, 0), (30, 17, float('inf'))):
            with self.assertRaises(ValueError):
                timely_share(*args)

    def test_morning_orbit_and_camera_costs(self):
        before, after = (compare(575, 97.7, 22.5, kw)['annual_fraction'] for kw in (0, 1))
        sales = 504576*3.50
        self.assertEqual(round((1-before)*sales), 362794)
        self.assertEqual(round((before-after)*sales), 10092)
        self.assertEqual(round((.8-after)*72*8760*3.50), 24603)

    def test_view_spacing(self):
        self.assertEqual(mean_wait(60), mean_wait(0, 60))
        self.assertEqual(mean_wait(30, 30), 15)
        self.assertEqual(round(mean_wait(5, 55), 1), 25.4)
        self.assertEqual(round(mean_wait(5, 55) + 17, 1), 42.4)
        self.assertLess(mean_wait(30, 30) + 17, alert_times()["faster"])
        self.assertGreater(mean_wait(5, 55) + 17, alert_times()["faster"])
        for gaps in ((), (0, 0), (-1, 60), (4, float('inf'))):
            with self.assertRaises(ValueError):
                mean_wait(*gaps)

    def test_alert_chain(self):
        self.assertEqual(alert_times(), dict(baseline=47, faster=40.2, extra_view=32,
                                             equal_gap=4 * .4 * 17))
        tie = alert_times(gap=27.2)
        self.assertAlmostEqual(tie["faster"], tie["extra_view"])
        frequent = alert_times(gap=5)
        self.assertEqual(60 * (frequent["baseline"] - frequent["extra_view"]), 75)
        morning = compare(575, 97.7, 22.5, 1)
        self.assertEqual(round((morning["solar_kw"]-250)/.25), 248)
        continuous = 175 - morning["compute_kw"]
        self.assertEqual(round(continuous), 38)
        self.assertEqual(round(continuous*(1/.25-1)), 114)
        self.assertAlmostEqual(continuous, 191 * (1 - 250/morning["solar_kw"]))

    def test_dawn_dusk_against_part_two(self):
        base = compare(575, 97.7, 18, 0)
        self.assertAlmostEqual(base["solar_kw"], Satellite().balance()["required_solar_kw"])
        self.assertEqual(base["annual_fraction"], 1)
        self.assertEqual(round(compare(575, 97.7, 18, 1)["compute_kw"], 1), 174.3)
        fire = compare(575, 97.7, 18, 1)
        self.assertEqual(round((1-fire["annual_fraction"])*72*8760*.8*3.5), 216)

    def test_orbits_and_displaced_work(self):
        for args, solar, battery, it in [
                ((693, 98.18, 18, 3.87), 245.1, 61.2, 175),
                ((575, 97.7, 22.5, 1), 312., 111.2, 137.),
                ((786, 98.62, 22.5, 1), 301.4, 109.6, 142.4),
                ((35786, 0, None, 1), 202.2, 229.2, 175)]:
            geo = args[2] is None
            result = compare(*args, geo=geo)
            self.assertEqual(round(result["solar_kw"], 1), solar)
            self.assertEqual(round(result["battery_kwh"], 1), battery)
            self.assertEqual(round(result["compute_kw"], 1), it)
            self.assertEqual(result["annual_fraction"] is None, geo)
        served = compare(575, 97.7, 22.5, 1)["annual_fraction"]
        self.assertEqual(round((1-served)*504576*3.5), 372886)
        with self.assertRaises(ValueError):
            compare(575, 97.7, 18, 5, array_kw=0)
