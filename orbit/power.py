"""Power, battery and thermal balance for an idealized dawn–dusk satellite."""

from argparse import ArgumentDefaultsHelpFormatter, ArgumentParser
from dataclasses import dataclass
from math import acos, asin, cos, degrees, isfinite, pi, radians, sin, sqrt
from statistics import fmean

from economics import Case, SITES, factor

RADIUS = 6378.137       # km, spherical Earth
MU = 398600.4418        # km³/s²
SIGMA = 5.670374419e-8  # W/(m² K⁴)


def eclipse_fraction(altitude_km, beta):
    """Circular orbit, cylindrical umbra, Sun elevation beta in radians."""
    tangent = sqrt(1 - (RADIUS / (RADIUS + altitude_km))**2)
    return acos(tangent / cos(beta)) / pi if cos(beta) > tangent else 0.


def beta_angle(phase, inclination_deg):
    """Ideal terminator plane. Phase zero is the less favorable solstice."""
    declination = asin(sin(radians(23.44)) * cos(phase))
    return pi / 2 - abs(radians(inclination_deg - 90) + declination)


def blackbody(celsius):
    return SIGMA * (celsius + 273.15)**4


@dataclass(frozen=True)
class Satellite:
    solar_kw: float = 210
    it_kw: float = 175
    auxiliary_kw: float = 15
    efficiency: float = .90
    area_m2: float = 160
    faces: int = 2
    emissivity: float = .90
    absorbed_wm2: float = 200  # total across all faces per m² of footprint
    panel_c: float = 75        # effective temperature limit
    altitude_km: float = 575
    inclination_deg: float = 97.7

    def __post_init__(self):
        if not all(isfinite(v) and v >= 0 for k, v in vars(self).items() if k != "panel_c"):
            raise ValueError("Use finite nonnegative inputs")
        if not isfinite(self.panel_c) or self.panel_c <= -273.15:
            raise ValueError("Panel temperature must exceed absolute zero")
        if not 0 < self.efficiency <= 1 or not 0 < self.emissivity <= 1:
            raise ValueError("Use efficiency and emissivity above zero and at most one")
        if self.faces not in (1, 2) or min(self.area_m2, self.it_kw, self.altitude_km) <= 0:
            raise ValueError("Use one or two faces and positive area, IT load and altitude")
        if not 90 <= self.inclination_deg <= 110:
            raise ValueError("This example uses near-polar inclinations from 90 to 110 degrees")

    @property
    def period_minutes(self):
        return 2 * pi * sqrt((RADIUS + self.altitude_km)**3 / MU) / 60

    @property
    def rejection_wm2(self):
        return self.faces * self.emissivity * blackbody(self.panel_c) - self.absorbed_wm2

    def required_temperature(self, heat_kw):
        emitted = heat_kw * 1000 / self.area_m2 + self.absorbed_wm2
        return (emitted / (self.faces * self.emissivity * SIGMA))**.25 - 273.15

    def balance(self, phase=0):
        """Hold IT power steady within an orbit. Charge uniformly in sunlight."""
        beta = beta_angle(phase, self.inclination_deg)
        f = eclipse_fraction(self.altitude_km, beta)
        # All storage losses appear as heat during charging in this scenario.
        ratio = f / (1 - f)
        power_factor = 1 + ratio / self.efficiency
        heat_factor = 1 + ratio * (1 / self.efficiency - 1)
        load = self.it_kw + self.auxiliary_kw
        heat = load * heat_factor
        cooling_kw = self.area_m2 * self.rejection_wm2 / 1000
        supported = min(self.solar_kw / power_factor, cooling_kw / heat_factor)
        return dict(beta_deg=degrees(beta), shadow=f,
                    eclipse_minutes=f * self.period_minutes,
                    battery_kwh=load * f * self.period_minutes / 60,
                    required_solar_kw=load * power_factor,
                    required_heat_kw=heat,
                    required_c=self.required_temperature(heat),
                    rejection_kw=cooling_kw,
                    auxiliary_met=supported >= self.auxiliary_kw,
                    it_kw=max(0., min(self.it_kw, supported - self.auxiliary_kw)))

    def favor_sunlight(self, phase=0):
        """Run full IT in sunlight and as much as possible in eclipse.

        Use the same loss and cooling convention as balance(). Return None if
        even the auxiliary load cannot be kept up with this schedule.
        """
        row = self.balance(phase)
        load = self.it_kw + self.auxiliary_kw
        f = row["shadow"]
        if min(self.solar_kw, row["rejection_kw"]) < load:
            return None
        charge = min(self.solar_kw, row["required_solar_kw"]) - load
        if self.efficiency < 1:
            charge = min(charge, (row["rejection_kw"] - load) / (1 - self.efficiency))
        night = min(load, charge * self.efficiency * (1-f) / f) if f else load
        if night < self.auxiliary_kw:
            return None
        return dict(eclipse_it_kw=night-self.auxiliary_kw if f else None,
                    battery_kwh=night * f * self.period_minutes / 60,
                    average_it_kw=self.it_kw*(1-f) + (night-self.auxiliary_kw)*f)

    def year(self, samples=3650):
        """Sample solar longitude uniformly.

        Operating levels restore the battery every orbit. The separate
        full-load deficit sums the energy a seasonal store would supply.
        """
        if type(samples) is not int or samples <= 0:
            raise ValueError("Use a positive sample count")
        rows = [self.balance(2 * pi * k / samples) for k in range(samples)]
        shadow = fmean(x["shadow"] for x in rows)
        # Count usable energy. Send daylight surplus through storage once.
        # Ignore thermal limits and self-discharge in this full-load test.
        load = self.it_kw + self.auxiliary_kw
        daylight_gap = load - self.solar_kw
        if daylight_gap < 0:
            daylight_gap *= self.efficiency
        deficits = [load * x["shadow"] + daylight_gap * (1 - x["shadow"]) for x in rows]
        return dict(shadow=shadow, average_solar_kw=self.solar_kw * (1 - shadow),
                    deficit_kwh=365.25 * 24 * fmean(max(0, d) for d in deficits),
                    shortfall_days=365.25 * sum(x["required_solar_kw"] > self.solar_kw
                                                for x in rows) / samples,
                    it_fraction=sum(x["it_kw"] for x in rows) / (samples * self.it_kw),
                    auxiliary_met=all(x["auxiliary_met"] for x in rows))


