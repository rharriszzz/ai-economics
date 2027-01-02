"""Part 5. Compare the end of a production run with its average cost.

Constant dollars. A manufacturing run is cumulative output of one design.
The model compares equal five-year missions at their own start dates.
"""
from argparse import ArgumentParser
from dataclasses import dataclass, replace
from math import expm1, isfinite, log, log2

from check_papers import power_and_cooling
from economics import Case, SITES, factor


@dataclass(frozen=True)
class Run:
    units: int = 1_000_000
    start: int = 13_888  # hypothetical end of the flat-price batch
    reduction: float = .10
    fixed_share: float = 0   # share of power and cooling that cannot get cheaper
    subtotal: float = power_and_cooling()["total"]
    other: float = 300_000   # all remaining recurring spacecraft costs
    development: float = 0   # one-time spending, if added explicitly

    def __post_init__(self):
        for n in (self.start, self.units):
            if type(n) is not int or n < 1:
                raise ValueError("Use positive whole numbers for the two quantities")
        if not 0 <= self.reduction < 1 or not 0 <= self.fixed_share <= 1:
            raise ValueError("Use a reduction in [0, 1) and a fixed share in [0, 1]")
        if not all(isfinite(n) and n >= 0 for n in (self.subtotal, self.other, self.development)):
            raise ValueError("Use nonnegative finite dollar amounts")

    @property
    def ratio(self):
        return max(1., self.units / self.start)

    def components(self, average=True):
        """Integrate the unit cost over continuous cumulative output, or sample the end."""
        x = self.ratio
        if x == 1 or self.reduction == 0:
            return self.subtotal
        b = log2(1 - self.reduction)
        if average:
            # One flat batch, then integral of t**b from 1 to x.
            tail = log(x) if b == -1 else expm1((1+b)*log(x)) / (1+b)
            factor = (1 + tail) / x
        else:
            factor = x**b
        return self.subtotal * (self.fixed_share + (1-self.fixed_share)*factor)

    def build(self):
        """Dollars per vehicle, including any allocated development spending."""
        return self.components() + self.other + self.development / self.units

    def redesign(self, reset_share):
        """Mean build if changed components start over halfway through the run.

        The same component cost and learning curve apply on both designs.
        Charge development once. No additional tooling cost is assumed.
        """
        if self.units % 2 or not 0 <= reset_share <= 1:
            raise ValueError("Use two equal batches and a reset share from 0 to 1")
        half = replace(self, units=self.units // 2)
        return self.build() + reset_share * (half.components() - self.components())

    def required_reduction(self, budget):
        """Smallest learning rate that puts the average build within budget."""
        if replace(self, reduction=0).build() <= budget:
            return 0.
        # Even near-perfect learning cannot eliminate the initial batch.
        low, high = 0., 1 - 2**-53
        if replace(self, reduction=high).build() > budget:
            return None
        for _ in range(55):
            mid = (low + high) / 2
            if replace(self, reduction=mid).build() <= budget:
                high = mid
            else:
                low = mid
        return high

    def redesign_gain(self, reset_share, launch=100):
        """Extra useful output per redesigned vehicle at unchanged power and life.

        Compare average cost per answer across both halves with the ground
        price, and the remaining order alone with the old design. The second
        decision excludes development costs already incurred. All machines
        sell the same fraction of their time, with no attrition.
        """
        if not isfinite(launch) or launch < 0:
            raise ValueError("Use a nonnegative launch price")
        changed = self.redesign(reset_share)
        first_components = replace(self, units=self.units // 2).components()
        remaining_old = 2*self.components() - first_components + self.other
        extra = 2*(changed - self.build())
        case = Case(launch=launch)
        common = case.computer + case.mass * launch + case.orbital_ops * factor(case.years, case.rate)
        limit = self.economics(case)["build_limit"]
        return dict(second_half_extra=extra,
                    remaining_old=common+remaining_old, remaining_new=common+remaining_old+extra,
                    revised_average=common+changed, ground_value=common+limit,
                    vs_fixed_price=extra/(common+limit),
                    vs_earth=2*(changed-limit)/(common+limit),
                    vs_old=extra/(common+remaining_old))

    def sales_value(self, shares, case=Case()):
        """Present surplus at launch for a calendar of sales, one share per year.

        As in Case, sell a fraction of surviving capacity, keep costs fixed,
        and collect the net price at each year end.
        """
        if len(shares) != case.years or not all(0 <= share <= 1 for share in shares):
            raise ValueError("Use an annual sales share between zero and one for each year")
        decline = (1 - case.loss) * (1 - case.decline)
        revenue = case.gpus * 8760 * case.price * sum(
            share * decline**t / (1 + case.rate)**(t + 1)
            for t, share in enumerate(shares))
        cost = (case.computer + case.premium + self.build() + case.launch*case.mass
                + case.orbital_ops*factor(case.years, case.rate))
        return revenue - cost

    def economics(self, case=Case()):
        return replace(case, build=self.build()).evaluate(SITES["reference"])


def main():
    parser = ArgumentParser(description=__doc__)
    for key, value in vars(Run()).items():
        parser.add_argument("--" + key.replace("_", "-"), type=int if key in ("start", "units") else float,
                            default=value,
                            help=f"default {value:g}")
    try:
        run = Run(**vars(parser.parse_args()))
    except ValueError as error:
        parser.error(str(error))
    print(f"{run.units:,} units, flat through {run.start:,}, {log2(run.ratio):.3f} doublings")
    print("Drop    End components   Mean components    Mean build   Orbit $/h   Max launch $/kg")
    for rate in sorted({0, .05, .10, .15, .20, run.reduction}):
        example = replace(run, reduction=rate)
        result = example.economics()
        print(f"{rate:5.1%} {example.components(False):16,.0f} {example.components():17,.0f}"
              f" {example.build():13,.0f} {result['space']:11.4f} {result['launch_limit']:17.2f}")

    print(f"Selected reduction {run.reduction:.2%}, mean build {run.build():,.0f}")
    if run.units % 2 == 0:
        half = run.redesign(1)
        budget = run.economics(Case(launch=100))["build_limit"]
        print(f"Unchanged design, first half ${half:,.0f}, second ${2*run.build()-half:,.0f}")
        print(f"At $100/kg, limit ${budget:,.0f}, full restart adds ${half-run.build():,.0f}")
        gains = run.redesign_gain(1)
        print(f"Extra build per changed vehicle ${gains['second_half_extra']:,.0f}. "
              f"Output gain to match Earth on the full run {gains['vs_earth']:.2%}, "
              f"to match the existing design on the remaining order {gains['vs_old']:.2%}")
        print(f"At 2% more work, complete cost per original mission's output: "
              f"Earth ${gains['ground_value']:,.0f}, full program ${gains['revised_average']/1.01:,.0f}, "
              f"remaining old ${gains['remaining_old']:,.0f}, new ${gains['remaining_new']/1.02:,.0f}")
        print(f"At the ground selling price, extra sales worth ${.02*gains['ground_value']:,.0f}. "
              f"Gain to cover extra cost {gains['vs_fixed_price']:.2%}")
        if half > run.build():
            print(f"Share at parity (outside 0–100% means no crossing): "
                  f"{(budget-run.build())/(half-run.build()):.2%}")
        parts = power_and_cooling()
        if run.subtotal == parts["total"]:
            solar = parts["solar"] / run.subtotal
            print(f"Only solar restarts ${run.redesign(solar):,.0f},"
                  f" only cooling ${run.redesign(1-solar):,.0f}")
    for key, values in (("start", (1_000, 13_888, 100_000, 1_000_000)),
                        ("units", (13_888, 100_000, 250_000, 500_000, 1_000_000)),
                        ("fixed_share", (.25, .5))):
        for value in values:
            example = replace(run, **{key: value})
            print(f"{key} {value:>10,}  mean components {example.components():10,.0f}"
                  f"  mean build {example.build():10,.0f}  orbit {example.economics()['space']:.4f}/h")

    print("Ground kW  Launch  Loss   Ground $/h   Build limit   Required drop   Left for other costs")
    for kw, launch, loss in ((175, 200, 0), (250, 200, 0), (175, 100, 0), (175, 200, .03)):
        result = run.economics(Case(ground_capacity_kw=kw, launch=launch, loss=loss))
        limit = result["build_limit"]
        rate = run.required_reduction(limit)
        needed = "unattainable" if rate is None else f"{rate:.2%}"
        left = limit - run.components() - run.development/run.units
        print(f"{kw:9} {launch:7} {loss:5.0%} {result['ground']:12.4f}"
              f" {limit:13,.0f} {needed:>15} {left:22,.0f}")

    for case in (Case(), Case(decline=.10), Case(utilization=.70), Case(loss=.03)):
        result = run.economics(case)
        share = case.utilization * result["first_price"] / case.price
        print(f"Sold {case.utilization:.0%}, decline {case.decline:.0%}, loss {case.loss:.0%}:"
              f" first price {result['first_price']:.4f}/h, NPV at {case.price:.2f}"
              f" = {result['net_present_value']:,.0f}, break-even sold {share:.2%}")
    base = Case()
    for shares in ((.50, .80, .80, .80, .80), (.74,)*5, (.80, .80, .80, .80, .50)):
        print(f"Same volume at ${base.price:.2f}/h, annual shares {shares}: "
              f"NPV ${run.sales_value(shares):,.0f}")
    print(f"If all active together: {run.units*base.mw/1000:,.3f} GW IT,"
          f" {run.units*base.gpus*8760*base.utilization:,.0f} paid hours/year")
    print(f"100 GW/year at this size: {100_000/base.mw:,.0f} spacecraft/year")


if __name__ == "__main__":
    main()
