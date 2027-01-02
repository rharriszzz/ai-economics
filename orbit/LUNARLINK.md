# Does Lunarlink put AI on the Moon?

[AI Economics](../README.md) · [Research guide](REFERENCES.md) · Revised 1 January 2027

When China’s Chang’e 4 sent home a panorama in January 2019, there was a small difficulty. The photographer was on the far side of the Moon. Between the camera and its audience lay the Moon itself.

The picture went [by way of Queqiao](https://www.cnsa.gov.cn/english/n6465719/c6805231/content.html), a Chinese relay satellite farther from Earth than the photographer was. From its orbit around a point beyond the Moon, Queqiao could see both the far side and Earth.

A traveler on the far side might find much the same use for [Lunarlink, which SpaceX announced on December 29, 2026](https://www.tomshardware.com/tech-industry/space/elon-musks-spacex-reveals-605-satellite-lunarlink-constellation-to-bring-high-speed-internet-to-the-moon-lunar-satellite-constellation-would-connect-to-starlink-using-optical-links). Elon Musk’s company wants to sell people and machines a connection they would otherwise have to arrange for themselves. It also proposes navigation signals and cameras to keep watch on the surface.

So where does AI come in? [SpaceX’s application](https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/3866ecc03ba957507491fcc964e45a2c#page=3) imagines people on the Moon working with AI agents on anything from medical research to city planning. **There’s no data center on the lunar surface in the application.** That leaves a wonderfully practical question open. When somebody on the Moon asks a computer for help, where should the computer be?

For a job that takes an hour of computing it could very well stay on Earth. For a job that takes three seconds I’d like to know more.

## What did SpaceX apply for?

There are up to **605 satellites** in [the application dated December 28](https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/3866ecc03ba957507491fcc964e45a2c#page=2). Fewer than half would go into circular orbits around the Moon. One reason a network for the Moon needs so many satellites elsewhere is that SpaceX wants to keep people connected on the way there.

| Where they would go | Maximum | Main job |
| --- | ---: | --- |
| Circular orbits around the Moon | 288 | Serve the surface, help users navigate and take pictures |
| Eight other groups in the Earth–Moon system | 317 | Relay traffic and serve Starship and other spacecraft in transit |

[The orbit table](https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/4297f0003b2d57507491fcc964e45adf#page=2) places ten of the relays near the same point beyond the Moon that Queqiao used. Most traffic bound for Earth would travel by laser through the Starlink network in low Earth orbit. The proposed radio links include service to crews in transit.

There’s a wrinkle for anyone planning to buy pictures. The table puts the circular orbits 300 to 1,800 km above the Moon. [The written proposal](https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/3866ecc03ba957507491fcc964e45a2c#page=4) also describes up to ten satellites flying lower for imaging alone. The table gives them no separate entry. I’ve kept its total of 605.

SpaceX offers the example of a university team sending a rover. The students could buy a connection much as a traveler buys satellite internet. If several teams share the same relays, each can spend more of its budget on the reason for going. The same argument applies to finding out where you are.

Even the navigation business has competition from Earth. In March 2025 a receiver called [LuGRE obtained a position fix on the Moon](https://www.nasa.gov/missions/artemis/clps/nasa-successfully-acquires-gps-signals-on-moon/) using signals from GPS and Europe’s Galileo. Why build local navigation satellites if the ones we already have reach that far?

Imagine trying to locate yourself by measuring your distance from several landmarks, all very close together on the horizon. Take a few steps sideways and the distances hardly change. Errors in them leave a lot of room for doubt about where you are. Seen from the Moon, [Earth’s navigation constellations occupy less than ten degrees of sky](https://www.nasa.gov/technology/space-comms/navigating-new-horizons/). Local transmitters could give a rover a better spread of bearings. On parts of [the lunar south polar region](https://www.nasa.gov/moonbase-systems/) the rover cannot see Earth at all.

NASA has already [selected SpaceX to launch communications satellites on Starship in 2028](https://www.nasa.gov/news-release/nasa-awards-moon-base-transportation-technology-science-projects/). That date belongs to a deployment demonstration. The award describes no purchase of the 605 satellites or their computing time. On December 31 the [FCC record for SAT-LOA-20261228-00510](https://fccprod.servicenowservices.com/icfs?id=ibfs_application_summary&number=SAT-LOA-20261228-00510) showed **Pending Review**. The application gives no customer price or timetable for the full network.

## Would you pay to see the picture today?

Give the university a little rover and a short time to do some geology on the far side. At a fork in its route the rover will photograph two outcrops. There’s enough battery power to visit one. It has to leave the fork this afternoon. The geologists would like to see the pictures before the rover sets off down either path.

Somebody offers to bring home every last pixel quite cheaply. Delivery tomorrow.

I have no price list for this expedition. Let me invent the prices, including the cost of running a small relay service, to see what I’d have to know before financing one. None of the sums is an estimate for the 605 satellites. Put all the bills on the same date, leave out the equipment the team needs whichever service it buys and compare contracts for one year.

Suppose a different expedition will sell us space on its relay for **\$600,000**, with a promise to get the pictures home in time and send our instructions back. Our own relay would cost far more. A new supplier offers the same guarantee for **\$400,000**. Have we just saved the university \$200,000?

Only if we were going to spend the \$600,000. There’s still that offer of delivery tomorrow. Say it costs \$200,000. We can pick an outcrop in advance, let the rover go there and get a perfectly respectable paper out of the results. Ask the scientists what else they would be prepared to give up for the privilege of changing their minds at the fork. Suppose the most they’d take out of the rest of the expedition is \$250,000.

The most they’ll pay for prompt service is **\$450,000**. At \$400,000 they get a choice they value at \$250,000 for an extra \$200,000. They’re \$50,000 to the good against the expedition they’d actually have flown. Give the rover a reliable way of making the selection itself and the scientists might prefer to keep the cheap ticket.

### One more rover

Now look at the operator’s schedule. A relay will pass over the fork at just the right time. The operator will spend an extra \$50,000 testing the university’s equipment, supporting the team and carrying its traffic. With an empty place on the schedule the \$400,000 order is an excellent one. The *marginal cost* of serving one more team is \$50,000. The other **\$350,000** goes toward keeping the service available.

If another expedition needs that very pass, we ought to look at its offer before congratulating ourselves. The geologists can’t use a spare pass next Thursday. If we’ve already guaranteed the time to somebody else, we may have nothing left to sell.

Now go back to the day somebody has to order the relays. Suppose it takes \$7 million a year to recover the investment, earn the required return and keep the service running even if no rover calls. At \$350,000 apiece it will take **twenty** contracts like ours every year. Let twelve teams sign and the operator collects \$4.8 million, spends \$600,000 serving them and has \$4.2 million toward the \$7 million. A business with a dozen delighted customers is **\$2.8 million short**.

Could we charge more? Spread the \$7 million over twelve teams and add back the \$50,000 it costs to serve each. The bill comes to about \$633,000 apiece. Suppose the other teams have the same choices as our university. We’ve already found them a rival at \$600,000. Above \$450,000 they’d be happy to wait for the pictures. Even at \$450,000, with \$400,000 left from each fee, the operator needs eighteen teams with compatible schedules.

A promise to pay for the year even if the rover never gets off the ground would be worth something to the operator. I can imagine a university having quite strong views about who should bear that risk. I’d much rather see a timetable of paid reservations for passes than a forecast of how many photographs future explorers will take.

## Which decisions can wait for Earth?

In 1970 the Soviet Union put an eight-wheeled vehicle on the Moon and gave it a driver. He sat in a room in Crimea.

[Vyacheslav Dovgan, one of the drivers of Lunokhod 1, described the job to Andrew Chaikin](https://www.smithsonianmag.com/air-space-magazine/the-other-moon-landings-6457729/). A new television picture arrived every seven to twenty seconds. A strip of ground immediately in front of the vehicle was invisible to the cameras. As the rover approached a rock, the driver had to remember where it was after it had disappeared from view.

With a modern link the driver might get a beautiful moving picture. Unfortunately, every frame would be a little out of date.

Suppose a rover spots a boulder. I’d let the rover stop on its own, then send the picture and ask the team which way to go. A better connection makes the second decision easier. How good would the connection have to be to entrust the first one to Earth?

Give the rover three seconds to process a 100-megabyte image locally. Give Earth a computer so fast it takes no time at all. Radio and laser signals travel at the [speed of light in vacuum](https://physics.nist.gov/cuu/Constants/Value/c.html). Double [the average distance of 384,400 km](https://science.nasa.gov/moon/facts/) and divide by that speed. The round trip takes **2.56 seconds** in travel alone. That leaves less than 0.44 seconds to put the picture on the link and send a tiny command back. At eight bits to the byte the picture contains 800 megabits.

Using the unrounded travel time, the rover needs **1.84 gigabits a second** of clear capacity to Earth just to draw level. And that assumes a straight shot over the mean distance between the two centers, no waiting for a relay and no processing delay anywhere. The distance varies. A route around the far side would be longer.

For perspective, in 2013 [MIT Lincoln Laboratory’s laser system](https://archive.ll.mit.edu/news/2014_RD100awards.html) sent data from NASA’s LADEE spacecraft in lunar orbit to Earth at **622 megabits per second**. In the other direction it demonstrated 20 megabits per second. At the faster rate our picture and negligible reply would still take about 3.85 seconds. Give our rover a more modest 100 megabits a second and they’d take 10.56. We have no measured Lunarlink rate for a rover.

But who says the rover has to send 100 megabytes? Let a small computer on board pick out the patch of ground in question. At 100 megabits a second, a **one-megabyte** picture and a tiny reply would take **2.64 seconds**. Now there’s more than a third of a second to spare for picking out the patch and deciding what to do with it. Whether a machine can pick the right patch in the first place is just the sort of thing I’d want to know before entrusting it with the brakes.

### A conversation with very little to say

An AI agent can have the opposite problem. It may have almost nothing to send, but need an answer before it can decide what to ask next. Imagine it looking up an entry in a maintenance manual, using the part number to query a stock list, then checking whether the substitute in stock fits this particular vehicle.

Suppose the job takes ten seconds of computation in total wherever it runs. Each request carries 8 kilobytes and each reply 4. A dedicated link carrying 100 megabits a second moves the bytes in 0.96 milliseconds per exchange. Keep the ten seconds fixed and vary the number of times the questions have to cross space.

| Where the job runs | One exchange | 25 exchanges | 100 exchanges |
| --- | ---: | ---: | ---: |
| Beside the customer | 10.00 s | 10.00 s | 10.00 s |
| Low Earth orbit from Earth, assuming 40 ms per round trip plus data | 10.04 s | 11.02 s | 14.10 s |
| Earth from the Moon, light travel plus data | 12.57 s | 74.14 s | 266.54 s |

With 25 exchanges the customer on the Moon spends **64 seconds waiting**. Making the link ten times faster saves 22 milliseconds. Move the manuals, stock list and software tools to the same computer on Earth as the model, so only the initial request and final answer have to travel, and the job takes about 13 seconds. For an hour’s computation done that way the same delay adds just 0.07%.

It’s easy enough to send Earth a copy of a manual. The rover still has to deal with the boulder.

## Where would the AI run?

I’d start with the rover. [NASA’s CADRE project](https://www.nasa.gov/lunar-surface-technology/) aims to have three small rovers map terrain and avoid obstacles together. I would measure how far they can travel safely between instructions. A reliable link could make local intelligence more valuable by giving the rovers more places to explore where they can still report what they find.

Think of the fork. A rover able to choose between outcrops could spare the university the extra \$200,000 for the quick connection in my example. That gives me a reason to ask how much it would cost to develop, test and fly that ability. A rover that could find an interesting rock, stop and ask a geologist about it might give the university an excellent reason to buy the connection after all.

In lunar orbit we have a particularly useful example of what an order for AI hardware looks like. [Firefly and Starcloud signed a payload agreement](https://fireflyspace.com/news/firefly-aerospace-signs-starcloud-as-commercial-customer-demonstrating-data-center-capabilities-around-the-moon/) to put a processor called SC-1L beside the Solux camera system on Firefly’s Elytra spacecraft. Launch is planned for 2028 at the earliest. This separate project names a processor, an instrument and a job. We’ll be able to ask how good the processed images are, how much time was saved and how much raw data still had to come home.

A base on the surface might share a larger computer. To get an idea of the size of the power plant it might need, borrow the 175 kW average load of [SpaceX’s proposed AI1 computer for Earth orbit](https://www.spacex.com/spacexai/starmind) and allow 15 kW more for pumps and other equipment. [One 24-hour period without generation](POWER.md#what-if-the-computer-sits-on-the-moon) would take 4.56 megawatt-hours of stored energy delivered to the load. How often the base could recharge its batteries would depend on where it was built.

**SpaceX has also proposed building AI satellites on the Moon.** The [opening paragraph of the Lunarlink application](https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/3866ecc03ba957507491fcc964e45a2c#page=2) alludes to this idea. [Slide 43 of the company’s investor presentation](https://content.spacex.com/cms-assets/assets/SpaceX%20IPO%20Roadshow.pdf#page=43) describes lunar factories and a mass driver, an electromagnetic launcher. The attraction is the Moon’s weak gravity and almost complete lack of air resistance. The factory and the computers it makes could end up a very long way apart.

## What changes in the cost estimate?

Suppose the lunar factory ships a computer back to Earth orbit to serve customers here. What could they afford to pay for the spacecraft and its delivery? If the same computer does the same work either way, they can offer what they save on a room in a data center and five years’ electricity. In [one example that comes to \$1.45 million](README.md). It assumes that every one of those bills can be escaped. A \$1.05 million vehicle would leave about \$403,000 to get it to its working orbit. Buying a communications service for the factory would have to come out of the money available to make and deliver those machines.

I’d leave that estimate alone. Lunarlink could make it easier to run the factory. The application gives us no price for that service and no order for computers. Assigning a 175 kW machine to every one of those 605 satellites would invent an entire fleet of AI computers.

<details>
<summary>How much could the customer pay the lunar factory?</summary>

Take a five-year computer with 175 kW of ground capacity reserved, 80% of the hours sold and no permanent loss. The building costs \$11,300 per kW, paid off over fifteen years. At seven cents per kWh, with another 15% of the computer’s load for cooling and overhead, the annual electricity bill comes to \$123,407. The annual building charge at a 10% real return is \$259,989.

Five years of those two savings are worth **\$1.45 million today** for the vehicle and delivery together. The buyer pays for the same computer either way. If the vehicle costs \$1.05 million, about \$403,000 is left for delivery.

For a [lunar factory](SCALE.md#what-would-a-lunar-factory-have-to-beat), the same test applies only if the machine reaches the same orbit and delivers the same work. Count the parts shipped from Earth, factory power and upkeep, rejected units and final delivery. An inexpensive launch from the Moon could still leave the whole journey too costly.

</details>

The first buyer I’d look for is a mission team paying for a map or a faster decision. The team that brought home the panorama already had a reason to pay for a relay. The value of the picture would depend on what the team had gone there to see.

There’s one more thing about the boulder. [Chaikin also spoke to the geologist Alexander Basilevsky](https://www.smithsonianmag.com/air-space-magazine/the-other-moon-landings-6457729/), who brought a chair into the Lunokhod control room and stayed. The drivers gave large rocks a wide berth. Basilevsky wanted to get close enough to study them. A high-resolution panorama required the rover to stand still, and the people in charge were keeping score in kilometres. Basilevsky recalled their answer to one request for a stop. “Sasha, it is Lunokhod, not Lunostop.”

To see the terrain in three dimensions he needed two panoramas of much the same place, taken from slightly different angles. He laid out one of his rare pairs in the control room and invited the colonel in charge of the crew to look through a stereo viewer. After the colonel had seen the Sea of Rains in three dimensions, Basilevsky found it much easier to get his pictures.

I’d still let the rover apply the brakes. I’d want the geologist in the room when we decided what to teach it to stop for.

*Independent analysis by Richard Harris, prepared with AI assistance.*

<!-- interactive -->

<details>
<summary>Relay contracts, timing assumptions and sources</summary>

The illustrative contract in `relay_contract` compares the cost of the
other equally prompt service with the price of delayed delivery plus
the value of the lost choice. The lower amount limits willingness to pay.
Divide annual standing cost by the fee less the avoidable cost per team.
Round up to whole contracts. This assumes comparable teams every year and
capacity for each reservation. No cost or signal rate is inferred from the
Lunarlink filing.

[The Python calculation](latency.py) uses decimal units, one round trip per
exchange and no overlap, queues, retries or interruptions. Subtract the
light travel time from the local computing time. If the result is positive,
divide the bits to be sent by those remaining seconds to get the rate at
parity. Otherwise a faster link alone can never win.

[Application and mission sources](REFERENCES.md#lunarlink-sources) · [PDF snapshot of 31 December 2026](lunarlink.pdf)

</details>
