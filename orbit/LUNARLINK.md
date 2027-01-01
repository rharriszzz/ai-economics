# Does Lunarlink put AI on the Moon?

[AI Economics](../README.md) · [Research guide](REFERENCES.md) · Revised 1 January 2027

When China’s Chang’e 4 sent home a panorama in January 2019, there was a small difficulty. The photographer was on the far side of the Moon. Between the camera and its audience lay the Moon itself.

The picture went [by way of Queqiao](https://www.cnsa.gov.cn/english/n6465719/c6805231/content.html), a Chinese relay satellite farther from Earth than the photographer was. From its orbit around a point beyond the Moon, Queqiao could see both the far side and Earth.

The traveler’s first use for [Lunarlink, announced by SpaceX on December 29, 2026](https://www.tomshardware.com/tech-industry/space/elon-musks-spacex-reveals-605-satellite-lunarlink-constellation-to-bring-high-speed-internet-to-the-moon-lunar-satellite-constellation-would-connect-to-starlink-using-optical-links), may be much the same. Elon Musk’s company wants to sell people and machines a connection they would otherwise have to arrange for themselves. It also proposes navigation signals and cameras to keep watch on the surface.

**SpaceX has proposed building AI satellites on the Moon.** The distinction between building an AI satellite there and putting a data center there is worth a moment’s thought. The factory and its product could end up a very long way apart. The Lunarlink filing specifies neither a surface data center nor a quantity of AI computing for sale.

## What did SpaceX apply for?

There are up to **605 satellites** in [the application dated December 28](https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/3866ecc03ba957507491fcc964e45a2c#page=2). Fewer than half would go into circular orbits around the Moon. One reason a network for the Moon needs so many satellites elsewhere is that SpaceX wants to keep people connected on the way there.

| Where they would go | Maximum | Main job |
| --- | ---: | --- |
| Circular lunar orbits, 300 to 1,800 km up | 288 | Serve the surface, help users navigate and take pictures |
| Eight other groups in the Earth–Moon system | 317 | Relay traffic and serve Starship and other spacecraft in transit |

[The orbit table](https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/4297f0003b2d57507491fcc964e45adf#page=2) includes ten near the same point beyond the Moon that Queqiao used. Most traffic bound for Earth would travel by laser through the Starlink network in low Earth orbit. The proposed radio links include those to customers.

Even the navigation business has competition from Earth. In March 2025 a receiver called [LuGRE obtained a position fix on the Moon](https://www.nasa.gov/missions/artemis/clps/nasa-successfully-acquires-gps-signals-on-moon/) using signals from GPS and Europe’s Galileo. Why build local navigation satellites if the ones we already have reach that far?

Imagine trying to locate yourself by measuring your distance from several landmarks, all very close together on the horizon. Take a few steps sideways and the distances hardly change. Errors in them leave a lot of room for doubt about where you are. Seen from the Moon, [Earth’s navigation constellations occupy less than ten degrees of sky](https://www.nasa.gov/technology/space-comms/navigating-new-horizons/). Local transmitters could give a rover a better spread of bearings. On parts of [the lunar south polar region](https://www.nasa.gov/moonbase-systems/) the rover cannot see Earth at all.

NASA has already [selected SpaceX to launch communications satellites on Starship in 2028](https://www.nasa.gov/news-release/nasa-awards-moon-base-transportation-technology-science-projects/). That date belongs to a deployment demonstration. The award describes no purchase of the 605 satellites or their computing time. On December 31 the [FCC record for SAT-LOA-20261228-00510](https://fccprod.servicenowservices.com/icfs?id=ibfs_application_summary&number=SAT-LOA-20261228-00510) showed **Pending Review**. The application gives no customer price or timetable for the full network.

## Which decisions can wait for Earth?

A rover spots a boulder. I’d let the rover stop on its own, then send the picture and ask the team which way to go. A better connection makes the second decision easier. How good would the connection have to be to entrust the first one to Earth?

Give the rover three seconds to process a 100 megabyte image locally. Give Earth a computer so fast it takes no time at all. Radio and laser signals travel at the [speed of light in vacuum](https://physics.nist.gov/cuu/Constants/Value/c.html). Double [the average distance of 384,400 km](https://science.nasa.gov/moon/facts/) and divide by that speed. The reply takes **2.56 seconds** in travel alone. That leaves 0.44 seconds to send 800 megabits of picture and get a tiny command back.

It takes **1.84 gigabits a second** of clear capacity from rover to Earth just to draw level. And that assumes a straight shot over the mean distance between the two centers, no waiting for a relay and no processing delay anywhere. The distance varies. A route around the far side would be longer.

For perspective, in 2013 [MIT Lincoln Laboratory’s laser system](https://archive.ll.mit.edu/news/2014_RD100awards.html) sent data from NASA’s LADEE spacecraft in lunar orbit to Earth at **622 megabits per second**. In the other direction it demonstrated 20 megabits per second. At the faster rate our picture and negligible reply would still take about 3.85 seconds. At 100 megabits per second they’d take 10.56. Those are comparisons with an earlier experiment and an assumed service, respectively. We have no measured Lunarlink rate for a rover.

A rover can save on transmission by sending a smaller picture. An AI agent can have the opposite problem. It may have almost nothing to say, but need an answer each time before deciding what to ask next.

Suppose the job takes ten seconds of computation in total wherever it runs. Each request carries 8 kilobytes and each reply 4. A dedicated 100 megabit connection moves the bytes in 0.96 milliseconds per exchange. Keep the ten seconds fixed and vary the number of times the questions have to cross space.

| Where the job runs | One exchange | 25 exchanges | 100 exchanges |
| --- | ---: | ---: | ---: |
| Beside the customer | 10.00 s | 10.00 s | 10.00 s |
| Low Earth orbit from Earth, assuming 40 ms per round trip plus data | 10.04 s | 11.02 s | 14.10 s |
| Earth from the Moon, light travel plus data | 12.57 s | 74.14 s | 266.54 s |

With 25 exchanges the lunar job spends **64 seconds waiting**. Making the link ten times faster saves 22 milliseconds. Put the software tools and the files they use beside the model, so only the initial request and final answer have to travel, and the job takes about 13 seconds. For an hour’s computation done that way the same delay adds just 0.07%.

A file can often be moved. The boulder stays put.

## Where would the AI run?

**On a rover.** [NASA’s CADRE project](https://www.nasa.gov/lunar-surface-technology/) aims to have three small rovers map terrain and avoid obstacles together. I would measure how far they can travel safely between instructions. A reliable link could make local intelligence more valuable by giving the rovers more places to explore where they can still report what they find.

**In lunar orbit.** [Firefly and Starcloud signed a payload agreement](https://fireflyspace.com/news/firefly-aerospace-signs-starcloud-as-commercial-customer-demonstrating-data-center-capabilities-around-the-moon/) to put a processor called SC-1L beside the Solux camera system on Firefly’s Elytra spacecraft. The target is launch no earlier than 2028. This separate project names a processor, an instrument and a job. The results to watch are image quality, time saved and how much raw data still has to come home.

**On the surface.** A base might share a larger computer. A single day without generation at [the 190 kW total load used in this series](POWER.md#what-if-the-computer-sits-on-the-moon) would take 4.56 megawatt-hours of delivered energy. Someone would have to specify the site, the customer and the power plant.

**In satellites built on the Moon.** [Slide 43 of SpaceX’s investor presentation](https://content.spacex.com/cms-assets/assets/SpaceX%20IPO%20Roadshow.pdf#page=43) describes lunar factories and a mass driver, an electromagnetic launcher. The attraction is the Moon’s weak gravity and almost complete lack of air resistance. The Lunarlink application imagines people working with AI agents and leaves open where the agents run.

## What changes in the cost estimate?

[Starmind’s AI1](https://www.spacex.com/spacexai/starmind) supplies the 175 kW average computing load in the Earth-orbit study. Assigning it to each Lunarlink satellite would invent an entire fleet of AI computers.

I’d leave the [Earth-orbit break-even price](README.md) unchanged. At 80% utilization, five years of service, no permanent losses and 175 kW reserved on Earth, the builder has **\$1.45 million for the vehicle and delivery together**, excluding the computer. If the vehicle costs \$1.05 million, that leaves about \$403,000 for delivery.

For a [lunar factory](SCALE.md#what-would-a-lunar-factory-have-to-beat), the same test applies only if the machine reaches the same orbit and delivers the same work. Count the parts shipped from Earth, factory power and upkeep, rejected units and final delivery. An inexpensive launch from the Moon could still leave the whole journey too costly.

The first buyer I’d look for is a mission team paying for a map or a faster decision. The team that brought home the panorama already had a reason to pay for a relay. It would take a separate order, with a price and a deadline for the work, to show what anybody will pay to rent a computer there.

*Independent analysis by Richard Harris, prepared with AI assistance.*

<!-- interactive -->

<details>
<summary>Timing assumptions and sources</summary>

[The Python calculation](latency.py) uses decimal units, one round trip per
exchange and no overlap, queues, retries or interruptions. Subtract the
light travel time from the local computing time. If the result is positive,
divide the bits to be sent by those remaining seconds to get the rate at
parity. Otherwise a faster link alone can never win.

[Application and mission sources](REFERENCES.md#lunarlink-sources) · [PDF snapshot of 31 December 2026](lunarlink.pdf)

</details>
