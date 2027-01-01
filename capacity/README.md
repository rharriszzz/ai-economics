# Could AI satellites be the peaker plants of computing?

*Richard Harris · Revised 31 December 2026*

[Interactive edition](https://rharriszzz.github.io/ai-economics/capacity/) · [Print edition](capacity.pdf) · [Methods and data](METHODS.md) · [References](references.bib)

Imagine that at four this afternoon the electric company would like a data center to use less power until seven. The manager can put off a few jobs until after supper. Then an AI laboratory calls. Its next computer room will be three weeks late. Can the manager find 64 more GPUs by tomorrow morning?

**Of the two calls, the second gives a satellite operator a better chance.** A rental lasting weeks gives the operator time to load and test a model. The most promising buyer may be a cloud company with customers of its own. It could keep conversations on Earth and send thousands of independent jobs to machines in orbit.

A peaking plant earns its keep by being ready when demand is high. A gas turbine can save fuel while it waits. The satellite keeps aging, even when its solar power would otherwise go unused. [GE Vernova](https://www.gevernova.com/gas-power/products/gas-turbines/lm6000) says its LM6000 gas turbine can reach full power in about five minutes. For the comparison to work, the spacecraft must already be in orbit. The next question is what it has to stop doing when the call comes.

## Who needs what by when?

| Caller | What would count as success? |
| --- | --- |
| Electric utility | The local meter shows fewer megawatts throughout the event. |
| Cloud operator | More customers get answers on time, even if local electricity use stays the same. |
| AI lab | A training run or a release decision finishes earlier. An extra batch of answers may or may not help. |

In [two Phoenix tests](https://arxiv.org/abs/2507.00909), operators cut power to a 256-GPU cluster by 25% for three hours while meeting agreed job targets. They could pause jobs, reallocate resources and adjust power locally. Moving work to orbit would have to improve on what local scheduling already achieves.

If the data center moves work into orbit and immediately fills the freed machines with paying customers, the cloud operator gains capacity. The electric company may see no change at all.

---

## Can I buy three weeks starting tomorrow?

Suppose the lab needs 64 NVIDIA B200 GPUs for 21 days. That is **32,256 GPU-hours**. I found the following advertised US dollar rates on December 26. The first two rows assume that eight separate eight-GPU machines can do the work. The third buys a connected cluster. None establishes that all 64 are available tomorrow.

| Offer | Per GPU-hour | 21 days at that rate |
| --- | ---: | ---: |
| [Lambda](https://lambda.com/pricing), first come | \$7.69 | \$248,049 |
| [Nebius](https://nebius.com/prices), on demand | \$8.50 | \$274,176 |
| Lambda, 64-GPU cluster, two-week minimum | \$9.36 | \$301,916 |
| Nebius, interruptible, advertised starting price | \$0.99 | \$31,933 |

That last figure assumes the lowest price lasts and no work is lost. A customer who can wait might do very well on Earth. A customer who needs a firm date should also check [Amazon's capacity blocks](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-blocks-how.html). The price and start time depend on the offer. Allow for the time reserved for cleanup at the end.

### Who might sell the service?

[SpaceX's September quarterly filing](https://www.sec.gov/Archives/edgar/data/1181412/000162828026066880/spcx-20260930.htm) describes outside customers paying fixed monthly fees for access to reserved computing capacity. Its [June prospectus](https://content.spacex.com/cms-assets/FINAL_Documents%20and%20Updates/SpaceX%20-%20EU%20Prospectus%20%28Approved%20by%20Bafin%29%20-%20June%205%2C%202026.pdf#page=98) discusses terrestrial sales and orbital plans separately. I found no matching offer for three weeks of orbital B200-equivalent work.

A fleet owner could sell its entire output to one lab, keep it for its own work or give outsiders the right to interrupt its jobs. In the last case I would ask for two prices. What would the operator charge to guarantee a start tomorrow? What if I accept whatever becomes available? [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/service-tiers-inference.html) already distinguishes priority requests from reserved throughput. A service that answers questions with a model it already hosts has a head start over one that must accept a stranger's software and private data.

What about [Lunarlink](https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/3866ecc03ba957507491fcc964e45a2c#page=2)? SpaceX is seeking authority for a network serving lunar missions. [NASA has ordered a communications deployment demonstration](https://www.nasa.gov/news-release/nasa-awards-moon-base-transportation-technology-science-projects/) for 2028. Neither document offers the lab a single GPU-hour. The rental calculation still requires computers already in service.

Even after the computers arrive, a buyer who needs two days to qualify a new provider loses almost a tenth of a three-week booking. A three-hour emergency would be over before the first test finished.

---

## How long does a rush last?

I counted **27,303,999 conversation requests** in a [Microsoft Azure sample](https://github.com/Azure/AzurePublicDataset/blob/master/AzureLLMInferenceDataset2024.md) covering May 12–18, 2024. Imagine a service able to start 3,743 requests a minute, the 90th percentile in that week. Each uninterrupted run above that line counts as one rush.

There were **244 rushes**. The median rush lasted two minutes. Only 13 ran longer than 15 minutes. Is it worth calling for help that takes a quarter of an hour to arrive?

![After a 15-minute delay, 43 percent of excess requests and 23 percent of excess output tokens remain.](rush.svg)

Surprisingly, **43% of the excess requests** arrived after the first 15 minutes of their rush. A few long events carried a lot of traffic. When I counted the output tokens produced by those requests instead, with a separate 90th-percentile threshold, the share fell to **23%**. At the 95th percentile the corresponding shares were 21% and 1%.

### What did we measure?

I assigned each answer's eventual length to the minute its prompt arrived. The server could only estimate that length in advance. I also assumed that each dip below or back to the line ends the call for help. A dispatcher could keep a machine ready through short dips, at a cost.

These are arrivals from one sample. We have no record here of a rejected customer, an overloaded machine or anyone paying a premium. The calculation assumes immediate detection, unlimited help once ready and no value for earlier requests still waiting. A patient queue changes the answer.

[Google received a poem from a model in orbit](https://blog.google/innovation-and-ai/models-and-research/google-research/project-suncatcher-satellite-response/) during a ground-station pass. I would next want the fraction of requests completed on time through a busy hour, including handoffs.

*Source for the calculation — Microsoft Azure Public Dataset, CC BY 4.0. I grouped the data by minute. See [Stojkovic and colleagues, DynamoLLM](https://arxiv.org/abs/2408.00741), and the [reproduction notes](https://github.com/rharriszzz/ai-economics/blob/main/capacity/METHODS.md).*

---

## Would reinforcement learning be the best job?

Give two computers the same 70-billion-parameter model. One runs a million tests on a proposed release. The other generates practice answers for a lab doing reinforcement learning, or RL. The lab scores those answers and changes the model to encourage better ones. Researchers call the generated attempts *rollouts*.

The first computer could work all day on one version. On the second, an answer generated at noon might be too old for the trainer at 12:02. [AReaL](https://arxiv.org/abs/2505.24298) lets generation and training proceed independently and explicitly manages the age of the answers. The acceptable delay depends on the training method.

### The cost of keeping up

At two bytes per parameter a full copy is 140 GB. If the receiver stops work to load it, 100 Gb/s takes 11.2 seconds and 8 Gb/s takes 140 seconds. Here is the fraction of each interval still available to generate answers, assuming a fresh copy at the start and no other delays.

| Time between copies | 100 Gb/s | 8 Gb/s |
| --- | ---: | ---: |
| One day | 99.99% | 99.84% |
| Ten minutes | 98.13% | 76.67% |
| One minute | 81.33% | 0% |

At 8 Gb/s and ten-minute updates, discard one answer in five as too old and about **61%** of nominal output remains useful. Smaller updates or overlapping transfers with computation would improve the result. The decisive test is time to the same model quality. Faster generation buys little if the lab is waiting for its scoring program.

I initially favored release testing. [Hu, Sun and Zhang](https://www.usenix.org/publications/loginonline/understanding-workload-characteristics-large-language-model-development) found that evaluation jobs waited longest on two clusters, yet used only **0.8% of GPU time** on one of them. They could be valuable rush orders and still leave most of the fleet empty.

I would try to fill the ordinary hours with document batches and synthetic training examples made with a stable model. RL could win if generation dominates the schedule and the trainer can use slightly older work. [Synchronized training](https://rharriszzz.github.io/ai-economics/orbit/workloads.html) has the additional problem of machines repeatedly waiting for one another.

---

## Which jobs could run nearly as fast?

Suppose the weights, the program and any test data are already aboard. Give both machines the same computing speed. How long can the satellite work before it has to ask Earth for something else?

Take the [small text example](https://rharriszzz.github.io/ai-economics/orbit/workloads.html) of 8 kB up and 4 kB down. At 100 Mb/s the bytes take 0.96 milliseconds. Add 40 milliseconds per round trip for an illustrative low Earth orbit service. For the Moon, use light travel alone across [the average distance](https://science.nasa.gov/moon/facts/) and back, about 2.56 seconds. Both examples assume an open link.

| Job | Compute | Round trips | Extra time in low Earth orbit | Extra time at lunar distance |
| --- | ---: | ---: | ---: | ---: |
| A short classification | 0.2 s | 1 | 20.48% | 1,282.70% |
| A long mathematical answer | 10 s | 1 | 0.41% | 25.65% |
| An assistant consulting remote tools | 10 s | 25 | 10.24% | 641.35% |
| A simulation driven step by step | 10 s | 100 | 40.96% | 2,565.40% |

For 5% extra time, allow **0.82 seconds of computing per round trip** in the low-orbit example and **51.3 seconds** at lunar distance. Count exchanges that must finish before the next step starts. These are [timing scenarios you can vary](https://rharriszzz.github.io/ai-economics/orbit/lunarlink.html#delay). No Lunarlink service benchmark went into them.

### What I would send

* **Many attempts at a hard problem.** Give independent workers a math or coding problem. Put the checker and a safe test environment beside the model. Return a few successful candidates.
* **Repeated tests of a fixed model.** Keep the test collection on board and return scores and selected failures. The same arrangement works for generating examples that a laboratory can check later.
* **Images that start in orbit.** A camera can send a few coordinates and a small crop instead of downlinking every pixel. Even a slower processor might get the alert to the ground sooner.

For conversation, measure the wait for the first word. For a batch, other requests can keep the computer busy while an answer travels. Count accepted answers per hour as well as waiting time.

---

## What would the owner have to charge?

Suppose a satellite operator sells ordinary work for 75% of the year. Premium customers ask for another 438 hours, or 5%. Assume 15 minutes to set up each call, an illustrative delay. Give the operator no warning and pay only for work delivered inside the requested window.

| Same annual demand | Paid hours per GPU | Orbit | Earth |
| --- | ---: | ---: | ---: |
| One 438-hour booking | 437.75 | \$5.59 | \$3.12 |
| 146 three-hour calls | 401.50 | \$6.10 | \$3.40 |
| 438 one-hour calls | 328.50 | \$7.45 | \$4.16 |
| 1,752 quarter-hour calls | 0 | No sale | No sale |

The last two columns give the minimum price per useful GPU-hour on the same hypothetical hardware. I have no benchmark equating it to a B200. The ground operator gets the same sales opportunities and the same setup delay. An operator with a model already loaded might do better in either location.

### Where did the \$5.59 come from?

I used the [million-unit production scenario](https://rharriszzz.github.io/ai-economics/orbit/scale.html) and the [100 MW campus assumptions](https://rharriszzz.github.io/ai-economics/#campus). The satellite carries 72 GPUs, lasts five years and loses none permanently. Launch costs \$200/kg. Power and cooling get 10% cheaper with each doubling after the initial batch. These are favorable assumptions. Both businesses must earn a 10% real return.

At 80% paid utilization the models require \$3.27 in orbit and \$3.12 on Earth per equivalent hour. One orbital GPU must bring in **\$22,923 a year**. Suppose it sells 6,570 ordinary hours at the unrounded ground rate. That leaves **\$2,447** to collect. Divide by 437.75 paid hours to get \$5.59.

The greatest risk is the price of ordinary work. At \$2 an hour, the long booking needs **\$22.35** an hour. With no ordinary sales it needs **\$52.36**. The jobs that are easiest to interrupt may also pay the least.

<!-- calculator -->

---

## What if everybody on Earth is booked?

The lab need only exhaust the suppliers that can run **this job by tomorrow**. An idle chip in a region the customer cannot use is no help. Neither are 64 scattered GPUs if the job needs one fast network. [Microsoft told investors in October](https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1) that Azure demand exceeded available supply. That tells us about one supplier. I have no count of the days a buyer struck out everywhere.

Return to the three-week order. Give a day's notice, put the 15 minutes of setup before the rental and assume this is the only premium booking each year. With ordinary sales still at 75%, the orbital price is **\$4.86 per useful hour**. The matching terrestrial operator needs **\$2.71**. When the terrestrial operator has a vacancy, it can underbid the satellite. It might even take less on a single order since the building and computers are already paid for.

### How much is tomorrow worth?

Suppose the lab can slip its release date at a cost. The best available ground alternative costs \$7.69 per B200-hour but starts a day late. If that day costs the lab \$50,000, the ceiling rises by \$50,000 divided by 32,256, or **\$1.55 per hour**. The most it should pay for an immediate start is now \$9.24 for the same work.

Suppose the orbital computer finishes half as many accepted tests per hour as a B200. It needs twice as many GPUs to finish on time. Even if 128 are available, the effective price is **\$9.71 per B200-hour**, using the unrounded orbital cost. Waiting a day wins. Waiting two days at the same daily loss raises the ceiling to \$10.79. Now orbit could win.

The buyer should also ask what happens if it runs fewer tests, postpones a different project or buys unused time from an existing tenant. [SF Compute](https://sfcompute.com/news/realized-discount) describes such resales. The cheapest acceptable choice sets the ceiling.

Orbit is a difficult place to keep a promise. The operator has to qualify a customer's model, keep a route open and cover hardware failures. A surge in demand for the same chips on Earth could make it harder to build the fleet in the first place. Only machines already flying can help tomorrow.

---

## Who would keep a satellite free?

Imagine a cloud company that already sells 80% of its hours at the ground rate. It can give a new customer priority by displacing a paying job. Keep total paid hours at 80%, assume instant switching and ask how often the new customer must call. Each GPU still needs **\$1,082 extra a year** to close the gap between Earth and orbit.

| Annual hours sold at a premium | Total required price per rush hour |
| --- | ---: |
| One day, 24 hours | \$48.21 |
| One week, 168 hours | \$9.56 |
| Three weeks, 504 hours | \$5.26 |

The price is the ordinary \$3.12 plus the gap spread over those hours, before rounding. This time the three-week booking replaces other sales. In the earlier \$4.86 example the booking used slack left after 75% ordinary sales.

At a hypothetical \$7.69 for equivalent work, it takes **237 premium hours a year**. The harder question is whether that many hours of shortage exist for jobs that can actually move. A small fleet could find them. A large fleet selling into the same shortage helps end it.

### A better way to sell insurance

A lab could pay for first call. At the ground usage rate for all paid hours, about **\$78,000 a year for 72 GPUs** covers the modeled gap. That is an alternative to collecting the same premium hourly. Add the cost of backup, communications, penalties and jobs that cannot be rescheduled. If two customers reserve the same 72 GPUs and both call, one will be disappointed.

I would try local scheduling first for grid relief. For an unexpected rush I would want the model already aboard. For an outside buyer I would bet on days or weeks of independent work. The experiment I want is a log of real orders with competing bids, earliest start times and the last accepted answer. **How often would the satellite actually finish first, and what was that time worth?**

*Independent analysis prepared with AI assistance. [Sources, code and data](https://rharriszzz.github.io/ai-economics/capacity/#sources).*
