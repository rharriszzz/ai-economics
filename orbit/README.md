# Can cheaper launches make orbital AI competitive?

[AI Economics](../README.md) · [Orbital Inference](https://rharriszzz.github.io/ai-economics/orbit/) · Revised 1 January 2027

Suppose somebody offers to cut the price of launching your computer in half. The only catch is that, at the end of each year, the machine will lose 3% of its remaining ability to do useful work. Would you take the deal?

In the case below you would save about **two tenths of a cent per hour of a processor’s time**. Before accepting, I’d ask for a price from a data center on Earth. How the neighbors there share the electrical equipment could matter more than the price of the rocket.

The job is inference, running an already trained model. Think of a queue of short text requests a spacecraft can answer on its own. Take one graphics processor, or GPU, on Earth and count the answers it produces in an hour. A *useful GPU-hour* in either place buys that many answers of the same quality delivered just as promptly. If the satellite has to do a job twice to get it right, its customer pays for one answer.

Start with the argument for cheap launches at its most attractive. Once the computer is up there, nobody sends it an electricity bill.

## Where the launch savings go

[Google’s Project Suncatcher team](https://arxiv.org/pdf/2511.19468v2) makes an intriguing comparison in section 2.4. At a future launch price of \$200 per kilogram, spreading the ride over the life of a satellite with the power and mass of a Starlink v2 would cost about \$810 per kilowatt per year. The researchers put annual electricity spending in US data centers at roughly \$570 to \$3,000 per kilowatt. A ride to orbit could cost about as much as buying electricity on Earth.

Try it on a different machine. [SpaceX’s AI1](https://www.spacex.com/spacexai/starmind) lists 175 kW average computing power and 250 kW peak. Put one of [NVIDIA’s proposed 72-GPU systems](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex) aboard. I assume a total mass of 3,325 kg, a five-year life and the same \$200/kg ride. That comes to \$665,000. Divide by 175 kW and five years and the trip costs **\$760 per kW per year**. Back on Earth, running one kilowatt of computing for all 8,760 hours of the year at 7 cents per kilowatt-hour, with another 15% for cooling and other loads, costs **\$705**.

The two bills really are close. But a data center can pay for next year’s electricity out of next year’s sales. The launch company wants its money up front. Suppose the buyer can earn 10% a year above inflation on comparable investments. I’ll keep every price here in dollars of today’s purchasing power. Pay the buyer \$133,000 a year for five years and you’ve returned the \$665,000, down to the last dollar. The buyer has earned nothing on that money while waiting.

Give the money its alternative earnings as well. At the end of the first year there’s \$66,500 to earn on the whole sum. After the buyer gets some of its money back there’s less to earn on. The level payment that does both jobs and leaves nothing outstanding after five years is \$175,425. Divide by 175 kW and that cheap ride now costs **\$1,002 per kW each year**. And we have yet to pay for anything to put on the rocket.

### What the satellite can replace

Imagine the buyer of a \$4.375 million computer considering two delivery addresses. One is a new data center with a grid connection. The other is a spacecraft on the factory floor. In either place the computer will last five years, sell 80% of its time and cost \$35,000 a year to operate, apart from electricity and the cost of housing it. Assume for now that it works equally well in both places.

We can cross the \$4.375 million and the \$35,000 off both bids. We have to pay them whichever way we jump. The interesting question is what the buyer could afford to pay for a spacecraft and a ride with the money saved by giving up the room on Earth.

| Ground expense avoided | How it is priced | Annual cost |
| --- | --- | ---: |
| Building and core systems | 175 kW at \$11,300 per kW, recovered over 15 years at 10% | \$259,989 |
| Electricity | 175 kW × 1.15 × 8,760 hours × \$0.07 | \$123,407 |
| **Total** | | **\$383,396** |

If the building lasts fifteen years, why charge the computer for only five? A second tenant and then a third can use the same switchgear and cooling pipes. The \$259,989 is the annual payment that would recover \$1,977,500 of construction costs and earn the owner 10% over those fifteen years. Our computer pays the first five installments. If all the later tenants are imaginary, the builder has a problem. In this example the satellite retires with its first computer.

### A check for the rocket company

The rocket company will take a check today. We’ve found it five annual savings of \$383,396. What size check can we write?

We just turned a purchase price into a series of payments. Try running the calculation backwards. Imagine we decide to stay on Earth and set aside enough money this morning to pay every one of those bills as it falls due. For the first one we need \$348,542. At 10% that earns \$34,854 by the end of the year. For the last bill we have the luxury of earning a return for five years, including a return on the previous years’ earnings. We need to put aside only \$238,059. Each year we leave it alone, it grows into the sum we’d have needed for a bill one year nearer.

| Bill due at the end of | Amount to set aside today |
| --- | ---: |
| Year 1 | \$348,542 |
| Year 2 | \$316,856 |
| Year 3 | \$288,051 |
| Year 4 | \$261,865 |
| Year 5 | \$238,059 |
| **All five, before rounding** | **\$1,453,372** |

Pay the bills from this fund and it ends up empty. Send the computer to space and we can spend the fund. That is what it means to say the *present value* of the savings is **\$1,453,372**. At this return, five year-end bills of a dollar each cost about \$3.79 today. Now we can check that payment for the ride. Divide the \$665,000 price by 3.7908, keeping two more decimal places, and we get our \$175,425 a year.

The spacecraft builder gets first crack at the money. Suppose the vehicle costs \$1.05 million before the computer. That leaves **\$403,372**. Divide by 3,325 kg and the launch company can charge **\$121/kg**. Let the rocket company go first at \$200/kg and the vehicle itself has to come in below **\$788,372**. It’s the same money.

The \$1.05 million is an allowance. [Applying the optimistic component estimates of one research team](REFERENCES.md#power-and-cooling-costs) to a 250 kW array and a radiator at 60°C uses \$1.28 million for power and cooling alone. Finding a cheap launch is useful mainly if the factory can also find a cheaper way to make the spacecraft.

<details>
<summary>How could a launch at $500 per kilogram pay?</summary>

How does [Starcloud’s Philip Johnston get a break-even launch price of about \$500/kg](https://www.youtube.com/watch?v=94b6i5jI1nE&t=181s)? He [starts with a new solar project on Earth](https://www.youtube.com/watch?v=94b6i5jI1nE&t=112s), including the land, permits and batteries, and assumes continuous sunshine in orbit. Our terrestrial operator already has a grid connection and can buy power at 7 cents.

Try his launch price on our machine. The ride alone costs \$1,662,500, more than our entire spacecraft budget. To afford the ride **and** the \$1.05 million vehicle, the terrestrial alternative would have to cost **25.8 cents per kWh** for power, holding everything else fixed. That gives a developer with an expensive off-grid project a figure to compare with the cost of generating reliable electricity on site.

</details>

### The cost of a missing answer

We crossed the computer off the two bids on the understanding that both machines would produce the same number of answers. Imagine losing a processor for good. Its share of the original purchase price is still in the bill. The remaining processors have to earn it back.

Now put the common bills back in. With a \$200/kg launch, the computer, spacecraft and ride cost \$6.09 million. Five year-end operating bills of \$35,000 cost another \$132,678 in today’s money, bringing us to **\$6.223 million**. Halving the launch charge saves \$332,500, or **5.34%**. A healthy year supplies 72 × 8,760 × 0.80 = 504,576 useful hours. The lower launch price looks attractive until we count how many of those hours will remain.

After one year the computer has 97% of its original capacity. After two it has 97% of that 97%. By the start of year five, four such losses leave 88.5% of the original output. An early failure takes answers out of every later year. By the end of the mission we’re carrying almost the entire history of failures.

What would the healthy satellite earn at a dollar an hour? Five payments of \$504,576, worth \$504,576 times 3.7908, or about \$1.913 million, before the launch. To cover \$6.223 million at that volume we need **\$3.253 a useful hour**. The landlord on Earth can work backwards the same way from a smaller investment.

Now try selling the worn machine’s hours for a dollar apiece. We’d miss a good many sales in year five, but a dollar received then could pay for only 62 cents’ worth of rocket this morning. A dollar in year one could pay for 91 cents. Put the shrinking sales through the same calculation as the bills. We lose **5.28%** of the value of the work, almost exactly the percentage we saved on the rocket. We’d get the same percentage at any constant price. Raise the price until the receipts cover the cheaper investment, and we’re at **\$3.251 an hour**.

![A \$200 per kilogram launch with no losses costs \$3.253 per useful orbital hour. A \$100 launch with 3% annual loss costs \$3.251.](cost.svg)

There’s no suggestion that a cheaper rocket damages its cargo. The point of tying the two offers together is to see how much a buyer could afford to spend keeping the computer productive. Avoiding the damage is worth almost half the launch bill. At 3% permanent annual loss the most we can offer for launch and still match the new data center falls from \$121 to **\$27/kg**.

## Which data center on Earth?

We’ve given the builder of the data center a remarkably easy time. What happened to the other 75 kilowatts?

The computer averages 175 kW but can draw 250. So far we’ve paid for electrical equipment to deliver only the average. Yet the machine might ask for the rest at any moment. Whether the builder can offer that deal depends partly on what the neighbors are doing.

Imagine two rooms full of identical machines. In one, the machines train a single large model. They do much of their arithmetic at the same time and wait for one another at the same points. In the other, a thousand customers ask questions when they please. One server draws a burst of power reading a long prompt while its neighbor generates a reply a word at a time.

[Pratyush Patel and colleagues, table 4](https://www.microsoft.com/en-us/research/wp-content/uploads/2024/03/GPU_Power_ASPLOS_24.pdf#page=8), measured production clusters at a large cloud provider. The training cluster peaked at **97%** of the power provided. An interactive inference cluster peaked at **79%**. The largest swings over two seconds were 37.5% and 9% of provisioned power. What a facility must be ready to supply depends on how often the machines want their peaks together.

A landlord with many independent jobs can try to spread the cost of the electrical plant across more computers. It may need controls to slow some of them if a rare common peak arrives. A customer reserving a whole room for one synchronized job may insist on full power at all times.

Try the two extremes for one computer doing the same job. In a dedicated room the tenant pays for equipment to deliver the full 250 kW peak. In a shared room it pays for just the 175 kW average. The meter records exactly the same number of kilowatt-hours either way. Compare the two entries in each of the last three columns. They show the most we can pay the rocket company per kilogram and still match the price on Earth.

| Ground capacity | Ground cost per hour | No loss | 3% a year | 6% a year |
| --- | ---: | ---: | ---: | ---: |
| 250 kW | \$3.34 | \$248 | \$147 | \$51 |
| 175 kW | \$3.12 | \$121 | \$27 | −\$63 |

That minus sign is an awkward opening to a negotiation. Even with free launch the satellite in that case is \$208,000 short of matching the cost on Earth.

The \$200/kg ride that looked expensive in the first calculation now comes in under the \$248/kg limit for a healthy satellite competing with a dedicated room. At **221.5 kW** the two bids are equal. The ground operator can erase the advantage of orbit by trimming just **11.4%** from the capacity it charges to the tenant.

The measured 79% peak does not grant a builder permission to remove 21% of its equipment. The observations cover particular machines, workloads and times. A reserve for outages may be essential. But the difference is large enough to make the power contract worth reading before betting on the rocket.

### A room with nobody in it

Here’s an objection to the whole exercise. What if the data center is already built? The electrician has cashed the check. Has the satellite just lost its biggest saving?

Suppose we own the building as well as the computer. There’s a second customer at the door, pen in hand, willing to sign a five-year lease. After paying the costs of serving that tenant, we’d have exactly \$259,989 a year left over. Install our own computer and we turn down five rent checks worth **\$985,564** today. Add the \$467,808 we’d spend on electricity for our machine and we are back to the full \$1,453,372. The cost of building the room is sunk. The chance to rent it is alive and well.

Suppose the second customer won’t be ready for two years. We can still save five years of electricity by going to space. We can free the room for only three rent checks, starting at the end of year three. Those are worth \$534,343 today. Together the savings leave **\$1,002,151** for a \$1.05 million spacecraft. Even a free launch won’t quite do.

Let the room stand empty the whole five years and suppose the upkeep is the same whether we occupy it or leave it vacant. Going to orbit frees **\$467,808**. I can find the old construction invoice quite easily. I can’t get any of the money back.

### Who signed the lease?

This time we rent the room from somebody else for \$259,989 a year. The landlord has another tenant waiting and tells us there’s nearly a million dollars’ worth of room to be had by moving our computer out. We look at our own copy of the lease. We’ve signed for five years, we can’t cancel and we have no right to sublet. We’d owe the rent if the machine were at the bottom of the Atlantic.

We can stop a separate electricity meter and save the \$467,808. If even the power is included in a fixed payment with no refund for unused energy, we can save **nothing** on either bill. The utility may send the landlord a smaller invoice. I doubt the rocket company will accept it from us.

There’s room here for a deal. Go back to separate metering. Say the landlord can sign the replacement at identical net rent and will release us from our lease for \$200,000 today. The landlord gets the same rent plus \$200,000. We recover the value of the old rent less that fee, or \$785,564. With the electricity, **\$1,253,372** is now available for the move. Every physical fact about the computer, the building and the rocket has stayed the same.

## What if the computer is obsolete in three years?

[Angela Collier](https://www.youtube.com/watch?v=fLAlPZsweI4) points out that in orbit a [new computer might need a new spacecraft](https://www.youtube.com/watch?v=fLAlPZsweI4&t=1908s). Suppose both operators lose their customers after three years. They get nothing for the old computers. The ground operator can let the building to the next generation of machines. The satellite operator retires the whole vehicle. Even without failures, at \$200/kg the required price becomes **\$4.92 per hour in orbit** and **\$4.32 on Earth** with 175 kW charged to the computer.

At three years the chance to avoid the fourth and fifth bills is gone. The two sums at the bottom of the list, \$261,865 and \$238,059, go with it. Even a free ride leaves only **\$953,449** to build the spacecraft. Preserving the power and cooling systems for another computer could help. Someone would have to deliver and install the replacement, and the old system would have to fit it. On Earth there is also the possibility of finding a [second tenant for the old machines](https://rharriszzz.github.io/ai-economics/#campus).

A last complication. The terrestrial bid may be excellent, with delivery sometime next year. Restore the five-year life and suppose a customer really will buy 80% of our capacity at \$3.50 a useful hour. At \$200/kg launch the healthy satellite earns about **\$472,000** more than the required return in today’s money. That’s quite possible even though we’ve found a cheaper way to do the work on Earth. A room you can’t have yet makes a poor competitor. At 6% annual loss the satellite falls **\$215,000 short** even at that selling price. It would take a real deadline and a real order to find out how long the higher price would last.

Just over two thirds of the saving in the original comparison came from doing without a building. That suggests a useful question for anybody offering a remarkably low launch price. If the computer goes into space, when will somebody else move into its room on Earth?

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
