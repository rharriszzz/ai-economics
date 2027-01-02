# How much worse can a space computer be and still be competitive?

[AI Economics](../README.md) · [Research guide](REFERENCES.md) · Revised 1 January 2027

A computer in orbit went through sixteen resets on a single pass through a region of unusually intense radiation. Two tests later it stopped answering altogether. One suspect was the way the experimenters turned it off.

The pass was part of test 13 in [a series run by Dongshik Won and colleagues](https://link.springer.com/article/10.1007/s42405-026-01130-w). Their commercial NVIDIA Jetson had been spending more of its working time in the South Atlantic Anomaly, where charged particles come particularly close to Earth. Yet in test 12 the team had already seen nine or ten resets during runs **outside** the anomaly.

The Jetson started up from a solid-state drive. At the end of a run the experimenters cut the power abruptly. Repeated interruptions could have damaged the file system. The engineers had neither the operating system’s diagnostic logs nor readings of the drive’s health during the failures. They could describe the sequence in great detail and still be unsure what killed the computer.

Suppose you’d paid a handsome premium for a processor that could withstand radiation. How much of your investment would it have saved?

There was a second computer aboard, built around a Microchip PolarFire processor. Counting any reset as a failure, 38% of its runs outside the anomaly failed, against 19% for the Jetson. The Jetson looks like the better bet even for someone chiefly interested in reliability.

But what was failing on the second machine? It had trouble starting Linux. A problem with its intended storage had obliged the team to start it from a little removable memory card. Sometimes it appeared to get stuck reading the card. Between them the two boards gave us quite an education about the hazards of getting in and out of the operating system. They tell us remarkably little about which processor would last longer in space.

## Two computers that went to Mars together

NASA sent two very different answers to the hardware question on the same mission. [Perseverance has a spare computer and radiation-tolerant memory](https://science.nasa.gov/mission/mars-2020-perseverance/rover-components/). The [Ingenuity helicopter used a commercial Qualcomm phone processor](https://sma.nasa.gov/news/articles/newsitem/2021/07/21/nepp-investments-and-their-impact-on-ingenuity-s-success). The memory sat right on top of it, convenient for moving bits quickly and quite inconvenient for an engineer trying to aim radiation at one of the two parts.

A satellite answering text requests for customers on Earth could make both choices at once. Lose one worker and another might finish the job. Lose the ability to point the solar arrays and there may soon be no workers. I’d protect the controller separately and give it the means to save a record of the failure and restart the machine even if its usual copy of the software is bad. [NVIDIA’s Kyber Galaxy design](https://developer.nvidia.com/blog/nvidia-space-computing-platform-expands-computing-in-orbit-and-accelerates-geospatial-agents) includes a separate hardware watchdog that can trigger recovery.

Even when the machine keeps running, the buyer would like to know how much work it gets through. [JPL researchers](https://ai.jpl.nasa.gov/public/documents/papers/Dunkel-DL-ISS-ASTRA-2022.pdf) ran a cloud classifier nine times on the International Space Station and found no discrepancy with the ground runs. [A second ISS team](https://www.mdpi.com/2072-4292/18/19/3371) had to restrict its image-processing job to eight processor cores at 2 GHz to avoid thermal shutdowns. All three tasks then finished and accuracy agreed with the ground tests to the precision reported. The paper gives no in-flight running times. A buyer could be entirely satisfied with the answers and still have no idea how many to expect in an hour.

## What reliability buys

Suppose a computer built specially for space costs an extra \$100,000. It can run hotter, so the spacecraft needs a smaller radiator. It also keeps working for five years without losing any capacity. There’s just one drawback. It answers 95 questions in the time a standard machine answers 100.

Give both computers 175 kW and count only answers that meet the same quality and response-time tests. Suppose the standard machine permanently loses 3% of its remaining capacity at each year end, after everything that can be restarted or rerouted has been put back to work. The custom one comes through unscathed. These are hypothetical offers.

Here’s the race. Put 100 in the first row for a year’s production by a healthy standard computer. Hold the hours of work on offer the same from year to year and assume there are buyers for all the answers in the table.

| Year | Standard | Custom |
| ---: | ---: | ---: |
| 1 | 100.0 | 95.0 |
| 2 | 97.0 | 95.0 |
| 3 | 94.1 | 95.0 |
| 4 | 91.3 | 95.0 |
| 5 | 88.5 | 95.0 |

The custom computer starts producing more answers per hour in year three. Does it ever catch up on the work it missed in the first two? At the end of year four the standard machine still leads by 382.4 to 380. By the end of year five it has lost, 470.9 to 475.

I would like to put a price on that victory. A customer who wants a weather report this afternoon wouldn’t thank us for offering two next week. But suppose we are in the business of selling reports every year at a fixed price in dollars of constant purchasing power. The report we sell today can start paying for the next computer today. The report we sell in five years can’t.

Try putting a dollar on each unit in the table and collecting at the end of each year. If the owner can earn 10% a year above inflation at comparable risk, the first \$100 is worth \$90.91 today. That much earning 10% for a year will produce \$100. An identical \$100 in year five is worth only \$62.09 today. It has five years to grow. We’re discounting the payments. The weather will have to take care of itself.

A machine that kept up its first year’s pace of 100 throughout would bring in five payments worth **\$379.08** today. Apply the same calculation to the shrinking payments in the standard column and they’re worth **\$359.07**. The custom computer’s five \$95 payments are worth **\$360.12**.

Divide the standard machine’s receipts by the healthy one’s and we get **94.72%**. At a constant price the standard computer earns \$359.07 for every \$379.08 the undamaged one could earn. It still delivers 88.5% of its original output in year five. Neither figure is the probability that a processor survives. The custom machine earns **95%** of the undamaged machine’s receipts. It wins by rather less than it did on a straight count of answers.

### How much would I offer?

A salesman might suggest multiplying the difference by the price of a processor. But the people buying the answers have to pay for the rest of the satellite too. It costs [about \$6.223 million in today’s money](METHODS.md). That includes \$4.375 million for the standard computer, \$1.05 million for the spacecraft, \$665,000 for the ride and five years of operations at \$35,000 a year.

Suppose I’ve set the price per answer just high enough to earn that money back with the 10% return. Switch computers and keep selling at the same price. For every \$359.07 I expected I’ll now collect \$360.12. That’s a gain of about 0.29%, measured against the machine I’d actually replace. If I’m prepared to spend the same amount per answer I can spend 0.29% more on the whole satellite, or **\$18,242** using unrounded figures. That’s the most extra I can pay for the new computer on the strength of its answers. The salesman wants \$100,000.

Had the standard computer proved equally durable, accommodating a 5% slowdown would have required \$311,134 in savings elsewhere. The rocket and the solar array still have to be paid for when the computer runs slowly. And if the mission ends a year early the custom machine never even catches up.

## How much does running hotter save?

A radiator in space sheds energy by emitting infrared light. Warm it up and every square meter can dispose of more heat. The savings could include the price of launching the metal we leave behind.

The computer’s 175 kW turns almost entirely into heat. Put another 15 kW through pumps and other equipment and allow 6 kW of losses while the solar array is charging the battery. In sunlight we have to get rid of all 196 kW.

For this bid I’ll assume the original spacecraft budget already buys enough solar power for full service and a [two-sided radiator disposing of 196 kW](POWER.md) at 60°C. That takes 185.3 square meters of panel. The 160 m² panel in the power calculation would be too small at this temperature. At 80°C we need only 141.2.

Ask the spacecraft builder a very specific question. If I strike those 44.1 square meters off my order, how much smaller a check can I write? Suppose the answer is \$2,000 per square meter **including** any reduction in the price of the ride. Using the unrounded panel areas, the saving is \$88,217.

I can now give the computer salesman the \$88,217 I won’t have to pay the spacecraft builder and the \$18,242 I expect from extra sales. That makes **\$106,460**, adding before rounding. Or I can start with his \$100,000 quote and subtract the panel saving. The computer change then costs me \$11,783 net and earns \$18,242. I get about \$6,460 of change either way. If the salesman meant \$100,000 extra for the complete delivered system *after* the panel saving, all I’d have to meet his price would be the \$18,242.

What if the processor can stand the heat but its memory can’t? Set aside part of the old, cooler radiator for the memory. Our **\$6,460** of change will buy back 3.23 square meters, just **7.3%** of the area we thought we could remove. If more than 7.3% of the heat has to go through that cooler circuit, the standard computer wins. Keep a quarter of the heat on a cooler circuit, throw in the extra plumbing for free, and the premium we can afford falls to **\$84,405**.

![The custom computer’s maximum premium at 95% speed and zero loss rises from \$18,242 at 60°C to \$106,460 at 80°C. With 1% permanent loss per year even the hot panel is insufficient.](hardware.svg)

## Could bigger memory cells change the answer?

Without a heat pump, the chip has to be hotter than the coolant, and the coolant hotter than the panel where it gives up its heat. NASA [ran an oscillator at 460°C](https://science.nasa.gov/science-research/science-enabling-technology/technology-highlights/electronics-demonstrate-operability-in-simulated-venus-conditions/) under simulated Venus conditions. That circuit had 12 transistors. An AI computer has to keep a great deal of dense memory working as well.

In dynamic memory a tiny capacitor stores a bit as electric charge. The charge leaks away. The computer periodically reads each cell and restores the charge, a process called refreshing. More capacitance buys more time at the same voltage and leakage. [One way of enlarging the capacitor](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s1/) is to dig a deeper trench for it. If instead its footprint grows 25%, a fixed area of cells holds 20% fewer bits, all else equal.

How fast does the charge escape? [Jamie Liu and colleagues](https://people.inf.ethz.ch/omutlu/pub/dram-retention-time-characterization_isca13.pdf#page=6) found a 10°C rise shortened typical retention time in DDR3 memory by about 39%. [Kwon and colleagues, figures 14 and 15](https://www.mdpi.com/2079-9292/12/1/32), deliberately made stacked high-bandwidth memory go so long between refreshes that errors appeared. In one part of the stack they saw a particular error rate at intervals of 1.022 seconds with the logic beneath the memory at 70°C. At 80°C that interval shrank to 0.640 seconds, down 37%. The temperatures were inside the package. The two numbers tell us neither how hot the radiator can be nor how much useful work a refresh will displace.

An engineer could keep the memory cooler than the processor. That gets us back to the second cooling circuit. Or the machine could refresh its memory more often and spend less time answering questions. How much time could it spare?

**About four seconds an hour.** Take the custom computer at its word about getting 95 answers and letting all the heat out through the hot panel. Ask it to spend an extra four seconds of every paid hour refreshing memory or repeating a calculation whose answer it can’t trust. Four seconds out of 3,600 is just over a tenth of one percent. So is \$6,460 on a mission costing over \$6 million. At 3.73 seconds we’ve used up the advantage.

Imagine the memory engineer wants to keep just 5% of the heat on the cool circuit. That looks fine against a limit of 7.3%. The software engineer asks for two seconds an hour to check suspect answers. Fine again, surely. But the extra panel area costs us \$4,411 of the saving. At the price we’ve allowed, the custom machine’s receipts are worth \$6.241 million. Two seconds out of every 3,600 cost us \$3,467 of them. Together they want \$7,878. I appear to have promised them both the same \$6,460.

What if the computer quietly gives the wrong answer instead? Google’s researchers got a surprise when they repeated a radiation experiment.

**Correction · 22 December 2026.** An earlier edition followed [page 10 of the original report](https://services.google.com/fh/files/misc/suncatcher_paper.pdf#page=10) in identifying high-bandwidth memory as the part most sensitive to individual particle strikes. In [the repeated proton tests](https://arxiv.org/pdf/2511.19468v2#page=10), processor logic and the small fast memories on the chip were most sensitive to those strikes. Sometimes the machine kept going and silently produced a wrong result. Uncorrectable errors in the high-bandwidth memory stopped tests. That memory was most sensitive to radiation **accumulated over time**.

[The team’s results](https://doi.org/10.1016/j.joule.2026.102678) give us no annual rate of permanent loss. A repeat calculation costs us the seconds it takes. Damage that lasts costs us the work the missing hardware could have done for the rest of the mission. Lose a processor at the end of year one and we’ll still be missing it in year five. Even a permanent loss of **0.057% of the custom machine’s remaining capacity each year** would use up the same \$6,460.

## Which design would I fly?

So far I’ve let the salesman choose his rival. Here’s the third offer I’d seek. Keep the commercial processor and spend \$50,000 protecting selected parts. Suppose it delivers 99 answers initially and loses 1% a year. Each price includes the extra cost of design and testing spread over the spacecraft built.

I’ll quote the bids in the units a customer might recognize. A healthy machine has 72 graphics processors and sells 80% of its time, or 504,576 processor-hours a year. One *useful hour* buys as many good answers as a healthy graphics processor on Earth can produce in an hour. Find the price per useful hour that pays for each design over five years with the same 10% return.

| Design | Initial output | Annual loss | Panel | Cost per useful hour |
| --- | ---: | ---: | ---: | ---: |
| Standard | 100 | 3% | 60°C | \$3.435 |
| Selective | 99 | 1% | 60°C | **\$3.373** |
| Custom | 95 | 0% | 80°C | \$3.431 |
| Faster custom | 98 | 0% | 80°C | **\$3.326** |

The custom computer needs to deliver 96.63 answers to match selective protection. That ought to make the last row interesting to the designer. Three more answers in the time it took to deliver 95 would make it the cheapest to fly. The \$106,460 ceiling I was quite willing to discuss a few paragraphs ago would make a poor starting offer now.

Would I buy it? At seven cents per kilowatt-hour, a ground operator who reserves enough electrical equipment for the full 250 kW peak needs \$3.337 per useful hour in the [ground comparison](README.md). The faster custom machine just beats that offer. A site where customers can share the equipment and pay for their 175 kW average can supply the hour for \$3.116. To compete there, the custom computer would need to produce 104.59 answers. **If I can buy there, I’d keep the work on Earth.**

<details>
<summary>Can the 95-answer machine beat selective protection?</summary>

There’s another way the 95-answer machine could win in orbit. Its maker should ask the launch company an awkward question. If we lighten the payload, will you actually cut the bill?

The custom design draws level with selective protection at **\$4,388 saved per square meter** removed. Applying [the University of Michigan group’s optimistic component prices](https://crucible.eecs.umich.edu/data/papers/paper-30-orbital-ai-datacenter-an-architectural-analysis.pdf#page=7) gives \$4,200 if both the panel and the rest of the cooling circuit shrink in proportion. Selective protection still wins. If all 4.2 kilograms per square meter disappear from the launch bill too, the saving rises to **\$5,040**. Now the custom machine wins at \$3.357 an hour. Keep just 13% of the heat on the cool circuit and the lead is gone again.

</details>

I’d ask the hardware teams to run the same requests at several coolant temperatures, check the answers and meter the heat going to each panel. And I’d want a log that survives the next restart. A buyer needs to know how much work came back after the power went on again.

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

To price a constant share of time spent on extra retries, divide the original
hourly cost by one minus that share. The tie with the standard design occurs
at 1 − 3.430989 / 3.434544, about 3.73 seconds out of 3,600. This assumes
all lost time would otherwise have earned revenue.

Solve that last equality for **s** with price and loss fixed to get the
throughput thresholds. Hold speed and price fixed and increase **l** until
costs tie to get the annual loss limit. All three thresholds change one
input at a time. The 3%, 1% and 0% rates are stress tests. Actual speed,
power, retention, production volume and reliability may change together.
Charge extra shielding, plumbing and their launch mass to the premium.
Avoid counting recoverable errors again as permanent losses.

</details>
