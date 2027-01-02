"""Compare observation orbits using the geometry and limits in Part 2."""
from math import asin, cos, isfinite, pi, radians, sin

from power import Satellite, eclipse_fraction


def mean_wait(*gaps):
    """Minutes to the next view for uniform arrivals over a repeating schedule.

    Each gap catches a share of arrivals proportional to its length. Inside
    a gap the remaining wait averages half its length. Zero permits two
    simultaneous views, but a full cycle must have positive duration.
    """
    if not all(isfinite(g) and g >= 0 for g in gaps) or not sum(gaps):
        raise ValueError("Use nonnegative gaps with a positive total duration")
    return sum(g*g for g in gaps) / (2 * sum(gaps))


def alert_times(gap=60, processing=17, preparation=.8):
    """Minutes to a message for a random ignition, before a common review time.

    Compare an extra view halfway between looks and halving preparation time.
    Assume immediate visibility and no missed detections.
    """
    if (not all(map(isfinite, (gap, processing, preparation))) or
            min(gap, processing) < 0 or not 0 <= preparation <= 1):
        raise ValueError("Use nonnegative times and a fraction for preparation")
    saved = preparation * processing / 2
    return dict(baseline=gap/2 + processing, faster=gap/2 + processing - saved,
                extra_view=gap/4 + processing, equal_gap=4*saved)


def timely_share(deadline, processing, *gaps):
    """Probability of a message by a deadline, with immediate, persistent visibility.

    Only the final deadline-minus-processing minutes of each gap count,
    capped by the gap itself. Arrivals are uniform over the whole cycle.
    """
    if not all(isfinite(v) and v >= 0 for v in (deadline, processing, *gaps)) or not sum(gaps):
        raise ValueError("Use nonnegative times and a positive observation cycle")
    window = max(0, deadline-processing)
    return sum(min(gap, window) for gap in gaps) / sum(gaps)


def compare(height, inclination, ascending_hour, payload_kw, array_kw=250,
            samples=3650, geo=False):
    """Return worst-case sizes and steady computing power, in minutes, kWh and kW."""
    if geo:
        period = 1436.07
        eclipses = [72 / period]  # NOAA GOES worst day, no annual extrapolation
    else:
        period = Satellite(altitude_km=height).period_minutes
        i = radians(inclination)
        hour = radians(15 * (ascending_hour - 12))
        eclipses = []
        for k in range(samples):
            dec = asin(sin(radians(23.44)) * cos(2*pi*k/samples))
            beta = asin(sin(i)*cos(dec)*sin(hour) + cos(i)*sin(dec))
            eclipses.append(eclipse_fraction(height, beta))
    ref = Satellite()
    aux = ref.auxiliary_kw + payload_kw
    load = ref.it_kw + aux
    eta = ref.efficiency
    cooling = ref.area_m2 * ref.rejection_wm2 / 1000

    def power_factor(f):
        return 1 + f / (1-f) / eta

    def heat_factor(f):
        return 1 + f / (1-f) * (1/eta - 1)

    def compute(f):
        possible = min(array_kw / power_factor(f), cooling / heat_factor(f))
        if possible < aux:
            raise ValueError("Insufficient resources even with the computer off")
        return min(ref.it_kw, possible - aux)

    f = max(eclipses)
    return dict(shadow_min=period*f, battery_kwh=period*f*load/60,
                solar_kw=load*power_factor(f), heat_kw=load*heat_factor(f),
                compute_kw=compute(f), annual_fraction=None if geo else
                sum(map(compute, eclipses)) / (samples*ref.it_kw))


if __name__ == "__main__":
    print("Minutes to an alert before review, then the gap at parity", alert_times())
    for gaps in ((60,), (30, 30), (5, 55)):
        wait = mean_wait(*gaps)
        print(f"View gaps {gaps} min: wait {wait:.2f} min, message in {wait + 17:.2f} min")
    for gaps, minutes in (((60,), 17), ((60,), 10.2), ((30, 30), 17), ((5, 55), 17)):
        print(f"Gaps {gaps}, processing {minutes} min, message by 30 min "
              f"{timely_share(30, minutes, *gaps):.2%}, by 15 min "
              f"{timely_share(15, minutes, *gaps):.2%}")
    scenarios = {
        "Original": compare(575, 97.7, 18, 0),
        "Fire": compare(575, 97.7, 18, 1),
        "Radar ceiling": compare(693, 98.18, 18, 3.87),
        "Morning without camera": compare(575, 97.7, 22.5, 0),
        "Morning 575": compare(575, 97.7, 22.5, 1),
        "Morning 786": compare(786, 98.62, 22.5, 1),
        "GEO": compare(35786, 0, None, 1, geo=True),
    }
    reference = Satellite().balance()
    assert abs(scenarios["Original"]["solar_kw"] - reference["required_solar_kw"]) < 1e-6
    for label, result in scenarios.items():
        assert 0 < result["compute_kw"] <= 175
        assert result["heat_kw"] <= reference["rejection_kw"]
        print(label, {k: round(v, 5) for k, v in result.items() if v is not None})
    morning = scenarios["Morning 575"]
    extra = morning["solar_kw"] - 250
    # A constant generator also displaces battery demand in eclipse.
    continuous = Satellite().it_kw - morning["compute_kw"]
    print(f"Generation gap: {extra:.2f} kW solar ({extra*1000/250:.1f} m²)"
          f" or {continuous:.2f} kW continuously, {continuous*(1/.25-1):.2f} kW waste heat")
    paid_hours = 72 * 8760 * .8
    for name in ("Fire", "Morning without camera", "Morning 575"):
        served = scenarios[name]["annual_fraction"]
        print(f"{name} annual sales displaced at $3.50/hour: ${(1-served)*paid_hours*3.5:,.0f}")
    before = scenarios["Morning without camera"]["annual_fraction"]
    after = morning["annual_fraction"]
    print(f"Camera alone on morning orbit: ${(before-after)*paid_hours*3.5:,.0f}")
    print(f"Morning orbit plus camera, if jobs can wait: "
          f"${max(0, .8-after)*72*8760*3.5:,.0f}")
