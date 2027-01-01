# How much worse can a space computer be and still be competitive?

[AI Economics](../README.md) · [Research guide](REFERENCES.md) · Revised 1 January 2027

A computer in orbit went through sixteen resets on a single pass through a region of unusually intense radiation. Two tests later it stopped answering altogether. One suspect was the way the experimenters turned it off.

The pass was part of test 13 in [a series run by Won and colleagues](https://link.springer.com/article/10.1007/s42405-026-01130-w). Their commercial NVIDIA Jetson had been spending more of its working time in the South Atlantic Anomaly, where charged particles come particularly close to Earth. Yet in test 12 the team had already seen nine or ten resets during runs **outside** the anomaly.

The Jetson started up from a solid-state drive. At the end of a run the experimenters cut the power abruptly. Repeated interruptions could have damaged the file system. The engineers had neither the operating system’s diagnostic logs nor readings of the drive’s health during the failures. They could describe the sequence in great detail and still be unsure what killed the computer.

Suppose you’d paid a handsome premium for a processor that could withstand radiation. How much of your investment would it have saved?

## Two computers that went to Mars together

NASA sent two very different answers to the hardware question on the same mission. [Perseverance has a spare computer and radiation-tolerant memory](https://science.nasa.gov/mission/mars-2020-perseverance/rover-components/). The [Ingenuity helicopter used a commercial Qualcomm phone processor](https://sma.nasa.gov/news/articles/newsitem/2021/07/21/nepp-investments-and-their-impact-on-ingenuity-s-success). The memory sat right on top of it, convenient for moving bits quickly and quite inconvenient for an engineer trying to aim radiation at one of the two parts.

A satellite answering text requests for customers on Earth could make both choices at once. Lose one worker and another might finish the job. Lose the ability to point the solar arrays and there may soon be no workers. I’d protect the controller separately and give it the means to save a record of the failure and restart the machine even if its usual copy of the software is bad. [NVIDIA’s Kyber Galaxy design](https://developer.nvidia.com/blog/nvidia-space-computing-platform-expands-computing-in-orbit-and-accelerates-geospatial-agents) includes a separate hardware watchdog that can trigger recovery.

A working computer can be more deceptive than a dead one. [JPL researchers](https://ai.jpl.nasa.gov/public/documents/papers/Dunkel-DL-ISS-ASTRA-2022.pdf) ran a cloud classifier nine times on the International Space Station and found no discrepancy with the ground runs. [A second ISS team](https://www.mdpi.com/2072-4292/18/19/3371) had to restrict its image-processing job to eight processor cores at 2 GHz to avoid thermal shutdowns. All three tasks then finished and accuracy agreed with the ground tests to the precision reported. The paper gives no in-flight running times. A buyer could be entirely satisfied with the answers and still have no idea how many to expect in an hour.

## What reliability buys

Suppose a computer built specially for space costs an extra \$100,000. It can run hotter, so the spacecraft needs a smaller radiator. It also keeps working for five years without losing any capacity. There’s just one drawback. It answers 95 questions in the time a standard machine answers 100.

Give both computers 175 kW and count only answers that meet the same quality and response-time tests. Suppose the standard machine permanently loses 3% of its remaining capacity at each year end, after everything that can be restarted or rerouted has been put back to work. These are hypothetical offers.

| Year | Standard | Custom |
| ---: | ---: | ---: |
| 1 | 100.0 | 95.0 |
| 2 | 97.0 | 95.0 |
| 3 | 94.1 | 95.0 |
| 4 | 91.3 | 95.0 |
| 5 | 88.5 | 95.0 |

The custom machine pulls ahead in year three. The early years count more to an investor who wants a 10% annual return. Allow for that and the standard machine delivers 94.72% of the output of a perfect machine. The custom one delivers 95%.

The [five-year cost of the entire mission](METHODS.md), including the ride at \$200 per kilogram and the present value of operating expenses, comes to \$6.223 million. At equal cost per good answer the custom machine can spend the same fraction more than that as its lead in output, about 0.29%. **Its edge is worth \$18,242.** We still have to find most of the \$100,000.

Had the standard computer proved equally durable, accommodating a 5% slowdown would have required \$311,134 in savings elsewhere. The rocket and the solar array still have to be paid for when the computer runs slowly.

## How much does running hotter save?

[A two-sided radiator disposing of 196 kW](POWER.md) takes 185.3 square meters of panel at 60°C. At 80°C it takes 141.2. Suppose each square meter removed saves \$2,000, including the ride. The 44.1 square meters save \$88,217. Add that to the value of the extra answers and the most we can pay above the standard price is **\$106,460** using unrounded figures.

That leaves just \$6,460 of change. What if some of the computer has to stay cool?

Without a heat pump, the chip has to be hotter than the coolant, and the coolant hotter than the panel where it gives up its heat. NASA [ran an oscillator at 460°C](https://science.nasa.gov/science-research/science-enabling-technology/technology-highlights/electronics-demonstrate-operability-in-simulated-venus-conditions/) under simulated Venus conditions. That circuit had 12 transistors. An AI computer has to keep a great deal of dense memory working as well.

The change in our pocket buys back **7.3%** of the area we thought we could remove. If more than that fraction of the heat must still leave through a 60°C panel, the standard computer wins. Keep a quarter of the heat on a cooler circuit, throw in the extra plumbing for free, and the premium we can afford falls to **\$84,405**.

![The custom computer’s maximum premium at 95% speed and zero loss rises from \$18,242 at 60°C to \$106,460 at 80°C. With 1% permanent loss per year even the hot panel is insufficient.](hardware.svg)

## Could bigger memory cells change the answer?

A bit in dynamic memory is a little store of charge that leaks away. The machine must read and replenish it periodically. More capacitance buys more time at the same voltage and leakage. [One way of enlarging the capacitor](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s1/) is to dig a deeper trench for it. If instead its footprint grows 25%, a fixed area of cells holds 20% fewer bits, all else equal.

How fast does the charge escape? [Jamie Liu and colleagues](https://people.inf.ethz.ch/omutlu/pub/dram-retention-time-characterization_isca13.pdf#page=6) found a 10°C rise shortened typical retention time in DDR3 memory by about 39%. [Kwon and colleagues, figures 14 and 15](https://www.mdpi.com/2079-9292/12/1/32), deliberately made stacked high-bandwidth memory wait so long between refreshments that errors appeared. In one part of the stack they saw a particular error rate at intervals of 1.022 seconds with the logic beneath the memory at 70°C. At 80°C that interval shrank to 0.640 seconds, down 37%. The temperatures were inside the package. The two numbers tell us neither how hot the radiator can be nor how much useful work a refresh will displace.

Radiation gave Google an equally good reason to look at the memory, and a surprise when the researchers repeated their experiment.

**Correction · 22 December 2026.** An earlier edition followed [the original report, page 10](https://services.google.com/fh/files/misc/suncatcher_paper.pdf#page=10) in identifying high-bandwidth memory as the part most sensitive to individual particle strikes. In [the repeated proton tests](https://arxiv.org/pdf/2511.19468v2#page=10), processor logic and the small fast memories on the chip were most sensitive to those strikes. Sometimes the machine kept going and silently produced a wrong result. Uncorrectable errors in the high-bandwidth memory stopped tests. That memory was most sensitive to radiation **accumulated over time**.

[The team’s results](https://doi.org/10.1016/j.joule.2026.102678) give us no annual rate of permanent loss. Correcting a bit, redoing a job, slowing down to stay cool and permanently losing a processor have four different prices. At 95% speed with all the heat on the hot panel, a permanent loss of just **0.057% a year** uses up our \$6,460.

## Which design would I fly?

Here’s the third offer I’d seek. Keep the commercial processor and spend \$50,000 protecting selected parts. Suppose it delivers 99 answers initially and loses 1% a year. Each price includes the extra cost of design and testing spread over the spacecraft built. An hour here buys as many good answers as a healthy graphics processor on Earth can produce in an hour.

| Design | Initial output | Annual loss | Panel | Cost per useful hour |
| --- | ---: | ---: | ---: | ---: |
| Standard | 100 | 3% | 60°C | \$3.435 |
| Selective | 99 | 1% | 60°C | **\$3.373** |
| Custom | 95 | 0% | 80°C | \$3.431 |
| Faster custom | 98 | 0% | 80°C | **\$3.326** |

The custom computer needs to deliver 96.63 answers to match selective protection at the assumed prices. Three more answers in the time it took to deliver 95 would make it the cheapest to fly. They’d even put it ahead of a terrestrial site charging this customer for the full 250 kW peak, which takes 97.67 answers. At a site that can charge for just 175 kW it would need 104.59. **If I can buy there, I’d keep the work on Earth.**

There’s another way the 95-answer machine could win in orbit. Its maker should ask the launch company an awkward question. If we lighten the payload, will you actually cut the bill?

The custom design draws level with selective protection at **\$4,388 saved per square meter** removed. Applying [the University of Michigan group’s optimistic component prices](https://crucible.eecs.umich.edu/data/papers/paper-30-orbital-ai-datacenter-an-architectural-analysis.pdf#page=7) gives \$4,200 if both the panel and the rest of the cooling circuit shrink in proportion. Selective protection still wins. If all 4.2 kilograms per square meter disappear from the launch bill too, the saving rises to **\$5,040**. Now the custom machine wins at \$3.357 an hour. Keep just 13% of the heat on the cool circuit and the lead is gone again.

I’d ask the hardware teams to run the same requests at several coolant temperatures, check the answers and meter the heat going to each panel. And I’d want a log that survives the next restart. A buyer needs to know what work came back after the power went on again.

*Independent analysis by Richard Harris, prepared with AI assistance.*

## Try your own assumptions

[Compare computers](https://rharriszzz.github.io/ai-economics/orbit/hardware.html) · [Offline copy](https://rharriszzz.github.io/ai-economics/orbit/calculator-offline.html) · [Evidence on radiation and memory](REFERENCES.md#radiation-and-memory)

<details>
<summary>Reproduce the break-even lines and inspect the assumptions</summary>

The [hardware model](hardware.py) and [component test](check_papers.py) use the Python standard library.

```sh
python3 check_papers.py
python3 hardware.py
python3 hardware.py --speed 0.98
python3 hardware.py --loss 0.01
python3 hardware.py --cool-share 0.25
python3 hardware.py --standard-loss 0 --per-m2 0
python3 hardware.py --help
```



Use part 1's total cost as the budget for a reference spacecraft already
equipped with a 60°C radiator and enough generation to meet part 2's
250 kW sunlit requirement. This is a new reference design at the same
assumed price. The earlier 160 m² example would be too small at 60°C. The alternative component prices change only the marginal saving, leaving the starting budget intact.
Resize the panels for 195.96 kW with no reserve margin. Keep the power
budget fixed and count only costs that disappear with removed area.

Let the candidate's initial useful throughput relative to the healthy
standard machine be **s**, its annual loss fraction **l**, and its quoted
premium **P**. The [discount factor F](METHODS.md) uses year-end output.
Each useful GPU-hour represents the same number of acceptable answers.

```text
H = 504,576 × s × F(5, 1 − l)            discounted equivalent GPU-hours
A = heat in watts / net watts per m²    panel footprint at each temperature
S = (A60 − Anew) × (1 − cool share) × avoided dollars per m²
C = 6,090,000 + 35,000 × F(5, 1)        baseline discounted cost

cost per useful hour = (C + P − S) / H
maximum premium against an alternative costing g per hour = g × H − C + S
```

Solve that last equality for **s** with price and loss fixed to get the
throughput thresholds. Hold speed and price fixed and increase **l** until
costs tie to get the annual loss limit. All three thresholds change one
input at a time. The 3%, 1% and 0% rates are stress tests. Actual speed,
power, retention, production volume and reliability may change together.
Charge extra shielding, plumbing and their launch mass to the premium.
Avoid counting recoverable errors again as permanent losses.

</details>
