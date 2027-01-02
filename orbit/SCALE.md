# What if we build a million satellites?

[AI Economics](../README.md) · [Research guide](REFERENCES.md) · Revised 1 January 2027

It took 226,000 hours of direct labor to make the 112th Lockheed TriStar, about a sixth as much as the first. How many hours would it take to make the 181st? A glance at [the factory’s records](https://web.stanford.edu/~lanierb/research/Learning_and_Forgetting_AER.pdf#page=6) gives a disconcerting answer. Almost twice as many as the 112th.

The economist C. Lanier Benkard obtained those records from Lockheed. The factory turned out as few as four planes a year and as many as 42. Perhaps the company kept workers on the payroll through a slump. Then you’d expect a lot of people billing their time to very few airplanes. But the second peak in labor hours came as production picked up again.

There had been a strike, too. It was over more than two years before plane number 181 was finished in March 1980. What the strike was about turns out to be more interesting than how long it lasted.

How can a factory forget how to build an airplane? Consider [one provision in the machinists’ contract](https://web.stanford.edu/~lanierb/research/Learning_and_Forgetting_AER.pdf#page=4). When a better job opened, a worker with seniority could claim it. That left another vacancy to be filled under the same rules. Benkard reports that a single opening could affect as many as ten positions. Nobody had to forget a thing for a great many people to need training.

[In a footnote](https://web.stanford.edu/~lanierb/research/Learning_and_Forgetting_AER.pdf#page=7) Benkard tells us what Lockheed managers said the strike had been about. Management had tried to get rid of those very rights. The machinists kept them. Seniority also counted when layoffs came. A rule that gave an experienced worker some protection against losing a job could also disperse the experience of a team. The records don’t tell us how many hours on the 181st plane were spent teaching people their new jobs.

Experience also carried over imperfectly to a new design. [Benkard estimates](https://web.stanford.edu/~lanierb/research/Learning_and_Forgetting_AER.pdf#page=17) that the first long-range L-1011-500 took about a quarter more labor than another of the older model would have taken. Only one of those two airplanes could be built in that slot. The other lives in the economist’s model.

A million computing satellites would give a factory ample opportunity to get good at making them. The question is how many times it gets to make the same thing.

Halfway through that enormous order, an engineer offers a new design. How much better would it have to be to justify upsetting the factory?

## The last one and the whole order

Ask for two prices. What would the factory charge for the millionth satellite? What would it charge for the entire order?

Suppose power and cooling get 10% cheaper with each doubling of cumulative output after an initial batch. Leave the rest of the vehicle alone. In the example I’ll work through, the millionth satellite costs **\$967,349** to build, excluding its computer and launch. The average across the order is **\$1,083,788**. Multiplying the last price by a million understates the bill by **\$116 billion**.

Which price would you quote a customer? That depends on when the telephone rings. A factory that has already delivered 999,999 units could quite sensibly take one more order at a price its investors would have been foolish to accept for the first million.

Try an offer of a million dollars apiece, with the line open, no better use for it and the customer paying separately for the computers and delivery. Almost \$33,000 to the good on that last vehicle. On the entire order the factory would be about \$84 billion short. Now let the telephone ring after half the deliveries. Neither figure tells us what to do. We need the bill for the machines we haven’t yet made.

## How big is the proposed order?

The [FCC’s Starmind order, pp. 2 and 5](https://eu-assets.contentstack.com/v3/assets/blt23eb5bbc4124baa6/bltf4cdf2af47159e12/6b071c5f5506bb38bca5b0ec/FCC_report_and_order_on_SpaceX_Starmind_AI_constellation_11-25-2026.pdf#page=2), conditionally authorizes backup and emergency radio communications for a constellation of one million satellites. A regulator can describe the scope of a network without a manufacturer having placed a single order for its pumps.

Even a stable fleet of a million vehicles lasting five years needs 200,000 replacements a year. Replacement can mean redesign. In January 2026 [Airbus announced an order for 340 more OneWeb satellites](https://mediaassets.airbus.com/pm_38_778_778422-xatkchgxc7.pdf), bringing that procurement to 440. More than 600 were already flying. The replacements were to incorporate upgrades and come off a new line in Toulouse. Those three numbers count different things.

A pump that survives a redesign might enjoy the full production run. A radar fitted on 1% of the fleet gets only 10,000 orders. The [605 proposed Lunarlink satellites](LUNARLINK.md) count toward a supplier’s experience only to the extent that they actually get built and use the same parts or processes.

<details>
<summary>What it would take to launch 100 gigawatts a year</summary>

[SpaceX’s May 2026 filing](https://www.sec.gov/Archives/edgar/data/1181412/000162828026036936/spaceexplorationtechnologi.htm) gives a long-term goal of launching 100 GW of computing capacity a year. At 175 kW of average computing load apiece that would take about **571,000 vehicles a year**. The same filing reports roughly 70 Starlink satellites a week at Redmond from December 2025 through April 2026, or 3,640 a year at that pace. The products differ. The comparison gives a sense of how many lines, or how different a line, the higher rate would require.

</details>

Even with the order book in hand, there’s a rather delicate part to asking a supplier for a volume discount. How much volume was already in the price?

## What quantity did Michigan price?

One of the best detailed estimates of an orbital data center also involves a million. In [a study by Lyu and colleagues at Michigan and EPFL, figures 5 and 6](https://crucible.eecs.umich.edu/data/papers/paper-30-orbital-ai-datacenter-an-architectural-analysis.pdf#page=7), it is a million **installed graphics processors**, or GPUs. How many vehicles does that buy?

| GPUs per spacecraft | Spacecraft in service | Installed GPUs |
| ---: | ---: | ---: |
| 72 | 13,888 | 999,936 |
| 512 | 1,953 | 999,936 |
| 1,000 | 1,000 | 1,000,000 |
| 5,000 | 200 | 1,000,000 |

Putting more computers aboard lets them share radios, propulsion and pointing equipment. Eventually the cost of building and handling very large structures catches up. The study’s middle set of assumptions favors 512 GPUs per vehicle. Its optimistic case gives nearly a tie at 1,000 and 5,000. Replacements and servicing determine how many complete spacecraft are built over the 20 years studied.

There is a clue in the [authors’ archived computer model](https://zenodo.org/records/22698121) to a difficulty with quoting a factory price. The optimistic \$25,000 GPU already allows for volume buying or future savings. The \$30,000 laser terminal assumes at least 8,000 units. **No production quantity accompanies the solar array, radiator or coolant loop prices.** Applying a second volume discount to a price that already anticipates it would flatter the business plan.

## Where does the discount start?

Take one 72-GPU computer. It draws 175 kW on average. Allow 250 kW of solar output in sunlight so it can work and recharge the battery. At the Michigan study’s optimistic \$2 per watt, that array costs \$500,000.

Count another 15 kW for pumps and other equipment and 6 kW of heat from recharging the battery. Disposing of nearly 196 kW with [a radiator at 60°C](POWER.md#what-does-a-square-metre-of-radiator-mean) takes 185.34 m² of panel with both sides exposed. The panel costs \$2,000 per square metre. Each square metre also brings 2.2 kg of cooling equipment at \$1,000 per kilogram. Together they cost \$4,200 per square metre, or **\$778,432** for cooling. The power and cooling bill starts at **\$1,278,432**. These are estimates from a model, before launch.

That \$2,000 has a familiar ring to it. In the [choice between two computers](HARDWARE.md) I supposed the builder would cut the delivered price by \$2,000 for each square metre I could do without. Here \$2,000 is the estimated cost of the panel alone. Suppose all the pipework has already been ordered and the launch price is fixed. The amount I can save by making the radiator smaller could be quite different from the amount I spent per square metre designing it in the first place.

I hold the entire \$1,278,432 subtotal steady through the first **13,888** vehicles. That was my choice, suggested by the first row of the Michigan comparison. The authors never assigned their prices to that batch. It is generous to the factory if the first vehicles cost more.

From there to a million is 6.17 doublings. I’ll use what manufacturers call a *learning curve*. Each doubling cuts the *next unit’s* power and cooling bill by the chosen percentage. Two successive 10% cuts turn \$100 into \$90 and then \$81. To get the average I add up the prices along the way, including the expensive first batch.

The [Congressional Budget Office](https://www.cbo.gov/publication/59175) illustrates a 5% saving per doubling based on other satellites it examined and explicitly leaves the rate for very large constellations open. I try that and faster improvements. I add \$300,000 per vehicle for storage, power conditioning, structure, propulsion, communications, control and integration. I have no supplier quote for that amount.

Look at the two middle columns. To see how the average in the 10% row comes about, divide the order in two. The first half costs \$1,168,047 apiece. Subtract the cost of those deliveries from the whole bill and divide by the 500,000 machines still to come. The second half averages **\$999,530**. That million-dollar offer just squeaks through, with \$470 apiece to spare if we keep making the same vehicle. For the last column I start with the *mean* build price and add the computer, a ride at \$200/kg and five years of operations. What must I charge per hour to pay for the lot?

| Cut per doubling | Last build | Mean build | Per GPU-hour |
| ---: | ---: | ---: | ---: |
| 0% | \$1,578,432 | \$1,578,432 | \$3.5295 |
| 5% | \$1,231,605 | \$1,304,635 | \$3.3864 |
| 10% | \$967,349 | \$1,083,788 | \$3.2709 |
| 15% | \$769,020 | \$907,231 | \$3.1786 |
| 20% | \$622,657 | \$767,415 | \$3.1055 |

Moving the point at which the discount starts makes an extraordinary difference. With the same 10% saving, starting the cuts after 1,000 units puts the average build at **\$827,333**. Starting after 100,000 puts it at **\$1,339,465**.

The [first cost comparison](README.md) allowed \$1.05 million for a finished spacecraft before the computer and launch. The 10% factory gets under that price on the second half of the order. Over the full run it overspends the allowance by \$34 billion. And the allowance itself may be too generous.

## What price would win?

The satellite and the data center each get a \$4.375 million computer for five years, sell 80% of available time and earn a 10% real return at their break-even prices. A useful hour buys equal work at equal quality. The spacecraft weighs 3,325 kg. Set aside \$35,000 a year for operations in either place. On Earth the operator either shares spare power capacity with other computers or builds for this one’s 250 kW peak. Its power bill reflects the same 175 kW average either way.

Think of the ground costs we escape by putting the computer into orbit. At seven cents a kilowatt-hour and 15% extra consumption for cooling and other loads, we save \$123,407 a year on electricity. If our share of the building is 175 kW at \$11,300 per kW, we save another \$259,989 a year, recovering the building cost over fifteen years. At 10%, it takes \$1,453,372 on the day of launch to pay those five year-end bills. That’s the most the satellite builder and the launch company can have between them, assuming the machines work equally well.

At \$200/kg the rocket company gets \$665,000 of that. The factory can have **\$788,372**. The following chart shows just how far even the millionth satellite has to go at 10% savings per doubling.

![At 10% savings per doubling, the average spacecraft build ends at \$1.084 million, the last at \$967,000. Matching shared ground capacity at \$200 per kilogram allows \$788,372.](scale.svg)

Give the ground operator a more expensive building, cut the launch price or allow for permanent failures in orbit and the limit changes. Compare the first two rows to see what the ground customer’s power reservation is worth.

| Ground kW | Launch per kg | Annual loss | Mean build limit | Cut per doubling |
| ---: | ---: | ---: | ---: | ---: |
| 175 | \$200 | 0% | \$788,372 | 19.17% |
| 250 | \$200 | 0% | \$1,210,757 | 6.99% |
| 175 | \$100 | 0% | \$1,120,872 | 9.08% |
| 175 | \$200 | 3% | \$473,767 | 38.26% |

One way to challenge my \$300,000 estimate is to take it out. At 10% savings the first row leaves just **\$4,584** after average power and cooling for every other spacecraft system. The second leaves **\$426,968**. The same factory could beat a customer’s dedicated ground facility and lose to a competitor sharing capacity.

<details>
<summary>What if materials keep costing the same?</summary>

In the first row, if a quarter of power and cooling costs cannot fall at all, the required saving on the rest jumps from 19.17% to **33.52%**. A faster assembly operation can still be paying the same price for its materials.

</details>

<details>
<summary id="what-would-a-lunar-factory-have-to-beat">What would a lunar factory have to beat?</summary>

[SpaceX has proposed building AI satellites on the Moon](https://content.spacex.com/cms-assets/assets/SpaceX%20IPO%20Roadshow.pdf#page=43). Suppose two factories deliver the same working machine to the same orbit. The first row of the ground comparison already deducts \$665,000 for the trip from Earth. Add that charge back once to get the combined limit for the vehicle and its journey.

| Annual permanent loss | Maximum build and delivery | Left for delivery if the build costs \$1.05 million |
| ---: | ---: | ---: |
| 0% | \$1,453,372 | \$403,372 |
| 3% | \$1,138,767 | \$88,767 |

The computer and ordinary operations remain separate. A lunar bid must cover imports from Earth, a share of the factory and launcher, assembly losses, testing and final delivery. A panel manufactured locally might save freight. A new production line working through its first expensive batch could spend the saving quickly.

</details>

### Suppose the design changes halfway through

Give the satellite the more favorable **\$100/kg** launch price in the third row and the original 10% saving per doubling. After 500,000 vehicles a new design arrives. Unchanged components keep getting cheaper. A replaced family of parts has to start over, at the same starting cost and with the same initial batch size. How much can change before the fleet loses to Earth?

| What starts over | Average build across both designs | Room under the \$1,120,872 limit |
| --- | ---: | ---: |
| Neither system | \$1,083,788 | +\$37,084 |
| Solar array only | \$1,116,742 | +\$4,130 |
| Cooling only | \$1,135,093 | −\$14,221 |
| Both systems | \$1,168,047 | −\$47,175 |

Two separate half-million runs cost an extra **\$84,259 per vehicle** on average. Only \$37,084 is available. Dividing one by the other, the factory can afford to restart about **44%** of the original power and cooling bill. The solar array accounts for 39%. Cooling accounts for 61%. Which set of drawings the engineers can keep matters more than the number of finished satellites on the order form.

So far I’ve asked an engineer to draw up a new satellite, lose half a million units’ worth of practice and offer the customer exactly the same performance. It’s time to let the engineer make a case.

### What would three percent more work buy?

Here’s a proposal I’d be very tempted to accept. The new design delivers **2% more good answers** at the same weight and power. We can use every one. I’ve run the figures on the whole program. Even after starting over on both systems, the cost per answer beats the bid from Earth.

I would vote against it.

### The order we can still change

Let’s give the factory and the satellite operator a common owner. It’s halfway through the run. The owner can keep the old drawings and pay \$999,530 per vehicle for the remaining order. Or it can take the engineer’s advice and pay \$1,168,047. On average each **new** satellite costs an extra **\$168,517**. The \$84,259 figure spread that expense over twice as many vehicles. I can’t see how to get the first 500,000 machines to help. They’re gone.

The engineer has a good objection. A 2% improvement in answers makes better use of everything that goes up with those panels. At \$100/kg the ride costs \$332,500. Add the \$4.375 million computer and five years of operations at \$35,000 a year, worth \$132,678 at launch. These common expenses come to \$4.84 million. The redesign needs to earn its keep on the cost of producing an answer with the *entire machine*.

Call the work of one old satellite over its life a mission’s worth of answers. With the old design, the next half-million machines cost **\$5,839,707** apiece including all those expenses. The new design costs **\$6,008,225** and delivers **1.02** missions’ worth. To compare the cost of the same number of answers at these batch prices, divide \$6,008,225 by 1.02. That’s **\$5,890,416** per mission’s worth. I’m spending about \$51,000 more to get the same answers.

The engineer needs to give me \$168,517 divided by \$5,839,707, or **2.89%** more answers, to hold the cost per answer steady. At **3%** I’d take the new design.

### How did we beat Earth?

Reopen the books on the whole program. The ground bid for one mission’s worth of answers is **\$5,961,050**. That’s the computer, five years of operations and the \$1,453,372 for the building and power on Earth. It’s also the most I could spend to match that bid in orbit. I’ll value each mission on its own launch date, in constant dollars. The average satellite with a full restart costs \$6,008,225. Both halves of the order had to start from scratch.

The difference is \$47,175 per satellite. To earn that back at the ground price takes about 0.79% more answers across the fleet. Only half the machines can improve, so each new one needs to deliver **1.58%** more. Our engineer offered 2%. The fleet as a whole delivers 1% more answers, at an average of \$6,008,225 divided by 1.01, or **\$5,948,737** per original mission’s worth.

| Which work are we pricing? | Keep the old design | Take the 2% improvement |
| --- | ---: | ---: |
| Whole program, per mission’s worth | \$5,923,966 | \$5,948,737 |
| Remaining order, per mission’s worth | \$5,839,707 | \$5,890,416 |

Both columns beat Earth. That was the part of the sales pitch I would have liked to hear. The useful comparison at the factory is along the bottom row.

There’s a wrinkle if the order specifies exactly half a million more satellites and we can sell *all* the extra answers at a fixed price. Then I want to know how much money comes in on the additional sales. At the ground price, 2% of \$5,961,050 brings in \$119,221 per changed vehicle. I’ll spend \$168,517 to get it. I’m still against. At this selling price it takes **2.83%** more output to make the change pay. That’s a little less than the 2.89% needed to lower my own cost per answer. I was making money on the old satellite. I can afford to earn a little less per answer if I can sell enough more of them.

I’ve given the engineer free design work and assumed a rival on Earth can’t adopt the same improvement. In another respect I’ve made the job particularly difficult. I’ve had the factory lose every bit of experience with the parts that change. A new pump might fit the old test stand, or a redesigned panel might use less material from the outset. Lockheed’s records covered direct labor at its California operation and excluded major bought-in assemblies, even the wings. Applying its estimated learning rate to the entire cost of a solar array would be hard to defend. The question the airplane suggests is which workers, tools, processes and suppliers make it into the next design.

## Could it make money?

“If I can sell enough” is doing a good deal of work there. The factory can get faster at building satellites without the sales department getting any faster at finding customers.

Go back to the original design, a 10% saving per doubling on power and cooling and a **\$200/kg** launch. The mean build is \$1,083,788. That’s \$33,788 above the \$1.05 million allowance in the launch comparison, which is why the orbital cost here is \$3.271 an hour against \$3.253 there. Suppose the operator gets \$3.50. Perhaps the cheaper computer room on Earth has a waiting list. Sell 80% of the hours every year and the average spacecraft earns **\$438,124** above the required return in today’s money.

Now let customers take a year to get used to us. Sell 50% the first year and 80% in each of the next four. We missed sales on 30% of 72 processors’ 8,760 hours, or 189,216 hours. At \$3.50 that’s a missing check for **\$662,256** at the end of year one. It would have been worth \$602,051 on launch day. There goes the \$438,124. We’re **\$163,927 short**.

Try the same disappointing year at the other end of the mission, when a better computer has just come out. A check for \$662,256 due five years from now would be worth \$411,209 today. This time we’re still **\$26,915 ahead**. Both sales departments sold exactly 2,333,664 hours. Both can truthfully report that the machine was 74% booked over its life.

If we sell the same share every year, we need about 74.8% to break even. At a steady 70% the result is **−\$399,000**. Keep 80% but let prices fall 10% a year and it becomes **−\$664,000**. All these cases assume no permanent losses.

A million active spacecraft of this size would draw **175 GW** for computing and need buyers for **504.6 billion GPU-hours a year** at 80% utilization. An old factory can celebrate its millionth delivery with far fewer satellites still in service. Only the active machines need customers today.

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

For the gain in output needed on the second design alone, add the common
computer, launch and operating cost to each second-half build price.
Divide the extra cost per changed vehicle by the complete cost of one
old-design vehicle from that half. Exclude development costs already paid
when deciding what to build next. For the full program against Earth,
divide the mean overrun by the complete cost at the ground limit and
double it, since only half of the machines improve. Both bids assume
unchanged 80% paid utilization, no attrition and equally useful answers.
Run the default model for both thresholds at \$100/kg. For a fixed fleet
and a fixed selling price equal to the ground rate, divide the extra cost
by the revenue on a normal mission at that price. The unit-cost comparison
uses unchanged batch prices and compares cost per answer at each output.
It does not recompute the learning curve for a shorter production order.

`Run.sales_value` takes a sequence of annual sales fractions. Multiply
each year's surviving capacity by the share sold and the year's net
price. Discount each payment to launch and deduct the same present cost
as in `Run.economics`. Each of the three calendars averages 74% over five
years. The difference is the date of the missing sales.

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