def upgrade_budgets(it_fraction):
    """Maximum extra present cost to restore full output in the 175 kW case."""
    if not 0 < it_fraction <= 1:
        raise ValueError("IT fraction must be positive and at most one")
    case = Case(ground_capacity_kw=250)
    costs = case.evaluate(SITES["reference"])
    hours = 8760 * case.gpus * case.utilization * factor(case.years, case.rate)
    return dict(hourly=costs["space"] / it_fraction,
                vs_curtailed=costs["space"] * hours * (1 / it_fraction - 1),
                vs_ground=costs["build_limit"] - case.build)


def upgrade_value(it_fraction, price, cost=180_000, deferred=0):
    """Compare both designs at one net price per useful hour and fixed orders.

    'deferred' is the share of otherwise missed sales that can wait. No
    shifting can deliver more work than the small array powers in a year.
    All orders arrive early enough for any permitted rescheduling.
    """
    if (not 0 < it_fraction <= 1 or not 0 <= deferred <= 1 or
            not all(isfinite(v) and v >= 0 for v in (price, cost))):
        raise ValueError("Check power fraction, price, upgrade cost and delayed sales")
    case = Case()
    capacity = 8760 * case.gpus
    orders = capacity * case.utilization
    missed = orders * (1 - it_fraction)
    sold = min(capacity * it_fraction, orders - missed * (1 - deferred))
    years = factor(case.years, case.rate)
    base_cost = case.evaluate(SITES["reference"])["space"] * orders * years
    extra_hours = orders - sold
    receipts = extra_hours * price * years
    before = sold * price * years - base_cost
    return dict(extra_hours=extra_hours, receipts=receipts, gain=receipts-cost,
                before=before, after=orders*price*years-base_cost-cost)


