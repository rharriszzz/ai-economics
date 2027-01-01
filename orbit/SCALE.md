# What if we build a million satellites?

[AI Economics](../README.md) · [Research guide](REFERENCES.md) · Revised 1 January 2027

It took 226,000 hours of direct labor to make the 112th Lockheed TriStar, about a sixth as much as the first. How many hours would it take to make the 181st? A glance at [the factory’s records](https://web.stanford.edu/~lanierb/research/Learning_and_Forgetting_AER.pdf#page=6) gives a disconcerting answer. Almost twice as many as the 112th.

The economist C. Lanier Benkard obtained those records from Lockheed. Annual output of the airliner varied from four to 42. The company might simply have kept workers on the payroll through a slump. But hours per plane rose as output picked up again. There had been a strike, too. It was over more than two years before labor hours reached that second peak in March 1980.

How can a factory forget how to build an airplane? Consider [one provision in the machinists’ contract](https://web.stanford.edu/~lanierb/research/Learning_and_Forgetting_AER.pdf#page=4). Senior workers could move up when a better job opened. That left another vacancy. Benkard reports that a single opening could affect as many as ten positions. Nobody had to forget a thing for a great many people to need training.

Experience also carried over imperfectly to a new design. [Benkard estimates](https://web.stanford.edu/~lanierb/research/Learning_and_Forgetting_AER.pdf#page=17) that the first long-range L-1011-500 took about a quarter more labor than another of the older model would have taken. Only one of those two airplanes could be built in that slot. The other lives in the economist’s model.

A million computing satellites would give a factory ample opportunity to get good at making them. The question is how many times it gets to make the same thing.

## The last one and the whole order

Ask for two prices. What would the factory charge for the millionth satellite? What would it charge for the entire order?

Suppose its power and cooling systems become 10% cheaper each time cumulative output doubles after an initial batch. The millionth satellite in this example costs **\$967,000** to build, excluding its computer and launch. The average costs **\$1,084,000**. Multiplying the last price by a million understates the bill by **\$116 billion**, using unrounded prices.

The first half of the order averages \$1,168,047 apiece. The second half averages \$999,530. The \$1.05 million allowance in the initial cost study is enough for the second half. The saving on those vehicles never makes up for the excess on the first half.

![At 10% savings per doubling, the average spacecraft build ends at \$1.084 million, the last at \$967,000. Matching shared ground capacity at \$200 per kilogram allows \$788,372.](scale.svg)

Both prices have their uses. A company deciding whether to start the whole program needs the cost of the whole program. A factory that has already delivered 999,999 units could quite sensibly take one more order at a price its investors would have been foolish to accept for the first million.

## What quantity did Michigan price?

One of the best detailed estimates of an orbital data center also involves a million. In [a study by Lyu and colleagues at Michigan and EPFL, figures 5 and 6](https://crucible.eecs.umich.edu/data/papers/paper-30-orbital-ai-datacenter-an-architectural-analysis.pdf#page=7), it is a million **installed graphics processors**. How many vehicles does that buy?

| GPUs per spacecraft | Spacecraft in service | Installed GPUs |
| ---: | ---: | ---: |
| 72 | 13,888 | 999,936 |
| 512 | 1,953 | 999,936 |
| 1,000 | 1,000 | 1,000,000 |
| 5,000 | 200 | 1,000,000 |

Putting more computers aboard lets them share radios, propulsion and pointing equipment. Eventually the cost of building and handling very large structures catches up. The study’s middle set of assumptions favors 512 GPUs per vehicle. Its optimistic case gives nearly a tie at 1,000 and 5,000. Replacements and servicing determine how many complete spacecraft are built over the 20 years studied.

There is a clue in the [authors’ archived computer model](https://zenodo.org/records/22698121) to a difficulty with quoting a factory price. The optimistic \$25,000 GPU already allows for volume buying or future savings. The \$30,000 laser terminal assumes at least 8,000 units. **No production quantity accompanies the solar array, radiator or coolant loop prices.** Applying a second volume discount to a price that already anticipates it would be very good for the business plan.

## How big is the proposed order?

The [FCC’s Starmind order, pp. 2 and 5](https://eu-assets.contentstack.com/v3/assets/blt23eb5bbc4124baa6/bltf4cdf2af47159e12/6b071c5f5506bb38bca5b0ec/FCC_report_and_order_on_SpaceX_Starmind_AI_constellation_11-25-2026.pdf#page=2), conditionally authorizes backup and emergency radio communications for a constellation of one million satellites. A regulator can describe the scope of a network without a manufacturer having placed a single order for its pumps.

[SpaceX’s May 2026 filing](https://www.sec.gov/Archives/edgar/data/1181412/000162828026036936/spaceexplorationtechnologi.htm) gives a long-term goal of launching 100 GW of computing capacity a year. At 175 kW of average computing load apiece that would take about **571,000 vehicles a year**. The same filing reports roughly 70 Starlink satellites a week at Redmond from December 2025 through April 2026, or 3,640 a year at that pace. The products differ. The comparison gives a sense of how many lines, or how different a line, the higher rate would require.

Even a stable fleet of a million vehicles lasting five years needs 200,000 replacements a year. Replacement can mean redesign. In January 2026 [Airbus announced an order for 340 more OneWeb satellites](https://mediaassets.airbus.com/pm_38_778_778422-xatkchgxc7.pdf), bringing that procurement to 440. More than 600 were already flying. The replacements were to incorporate upgrades and come off a new line in Toulouse. Those three numbers count different things.

A pump that survives a redesign might enjoy the full production run. A radar fitted on 1% of the fleet gets only 10,000 orders. The [605 proposed Lunarlink satellites](LUNARLINK.md) count toward a supplier’s experience only to the extent that they actually get built and use the same parts or processes.

## Where does the discount start?

Take one 72-GPU computer. It draws 175 kW on average. Allow 250 kW of solar output in sunlight so it can work and recharge the battery. At the Michigan study’s optimistic \$2 per watt, that array costs \$500,000.

At 60°C the vehicle needs 185.34 m² of two-sided radiator. The panel costs \$2,000 per square metre. Each square metre also brings 2.2 kg of cooling equipment at \$1,000 per kilogram. Together they cost \$4,200 per square metre, or **\$778,432** for cooling. The power and cooling bill starts at **\$1,278,432**. These are estimates from a model, before launch.

I hold that price through the first **13,888** vehicles. That was my choice, suggested by the first row of the Michigan comparison. The authors never assigned their prices to that batch. It is generous to the factory if the first vehicles cost more.

From there to a million is 6.17 doublings. Each doubling cuts the *next unit’s* power and cooling bill by the chosen percentage. Two successive 10% cuts turn \$100 into \$90 and then \$81. To get the average I add up the prices along the way, including the expensive first batch.

The [Congressional Budget Office](https://www.cbo.gov/publication/59175) illustrates a 5% saving per doubling based on other satellites it examined and explicitly leaves the rate for very large constellations open. I try that and faster improvements. I add \$300,000 per vehicle for storage, power conditioning, structure, propulsion, communications, control and integration. I have no supplier quote for that amount.

Here is what a spacecraft costs once the other systems are included. The last column uses the **mean build price**, adds the computer, launch at \$200/kg and operating costs, and spreads the bill over the useful hours sold.

| Cut per doubling | Last build | Mean build | Per GPU-hour |
| ---: | ---: | ---: | ---: |
| 0% | \$1,578,432 | \$1,578,432 | \$3.5295 |
| 5% | \$1,231,605 | \$1,304,635 | \$3.3864 |
| 10% | \$967,349 | \$1,083,788 | \$3.2709 |
| 15% | \$769,020 | \$907,231 | \$3.1786 |
| 20% | \$622,657 | \$767,415 | \$3.1055 |

The unpriced first batch matters enormously. With the same 10% saving, starting the cuts after 1,000 units puts the average build at **\$827,333**. Starting after 100,000 puts it at **\$1,339,465**.

## What price would win?

The satellite and the data center each get a \$4.375 million computer for five years, sell 80% of available time and earn a 10% real return at their break-even prices. A useful hour buys equal work at equal quality. The spacecraft weighs 3,325 kg. On Earth the operator either shares spare power capacity with other computers or builds for this one’s 250 kW peak. Its power bill reflects the same 175 kW average either way.

What can the factory spend on the average spacecraft and still match the ground price? The last column gives the cut in power and cooling costs needed at each doubling. Each year’s loss of computing capacity in orbit is permanent.

| Ground kW | Launch per kg | Annual loss | Mean build limit | Cut per doubling |
| ---: | ---: | ---: | ---: | ---: |
| 175 | \$200 | 0% | \$788,372 | 19.17% |
| 250 | \$200 | 0% | \$1,210,757 | 6.99% |
| 175 | \$100 | 0% | \$1,120,872 | 9.08% |
| 175 | \$200 | 3% | \$473,767 | 38.26% |

One way to challenge my \$300,000 estimate is to take it out. At 10% savings the first row leaves just **\$4,584** after average power and cooling for every other spacecraft system. The second leaves **\$426,968**. The same factory could beat a customer’s dedicated ground facility and lose to a competitor sharing capacity.

In the first row, if a quarter of power and cooling costs cannot fall at all, the required saving on the rest jumps from 19.17% to **33.52%**. A faster assembly operation can still be paying the same price for its materials.

### Suppose the design changes halfway through

Give the satellite the more favorable **\$100/kg** launch price in the third row and the original 10% saving. After 500,000 vehicles a new design arrives. Unchanged components keep getting cheaper. A replaced family of parts has to start over, at the same starting cost and with the same initial batch size. How much can change before the fleet loses to Earth?

| What starts over | Average build across both designs | Room under the \$1,120,872 limit |
| --- | ---: | ---: |
| Neither system | \$1,083,788 | +\$37,084 |
| Solar array only | \$1,116,742 | +\$4,130 |
| Cooling only | \$1,135,093 | −\$14,221 |
| Both systems | \$1,168,047 | −\$47,175 |

Two separate half-million runs cost an extra **\$84,259 per vehicle** on average. Only \$37,084 is available. Dividing one by the other, the factory can afford to restart about **44%** of the original power and cooling bill. The solar array accounts for 39%. Cooling accounts for 61%. Which set of drawings the engineers can keep matters more than the number of finished satellites on the order form.

The zero carryover on changed parts is deliberately harsh. A new pump might fit the old test stand, or a redesigned panel might use less material from the outset. Lockheed’s records covered direct labor at its California operation and excluded major bought-in assemblies, even the wings. Applying its estimated learning rate to the entire cost of a solar array would be hard to defend. The question the airplane suggests is which workers, tools, processes and suppliers make it into the next design.

## What would a lunar factory have to beat?

[SpaceX has proposed building AI satellites on the Moon](https://content.spacex.com/cms-assets/assets/SpaceX%20IPO%20Roadshow.pdf#page=43). Suppose two factories deliver the same working machine to the same orbit. The first row of the ground comparison already deducts \$665,000 for the trip from Earth. Add that charge back once to get the combined limit for the vehicle and its journey.

| Annual permanent loss | Maximum build and delivery | Left for delivery if the build costs \$1.05 million |
| ---: | ---: | ---: |
| 0% | \$1,453,372 | \$403,372 |
| 3% | \$1,138,767 | \$88,767 |

The computer and ordinary operations remain separate. A lunar bid must cover imports from Earth, a share of the factory and launcher, assembly losses, testing and final delivery. A panel manufactured locally might save freight. A new production line working through its first expensive batch could spend the saving quickly.

## Could it make money?

At a steady \$3.50 per useful hour, 10% manufacturing savings per doubling and \$200/kg launch, an average spacecraft produces **\$438,000** in net present value at 80% utilization. The operator needs to sell about 74.8% of the hours. At 70% the result is **−\$399,000**. Keep 80% but let prices fall 10% a year and it becomes **−\$664,000**. All three cases assume no permanent losses.

A million active spacecraft of this size would draw **175 GW** for computing and need buyers for **504.6 billion GPU-hours a year** at 80% utilization. Cumulative production can reach a million when far fewer are active. Only the active machines need customers today.

The manufacturer has an incentive to promise a long run of identical machines. The customer has an incentive to ask for the newest machine available. I would want a supplier’s price by batch and a buyer’s commitment to take the output. The crucial clause in both contracts may be what happens when a better computer comes along.

*Independent analysis by Richard Harris, prepared with AI assistance.*

<!-- interactive -->

## Reproduce the calculation

<details>
<summary>Production model and worked cases</summary>

Run the [production model](manufacturing.py) with Python 3.8 or newer.
It uses the [component check](check_papers.py) and the [cost model](economics.py).
For example, try a shorter run, a later starting point, a fixed component
share or a separate billion-dollar development program.

```sh
python3 manufacturing.py
python3 manufacturing.py --units 100000 --reduction 0.05
python3 manufacturing.py --start 100000
python3 manufacturing.py --fixed-share 0.25
python3 manufacturing.py --development 1000000000
python3 manufacturing.py --other 0
```

</details>

<details>
<summary>Equations and limits of the comparison</summary>

Use a [unit learning curve, pp. 19–20](https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/18.%20Cost_Module_V1.0.pdf#page=19).
Let **B** be the initial power and cooling subtotal, **n** the total number
produced, **n₀** the size of the initial batch and **d** the fractional
saving per doubling. For the first batch both unit and average cost equal B.
After it, the average is the area under the unit cost curve divided by output.

```text
x = n / n₀
b = log₂(1 − d)
end cost = B × xᵇ
mean cost = B × [1 + (x^(1+b) − 1) / (1+b)] / x
```

For b = −1, use ln(x) for the fraction inside the brackets.
This continuous approximation is within a dollar per satellite of summing
individual units in the million-unit examples. If a share f stays fixed,
apply the curve to (1 − f) × B and add f × B back to each result. Add the
remaining spacecraft cost and any development expense divided by n to the
mean. The script searches for the smallest d that meets each build limit.

For the redesign, let A be the mean component cost of the full run and
H that of the first half. The second half averages 2A − H if nothing
changes. Starting over on a fraction s of the components makes the
full-run average A + s × (H − A). Include the other recurring costs and
allocate development once. A redesign that requires new development
spending would cost more.

The \$1.05 million allowance from Part 1 is replaced in full. Computer,
launch and operations are charged separately. Cheaper commercial processors
could also benefit ground operators. Development is zero in the table.
Adding \$1 billion would add \$1,000 per unit at a million units or \$100,000
at 10,000. Higher volume cannot by itself restore speed lost to a
[custom computer design](HARDWARE.md).

All build costs use constant dollars. The hourly results compare identical
missions valued at each launch date. A company-wide valuation would need a
production calendar, factory capital, financing, launch failures, disposal,
customer growth and evolving terrestrial prices. See the
[manufacturing references](REFERENCES.md#manufacturing-sources) and
[open questions](PLANS.md).

</details>

<details>
<summary>Where to find the quantities and prices in the archive</summary>

Open `artifact-v2.tar.gz` and look under `analysis/`.

* `cost_model/presets/sweeps/gpu_per_sat.yaml` lists the fleet configurations.
* `cost_model/presets/sensitivity_tiers.yaml` documents the optimistic prices and their basis.
* `space_tco_model.py`, section 12, multiplies watts, square metres and loop mass by the corresponding unit prices.

The [paper, pp. 6–8](https://crucible.eecs.umich.edu/data/papers/paper-30-orbital-ai-datacenter-an-architectural-analysis.pdf#page=6)
excludes nonrecurring engineering. Its detailed optimistic case uses \$500/kg
and reports a cost per GPU-kW-year. Here I borrow three component prices and
use the [series model](METHODS.md) to value useful output at \$200/kg.

</details>
