"""Small numerical experiments for Who pays for the next AI data center?

Amounts are USD. The quarter-level figures are in millions of USD.
This file has no network or third-party dependencies. Run with Python 3.9+.
"""
from dataclasses import dataclass, replace
from math import isfinite


def growth_needed(revenue, operating_expenses, annual_cost_growth, years=2):
    """Annual sales growth to meet a future quarter's costs, at zero operating margin."""
    if min(revenue, operating_expenses, years) <= 0 or annual_cost_growth < -1:
        raise ValueError("Check sales, costs, growth and horizon")
    return (operating_expenses / revenue)**(1 / years) * (1 + annual_cost_growth) - 1


def saving_per_case(hourly_cost=40, cases_per_hour=10, productivity_gain=.15):
    """The maximum value of released staff time per case, at the same quality."""
    return hourly_cost / cases_per_hour * productivity_gain / (1 + productivity_gain)


def annual_charge(amount, rate, years):
    """Equivalent annual cost over a complete asset life with no salvage value."""
    if rate == 0:
        return amount / years
    return amount * rate / (1 - (1+rate)**(-years))


@dataclass(frozen=True)
class Campus:
    """An operator paying for the building, computers and energy, before model costs."""
    it_mw: float = 100
    pue: float = 1.15
    price_kwh: float = .07
    utilization: float = .8  # fraction of physical capacity earning revenue
    structure_per_mw: float = 11_300_000
    equipment_per_mw: float = 25_000_000
    ops_per_mw: float = 200_000
    building_years: int = 15
    equipment_years: int = 5
    discount: float = .10

    def __post_init__(self):
        for name, value in vars(self).items():
            if not isfinite(value) or value < 0:
                raise ValueError(f"Invalid {name}")
        if (not 0 < self.utilization <= 1 or self.pue < 1 or self.it_mw == 0
                or min(self.building_years, self.equipment_years) == 0):
            raise ValueError("Invalid capacity, efficiency, utilization or life")

    def costs(self):
        b = self.it_mw * self.structure_per_mw
        e = self.it_mw * self.equipment_per_mw
        # Like the earlier orbital comparison, hold metered draw constant.
        grid_kw = self.it_mw * 1000 * self.pue
        kwh = grid_kw * 8760
        energy = kwh * self.price_kwh
        plant = annual_charge(b, self.discount, self.building_years)
        servers = annual_charge(e, self.discount, self.equipment_years)
        other = self.ops_per_mw * self.it_mw
        annual = energy + plant + servers + other
        sold = self.it_mw * 1000 * 12 * self.utilization
        return dict(capital=b+e, grid_kw=grid_kw, kwh=kwh, energy=energy,
                    facility=plant, hardware=servers, operations=other, annual=annual,
                    sold_kw_months=sold, price_kw_month=annual/sold)


def main():
    # Anthropic 424B4, quarterly statements, and OpenAI reported adjusted figures.
    for firm, revenue, expenses in (("Anthropic", 16956, 17523), ("OpenAI", 10000, 20900)):
        print(f"{firm} Q3: operating margin {1-expenses/revenue:.2%}")
        for g in (0, .30, .60):
            needed = growth_needed(revenue, expenses, g)
            print(f"  Expense growth {g:.0%}: sales CAGR {needed:.2%} to Q3 2028,"
                  f" quarterly revenue {revenue*(1+needed)**2/1000:.2f} billion")
    print("Compute increase as a share of additional revenue:",
          f"{(9863-5558)/(16956-11555):.2%}")
    print(f"Support labor released per case: ${saving_per_case():.4f}")
    print(f"Share of time savings required to cover 30 cents: {.30/saving_per_case():.2%}")
    base = Campus()
    print("Base case", base.costs())
    for variant in (base, replace(base, price_kwh=.14), replace(base, utilization=.6),
                    replace(base, equipment_years=3), replace(base, price_kwh=0),
                    replace(base, utilization=.6, equipment_years=3)):
        result = variant.costs()
        print(f"Power {variant.price_kwh*100:.0f} cents/kWh, sold {variant.utilization:.0%},"
              f" {variant.equipment_years} years: ${result['annual']/1e6:.2f}M/year,"
              f" ${result['price_kw_month']:.2f}/sold IT kW-month")
    print("Reservation at $1,000 per IT kW-month, annual gap vs required revenue:")
    for utilization in (.60, .80):
        costs = replace(base, utilization=utilization).costs()
        print(f"  {utilization:.0%} sold: {(1000*costs['sold_kw_months']-costs['annual'])/1e6:+.2f}M")
    print(f"Break-even share sold at $1,000: {base.costs()['annual']/1.2e9:.2%}")


if __name__ == "__main__":
    main()