def main():
    parser = ArgumentParser(description=__doc__, formatter_class=ArgumentDefaultsHelpFormatter)
    defaults = Satellite()
    for key, label in {
        "solar_kw": "total array output in sunlight, kW",
        "it_kw": "target computer power, kW",
        "auxiliary_kw": "other electrical load, kW",
        "efficiency": "storage round-trip fraction",
        "area_m2": "panel footprint in square metres",
        "faces": "emitting faces per panel, 1 or 2",
        "emissivity": "infrared emissivity of each face",
        "absorbed_wm2": "external heat absorbed per square metre of footprint, W",
        "panel_c": "maximum effective radiating temperature, Celsius",
        "altitude_km": "circular altitude in km",
        "inclination_deg": "assumed inclination in degrees, 90 to 110",
    }.items():
        parser.add_argument("--" + key.replace("_", "-"), default=getattr(defaults, key),
                            type=int if key == "faces" else float, help=label)
    try:
        sat = Satellite(**vars(parser.parse_args()))
    except ValueError as error:
        parser.error(str(error))
    worst = sat.balance()
    year = sat.year()
    print(f"Longest eclipse {worst['eclipse_minutes']:.2f} min in {sat.period_minutes:.2f} min"
          f" at beta {worst['beta_deg']:.2f} degrees")
    print(f"To sustain {sat.it_kw:g} kW of computing in that orbit")
    print(f"  Sunlit power required  {worst['required_solar_kw']:7.2f} kW")
    print(f"  Battery must deliver   {worst['battery_kwh']:7.2f} kWh")
    print(f"  Sunlit heat to reject  {worst['required_heat_kw']:7.2f} kW")
    print(f"  Panel must reach       {worst['required_c']:7.2f} C")
    print(f"At {sat.panel_c:g} C the panel can reject {worst['rejection_kw']:.2f} kW")
    fast = sat.favor_sunlight()
    if fast and fast["eclipse_it_kw"] is not None:
        print(f"Full computing power in sunlight: {fast['battery_kwh']:.2f} kWh delivered,"
              f" {fast['eclipse_it_kw']:.2f} kW in shadow, {fast['average_it_kw']:.2f} kW mean IT")
    print(f"Days with insufficient solar output for target load {year['shortfall_days']:.1f}")
    print(f"Mean gross solar output over the year {year['average_solar_kw']:.2f} kW")
    print(f"Full-load energy deficit across orbits with too little sunlight {year['deficit_kwh']:,.0f} kWh"
          " (before cooling limits, in usable energy)")
    if not year["auxiliary_met"]:
        print("This design cannot sustain the auxiliary load throughout the year.")
        return
    print(f"With these limits, worst-orbit compute is {worst['it_kw']:.2f} kW")
    print(f"Annual shadow {year['shadow']:.2%}, annual IT energy delivered {year['it_fraction']:.2%}")
    if sat.it_kw == defaults.it_kw and year["it_fraction"] > 0:
        budget = upgrade_budgets(year["it_fraction"])
        print(f"At fixed baseline costs, if sales track energy, cost per hour = ${budget['hourly']:.3f}")
        print("Extra budget to restore full output at the same unit cost")
        print(f"  versus curtailed satellite   ${budget['vs_curtailed']:,.0f}")
        print(f"  versus 250 kW ground case    ${budget['vs_ground']:,.0f}")
        price = Case(ground_capacity_kw=250).evaluate(SITES["reference"])["ground"]
        print(f"At a constant ${price:.4f} per useful hour, $180,000 to restore full output")
        for share in (0, .10, 1):
            value = upgrade_value(year["it_fraction"], price, deferred=share)
            print(f"  Can defer {share:4.0%} of missed orders: "
                  f"extra hours/year {value['extra_hours']:,.0f}, "
                  f"extra receipts today ${value['receipts']:,.0f}, "
                  f"change ${value['gain']:,.0f}, "
                  f"NPV before ${value['before']:,.0f}, after ${value['after']:,.0f}")


if __name__ == "__main__":
    main()
