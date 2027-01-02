"""Checks for the article, the timing experiment and the interactive price test."""
import json
from pathlib import Path
import re
import subprocess
import unittest
from xml.etree import ElementTree

import bibtexparser
import rispy

from arrivals import dispatch, duration_groups, load, measure, episodes, MINUTES
from market import added_time, Booking, practice, orders, single_order, Run, GROUND, SPACE, HOURS, LUNAR_MS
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

    def test_same_bid_different_calendars(self):
        for share, lost, effect, balance, floor in [
                (.75, 0, 2520, 73, 4.86), (.8, 504, 949, -133, 5.26),
                (.8, 0, 2520, 1438, 2.15)]:
            b = Booking(1, 30240, notice=1440, ordinary=share, displaced=lost)
            terms = b.price()
            self.assertAlmostEqual(terms['incremental'], lost*GROUND)
            self.assertAlmostEqual(terms['sold'], share*HOURS-lost)
            self.assertAlmostEqual(b.offer(GROUND*lost/504)['gain'], 0)
            self.assertAlmostEqual(b.offer(terms['floor'])['after'], 0)
            self.assertEqual(round(terms['floor'], 2), floor)
            self.assertEqual(round(b.offer(5)['gain']), effect)
            self.assertEqual(round(b.offer(5)['after']), balance)
            fee = Booking(1, 30240, notice=1440, ordinary=share, displaced=lost, extra=1000)
            self.assertEqual(round(fee.offer(5)['gain']), effect-1000)
        # Conflicts already forced by the length of the year count only once.
        full = Booking(1, 30240, notice=1440, ordinary=1, displaced=504)
        self.assertAlmostEqual(full.price()['incremental'], 504.25*GROUND)
        self.assertAlmostEqual(full.offer(full.price()['floor'])['gain'], 0)
        self.assertGreater(full.offer(full.price()['floor'])['after'], 0)
        for bad in (Booking(displaced=439), Booking(ordinary=0, displaced=1),
                    Booking(displaced=-1), Booking(displaced=float("nan"))):
            with self.assertRaises(ValueError):
                bad.price()

    def test_selling_part_of_the_satellite(self):
        b = Booking(1, 30240, notice=1440)
        fleet = b.offer(5, 64, 72)
        self.assertEqual(round(fleet['before']), -176212)
        self.assertEqual(fleet['gain'], 161280)
        self.assertEqual(round(fleet['after']), -14932)
        self.assertEqual(round(fleet['recovery_price'], 2), 5.46)
        self.assertAlmostEqual(b.offer(fleet['recovery_price'], 64, 72)['after'], 0)
        fixed = Booking(1, 30240, notice=1440, ordinary=.80, displaced=504)
        for count in (1, 2):
            self.assertAlmostEqual(fixed.offer(7.69, 64, count*72)['after'],
                                   single_order(count)['balance'])
        for args in ((5, 0, 72), (5, 73, 72), (-1, 1, 1)):
            with self.assertRaises(ValueError):
                b.offer(*args)

    def test_scarcity(self):
        gap = (SPACE-GROUND)*.8*HOURS
        self.assertEqual(round(72*gap),77930)
        self.assertEqual([round(GROUND+gap/h,2) for h in (24,168,504)],[48.21,9.56,5.26])
        self.assertTrue(236 < gap/(7.69-GROUND) < 237)
        one, two = single_order(1), single_order(2)
        self.assertEqual(round(one['premium']), 147523)
        self.assertEqual(one['premium'], two['premium'])
        self.assertEqual(round(one['balance']), 69593)
        self.assertEqual(round(two['balance']), -8337)
        self.assertEqual(round(two['floor'], 2), 7.95)
        self.assertAlmostEqual(single_order(2, two['floor'])['balance'], 0)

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

    def test_dispatch(self):
        data = load()
        calls = [int(r['requests']) for r in data]
        line = measure(calls, 90)['threshold']
        self.assertEqual(list(duration_groups(calls, line)), [
            (165, 26014, 0), (66, 86454, 0), (11, 146459, 74160), (2, 94797, 79548)])
        self.assertEqual(dispatch(calls, line),
                         dict(starts=244, ready=258, quiet=0, captured=153708))
        self.assertEqual(dispatch(calls, line, grace=1),
                         dict(starts=142, ready=533, quiet=44, captured=248133))
        dip = next(i for i, r in enumerate(data) if r['minute_utc'] == '2024-05-13 15:10')
        self.assertEqual(calls[dip], 3660)
        first = episodes(calls[:dip], line)[-1]
        self.assertEqual((len(first), sum(first)), (72, 50303))
        self.assertEqual(len(episodes(calls[dip+1:], line)[0]), 45)
        # A single quiet minute spanning setup, a hold, then a full release.
        self.assertEqual(dispatch([5, 4, 9, 3, 4, 6], 4, delay=2, grace=1),
                         dict(starts=2, ready=2, quiet=1, captured=5))
        self.assertEqual(dispatch([7]*15, 5)['captured'], 0)

    def test_minutes_diverted_include_abandoned_starts(self):
        calls = [int(r['requests']) for r in load()]
        for grace, total, setup in ((0, 1006, 748), (1, 1250, 717)):
            ready = dispatch(calls, 3743, grace=grace)['ready']
            diverted = dispatch(calls, 3743, grace=grace, delay=0)['ready']
            self.assertEqual(diverted, total)
            self.assertEqual(diverted - ready, setup)
        # The first two minutes count as setup even if there is no delivery.
        self.assertEqual(dispatch([6, 6, 4], 4, delay=0)['ready'], 2)
        self.assertEqual(dispatch([6, 6, 4], 4, delay=15)['ready'], 0)

    def test_dispatch_after_observation(self):
        # The first peak cannot trigger help until the next minute. A dip
        # can now use a minute of readiness before the order to stand down.
        self.assertEqual(dispatch([10, 4, 12], 4, delay=0, completed_only=True),
                         dict(starts=1, ready=1, quiet=1, captured=0))
        self.assertEqual(dispatch([10, 4, 12], 4, delay=0, grace=1, completed_only=True),
                         dict(starts=1, ready=2, quiet=1, captured=8))
        counts = [int(r['requests']) for r in load()]
        self.assertEqual(dispatch(counts, 3743, completed_only=True),
                         dict(starts=244, ready=258, quiet=13, captured=147936))
        self.assertEqual(dispatch(counts, 3743, grace=1, completed_only=True),
                         dict(starts=142, ready=533, quiet=55, captured=244421))

    def test_monday_restart_and_bounded_service(self):
        data = load()
        calls = [int(row['requests']) for row in data]
        dip = next(i for i, r in enumerate(data) if r['minute_utc'] == '2024-05-13 15:10')
        window = calls[dip-72:dip+46]
        for late, difference in ((False, 5854), (True, 6367)):
            def kept(grace):
                return dispatch(window, 3743, grace=grace, completed_only=late)['captured']
            self.assertEqual(kept(1)-kept(0), difference)
        for grace, count in ((0, 24165), (1, 46027)):
            actual = dispatch(calls, 3743, grace=grace, completed_only=True, limit=100)
            self.assertEqual(actual['captured'], count)
            self.assertEqual(actual['ready'], (258, 533)[grace])
        self.assertEqual(dispatch([40, 50, 20], 20, delay=0, limit=0)['starts'], 1)
        self.assertEqual(dispatch([40, 50, 20], 20, delay=0, limit=0)['captured'], 0)
        with self.assertRaises(ValueError):
            dispatch(calls, 3743, limit=-1)

    def test_price_of_waiting(self):
        calls = [int(row['requests']) for row in load()]
        def replay(grace, delay):
            return dispatch(calls, 3743, grace=grace, delay=delay,
                            completed_only=True, limit=100)
        minutes = replay(1, 0)['ready'] - replay(0, 0)['ready']
        extra = replay(1, 15)['captured'] - replay(0, 15)['captured']
        self.assertEqual((minutes, extra), (244, 21862))
        self.assertEqual(round(extra*.01/minutes, 2), .90)
        self.assertTrue(.5*minutes < .01*extra < minutes)

    def test_browser_math(self):
        examples = [Booking(),Booking(latest=5),Booking(1,30240,notice=1440),
                    Booking(1,30240,notice=1440,ordinary=.8,displaced=504),
                    Booking(1,30240,notice=1440,ordinary=.8),Booking(displaced=200,extra=800),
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

    def test_booking_examples_use_the_unrounded_ground_rate(self):
        page = (ROOT/'dist/index.html').read_text()
        annual = json.loads(re.search(r'const annual = (.+);', page)[1])
        self.assertEqual(annual['rate'], GROUND)
        self.assertEqual(annual['ground'], GROUND * .80 * HOURS)
        self.assertEqual(annual['space'], SPACE * .80 * HOURS)
        clash = Booking(1, 30240, notice=1440, ordinary=.8, displaced=504, rate=annual['rate'])
        result = clash.offer(5, annual_cost=annual['space'])
        self.assertEqual(round(result['gain'], 2), 949.29)
        self.assertEqual(round(result['after'], 2), -133.08)

    def test_public_article(self):
        out = ROOT/'dist'
        page = (out/'index.html').read_text()
        self.assertEqual(page.count('<section '),8)
        self.assertIn('id="calculate"',page)
        self.assertGreater(page.index('id="calculate"'), page.index('id="decision"'))
        self.assertIn('PDF snapshot of 31 December 2026', page)
        self.assertNotIn('citation_pdf_url', page)
        self.assertIn('248,133', page)
        self.assertIn('$8,337 short', page)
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

    def test_small_screen_chart(self):
        page = (ROOT/'dist/index.html').read_text()
        svg, = re.findall(r'<svg [^>]*class="compact-chart".*?</svg>', page, re.S)
        plot = ElementTree.fromstring(svg)
        lines = plot.findall('.//{*}polyline')
        self.assertEqual([len(line.get('points').split()) for line in lines], [31, 31])
        self.assertIn('43%', list(plot.itertext()))

    def test_references(self):
        page = (ROOT/'dist/index.html').read_text().split('<div class="prose">')[1].split('</article>')[0]
        for label,n in [('references',24),('article',1)]:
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
                                  'https://creativecommons.org/licenses/by/4.0/'})
            else:
                self.assertIn('Revised 1 January 2027', bib[0]['note'])
                self.assertIn('third edition', bib[0]['note'])
                self.assertIn('Computing capacity · Third edition', (ROOT/'dist/index.html').read_text())
