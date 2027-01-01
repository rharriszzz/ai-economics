"""Checks for the article, the timing experiment and the interactive price test."""
import json
from pathlib import Path
import re
import subprocess
import unittest
from xml.etree import ElementTree

import bibtexparser
import rispy

from arrivals import load, measure, episodes, MINUTES
from market import added_time, Booking, practice, orders, Run, GROUND, SPACE, HOURS, LUNAR_MS
from rush_chart import chart

ROOT = Path(__file__).resolve().parent


class Study(unittest.TestCase):
    def test_common_baseline(self):
        self.assertAlmostEqual(GROUND, Run().economics()['ground'])
        self.assertAlmostEqual(GROUND, 3.11649756)
        self.assertAlmostEqual(SPACE, 3.27094427)
        self.assertEqual([round(v) for v in orders().values()], [248049,301916,274176,31933])

    def test_orders(self):
        for calls, hours, space, ground in [(1,437.75,5.59,3.12),(146,401.5,6.10,3.40),
                                             (438,328.5,7.45,4.16)]:
            b = Booking(calls,438*60/calls)
            self.assertEqual(hours, b.price()['accepted'])
            self.assertEqual(round(b.price()['floor'],2),space)
            self.assertEqual(round(b.price(GROUND*.8*HOURS)['floor'],2),ground)
        self.assertIsNone(Booking(1752,15).price()['floor'])
        self.assertIsNone(Booking(latest=14).price()['floor'])
        self.assertIsNone(Booking(delivered=0).price()['floor'])
        with self.assertRaises(ValueError):
            Booking(calls=8760,notice=15).price()
        with self.assertRaises(ValueError):
            Booking(ordinary=1.1).price()

    def test_calendar(self):
        b = Booking(1,21*24*60,notice=1440)
        self.assertEqual(b.price()['occupied'],504.25)
        self.assertEqual(b.price()['accepted'],504)
        self.assertEqual(round(b.price()['floor'],2),4.86)
        self.assertEqual(round(b.price(GROUND*.8*HOURS)['floor'],2),2.71)
        rate = b.price()['floor']/.5
        penalty = 50_000/(504*64)
        self.assertLess(7.69+penalty,rate)
        self.assertLess(rate,7.69+2*penalty)
        self.assertEqual(round(rate,2),9.71)
        # A fully booked seller cannot lose full-price demand for free.
        self.assertAlmostEqual(Booking(ordinary=1, setup=0, rate=5).price()['floor'],5)
        self.assertAlmostEqual(Booking(ordinary=1, notice=15, rate=5).price()['floor'],6.25)
        self.assertEqual(round(Booking(1,438*60,rate=2).price()['floor'],2),22.35)
        self.assertEqual(round(Booking(1,438*60,ordinary=0).price()['floor'],2),52.36)

    def test_scarcity(self):
        gap = (SPACE-GROUND)*.8*HOURS
        self.assertEqual(round(72*gap),77930)
        self.assertEqual([round(GROUND+gap/h,2) for h in (24,168,504)],[48.21,9.56,5.26])
        self.assertTrue(236 < gap/(7.69-GROUND) < 237)

    def test_round_trips(self):
        self.assertEqual([round(100*added_time(c,n),2) for c,n in
                          [(.2,1),(10,1),(10,25),(10,100)]],[20.48,.41,10.24,40.96])
        self.assertLess(added_time(.82,1),.05)
        self.assertGreater(added_time(.81,1),.05)
        page = (ROOT/'dist/index.html').read_text()
        for seconds, trips in ((.2, 1), (10, 1), (10, 25), (10, 100)):
            self.assertIn(f'{added_time(seconds, trips, LUNAR_MS):,.2%}', page)
        self.assertIn('lunarlink.html#delay', page)

    def test_rl(self):
        self.assertAlmostEqual(practice(600,gbps=8,rejected=.2),.61333333333)
        self.assertEqual(practice(60,gbps=8),0)
        self.assertAlmostEqual(practice(60),(60-11.2)/60)

    def test_trace(self):
        data = load()
        self.assertEqual(len(data), MINUTES)
        calls = [int(r['requests']) for r in data]
        tokens = [int(r['output_tokens']) for r in data]
        self.assertEqual(sum(calls),27303999)
        self.assertEqual(episodes([1,2,3,1,2],1),[[1,2],[1]])
        for series,p,expected in [(calls,90,(3743,244,13,353724,153708)),
                                  (calls,95,(4024,133,5,152726,32540)),
                                  (tokens,90,(386013,301,11,31172082,7114860)),
                                  (tokens,95,(413505,191,2,10733082,136654))]:
            result = measure(series,p)
            self.assertEqual(tuple(result[k] for k in ('threshold','runs','over_delay','excess','remaining')),expected)
        self.assertEqual(measure(calls,90)['median'],2)

    def test_browser_math(self):
        examples = [Booking(),Booking(latest=5),Booking(1,30240,notice=1440),
                    Booking(rate=2),Booking(extra=500,delivered=.9),Booking(ordinary=1,notice=15),
                    Booking(1752,15),Booking(1,180,ordinary=0),Booking(delivered=0)]
        inputs = [dict(vars(b),ordinary=b.ordinary*100,delivered=b.delivered*100) for b in examples]
        js = (ROOT/'price.js').read_text() + '\nconsole.log(JSON.stringify(' + json.dumps(inputs)
        js += '.map(b=>quote(b,' + str(SPACE*.8*HOURS) + '))));'
        results = json.loads(subprocess.check_output(['node','-e',js]))
        for b, got in zip(examples,results,strict=True):
            expected = b.price()
            if expected['floor'] is None:
                self.assertIn('error',got)
            else:
                for key,value in expected.items():
                    self.assertAlmostEqual(got[key],value)

    def test_public_article(self):
        out = ROOT/'dist'
        page = (out/'index.html').read_text()
        self.assertEqual(page.count('<section '),8)
        self.assertIn('id="calculate"',page)
        self.assertNotIn('/* LOGIC */',page)
        self.assertIn('How much of the rush is left?',page)
        self.assertIn(chart(), page)
        ElementTree.fromstring(chart())
        for p in (ROOT,out):
            self.assertEqual(chart(),(p/'rush.svg').read_text())
        for name in ['minutes.csv','article.bib','references.bib','capacity.pdf']:
            self.assertEqual((ROOT/name).read_bytes(),(out/name).read_bytes())
        self.assertTrue((out/'capacity.pdf').read_bytes().startswith(b'%PDF-'))
        self.assertNotIn('file://',page)

    def test_references(self):
        page = (ROOT/'dist/index.html').read_text().split('<main>')[1].split('</main>')[0]
        for label,n in [('references',22),('article',1)]:
            bib = bibtexparser.loads((ROOT/(label+'.bib')).read_text()).entries
            ris = rispy.loads((ROOT/'dist'/(label+'.ris')).read_text())
            self.assertEqual(len(bib),n)
            self.assertEqual(len(set(a['ID'] for a in bib)),n)
            for a,b in zip(bib,ris,strict=True):
                self.assertEqual(b['id'],a['ID'])
                self.assertEqual(b['urls'],[a['url']])
                if label=='references':
                    self.assertIn(a['url'],page)
            if label=='references':
                self.assertEqual(set(re.findall(r'href="(https://[^"]+)"',page)) -
                                 {r['url'] for r in bib},
                                 {'https://github.com/rharriszzz/ai-economics/blob/main/capacity/METHODS.md',
                                  'https://rharriszzz.github.io/ai-economics/capacity/#sources'})
