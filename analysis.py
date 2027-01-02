"""Small numerical experiments for Who pays for the next AI data center?

Amounts are USD except the eight euro auction prices. Quarter-level figures are in millions of USD.
This file has no network or third-party dependencies. Run with Python 3.9+.
"""
from dataclasses import dataclass, replace
from math import isfinite

# Auktionspunkt auction 218, lots 1–8. Published sale amounts, not net receipts.
A100_EUR = (7250, 7750, 8000, 8750, 6750, 4800, 4600, 5000)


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


def capital_recovery(amount, rate, years):
    """Split each level year-end receipt between return and principal."""
    if (type(years) is not int or years < 1 or
            not all(isfinite(n) and n >= 0 for n in (amount, rate))):
        raise ValueError("Use nonnegative capital and rate and positive whole years")
    payment = annual_charge(amount, rate, years)
    balance = amount
    for year in range(1, years + 1):
        earnings = rate * balance
        recovered = payment - earnings
        balance -= recovered
        yield year, earnings, recovered, balance


def billing_mw(contract, peak, previous_high):
    """AEP Ohio DCT illustration, one contract over 75 MW after the ramp.

    previous_high is the highest billed demand over the preceding 11 months.
    The result is a quantity of capacity, separate from metered energy.
    """
    if (not all(map(isfinite, (contract, peak, previous_high))) or
            contract <= 75 or min(peak, previous_high) < 0):
        raise ValueError("Use nonnegative MW and a contract above 75 MW")
    floor = min(57.5 + (contract - 75), .85 * contract)
    return max(peak, .85 * previous_high, floor)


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

    def renewal(self, first_years=3, offer=1_000):
        """Alternative break-evens for sale or reletting, at fixed utilization.

        Charge the facility's normal annual rent in each occupied year. A
        successor covers the facility from the sale onward. Credit no other
        residual value. All annual flows arrive at year end.
        """
        if (type(first_years) is not int or not 0 < first_years < self.equipment_years
                or not isfinite(offer) or offer < 0):
            raise ValueError("Use a nonnegative offer and an interim renewal date")
        c = self.costs()
        volume = c["sold_kw_months"]
        surplus = offer * volume - c["annual"]
        # The present value of a dollar a year is the reciprocal of its
        # annual charge. Accumulate the interim cash flows to the sale date.
        future = (1 + self.discount)**first_years / annual_charge(1, self.discount, first_years)
        early = replace(self, equipment_years=first_years).costs()
        sale = (early["annual"] - offer * volume) * future
        credit = annual_charge(surplus * future, self.discount, self.equipment_years - first_years)
        return dict(net_sale=sale, later_rent=(c["annual"] - credit) / volume,
                    power_price=self.price_kwh + surplus / c["kwh"])

    def equipment_cash(self, rent):
        """End-of-year rent remaining for the computers after normal site costs."""
        if not isfinite(rent) or rent < 0:
            raise ValueError("Use a nonnegative monthly rent")
        c = self.costs()
        return rent * c["sold_kw_months"] - (c["annual"] - c["hardware"])

    def lease_value(self, rent, years):
        """Value at renewal, over a new lease, with no proceeds at retirement.

        Compare with a net sale price if the replacement use of the room just
        pays for itself. Any extra value of that use belongs on the sale side.
        """
        if type(years) is not int or years <= 0:
            raise ValueError("Use a positive whole number of years")
        return self.equipment_cash(rent) / annual_charge(1, self.discount, years)

    def rent_to_match(self, sale, years, room_surplus=0):
        """Rent matching a dealer and the next tenant on the decision date.

        Both inputs are net present amounts at renewal. The replacement
        tenant covers the regular site costs before earning room_surplus.
        Allow a negative surplus if vacating leaves expenses uncovered.
        """
        if (type(years) is not int or years <= 0 or not isfinite(sale)
                or sale < 0 or not isfinite(room_surplus)):
            raise ValueError("Check the net sale, remaining term and room value")
        payment = annual_charge(sale + room_surplus, self.discount, years)
        c = self.costs()
        return (payment + c["annual"] - c["hardware"]) / c["sold_kw_months"]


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
    print(f"Saving on short-term computing to cover Q3 operating loss: {567/5000:.2%}")
    print(f"Four quarters at Q3 sales, $M: {4*16956:,} vs commitments due $70,700M")
    print(f"Oracle Q2 FY27 free cash flow, $M: {6407-30825:,}")
    print(f"115 cases, minutes released: {115*saving_per_case()*60/40:.2f},"
          f" needed to pay for help: {115*.30*60/40:.2f}")
    print(f"A100 throughput needed relative to B200 at list prices: {3.19/7.69:.2%}")
    print("Two or three A100s per hour vs a B200:", 2*3.19, 3*3.19, "vs", 7.69)
    print("Eight A100 cards in Munich, euros (low, high, sum):",
          min(A100_EUR), max(A100_EUR), sum(A100_EUR))
    base = Campus()
    c = base.costs()
    print("Base case", c)
    print("Equipment, $M: year, return, principal recovered, remaining balance")
    for year, earned, recovered, left in capital_recovery(
            base.it_mw * base.equipment_per_mw, base.discount, base.equipment_years):
        print(year, *(round(v/1e6, 3) for v in (earned, recovered, left)))
    cash = 1000*c["sold_kw_months"] - c["energy"] - c["operations"]
    depreciation = base.it_mw*(base.equipment_per_mw / base.equipment_years
                               + base.structure_per_mw / base.building_years)
    print(f"Before financing and taxes, $M: cash {cash/1e6:.3f},"
          f" illustrative operating income {(cash-depreciation)/1e6:.3f}")
    print("Three-year lease at $1,000, net sale ($), later rent ($/kW-month),"
          " five-year energy ceiling ($/kWh)", base.renewal())
    balance = base.equipment_per_mw * base.it_mw
    for year in (1, 2, 3):
        balance = balance * (1 + base.discount) - base.equipment_cash(1000)
        print(f"End of year {year}: ${balance:,.2f} of equipment cost still to recover")
    for rent in (base.renewal()["later_rent"], 700):
        print(f"Renewal at ${rent:,.2f} per kW-month: ${base.equipment_cash(rent):,.0f} per year,"
              f" worth ${base.lease_value(rent, 2):,.0f} today")
    print(f"Gain over $600M sale at $700: ${base.lease_value(700, 2)-600e6:,.0f}")
    print("Present values at renewal, $M:", [
        round(base.equipment_cash(700) / (1+base.discount)**year / 1e6, 3) for year in (1, 2)])
    gap = base.renewal()["net_sale"] - base.lease_value(700, 2)
    print(f"Shortfall at renewal: ${gap:,.0f}, at construction: ${gap/(1+base.discount)**3:,.0f}")
    for room in (0, 200e6):
        print(f"Net sale $600M and room surplus ${room:,.0f} at renewal:"
              f" ${annual_charge(600e6+room, base.discount, 2):,.0f}/year,"
              f" rent ${base.rent_to_match(600e6, 2, room):.2f}/kW-month")
    for previous in (60, 115):
        print(f"DCT billed MW at 60 MW with prior high {previous} MW:",
              billing_mw(115, 60, previous))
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
