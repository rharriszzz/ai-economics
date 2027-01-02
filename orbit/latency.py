"""Serial request timing and an illustrative rover relay contract.

Distances represent a straight path at mean Earth–Moon separation. The
40 ms comparison is an illustrative low Earth orbit service. Neither
number is a measured end-to-end delay or a promise of service.
"""
from math import ceil, isfinite

MEAN_KM = 384_400
LIGHT_KM_S = 299_792.458
LUNAR_MS = 2000 * MEAN_KM / LIGHT_KM_S
LEO_MS = 40


def exchange_seconds(extra_ms=LEO_MS, kb=12, mbps=100):
    """One round trip, including both directions of data in decimal kB."""
    if (not all(map(isfinite, (extra_ms, kb, mbps))) or
            min(extra_ms, kb) < 0 or mbps <= 0):
        raise ValueError("Invalid delay, payload or link rate")
    return (extra_ms + 8 * kb / mbps) / 1000


def added_time(compute, trips, extra_ms=LEO_MS, kb=12, mbps=100):
    """Fractional slowdown for equally fast computers and serial exchanges."""
    if type(trips) is not int or trips < 0 or not isfinite(compute) or compute <= 0:
        raise ValueError("Invalid compute time or trip count")
    return trips * exchange_seconds(extra_ms, kb, mbps) / compute


def required_mbps(seconds, kb=100_000, extra_ms=LUNAR_MS):
    """Rate needed to fit a serial exchange in the given budget, or no finite rate."""
    if not isfinite(seconds) or seconds <= 0:
        raise ValueError("Use a positive finite budget")
    allowance = seconds - exchange_seconds(extra_ms, 0)
    if not isfinite(kb) or kb <= 0:
        raise ValueError("Use a positive finite payload")
    return 8 * kb / (1000 * allowance) if allowance > 0 else None


def relay_contract(teams=12, fee=400_000, extra=50_000, annual=7_000_000,
                   equivalent=600_000, basic=200_000, science=250_000):
    """Invented one-year commitments, all feasible on one calendar.

    'annual' covers standing costs and capital recovery. 'extra' is the
    cost of serving one team. The basic option sacrifices some science.
    All amounts have been put on the same date.
    """
    if (type(teams) is not int or teams < 1 or not all(
            isfinite(x) and x >= 0 for x in (fee, extra, annual, equivalent, basic, science))):
        raise ValueError("Use a positive team count and finite nonnegative amounts")
    ceiling = min(equivalent, basic + science)
    contribution = fee - extra
    return dict(ceiling=ceiling, benefit=ceiling-fee, contribution=contribution,
                balance=teams*contribution - annual, required_fee=annual/teams+extra,
                required_teams=ceil(annual/contribution) if contribution > 0 else
                (0 if not annual else None))


if __name__ == "__main__":
    for teams in (12, 20):
        print(f"Illustrative relay, {teams} contracts:", relay_contract(teams))
    print("Minimum Mb/s for a 100 MB lunar image and negligible reply in 3 s:", required_mbps(3))
    print("Same exchange at 622 Mb/s, seconds:", exchange_seconds(LUNAR_MS, 100_000, 622))
    print("Mean distance, km:", MEAN_KM, "   Vacuum round trip, s:", LUNAR_MS / 1000)
    for name, ms in (("Low Earth orbit example", LEO_MS), ("Lunar distance", LUNAR_MS)):
        print(name, "seconds per exchange:", exchange_seconds(ms))
        print("Compute seconds per exchange for 5% extra time:", exchange_seconds(ms) / .05)
        for seconds, trips in ((.2, 1), (10, 1), (10, 25), (10, 100), (3600, 1)):
            extra = added_time(seconds, trips, ms)
            print(f"{seconds:g} s, {trips} trips: {extra:.2%} extra, "
                  f"{seconds * (1 + extra):,.3f} s total")
        print("100 MB and a negligible reply, s:", exchange_seconds(ms, 100_000))
        print("1 MB crop and a negligible reply, s:", exchange_seconds(ms, 1_000))
