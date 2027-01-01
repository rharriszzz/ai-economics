# Can cheaper launches make orbital AI competitive?

[AI Economics](../README.md) · [Orbital Inference](https://rharriszzz.github.io/ai-economics/orbit/) · Revised 1 January 2027

Suppose somebody offers to cut the price of launching your computer in half. The only catch is that, at the end of each year, the machine will lose 3% of its remaining ability to do useful work. Would you take the deal?

In the case below you would save about **two tenths of a cent per hour**. You could do considerably better by finding out how a data center on Earth shares its electrical equipment.

The job is inference, running an already trained model. Think of a queue of short text requests a spacecraft can answer on its own. One useful GPU-hour buys as many answers as one graphics processor on Earth produces in an hour, with the same quality and response time. If the satellite has to do a job twice to get it right, its customer pays for one answer.

## Where the launch savings go

[Google’s Project Suncatcher team, §2.4](https://arxiv.org/pdf/2511.19468v2), makes an intriguing comparison. At a future launch price of \$200 per kilogram, spreading the ride over the life of a satellite with the power and mass of a Starlink v2 would cost about \$810 per kilowatt per year. The researchers put annual electricity spending in US data centers at roughly \$570 to \$3,000 per kilowatt. A ride to orbit could cost about as much as buying electricity on Earth.

Try it on a different machine. [SpaceX’s AI1](https://www.spacex.com/spacexai/starmind) lists 175 kW average computing power and 250 kW peak. Put one of [NVIDIA’s proposed 72-GPU systems](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex) aboard. I assume a total mass of 3,325 kg, a five-year life and the same \$200/kg ride. That comes to \$665,000. Divide by 175 kW and five years and the trip costs **\$760 per kW per year**. Electricity at 7 cents per kWh with another 15% for cooling and other loads costs **\$705**.

The two bills really are close. But the launch company wants its money up front. At a 10% real return, paying \$665,000 today is equivalent to paying **\$1,002 per kW each year** for five years. And we have yet to pay for anything to put on the rocket.

### What the satellite can replace

Give both operators the same \$4.375 million computer and \$35,000 a year of other operating costs. At first both sell 80% of the hours and lose no capacity. The common bills cancel when comparing locations. That leaves two bills on Earth the satellite owner can use to pay for a spacecraft and its ride.

| Ground expense avoided | How it is priced | Annual cost |
| --- | --- | ---: |
| Building and core systems | 175 kW at \$11,300 per kW, recovered over 15 years at 10% | \$259,989 |
| Electricity | 175 kW × 1.15 × 8,760 hours × \$0.07 | \$123,407 |
| **Total** | | **\$383,396** |

Five year-end payments of that size are worth **\$1,453,372 today** at 10%. Suppose the spacecraft costs \$1.05 million before the computer. The ride can cost at most \$403,372. Divide that by 3,325 kg and the launch company can charge **\$121/kg**. At \$200/kg the vehicle itself has to come in below **\$788,372**.

The \$1.05 million is an allowance. [Applying the optimistic component estimates of one research team](REFERENCES.md#power-and-cooling-costs) to a 250 kW array and a radiator at 60°C uses \$1.28 million for power and cooling alone. Finding a cheap launch is useful mainly if the factory can also find a cheaper way to make the spacecraft.

How does [Starcloud’s Philip Johnston get a break-even launch price of about \$500/kg](https://www.youtube.com/watch?v=94b6i5jI1nE&t=181s)? He [starts with a new solar project on Earth](https://www.youtube.com/watch?v=94b6i5jI1nE&t=112s), including the land, permits and batteries, and assumes continuous sunshine in orbit. Our terrestrial operator already has a grid connection and can buy power at 7 cents.

Try his launch price on our machine. The ride alone costs \$1,662,500, more than our entire spacecraft budget. To afford the ride **and** the \$1.05 million vehicle, the terrestrial alternative would have to cost **25.8 cents per kWh** for power, holding everything else fixed. That gives a developer with an expensive off-grid project a figure to compare with the cost of generating reliable electricity on site.

### The cost of a missing answer

Now put the common bills back in. With \$200/kg launch, all five years of expenditure add up to **\$6.223 million** in today’s money. Halving the launch charge saves \$332,500, or **5.34%**. A healthy year supplies 72 × 8,760 × 0.80 = 504,576 useful hours. The lower launch price looks attractive until we count how many of those hours will remain.

At 3% permanent loss each year, a computer starting at 100% enters year five with 0.97 multiplied by itself four times, or 88.5%. The earliest hours earn their money sooner. Weight each year’s production by the same 10% discount used for the bills and the mission loses **5.28%** of its useful hours. Almost exactly the saving on the rocket.

![A \$200 per kilogram launch with no losses costs \$3.253 per useful orbital hour. A \$100 launch with 3% annual loss costs \$3.251.](cost.svg)

This is a stress test. There is no reason in the model for a cheaper rocket to damage a computer. The comparison prices the value of preserving capacity after recovery and rerouting. With a 3% loss the maximum launch price against the original site falls from \$121 to **\$27/kg**.

## Which data center on Earth?

Imagine two rooms full of identical machines. In one, the machines train a single large model. They do much of their arithmetic at the same time and wait for one another at the same points. In the other, a thousand customers ask questions when they please. One server draws a burst of power reading a long prompt while its neighbor generates a reply a word at a time.

[Pratyush Patel and colleagues, table 4](https://www.microsoft.com/en-us/research/wp-content/uploads/2024/03/GPU_Power_ASPLOS_24.pdf#page=8), measured production clusters at a large cloud provider. The training cluster peaked at **97%** of the power provided. An interactive inference cluster peaked at **79%**. The largest swings over two seconds were 37.5% and 9% of provisioned power. What a facility must be ready to supply depends on how often the machines want their peaks together.

A landlord with many independent jobs can try to spread the cost of the electrical plant across more computers. It may need controls to slow some of them if a rare common peak arrives. A customer reserving a whole room for one synchronized job may insist on full power at all times.

How much can we afford to pay for launch? The last three columns show the most the rocket company can charge per kilogram at three rates of permanent loss in orbit.

| Ground capacity | Ground cost per hour | No loss | 3% a year | 6% a year |
| --- | ---: | ---: | ---: | ---: |
| 175 kW | \$3.12 | \$121 | \$27 | −\$63 |
| 250 kW | \$3.34 | \$248 | \$147 | \$51 |

That minus sign is an awkward opening to a negotiation. Even with free launch the satellite in that case is \$208,000 short of matching the cost on Earth.

Both ground computers still use 175 kW on average. Only the share of construction changes. At \$200/kg with no losses the satellite costs \$3.253 per useful hour. The ground price passes through that value at **221.5 kW**. A site that can avoid charging this tenant for about **11.4%** of its 250 kW peak can match orbit.

The measured 79% peak does not grant a builder permission to remove 21% of its equipment. The observations cover particular machines, workloads and times. A reserve for outages may be essential. But the difference is large enough to make the power contract worth reading before betting on the rocket.

## What if the computer is obsolete in three years?

[Angela Collier](https://www.youtube.com/watch?v=fLAlPZsweI4) points out that in orbit a [new computer might need a new spacecraft](https://www.youtube.com/watch?v=fLAlPZsweI4&t=1908s). Suppose both operators lose their customers after three years. They get nothing for the old computers. The ground operator can let the building to the next generation of machines. The satellite operator retires the whole vehicle. Even without failures, at \$200/kg the required price becomes **\$4.92 per hour in orbit** and **\$4.32 on Earth** with 175 kW charged to the computer.

In that case even a free ride leaves only **\$953,449** to build the spacecraft. Preserving the power and cooling systems for another computer could help. Someone would have to deliver and install the replacement, and the old system would have to fit it. On Earth there is also the possibility of finding a [second tenant for the old machines](https://rharriszzz.github.io/ai-economics/#campus).

An operator can still make money while charging more than a terrestrial competitor. At \$3.50 an hour for five years and \$200/kg launch, the satellite has about **\$472,000** in net present value with no losses and **−\$215,000** with 6% annual loss. An earlier start might persuade a customer to pay a premium. It would take a real deadline and a real order to find out.

The surprising part of the satellite’s budget is how much comes from the building. Just over two thirds of the annual saving available for the spacecraft comes from avoiding construction. Give the ground operator a way to fit one more computer into a building it already has, and much of the case for going to space goes with it.

*This independent analysis and its code were developed by Richard Harris with AI assistance.*

## Try a different assumption

<details>
<summary>Costs, sources and Python calculations</summary>

Read the [assumptions, sources and equations](METHODS.md) or run the
[calculator](economics.py) with Python 3.8 or newer. It needs no extra packages.
Use the `reference` row to reproduce the comparison above.

```sh
python3 economics.py
python3 economics.py --launch 500
python3 economics.py --launch 100 --loss 0.03
python3 economics.py --launch 100 --loss 0.03 --ground-capacity-kw 250
python3 economics.py --loss 0.06 --price 3.50
python3 economics.py --years 3 --ground-years 3
python3 economics.py --help
```

</details>

## Three videos

<details>
<summary>Cooling, launch prices and training networks</summary>

1. **Scott Manley · [Is It Really Impossible To Cool A Datacenter In Space?](https://www.youtube.com/watch?v=FlQYU3m1e80) · 24:30.**
   Start with the [radiator calculation at 2:25](https://www.youtube.com/watch?v=FlQYU3m1e80&t=145s).
   At [11:15](https://www.youtube.com/watch?v=FlQYU3m1e80&t=675s) Earth adds heat,
   and at [19:05](https://www.youtube.com/watch?v=FlQYU3m1e80&t=1145s) he asks
   how to move the heat through a large panel. His 20 kW example gives a
   useful starting point for [scaling up to 175 kW](POWER.md).
2. **Philip Johnston, Starcloud · [Why the Cheapest Compute Will Be in Space](https://www.youtube.com/watch?v=94b6i5jI1nE) · 11:51.**
   The [assumptions at 2:25](https://www.youtube.com/watch?v=94b6i5jI1nE&t=145s)
   lead to [\$500/kg at 3:01](https://www.youtube.com/watch?v=94b6i5jI1nE&t=181s).
   Questions about [radiators at 5:20](https://www.youtube.com/watch?v=94b6i5jI1nE&t=320s)
   and [workloads at 9:20](https://www.youtube.com/watch?v=94b6i5jI1nE&t=560s) follow.
3. **Madison Malone with Jonny Dyer, Muon Space · [Economics of Space-Based Data Centers Explained](https://www.youtube.com/watch?v=18EdMOJdD7w) · 31:51.**
   The discussion of annual cost per kilowatt starts at
   [15:27](https://www.youtube.com/watch?v=18EdMOJdD7w&t=927s).
   Skip to [29:55](https://www.youtube.com/watch?v=18EdMOJdD7w&t=1795s)
   for the problem of connecting training machines.
   [How fast would those links have to be?](WORKLOADS.md)

</details>
