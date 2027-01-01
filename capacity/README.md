# Could AI satellites be the peaker plants of computing?

*Richard Harris · 26 December 2026 · Revised 1 January 2027*

[Web article](https://rharriszzz.github.io/ai-economics/capacity/) · [Methods and data](METHODS.md) · [PDF snapshot of 31 December 2026](capacity.pdf)

<a id="who-needs-what-by-when"></a>

At 3:10 on a Monday afternoon the rush was over. For 72 minutes in a row Microsoft’s Azure logs had recorded more than 3,743 requests a minute for a language model to answer. Then the count dipped to 3,660. A minute later another rush began. It lasted 45 minutes.

If you had spent a quarter of an hour getting spare computers ready, would you have switched them off at 3:10?

An electric utility keeps a peaking plant available for the few hours when its regular suppliers cannot keep up. [GE Vernova](https://www.gevernova.com/gas-power/products/gas-turbines/lm6000) says its LM6000 gas turbine can reach full power in about five minutes. A computing satellite gets its sunlight free but keeps aging while it waits. To earn a living from rush orders, it probably needs a day job.

Imagine that at four this afternoon the electric company would like a data center to use less power until seven. The manager can put off a few jobs until after supper. Then an AI laboratory calls. Its next computer room will be three weeks late. Can the manager find 64 more graphics processors by tomorrow morning?

**Of the two calls, the second gives a satellite operator a better chance.** The two customers need different things to happen at the building.

In [two Phoenix field tests](https://arxiv.org/abs/2507.00909) in May 2025, operators cut the power used by a cluster of 256 NVIDIA A100s by 25% for three hours. They met the agreed targets for each job. Some jobs had strict requirements. The most flexible class allowed average throughput to fall by as much as half. That freedom to slow work was a resource the operator already owned.

Send work to orbit and immediately fill the freed machines with paying customers, and the cloud company has gained capacity. The electric company may see no change at all. The laboratory has a third measure of success. Did its release actually ship sooner?

---

## Can I buy three weeks starting tomorrow?

[Anthropic’s prospectus, pp. 143–144 and 166–168](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm), identifies a buyer with a substantial appetite for temporary capacity. In the September 2026 quarter it spent \$5 billion on short-term computing commitments, which it said cost considerably more than comparable long-term supply. The company intends to replace some of those purchases as its dedicated infrastructure comes online. A provider of temporary computing has to find the next customer just as the first one gets comfortable.

That \$5 billion includes the work itself. The filing supplies neither the premium paid for speed nor a count of rentals starting the next morning. To put a scale on one order, suppose the lab wants 64 NVIDIA B200 GPUs for 21 days. That is **32,256 GPU-hours**.

| Offer on December 26, 2026 | Per GPU-hour | 21 days at that rate |
| --- | ---: | ---: |
| [Lambda](https://lambda.com/pricing), first come | \$7.69 | \$248,049 |
| [Nebius](https://nebius.com/prices), on demand | \$8.50 | \$274,176 |
| Lambda, 64-GPU cluster, two-week minimum | \$9.36 | \$301,916 |
| Nebius, interruptible, starting price | \$0.99 | \$31,933 |

The first two rows assume the work fits on eight separate eight-GPU machines. The third buys a connected cluster. The last assumes the lowest price lasts and interruptions waste no work. None proves that all 64 are available tomorrow.

[Amazon’s EC2 Capacity Blocks](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-blocks-how.html) let a customer specify the earliest start and latest finish. Even a 21-day booking has a wrinkle. Ordinary instances begin shutting down half an hour before the end for cleaning up between tenants. For a 64-GPU job that is 32 GPU-hours the lab cannot use. If the last step needs them all working together, a small loss of time can spoil the run.

<a id="who-might-sell-the-service"></a>

A customer willing to use a model the provider already hosts can buy a faster response instead. [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/service-tiers-inference.html) sells priority requests and separately offers reserved throughput. [SpaceX’s September quarterly filing](https://www.sec.gov/Archives/edgar/data/1181412/000162828026066880/spcx-20260930.htm) describes customers paying a fixed monthly fee for continuous access to reserved computing. Its [June prospectus, PDF p. 98](https://content.spacex.com/cms-assets/FINAL_Documents%20and%20Updates/SpaceX%20-%20EU%20Prospectus%20%28Approved%20by%20Bafin%29%20-%20June%205%2C%202026.pdf#page=98), discusses terrestrial sales and orbital plans separately. I found no matching offer for three weeks of orbital B200-equivalent work.

---

## How long does a rush last?

The service that declares the rush over at 3:10 is imaginary. The dip is real. The [Microsoft Azure sample](https://github.com/Azure/AzurePublicDataset/blob/master/AzureLLMInferenceDataset2024.md) records **27,303,999 conversation requests** from May 12 through May 18, 2024. The 3,743 line is the 90th percentile of the 10,080 minute counts. Think of a service capable of starting that many requests a minute. Its actual capacity is unknown.

Each uninterrupted run above the line counts as one rush. Every arrival above the line counts toward the excess. A minute with 3,750 requests contributes seven. A minute with 4,750 contributes 1,007. The clock starts at the beginning of the first busy minute. In this first experiment help takes 15 minutes, can handle any excess once it arrives and leaves as soon as the count falls back to the line.

| Length of rush | Rushes | Excess requests | Of those, arriving after minute 15 |
| --- | ---: | ---: | ---: |
| 1–2 minutes | 165 | 26,014 | 0 |
| 3–15 minutes | 66 | 86,454 | 0 |
| 16–60 minutes | 11 | 146,459 | 74,160 |
| Over an hour | 2 | 94,797 | 79,548 |
| **Total** | **244** | **353,724** | **153,708** |

The median rush lasts **two minutes**. Pick an excess request at random and it has a **43%** chance of arriving after minute fifteen. Each rush got one vote in the first calculation. In the second, the two longest got nearly 95,000 votes between them. They account for more late arrivals than the other 242 rushes combined.

![After a 15-minute delay, 43 percent of excess requests and 23 percent of excess output tokens remain.](rush.svg)

<a id="what-did-we-measure"></a>

Asking for a sentence and asking for a book each count as one request. In a separate test I counted the tokens, or pieces of text, in each answer and drew a fresh 90th-percentile line at 386,013 tokens per minute. **23%** of the excess remained. Raise each line to the 95th percentile and the shares fall to **21% for requests and 1% for output tokens**.

The dispatcher gets to see the prompt. We get to see the eventual length of the answer and assign it to the minute the prompt arrived. Neither measure tells us how many GPUs were needed. Reading a long prompt and composing a long answer put different demands on the computer.

### The most interesting minute of the week

At 15:10 UTC on Monday, May 13, the spare capacity under my line was just **83 requests**. The preceding 72 minutes had produced **50,303** excess arrivals. If they had all waited in a queue, that quiet minute alone could have cleared less than two tenths of one percent of them. In the first experiment they had either been served elsewhere or ceased to count once their minute had passed.

Suppose the dispatcher waits for **two consecutive quiet minutes** before standing down. The 15-minute setup can now continue through one quiet minute, and a machine already on duty stays ready. In a replay of the same week, **248,133** excess requests arrive while help is available. That is **70%**. The price of patience is that the number of minutes on duty after setup rises from **258 to 533**. The extra 275 minutes buy a chance at 94,425 more requests. And the number of times someone has to start the machinery drops from 244 to 142.

So far the dispatcher has had an unfair advantage. At 3:10 sharp it already knows how many requests will arrive by 3:11. Make it wait for the count before it can call for help or send the machines home. The two shares fall from 43% and 70% to **42% and 69%**. In this week, the decision about when to give up mattered far more than a minute’s warning.

The records say nothing about rejected customers, prices, local electric loads or promises about response time. A queue that can wait overnight changes the problem again. Turning the week into a year of high-priced rentals would require inventing the very market we want to measure.

*Source — Microsoft Azure Public Dataset, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Richard Harris grouped the conversation data by minute and derived the table and chart. See [Stojkovic and colleagues, DynamoLLM](https://arxiv.org/abs/2408.00741) and the [reproduction notes](https://github.com/rharriszzz/ai-economics/blob/main/capacity/METHODS.md).*

---

<a id="would-reinforcement-learning-be-the-best-job"></a>

## Which jobs could fill the ordinary hours?

I initially favored release testing. A laboratory could send a proposed model to hundreds of machines and divide a million tests among them. Every result would still refer to the version under review when it came back.

Then I read [Hu, Sun and Zhang](https://www.usenix.org/publications/loginonline/understanding-workload-characteristics-large-language-model-development). Evaluation jobs waited longest on two clusters at Shanghai AI Laboratory. On one of them, Kalos, they accounted for **92.9% of jobs and just 0.8% of GPU time**. The [research team’s figures 4 and 6](https://www.usenix.org/system/files/nsdi24-hu.pdf) help explain the queue. Small evaluation jobs came in batches at low priority. Most resources were reserved for pretraining, which took 94% of GPU time. The long wait partly reflected a choice about who went first.

Evaluation includes checks during training as well as release work. It could supply valuable rush orders and still leave most of a fleet empty.

### The case for practice answers

Give the same machines thousands of mathematics problems. They generate candidate solutions, the lab scores them and the trainer changes the model to encourage better answers. This is reinforcement learning. A practice answer generated at noon might be too old for the trainer at 12:02.

There is some surprisingly good news for a distant worker. In [AReaL, table 2](https://arxiv.org/abs/2505.24298), researchers let the data lag by up to four training steps in a test with a 1.5-billion-parameter model. On one math benchmark, AIME 2024, the score was 23.3 with the ordinary update rule and 42.2 with a rule designed for older answers. Synchronous training scored 42.0. The interesting result is how much the choice of learning rule mattered. Four steps can last very different amounts of time in different labs.

<a id="the-cost-of-keeping-up"></a>

Now try a larger, hypothetical model with 70 billion parameters, the numbers that specify its behavior. At two bytes each a new copy is 140 GB. Loading it at a sustained 100 Gb/s takes 11.2 seconds. At 8 Gb/s it takes 140 seconds. If the receiver stops to load each copy, how much time remains to generate answers?

| Time between copies | 100 Gb/s | 8 Gb/s |
| --- | ---: | ---: |
| One day | 99.99% | 99.84% |
| Ten minutes | 98.13% | 76.67% |
| One minute | 81.33% | 0% |

At 8 Gb/s and ten-minute updates, discard one answer in five as too old and about **61%** of nominal output remains useful. Smaller updates or overlapping transfers with computation would help. The decisive test is time to the same model quality. Faster generation buys little if the lab is waiting for its scoring program.

I would try to fill the ordinary hours with document batches and synthetic training examples made with a stable model. Reinforcement learning could win if generation dominates the schedule and the trainer can use older work. [Synchronized training](https://rharriszzz.github.io/ai-economics/orbit/workloads.html) has the additional problem of machines repeatedly waiting for one another.

---

## Which jobs could run nearly as fast?

[Google got a haiku back from a computer in orbit](https://blog.google/innovation-and-ai/models-and-research/google-research/project-suncatcher-satellite-response/) during a ground-station pass. For a paying customer the interesting part might be the second prompt. Can the machine continue the conversation as it moves out of range? What if each answer tells another program what to do next?

Suppose the weights, software and test data are already aboard. Give both computers the same speed. Each exchange carries 8 kB up and 4 kB down, which takes 0.96 milliseconds at 100 Mb/s. Allow another 40 milliseconds per round trip for an illustrative low Earth orbit service. Across [the average Earth–Moon distance](https://science.nasa.gov/moon/facts/) light travel alone adds about 2.56 seconds. Assume an open link throughout.

| Job | Work | Round trips | Extra time in low orbit | Extra time at the Moon |
| --- | ---: | ---: | ---: | ---: |
| Flag spam | 0.2 s | 1 | 20.48% | 1,282.70% |
| Solve a math problem | 10 s | 1 | 0.41% | 25.65% |
| Consult remote tools | 10 s | 25 | 10.24% | 641.35% |
| Run a simulation step by step | 10 s | 100 | 40.96% | 2,565.40% |

<a id="what-i-would-send"></a>

In the low orbit example, keeping the network penalty to 5% requires **0.82 seconds of work per exchange**. At lunar distance it takes **51.3 seconds**. The ten-second assistant would take 74 seconds there. Put a checker and a safe environment for running code beside the model and it might try a hundred solutions before sending one back.

These [timing examples](https://rharriszzz.github.io/ai-economics/orbit/lunarlink.html#delay) assume one step must finish before the next starts. A queue of independent jobs can keep a computer busy while other answers travel. An interactive customer still experiences every pause.

---

## What would the owner have to charge?

Suppose the fleet finds steady work for 75% of the year. Premium customers ask for another 438 hours per GPU, or 5%. Allow 15 minutes to set up each call, an illustrative delay. Give the operator no warning and pay only for work delivered inside the requested window. The same annual order can now take four very different forms.

| Calls in a year | Paid hours per GPU | Orbit | Earth |
| --- | ---: | ---: | ---: |
| One 438-hour booking | 437.75 | \$5.59 | \$3.12 |
| 146 three-hour calls | 401.50 | \$6.10 | \$3.40 |
| 438 one-hour calls | 328.50 | \$7.45 | \$4.16 |
| 1,752 quarter-hour calls | 0 | No sale | No sale |

The last two columns give the minimum total price per useful GPU-hour on the same hypothetical hardware. An hour buys the same number of accepted results in either location. I have no benchmark equating that hour to a B200. The ground operator gets the same sales opportunities and setup delay. In either location keeping a popular model loaded could change the last row completely.

### Where did the \$5.59 come from?

In the [production scenario](https://rharriszzz.github.io/ai-economics/orbit/scale.html), power and cooling get 10% cheaper each time production doubles after the first 13,888 spacecraft. A million vehicles then cost an average of **\$1,083,788** each to build, before the computer and launch. That is \$33,788 more than the allowance in the [first cost comparison](https://rharriszzz.github.io/ai-economics/orbit/cost.html). Each satellite carries 72 GPUs, lasts five years and loses none permanently. Launch costs \$200/kg. The [100 MW campus](https://rharriszzz.github.io/ai-economics/#campus) and the fleet both have to earn a 10% real return.

That difference adds just under two cents to the cost of a useful GPU-hour in orbit, taking it from \$3.253 to **\$3.271** at 80% paid utilization. The same work costs \$3.12 on Earth. One orbital GPU must bring in **\$22,923 a year**. Suppose it sells 6,570 ordinary hours at the unrounded ground rate. That leaves **\$2,447** to collect. Divide by 437.75 paid hours to get \$5.59.

The greatest risk is the price of ordinary work. At \$2 an hour, the long booking needs **\$22.35** an hour. With no ordinary sales it needs **\$52.36**. The jobs that are easiest to interrupt may also pay the least.

---

## What if everybody on Earth is booked?

The lab need only exhaust the suppliers that can run **this job by tomorrow**. An idle chip in a region the customer cannot use is no help. Neither are 64 scattered GPUs if the job needs one fast network. [Microsoft told investors in October](https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1) that Azure demand exceeded available supply. That tells us about one supplier. I have no count of days a buyer struck out everywhere.

Return to the three-week order. Give a day’s notice, put the 15 minutes of setup before the rental and suppose each participating GPU gets this one premium booking a year. With ordinary sales still at 75%, the orbital price is **\$4.86 per useful hour**. The matching terrestrial operator needs **\$2.71**. A vacant ground site could underbid the satellite. A tenant already committed to a lease might take less still. [SF Compute](https://sfcompute.com/news/realized-discount) operates a market in which renters can resell time they have bought.

### How much is tomorrow worth?

Suppose the best available ground alternative costs \$7.69 per B200-hour and starts a day late. If losing that day costs the lab \$50,000, the ceiling rises by \$50,000 divided by 32,256, or **\$1.55 per hour**. The most it should pay for an immediate start is now \$9.24 for the same work.

Suppose the orbital computer finishes half as many accepted tests per hour as a B200. It needs twice as many GPUs to finish on time. Even if 128 are available, the effective price is **\$9.71 per B200-hour**, using the unrounded orbital cost. Waiting a day wins. Waiting two days at the same daily loss raises the ceiling to \$10.79. Now orbit could win.

That calculation gives the lab perfect freedom to split the tests and assumes the supplier has already qualified the software. Two days spent qualifying a new provider would consume the entire head start. A lab able to ship with fewer tests has another choice again.

---

<a id="who-would-keep-a-satellite-free"></a>

## What happens when the second satellite arrives?

Change one important assumption. The fleet now sells **80% of all hours** at the ground rate. A rush order displaces a paying customer. Keep total paid hours unchanged and give the operator instant switching. Each GPU still needs **\$1,082 extra a year** to close the gap between Earth and orbit.

| Hours of premium sales per GPU each year | Required total price per premium hour |
| --- | ---: |
| One day, 24 hours | \$48.21 |
| One week, 168 hours | \$9.56 |
| Three weeks, 504 hours | \$5.26 |

The price is the ordinary \$3.12 plus the gap spread over those hours, before rounding. The earlier \$4.86 used slack after 75% ordinary sales. At a hypothetical \$7.69 for equivalent work, the new case needs **237 premium hours per GPU per year**, rounded up.

### One order, two bidders

Suppose there is just one suitable rush order in this market each year, for 64 GPUs for 504 hours. This time grant every machine equal performance. Assume the buyer will pay \$7.69 and every other occupied hour earns the ground rate of about \$3.12. The most this order adds above ordinary revenue is **\$147,523** across all 32,256 hours.

A single 72-GPU satellite needs **\$77,930** extra a year. It could fill the order and have \$69,593 to spare above its required return. Eight GPUs would continue with ordinary work. Put a second identical satellite into that market. The fleet now needs **\$155,860**. Even if the customer pays the full \$7.69 and the suppliers share every dollar, they fall **\$8,337 short** between them. To keep both in business on that one order the customer would have to pay at least **\$7.95** an hour.

That is before any bidding. With one supplier the customer’s next choice might be a costly delay. With two, either can finish on time. Each has reason to bid down toward the value of the work it would displace. A provider can make money taking that particular order and still regret launching the satellite.

<a id="a-better-way-to-sell-insurance"></a>

The result changes if the second satellite brings a second buyer, or if the first needs a backup to make a guarantee credible. One way to sell insurance would be to charge the ground rate for use and collect about **\$78,000 a year per satellite** for first call. That covers the modeled gap once. Add the cost of backup, links, penalties and any work lost by holding capacity open. Two customers calling for the same machines at the same time will discover what their agreements were worth.

I would try local scheduling first for grid relief. For an unexpected rush I would want the model already aboard. For an outside buyer I would bet on days or weeks of independent work. A log of real orders with competing bids, earliest start times and the last accepted answer would tell us what the Azure trace cannot. **How often would the satellite actually finish first, and what was that time worth?**

*Independent analysis by Richard Harris, prepared with AI assistance.*

<!-- calculator -->

<!-- repository -->

[Booking calculator](https://rharriszzz.github.io/ai-economics/capacity/#calculate) · [Sources and downloads](https://rharriszzz.github.io/ai-economics/capacity/#sources) · [Minute counts](minutes.csv)
