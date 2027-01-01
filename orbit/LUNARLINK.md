# Does Lunarlink put AI on the Moon?

[Orbital Inference](README.md) · [Timing calculator](https://rharriszzz.github.io/ai-economics/orbit/lunarlink.html#delay) · [Sources](REFERENCES.md#lunarlink-sources) · [Print edition](lunarlink.pdf)

**Lunarlink would connect people and machines on the Moon.** SpaceX has
proposed building AI satellites there, but its Lunarlink application
specifies no data center on the surface.

A rover spots a boulder. Should it send a picture to Earth and wait for
directions? I would let the rover stop on its own, then send the picture
and ask the team which way to go. A better connection makes the second
decision easier. Distance still matters for the first.

[Elon Musk’s SpaceX announced Lunarlink on December 29, 2026](https://www.tomshardware.com/tech-industry/space/elon-musks-spacex-reveals-605-satellite-lunarlink-constellation-to-bring-high-speed-internet-to-the-moon-lunar-satellite-constellation-would-connect-to-starlink-using-optical-links).
Think of a lunar version of Starlink with navigation signals that would
help a rover find its position much as GPS does here. The company also
proposes cameras to monitor the surface. SpaceX wants to connect future
lunar cities. A single
robot exploring the far side could use a relay long before there is a city.

## What did SpaceX apply for?

The [December 28 FCC application, pp. 2–5](https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/3866ecc03ba957507491fcc964e45a2c#page=2)
and [technical table A.2.1](https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/4297f0003b2d57507491fcc964e45adf#page=2)
describe up to **605 satellites**. Most traffic bound for Earth would
travel by laser through Starlink satellites in low Earth orbit.

| Proposed group | Satellites | What they would do |
| --- | ---: | --- |
| Circular orbits around the Moon | 288 | Connect surface users, help them navigate and return imagery. |
| Other orbits in the Earth–Moon system | 317 | Relay traffic and keep crews aboard Starship and other spacecraft connected in transit. |

[Some south polar sites have no direct view of Earth](https://www.nasa.gov/moonbase-systems/).
An orbiter in view of the rover could pass a message along. If missions
can share that service, each team has less communications equipment to
build and operate. Coverage at a particular landing site still needs testing.

The filing imagines people working with AI agents. It leaves open where
those agents run. On December 31, the [FCC record for SAT-LOA-20261228-00510](https://fccprod.servicenowservices.com/icfs?id=ibfs_application_summary&number=SAT-LOA-20261228-00510)
showed **Pending Review**. The application gives no launch timetable,
customer price or quantity of AI computing for sale.

**What has NASA bought?** In November, [NASA selected SpaceX](https://www.nasa.gov/news-release/nasa-awards-moon-base-transportation-technology-science-projects/)
to launch communications satellites on Starship for a 2028 demonstration.
The announcement names neither the full Lunarlink fleet nor a purchase of AI
processing. The date belongs to that demonstration.

## Which decisions can wait for Earth?

Radio and laser signals travel at the same speed in vacuum. Double
[NASA’s average Earth–Moon distance of 384,400 km](https://science.nasa.gov/moon/facts/)
and divide by the [speed of light](https://physics.nist.gov/cuu/Constants/Value/c.html).
The result is **2.56 seconds per round trip**. This uses the distance
between the centers as a convenient approximation. Actual paths change
with the Moon’s distance, the locations of the terminals and the relays.

Take the [capacity study’s example](https://rharriszzz.github.io/ai-economics/capacity/#speed).
A job needs ten seconds of computing wherever it runs. Each exchange
carries 8 kB one way and 4 kB back. A dedicated 100 Mb/s link moves those
bytes in 0.96 milliseconds. What if each answer determines the next request?

| Where the work runs | One exchange | 25 exchanges | 100 exchanges |
| --- | ---: | ---: | ---: |
| Beside the user, with no remote wait | 10.00 s | 10.00 s | 10.00 s |
| Low Earth orbit, assumed 40 ms per round trip plus data | 10.04 s | 11.02 s | 14.10 s |
| Across the Earth–Moon distance, light travel plus data | 12.57 s | 74.14 s | 266.54 s |

<!-- interactive -->

With 25 exchanges the lunar job spends **64 seconds waiting**. Making
the link ten times faster saves only 22 milliseconds. Put the tools and
their data beside the model so only the initial request and final answer
cross that distance, and the job takes about 13 seconds. That works only
when the remote tools can actually move.

For a batch that runs for an hour with one small exchange, the same lunar
delay adds just **0.07%**. A fast first reply matters for chat. For a batch,
ask how many checked results arrive before the deadline.

**Try the rover’s camera.** Sending a 100 MB image at 100 Mb/s takes eight
seconds. Even if Earth processes it instantly and sends back a tiny command,
the rover waits about 10.56 seconds in this example. A local processor taking
three seconds could act sooner. A large file makes bandwidth valuable again.

All sizes use decimal units. The calculation adds each wait in sequence,
with no queues, interruptions or overlap. The lunar column omits relay and
processing delays. These are illustrative timings. SpaceX has yet to supply
a measured Lunarlink service time in the cited materials.

## Where would the AI run?

**On a rover.** [NASA’s CADRE project](https://www.nasa.gov/lunar-surface-technology/)
aims to have three small rovers map terrain and avoid obstacles together.
I would measure how far they can travel safely between instructions. That
test tells us more about a rover computer than its hourly rental price.

**In lunar orbit.** [Firefly and Starcloud signed a payload agreement](https://fireflyspace.com/news/firefly-aerospace-signs-starcloud-as-commercial-customer-demonstrating-data-center-capabilities-around-the-moon/)
to process camera data on the Elytra spacecraft. Their SC-1L experiment
targets launch no earlier than 2028. This separate project names a processor,
an instrument and a job. The results to watch are image quality, time saved
and how much raw data still has to come home.

**In a data center on the surface.** A base might eventually share a larger
computer. First, specify the load and the power source. A single day without
generation at the [series’ 190 kW total load](POWER.md#what-if-the-computer-sits-on-the-moon)
would require 4.56 MWh of delivered energy. Lunarlink gives us no such
installation to price.

**In satellites built on the Moon.** [Slide 43 of SpaceX’s investor presentation](https://content.spacex.com/cms-assets/assets/SpaceX%20IPO%20Roadshow.pdf#page=43)
describes lunar factories and a mass driver, an electromagnetic launcher.
The appeal is that lunar gravity is weak and there is scarcely any air
resistance. The factory could be on the Moon while the computers it builds
operate elsewhere in space.

## What changes in the cost estimate?

[Starmind’s AI1 design](https://www.spacex.com/spacexai/starmind) supplies
the 175 kW average computing load in this series. Assigning that load to
each Lunarlink satellite would invent an entire fleet of AI computers.

I would leave the [Earth-orbit break-even price](README.md) unchanged.
At 80% utilization, five years of service, no permanent failures and
175 kW reserved on Earth, the builder has **\$1.45 million for the vehicle
and delivery together**, excluding the computer. If the vehicle costs
\$1.05 million, that leaves about \$403,000 for delivery.

For a lunar factory, [the same test](SCALE.md#what-would-a-lunar-factory-have-to-beat)
applies only if the machine reaches the same orbit and delivers the same
work. Count the parts shipped from Earth, factory power and upkeep, rejected
units and final delivery. An inexpensive launch from the Moon could still
leave the whole journey too costly.

**The first buyer I would look for is a mission team paying for a map or
a faster decision.** Evidence for a rental business would be a different
contract, one specifying the work, deadline, price and performance actually
delivered to the buyer.

[Reproduce the timing table](latency.py) · [Review the sources](REFERENCES.md#lunarlink-sources) · [Test the assumptions](https://rharriszzz.github.io/ai-economics/orbit/lunarlink.html#delay)

*Independent analysis by Richard Harris, prepared with AI assistance.*
