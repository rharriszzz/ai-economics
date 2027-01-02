# What goes into the comparison

[Read the article](README.md) · [Inspect the calculator](economics.py) · [Check the tests](test_economics.py)

The comparison asks what an operator must earn for each unit of useful work to
recover all modeled costs, including a 10% real return. All amounts are in
constant US dollars. The model assumes the engineering works and asks how
much room that leaves in the budget.

## Where the numbers come from

| Input | Choice and basis |
| --- | --- |
| Computer | One system with 72 GPUs per spacecraft. [NVIDIA describes 72 GPUs in Kyber Galaxy](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex). The number of systems on board is an assumption. |
| Load | [SpaceX lists up to 250 kW peak and 175 kW average](https://www.spacex.com/spacexai/starmind). Both computers average 175 kW, including time when no customer buys the output. |
| Launch mass | The same specification lists 75 kW per ton. Treating a ton as 1,000 kg, using peak power implies roughly 3,333 kg. The model rounds the mass per average kW to 19 kg, giving 3,325 kg for the whole vehicle. Using average power in the ratio gives 2,333 kg. Try `--mass 2333`. |
| Facility and computer | [JLL's 2026 outlook, page 25](https://www.jll.com/content/dam/jllcom/en/global/documents/reports/research-reports/26-research-global-data-center-outlook-new.pdf#page=25) forecasts \$11.3 million per MW for an air-cooled building and core systems, excluding land and active IT. It gives up to \$25 million per MW for AI technical fit-out. The latter is a rough proxy for installed computing equipment on each side, or \$4.375 million at 0.175 MW. |
| Launch | [Google's launch analysis](https://research.google/blog/exploring-a-space-based-scalable-ai-infrastructure-system-design/) explores prices below \$200/kg if historical improvements continue. Here \$200 and \$100 per delivered kg are hypothetical prices. |

The specifications describe proposed hardware. They do not establish its
production cost, flight mass, reliability or throughput. The rest of the
inputs below are adjustable scenarios.

### Which numbers apply to the Moon?

The AI1 power rating and Earth launch prices describe the Earth-orbit
comparison. [Lunarlink](LUNARLINK.md) contributes no billable hours to it.
To test an alternative supply route, add the assumed launch charge back
to the maximum build allowance. This gives the most an operator could
spend on construction and delivery together, holding computer cost,
output and operations fixed. [Part 5](SCALE.md#what-would-a-lunar-factory-have-to-beat)
shows the result and what needs pricing.

For the separate [delay experiment](latency.py), run `python3 orbit/latency.py`
from the repository root. Each serial exchange adds the round-trip delay
plus `8 × total kB / (1,000 × Mb/s)` seconds. Multiply by the number of
exchanges and add local computing time. For the lunar path, use
`2 × 384,400 / 299,792.458` seconds as the approximate propagation delay.
For low Earth orbit the example allows 0.040 seconds including routing.
The [source notes](REFERENCES.md#lunarlink-sources) distinguish these inputs.

### In orbit

The spacecraft costs \$1.05 million before computing equipment and delivery.
That allowance covers solar power, storage, cooling, structure, controls,
propulsion, communications and integration. Fixed operations cost \$35,000
per year. The base case gives the spacecraft and computer five years of
service together. Use `--premium` for any extra cost in dollars to fly the
computer.

The operator sells 80% of surviving capacity. A healthy year yields
`72 × 8,760 × 0.80 = 504,576` billed hours. Permanent loss measures the
work the system can no longer do after recovery or rerouting. Losing 3% at
each year end leaves `0.97^4 = 88.53%` available in year five. Costs stay
fixed. Temporary interruptions can be represented by lower utilization.

### On Earth

The cost of the building is in millions of dollars per MW. The power ratio is the draw of the whole facility divided by that of the computers.

| Site | Build per MW | Per kWh | Power ratio | Other costs per MW per year |
| --- | ---: | ---: | ---: | ---: |
| Cheap | \$8m | 4.5¢ | 1.10 | \$100,000 |
| Reference | \$11.3m | 7¢ | 1.15 | \$200,000 |
| Constrained | \$15m | 14¢ | 1.30 | \$300,000 |

The building lasts 15 years. The computer lasts five. Operations include
repairs sufficient to maintain output, and 80% of hours are sold. Each asset
has zero residual value at retirement.

The default charges the computer for 175 kW of construction. This assumes the
operator can share capacity or manage peaks. Setting `--ground-capacity-kw 250`
charges it for dedicated peak capacity. Only construction changes. Power and
other operating expenses scale with the average load. At the reference site,
the annual power bill is `175 × 8,760 × 1.15 × 0.07 = $123,406.50`.

The reference site charges \$11,300 per kW for construction. Divide by
the present value factor for 15 years to get its annual charge per kW.
Multiply the gap in cost per useful hour by the 504,576 annual ground
hours, then divide by that annual charge. At \$200/kg with five years of
full capacity, the satellite costs as much as a ground site reserving
46.46 kW above the 175 kW average. [The measured peaks](README.md#which-data-center-on-earth)
illustrate why a builder might share equipment. The contract and workload
determine whether that saving is available.

For an existing room with no other use in the first *d* years, keep the
energy saving in all five years and count the construction charge only
in years *d* + 1 through five. That charge represents the net value of
the next available use of the facility. The model assumes the alternative
tenant would cover its own electricity and other operating costs.
`avoided_bills` in [economics.py](economics.py) prints the savings for
zero, two and five idle years at the reference site. The corresponding
budgets are \$1,453,372, \$1,002,151 and \$467,808 when all other costs
and useful output match. The main table always charges for a full room
from the first year.

For the five amounts set aside in [the launch comparison](README.md),
divide the sum of `facility_per_year` and `energy_per_year` by
`1.1**t` for t from 1 to 5. For a tenant under an unbreakable lease,
use zero for avoidable room rent and count only the metered energy
the tenant saves. Set both amounts to zero if neither payment changes.
In the release example, use the full five-year sum less the immediate
\$200,000 fee. The replacement pays the landlord equivalent net rent.
Never add a landlord's new receipts to the tenant's avoided rent as a
second saving for the same room.

In the same example, dividing the \$665,000 launch by 175 kW and five
years gives \$760 per kW-year. Replace five by the five-year present value
factor to annualize the up-front payment at 10%. This gives \$1,002 per
kW-year. The cost model charges launch once, on the first day.

## How to reproduce the calculation

Pay for hardware and launch up front. Book revenue and operations at year
end. Let **F(n, q)** be the present value of a payment starting at one dollar
in year one and multiplied by **q** each year for **n** years. With annual
discount rate **r**, the [calculator](economics.py) uses the following sum.

```text
F(n, q) = sum over t = 1 through n of q^(t−1) / (1+r)^t

H = first-year billed hours in orbit
G = annual billed hours on the ground
n = spacecraft life in years
g = ground computer life in years
q = 1 − annual permanent loss fraction

discounted hours = H × F(n, q)
orbital cost = computer + premium + spacecraft build + mass × launch price
               + annual orbital operations × F(n, 1)
orbit per hour = orbital cost / discounted hours

ground per hour = (computer / F(g, 1) + construction / F(15, 1)
                   + annual operations + annual electricity) / G
```

The two hourly costs are constant selling prices that would just repay the
modeled investment. To solve for the **maximum launch price**, multiply
ground cost per hour by discounted orbital hours, subtract all orbital
costs except launch, then divide by kilograms. **Max build** instead holds
launch fixed and solves for the spacecraft budget. A negative maximum means
that even a zero price for that item leaves orbit more expensive.

To find the **ground power price** at equal cost, multiply the difference
in hourly costs (orbit minus ground) by the ground hours sold in a year.
Divide by the year's metered kWh and add the result to the original price.
At a \$500/kg launch price, the annual difference is \$332,155 against
the reference site. Spread over 1,762,950 kWh, it adds 18.84 cents
to the original 7 cents. The separate test for **ground capacity**
changes the construction charge alone and leaves electricity use fixed.

**Extra in year 1** is the additional price per hour needed in year one
if the customer pays the ground cost per hour in every later year. The
calculator divides any positive present-value shortfall by `H / (1+r)`.

For the separate profit test, let the net price start at **p** and fall by
a fraction **d** each year. Orbital net present value is
`p × H × F(n, q × (1−d)) − orbital cost`. Set this expression to zero to
find the break-even first-year price. At 6% capacity loss and 10% price
decline, the example needs \$4.29 per hour in year one.

```sh
python3 economics.py --loss 0.06 --decline 0.10
python3 economics.py --years 3 --ground-years 3
python3 economics.py --mass 2333
python3 economics.py --launch 500
python3 figure.py
python3 -m unittest -v
```

## How to check the assumptions

* [The research guide](REFERENCES.md) distinguishes flight data, bench tests and scenarios. [Download the bibliography](references.bib) or [cite the series](REFERENCES.md#how-to-cite-this-work).
* [Part 5](SCALE.md) replaces the flat build allowance with a manufacturing run. [Check the component prices](check_papers.py) and [compute the run average](manufacturing.py).
* [Observation missions](MISSIONS.md) extend the eclipse calculation to other orbits. [Open questions](PLANS.md) list measurements that could change the comparison.

## What would change the answer?

The best comparison would run the same model on the same requests in both
locations and count answers meeting the same quality and latency targets.
Measure useful output over time, including outages, and compare the full
cost of delivering it. The equivalence of one working GPU-hour across the
two systems is an assumption here.

This calculation does not separately price development, land, insurance,
taxes, launch failures, ground stations, exceptional networking costs or
disposal. It does not simulate eclipse cycles, shared failure modes or
demand. It cannot establish a date for profitable service.
