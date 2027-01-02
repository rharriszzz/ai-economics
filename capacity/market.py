"""Prices per useful GPU-equivalent hour in constant dollars. Python 3.11+."""
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
ORBIT = ROOT / 'orbit'
sys.path[:0] = [str(ROOT), str(ORBIT)]
from analysis import Campus
from manufacturing import Run
from economics import Case
from latency import added_time, LUNAR_MS
from workloads import accepted_share

HOURS = 8760
MACHINE = Case()
GROUND = Campus(it_mw=MACHINE.mw).costs()['annual'] / (HOURS * MACHINE.gpus * .8)
SPACE = Run().economics()['space']


@dataclass(frozen=True)
class Booking:
    calls: int = 438
    minutes: float = 60
    setup: float = 15
    notice: float = 0
    latest: float = 60       # latest acceptable start, minutes after requested start
    ordinary: float = .75    # potential annual sales fraction without the customer
    rate: float = GROUND     # net dollars per ordinary GPU-hour
    delivered: float = 1     # share of usable time yielding accepted work
    extra: float = 0         # annual service costs per GPU, beyond common infrastructure
    displaced: float = 0     # hours of ordinary work tied to the same dates and lost

    def price(self, annual_cost=SPACE * .8 * HOURS):
        if type(self.calls) is not int or self.calls < 1 or self.minutes <= 0:
            raise ValueError("Use a positive call count and duration")
        if not all(isfinite(v) and v >= 0 for v in [*vars(self).values(), annual_cost]):
            raise ValueError("Expected finite nonnegative inputs")
        if self.ordinary > 1 or self.delivered > 1:
            raise ValueError("Shares cannot exceed one")
        lead = min(self.notice, self.setup)
        delay = self.setup - lead
        occupied = self.calls * (self.minutes + lead) / 60
        if occupied > HOURS:
            raise ValueError("Bookings and advance setup exceed a year")
        # A failed start consumes its reserved window. No automatic make-up time.
        accepted = 0 if delay > self.latest else (
            self.calls * max(0, self.minutes - delay) / 60 * self.delivered)
        potential = HOURS * self.ordinary
        if self.displaced > min(potential, occupied):
            raise ValueError("Fixed conflicts exceed ordinary demand or time occupied")
        # A conflict and a shortage of space on the calendar can cost the same sale.
        sold = min(potential - self.displaced, HOURS - occupied)
        incremental = (potential - sold) * self.rate + self.extra
        recovery = annual_cost - sold * self.rate + self.extra
        needed = max(incremental, recovery)
        return dict(occupied=occupied, accepted=accepted, sold=sold, needed=needed,
                    incremental=incremental, recovery=recovery,
                    delay=delay, floor=needed / accepted if accepted else None)

    def offer(self, bid, participants=1, processors=1, annual_cost=SPACE * .8 * HOURS):
        """Identical processors. Only participants see the offer and its extra costs."""
        if (not isfinite(bid) or bid < 0 or type(participants) is not int
                or type(processors) is not int or not 1 <= participants <= processors):
            raise ValueError("Check the bid and the number of participating processors")
        terms = self.price(annual_cost)
        baseline = processors * (HOURS * self.ordinary * self.rate - annual_cost)
        paid = participants * terms['accepted']
        gain = paid * bid - participants * terms['incremental']
        return dict(before=baseline, gain=gain, after=baseline + gain,
                    recovery_price=(participants * terms['incremental'] - baseline) /
                    paid if paid else None)


def practice(seconds=600, gigabytes=140, gbps=100, rejected=0):
    """Fraction of nominal work accepted in one serial refresh interval."""
    if not all(isfinite(x) for x in (seconds, gigabytes, gbps, rejected)) or (
            min(seconds, gbps) <= 0 or gigabytes < 0 or not 0 <= rejected <= 1):
        raise ValueError("Invalid time, transfer or rejection rate")
    return accepted_share(gigabytes * 8 / gbps, seconds, rejected)


def orders():
    """Lower bounds for 64 B200s for 21 days, ignoring tax, restarts and storage."""
    return {name: 64 * 21 * 24 * price for name, price in [
        ('Lambda first come', 7.69), ('Lambda cluster', 9.36),
        ('Nebius on demand', 8.50), ('Nebius spot minimum', .99)]}


def single_order(satellites, rate=7.69):
    """One 64-GPU order displaces ordinary revenue once, however many suppliers bid."""
    if type(satellites) is not int or satellites < 1 or not isfinite(rate) or rate < 0:
        raise ValueError('Use a positive fleet size and a nonnegative price')
    hours = 64 * 21 * 24
    gap = satellites * MACHINE.gpus * .8 * HOURS * (SPACE - GROUND)
    premium = hours * (rate - GROUND)
    return dict(gap=gap, premium=premium, balance=premium-gap, floor=GROUND+gap/hours)


if __name__ == '__main__':
    print('Ground and orbit dollars per paid hour', GROUND, SPACE)
    print('21 days', orders())
    for n in (1, 146, 438, 1752):
        booking = Booking(calls=n, minutes=438*60/n)
        print(n, booking.price(), 'same ground offer', booking.price(GROUND*.8*HOURS)['floor'])
    for b in (Booking(ordinary=0), Booking(rate=2), Booking(notice=15),
              Booking(calls=1, minutes=21*24*60, notice=1440),
              Booking(delivered=.9, extra=500), Booking(ordinary=1)):
        print(b, b.price())
    for seconds in (86400, 600, 60):
        print(seconds, [practice(seconds, gbps=speed) for speed in (100, 8)])
    for ordinary, lost in ((.75, 0), (.8, 0), (.8, 504)):
        b = Booking(1, 21*24*60, notice=1440, ordinary=ordinary, displaced=lost)
        print('Three weeks at $5, ordinary share and hours lost', ordinary, lost,
              b.price(), b.offer(5), '64 of 72:', b.offer(5, 64, 72))
    print('Minimum annual retainer at the ground usage rate',
          (SPACE-GROUND) * .8 * HOURS * MACHINE.gpus)
    for n in (1, 2):
        print(n, 'satellite(s), one premium order:', single_order(n))
    print('Compute seconds, trips, extra time in low Earth orbit and at lunar distance')
    for seconds, trips in ((.2,1), (10,1), (10,25), (10,100)):
        print(seconds, trips, f'{added_time(seconds,trips):.2%}',
              f'{added_time(seconds,trips,LUNAR_MS):,.2%}')
