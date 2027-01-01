"""Serial request timing for the capacity study and the Lunarlink comparison.

Distances represent a straight path at mean Earth–Moon separation. The
40 ms comparison is an illustrative low Earth orbit service. Neither
number is a measured end-to-end delay or a promise of service.
"""
from math import isfinite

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


if __name__ == "__main__":
    print("Mean distance, km:", MEAN_KM, "   Vacuum round trip, s:", LUNAR_MS / 1000)
    for name, ms in (("Low Earth orbit example", LEO_MS), ("Lunar distance", LUNAR_MS)):
        print(name, "seconds per exchange:", exchange_seconds(ms))
        print("Compute seconds per exchange for 5% extra time:", exchange_seconds(ms) / .05)
        for seconds, trips in ((.2, 1), (10, 1), (10, 25), (10, 100), (3600, 1)):
            extra = added_time(seconds, trips, ms)
            print(f"{seconds:g} s, {trips} trips: {extra:.2%} extra, "
                  f"{seconds * (1 + extra):,.3f} s total")
        print("100 MB and a negligible reply, s:", exchange_seconds(ms, 100_000))
