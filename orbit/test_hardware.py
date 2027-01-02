"""Numerical checks for the space hardware article and its illustrations."""

import json
import shutil
import subprocess
import unittest
from dataclasses import replace
from pathlib import Path
from xml.etree import ElementTree

from figure import hardware
from hardware import Design, SELECTIVE, STANDARD, Study, panel_area


class DesignTests(unittest.TestCase):
    study = Study()
    candidate = Design()

    def ceiling(self, design):
        return self.study.limits(design, self.study.rate(STANDARD))["premium"]

    def test_discounted_output_by_year(self):
        cost = 6090000 + sum(35000 / 1.1**i for i in range(1, 6))
        hours = sum(504576 * .97**i / 1.1**(i+1) for i in range(5))
        self.assertAlmostEqual(self.study.cost, cost)
        self.assertAlmostEqual(self.study.hours(STANDARD), hours)
        self.assertAlmostEqual(self.study.rate(STANDARD), cost / hours)
        self.assertAlmostEqual(hours / self.study.hours(Design(speed=1)), .947223, places=6)
        self.assertAlmostEqual(self.ceiling(STANDARD), 0)

    def test_pricing_the_last_year(self):
        def proceeds(speed, retention, years=5):
            return sum(100*speed*retention**t / 1.1**(t+1) for t in range(years))
        standard, custom, healthy = proceeds(1, .97), proceeds(.95, 1), proceeds(1, 1)
        self.assertLess(proceeds(.95, 1, 4), proceeds(1, .97, 4))
        self.assertGreater(custom, standard)
        self.assertEqual([round(x, 2) for x in (standard, custom, healthy)],
                         [359.07, 360.12, 379.08])
        self.assertEqual(round(100*standard/healthy, 2), 94.72)
        extra = self.study.cost*(custom/standard - 1)
        self.assertEqual(round(extra), 18242)
        self.assertAlmostEqual(extra, self.ceiling(Design(panel_c=60)))
        self.assertAlmostEqual(extra + self.study.savings(self.candidate), self.ceiling(self.candidate))

    def test_one_allowance_for_cooling_and_retries(self):
        d = self.candidate
        rerun = replace(d, speed=d.speed*(1 - 2/3600))
        cooler = replace(d, cool_share=.05)
        room = self.ceiling(d) - d.premium
        time = self.ceiling(d) - self.ceiling(rerun)
        area = self.ceiling(d) - self.ceiling(cooler)
        self.assertEqual([round(x) for x in (room, time, area)], [6460, 3467, 4411])
        self.assertTrue(max(time, area) < room < time + area)
        together = replace(cooler, speed=rerun.speed)
        self.assertAlmostEqual(self.ceiling(together) - d.premium, room-time-area)
        self.assertGreater(self.study.rate(together), self.study.rate(STANDARD))

    def test_retries_versus_permanent_loss(self):
        target = self.study.rate(STANDARD)
        limit = self.study.limits(self.candidate, target)
        fraction = self.study.retry_share(self.candidate, target)
        self.assertEqual(round(3600*fraction, 1), 3.7)
        self.assertEqual(round(100*limit["loss"], 3), .057)
        self.assertAlmostEqual(self.study.rate(self.candidate)/(1-fraction), target)
        self.assertGreater(self.study.rate(self.candidate)/(1-4/3600), target)
        self.assertLess(self.study.retry_share(self.candidate, target/2), 0)
        for value in (0, -1, float("inf"), float("nan")):
            with self.assertRaises(ValueError):
                self.study.retry_share(self.candidate, value)

    def test_radiator_and_memory_loop(self):
        self.assertAlmostEqual(panel_area(60), 185.341, places=3)
        self.assertAlmostEqual(panel_area(80), 141.232, places=3)
        self.assertEqual(round(self.study.savings(self.candidate)), 88217)
        split = Design(cool_share=.25)
        self.assertAlmostEqual(split.area, 152.26, places=2)
        self.assertAlmostEqual(self.study.savings(split), .75 * self.study.savings(self.candidate))
        self.assertEqual(round(self.ceiling(split)), 84405)
        self.assertEqual(self.study.savings(Design(cool_share=1)), 0)
        self.assertLess(self.study.savings(Design(panel_c=50)), 0)

    def test_quote_reversals(self):
        self.assertEqual(round(self.ceiling(Design(panel_c=60))), 18242)
        self.assertEqual(round(self.ceiling(self.candidate)), 106460)
        self.assertEqual(round(self.ceiling(Design(loss=.01))), -5440)
        self.assertLess(self.study.rate(self.candidate), self.study.rate(STANDARD))
        self.assertGreater(self.study.rate(Design(cool_share=.25)), self.study.rate(STANDARD))
        self.assertGreater(self.study.rate(self.candidate), self.study.rate(SELECTIVE))
        self.assertLess(self.study.rate(Design(speed=.98)), self.study.rate(SELECTIVE))
        self.assertGreater(self.study.rate(Design(speed=.98)), self.study.alternatives()["Earth, 175 kW"])
        self.assertLess(self.study.rate(Design(speed=.98)), self.study.alternatives()["Earth, 250 kW"])

    def test_equal_reliability(self):
        study = Study(standard_loss=0, per_m2=0)
        limit = study.limits(self.candidate, study.alternatives()["Standard in orbit"])
        self.assertAlmostEqual(limit["premium"], -.05 * study.cost)
        self.assertEqual(round(limit["premium"]), -311134)

    def test_each_threshold_reproduces_parity(self):
        speeds = {}
        for name, rate in self.study.alternatives().items():
            caps = self.study.limits(self.candidate, rate)
            speeds[name] = round(100 * caps["speed"], 2)
            for field, value in caps.items():
                if value is None:
                    self.assertEqual(field, "loss")
                    self.assertGreater(self.study.rate(Design(loss=0)), rate)
                else:
                    at_limit = replace(self.candidate, **{field: value})
                    self.assertAlmostEqual(self.study.rate(at_limit), rate)
        self.assertEqual(speeds, {"Standard in orbit": 94.90, "Selective protection": 96.63,
                                  "Earth, 250 kW": 97.67, "Earth, 175 kW": 104.59})

    def test_loss_solver_bounds(self):
        rate = self.study.rate(STANDARD)
        ceiling = self.study.limits(self.candidate, rate)["loss"]
        self.assertAlmostEqual(ceiling * 100, .057, places=3)
        self.assertAlmostEqual(self.study.limits(self.candidate, self.study.rate(self.candidate))["loss"], 0)
        self.assertIsNone(self.study.limits(self.candidate, 1)["loss"])
        self.assertEqual(self.study.limits(self.candidate, 20)["loss"], 1)

    def test_heat_left_on_cool_panel(self):
        quote = Design()
        for per_m2, rival, expected in ((2000, "Standard in orbit", 7.32),
                                        (5040, "Selective protection", 12.94)):
            study = Study(per_m2=per_m2)
            target = study.alternatives()[rival]
            cap = study.limits(quote, target)["premium"]
            share = (cap - quote.premium) / study.savings(quote)
            self.assertEqual(round(100*share, 2), expected)
            self.assertAlmostEqual(study.rate(replace(quote, cool_share=share)), target)
            self.assertGreater(study.rate(replace(quote, cool_share=.13)), target)

    def test_invalid_inputs(self):
        for arg in (dict(speed=0), dict(loss=-.01), dict(panel_c=-100),
                    dict(cool_share=1.01), dict(premium=float("nan"))):
            with self.assertRaises(ValueError):
                Design(**arg)
        with self.assertRaises(ValueError):
            Study(per_m2=-1)
        with self.assertRaises(ValueError):
            Study(standard_loss=2)
        with self.assertRaises(ValueError):
            self.study.rate(Design(premium=-5e6))

    def test_chart(self):
        svg = Path(__file__).with_name("hardware.svg").read_text(encoding="utf-8")
        self.assertEqual(ElementTree.fromstring(svg).tag, "{http://www.w3.org/2000/svg}svg")
        self.assertEqual(svg, hardware())

    @unittest.skipUnless(shutil.which("node"), "Optional cross-check requires Node.js")
    def test_offline_calculator(self):
        page = Path(__file__).with_name("hardware.html").read_text(encoding="utf-8")
        script = page.split("<script>")[1].split("const el =")[0]
        scenarios = [
            (self.candidate, self.study), (Design(speed=.98), self.study),
            (Design(cool_share=.25), self.study), (Design(loss=.01), self.study),
            (Design(.8, .08, 60, -500000, .5), Study(0, 0)),
            (Design(1.1, .03, 90, 500000, .1), Study(.08, 8000)),
        ]
        inputs = [dict(speed=d.speed*100, loss=d.loss*100, temperature=d.panel_c,
                       cool=d.cool_share*100, premium=d.premium,
                       standard=s.standard_loss*100, saving=s.per_m2) for d, s in scenarios]
        script += "console.log(JSON.stringify(" + json.dumps(inputs) + ".map(evaluate)))"
        output = json.loads(subprocess.check_output(["node", "-e", script]))
        self.assertEqual(len(output), len(scenarios))
        for (design, study), result in zip(scenarios, output):
            self.assertAlmostEqual(study.rate(design), result["price"])
            self.assertAlmostEqual(study.savings(design), result["saved"])
            self.assertAlmostEqual(design.area, result["area"])
            self.assertEqual(len(result["rows"]), len(study.alternatives()))
            for row, rate in zip(result["rows"], study.alternatives().values()):
                self.assertAlmostEqual(row["rate"], rate)
                limit = study.limits(design, rate)
                self.assertAlmostEqual(row["premium"], limit["premium"])
                self.assertAlmostEqual(row["speed"], limit["speed"] * 100)
