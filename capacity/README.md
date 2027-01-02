# Could AI satellites be the peaker plants of computing?

*Richard Harris · 26 December 2026 · Revised 1 January 2027*

[Web article](https://rharriszzz.github.io/ai-economics/capacity/) · [Methods and data](METHODS.md) · [PDF snapshot of 31 December 2026](capacity.pdf)

<a id="who-needs-what-by-when"></a>

At 3:10 on a Monday afternoon the rush was over. For 72 minutes in a row Microsoft’s Azure logs had recorded more than 3,743 requests a minute for a language model to answer. Then the count dipped to 3,660.

If you had spent a quarter of an hour getting spare computers ready, would you have released them at 3:10?

At 3:11 the count was back up to 3,971. It didn’t fall below the line again until 3:56.

The dip is real. I chose the line to represent an imaginary service that can get by on its own nine minutes out of ten in [a week of Azure traffic](https://github.com/Azure/AzurePublicDataset/blob/master/AzureLLMInferenceDataset2024.md). I wanted to know how much business was left for a supplier who could step in for the tenth.

## The most interesting minute of the week

Suppose the spare machines can take every request above the line. Releasing them for that one quiet minute on May 13, 2024, would have cost the supplier **5,854 requests**. That many arrived above the line in the fifteen minutes from 3:11 through 3:25. Even that gives the dispatcher a remarkable ability to know at 3:11 sharp how many requests are going to arrive by 3:12.

Try making the decision as the figures come in. At 3:11 you learn about the quiet minute and send the machines home, just as business picks up. At 3:12 you learn of the rebound and ask for them back. They’re ready at 3:27. You’ve missed **6,367** requests. All times are UTC.

I would find it hard to defend that first instruction at the evening meeting. Yet the dispatcher had a perfectly good reason to give it. The machines have a regular job, too. How many other afternoons would we have paid them to stand about in case somebody called back?

That’s the attraction and the difficulty of using a satellite as a peaking plant. An electricity supplier keeps a peaking plant in reserve for periods of high demand. It can bring [one model of gas turbine](https://www.gevernova.com/gas-power/products/gas-turbines/lm6000) up to full power in about five minutes when regular supplies run short. A satellite could help a busy computer room without drawing a watt from its local power supply. It would need a connection to the customers, the right programs and data aboard and a way of getting ready in time. But every day it spends waiting for a call is a day off the life of an expensive computer.

---

## How long does a rush last?

The Microsoft sample contains **27,303,999 conversation requests** from May 12 through May 18. It gives us no reason to think Azure was short of computers. To test the prospects of a supplier who takes fifteen minutes to get ready, give it the benefit of that minute’s foresight first.

Count each uninterrupted run above the line as one rush. A minute with 3,750 arrivals sends seven requests to the spare machines. A minute with 4,750 sends 1,007. Assume any request they miss that minute goes elsewhere. The machines stand down as soon as the count drops to the line or below.

| Length of rush | Rushes | Excess requests | Of those, arriving after minute 15 |
| --- | ---: | ---: | ---: |
| 1–2 minutes | 165 | 26,014 | 0 |
| 3–15 minutes | 66 | 86,454 | 0 |
| 16–60 minutes | 11 | 146,459 | 74,160 |
| Over an hour | 2 | 94,797 | 79,548 |
| **Total** | **244** | **353,724** | **153,708** |

The median rush lasts **two minutes**. Pick an excess request at random, though, and it has a **43%** chance of arriving after minute fifteen. Each rush got one vote in the first calculation. In the second, the two longest got nearly 95,000 votes between them. They account for more late arrivals than the other 242 rushes combined.

Now try holding on through one quiet minute every time, including during setup. A second quiet minute in a row releases the machines. In the very same week, **248,133** excess requests arrive while help is available, or **70%**.

How much longer did we keep the machines away from their ordinary work? Just one extra minute at the end of each of the 244 rushes, or four hours and four minutes in the week. Yet the time they were ready to take calls rose from 258 minutes to 533, a gain of 275 minutes. Where did the other 31 come from?

They came out of setup time, which fell from 748 minutes to 717. With 102 fewer starts, you might expect to save a great deal more. But the original dispatcher had abandoned most starts after a minute or two, and the new one spent some of those quiet minutes still setting up.

Make the dispatcher wait for completed counts and the two shares barely change, to **42% and 69%**. How much work the spare machines can take matters much more. Suppose they can start 100 extra requests a minute. Even the patient dispatcher can now take only **13%** of the excess. The same big surges that made the business look attractive swamp a small supplier.

Would I pay for the four hours and four minutes? This smaller supplier, working from completed counts, picks up 46,027 requests with the extra minute’s patience and 24,165 without. Give each of the 21,862 extra requests an invented value of a penny after the expense of answering it. The rule earned us \$218.62. Divide by the 244 minutes we kept the machines away from their regular jobs. We earned **about 90 cents a minute** for the whole pool.

At a dollar a minute for the regular job I would be sorry we waited. At 50 cents I would be pleased. And if the regular job was to sort a pile of documents by Friday and we still finished by Thursday, we might have given up nothing. That last possibility is rather important to the satellite business.

<a id="what-did-we-measure"></a>

There’s another difficulty with counting requests. Go back to the first experiment, with unlimited help, a dispatcher who knows the current count and no waiting through a lull. Asking for a sentence and asking for a book each count as one request. For the second curve in the chart I counted the pieces of text in the answers, called tokens, and gave the regular service enough capacity to handle nine minutes out of ten on that measure.

![After a 15-minute delay, 43 percent of excess requests and 23 percent of excess output tokens remain.](rush.svg)

After fifteen minutes just **23%** of the excess answer tokens remain. We know how long each answer turned out to be and can assign it to the minute the question arrived. A dispatcher sees only the question. Neither count tells us how many graphics processors, or GPUs, the work required.

<details>
<summary>What if the service is larger, or people are willing to wait?</summary>

The answer-token line is the 90th percentile of its own minute counts, 386,013 per minute. Raise both lines to their 95th percentiles and the shares left after fifteen minutes fall to 21% of excess requests and 1% of excess answer tokens.

At 15:10 UTC on Monday, May 13, the spare capacity under my line was just **83 requests**. The preceding 72 minutes had produced **50,303** excess arrivals. If they had all waited in a queue, that quiet minute alone could have cleared less than two tenths of one percent of them. In the first experiment they had either been served elsewhere or ceased to count once their minute had passed.

</details>

*Source — Microsoft Azure Public Dataset, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Richard Harris grouped the conversation data by minute and derived the table and chart. See [Stojkovic and colleagues, DynamoLLM](https://arxiv.org/abs/2408.00741) and the [reproduction notes](https://github.com/rharriszzz/ai-economics/blob/main/capacity/METHODS.md).*

---

## Can I buy three weeks starting tomorrow?

Imagine that at four this afternoon the electric company would like a data center to use less power until seven. The manager can put off a few jobs until after supper. Then an AI laboratory calls. Its next computer room will be three weeks late. Can the manager find 64 more graphics processors by tomorrow morning?

In [two Phoenix field tests](https://arxiv.org/abs/2507.00909) in May 2025, operators cut the power used by a cluster of 256 NVIDIA A100s by 25% for three hours. They met the agreed targets for each job. Some jobs had strict requirements. The most flexible class allowed average throughput to fall by as much as half. That freedom to slow work was a resource the operator already owned.

Suppose instead the manager sends the postponed jobs to orbit and starts the lab’s work early, filling the machines that afternoon. The lab is delighted. The electric company sees no reduction at the meter. **The better prospect for a satellite operator is the three-week job.** With a day’s notice it can be ready when the customer is.

[Anthropic’s prospectus, pp. 143–144 and 166–168](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm), identifies a buyer with a substantial appetite for temporary capacity. In the September 2026 quarter it recorded an expense of \$5 billion on short-term computing, which it said cost considerably more than comparable long-term supply. The company intends to replace some of those purchases as its dedicated infrastructure comes online. A provider of temporary computing has to find the next customer just as the first one gets comfortable.

That \$5 billion includes the work itself. The filing supplies neither the premium paid for speed nor a count of rentals starting the next morning. To put a scale on one order, suppose the lab wants 64 NVIDIA B200 GPUs for 21 days. Each does 504 hours. The bill is for **32,256 GPU-hours**. If the laboratory goes home for the weekend it still owes the rent on the reservation.

Two things are easily confused in a price list. The lab needs the machines at the same time. It might also need them to talk to one another.

| Offer on December 26, 2026 | Per GPU-hour | 21 days at that rate |
| --- | ---: | ---: |
| [Lambda](https://lambda.com/pricing), first come | \$7.69 | \$248,049 |
| [Nebius](https://nebius.com/prices), on demand | \$8.50 | \$274,176 |
| Lambda, 64-GPU cluster, two-week minimum | \$9.36 | \$301,916 |
| Nebius, interruptible, starting price | \$0.99 | \$31,933 |

The first two rows assume the work fits on eight separate eight-GPU machines. The third buys a connected cluster. The last assumes the lowest price lasts and interruptions waste no work. None proves that all 64 are available tomorrow.

[Amazon’s EC2 Capacity Blocks](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-blocks-how.html) let a customer specify the earliest start and latest finish. Even a 21-day booking has a wrinkle. Ordinary instances begin shutting down half an hour before the end for cleaning up between tenants. For a 64-GPU job that is 32 GPU-hours the lab cannot use. If the last step needs them all working together, a small loss of time can spoil the run.

<a id="who-might-sell-the-service"></a>

<details>
<summary>Can a customer buy priority on a model already in service?</summary>

A customer willing to use a model the provider already hosts can buy a faster response instead. [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/service-tiers-inference.html) sells priority requests and separately offers reserved throughput. [SpaceX’s September quarterly filing](https://www.sec.gov/Archives/edgar/data/1181412/000162828026066880/spcx-20260930.htm) describes customers paying a fixed monthly fee for continuous access to reserved computing. Its [June prospectus, PDF p. 98](https://content.spacex.com/cms-assets/FINAL_Documents%20and%20Updates/SpaceX%20-%20EU%20Prospectus%20%28Approved%20by%20Bafin%29%20-%20June%205%2C%202026.pdf#page=98), discusses terrestrial sales and orbital plans separately. I found no matching offer for three weeks of orbital B200-equivalent work.

</details>

---

## Which jobs could run nearly as fast?

Could each of the lab’s 64 processors work its way through a separate pile of tests? Suppose the connection adds about 41 milliseconds per round trip, including the time to send a short question and answer. On a ten-second test the extra trip will seldom matter. If the program on the ground wants to inspect the work a hundred times along the way, the same journey now adds four seconds.

[Google got a haiku back from a computer in orbit](https://blog.google/innovation-and-ai/models-and-research/google-research/project-suncatcher-satellite-response/) during a ground-station pass. For a paying customer the interesting part might be the second prompt. Can the machine continue the conversation as it moves out of range? What if each answer tells another program what to do next?

For the three-week job I’ll give orbit the benefit of independent tests and a continuous connection. The lab can keep a list of questions waiting on the satellite and take delivery of the answers as they come in.

<details>
<summary>How many trips can the program afford, in low orbit or at the Moon?</summary>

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

</details>

---

<a id="would-reinforcement-learning-be-the-best-job"></a>

## Which jobs could fill the ordinary hours?

After that three-week order the owner has forty-nine weeks left to fill. The nicest arrangement would be to keep doing the same thing, for other labs at a lower price, and interrupt it whenever somebody was in a hurry.

I initially favored release testing. A laboratory could send a proposed model to hundreds of machines and divide a million tests among them. Every result would still refer to the version under review when it came back.

Then I read [Hu, Sun and Zhang](https://www.usenix.org/publications/loginonline/understanding-workload-characteristics-large-language-model-development). Evaluation jobs waited longest on two clusters at Shanghai AI Laboratory. On one of them, Kalos, they accounted for **92.9% of jobs and just 0.8% of GPU time**. The [research team’s figures 4 and 6](https://www.usenix.org/system/files/nsdi24-hu.pdf) help explain the queue. Small evaluation jobs came in batches at low priority. Most resources were reserved for pretraining, which took 94% of GPU time. The long wait partly reflected a choice about who went first.

Evaluation includes checks during training as well as release work. The queue was real. It could have supplied valuable rush orders while leaving most of a fleet empty.

### The case for practice answers

Give the same machines thousands of mathematics problems. They generate candidate solutions, the lab scores them and the trainer changes the model to encourage better answers. This is reinforcement learning. A practice answer generated at noon might be too old for the trainer at 12:02.

At eight gigabits a second, a satellite that stops to load a 140-gigabyte model every ten minutes will spend more than two of them doing nothing else. And the laboratory might reject some of the answers as too old. The trainer has a say in how far behind a worker can get.

<details>
<summary>How a trainer can use answers from an older model</summary>

There is some surprisingly good news for a distant worker. In [AReaL, table 2](https://arxiv.org/abs/2505.24298), researchers let the data lag by up to four training steps in a test with a 1.5-billion-parameter model. On one math benchmark, AIME 2024, the score was 23.3 with the ordinary update rule and 42.2 with a rule designed for older answers. Synchronous training scored 42.0. The interesting result is how much the choice of learning rule mattered. Four steps can last very different amounts of time in different labs.

<a id="the-cost-of-keeping-up"></a>

Now try a larger, hypothetical model with 70 billion parameters, the numbers that specify its behavior. At two bytes each a new copy is 140 GB. Loading it at a sustained 100 Gb/s takes 11.2 seconds. At 8 Gb/s it takes 140 seconds. If the receiver stops to load each copy, how much time remains to generate answers?

| Time between copies | 100 Gb/s | 8 Gb/s |
| --- | ---: | ---: |
| One day | 99.99% | 99.84% |
| Ten minutes | 98.13% | 76.67% |
| One minute | 81.33% | 0% |

At 8 Gb/s and ten-minute updates, discard one answer in five as too old and about **61%** of nominal output remains useful. Smaller updates or overlapping transfers with computation would help. The decisive test is time to the same model quality. Faster generation buys little if the lab is waiting for its scoring program.

</details>

I would try to fill the ordinary hours with document batches and synthetic training examples made with a stable model. Reinforcement learning could win if generation dominates the schedule and the trainer can use older work. [Synchronized training](https://rharriszzz.github.io/ai-economics/orbit/workloads.html) has the additional problem of machines repeatedly waiting for one another.

---

## What would the owner have to charge?

For the moment I am going to put away the price list. Suppose two proprietors are deciding whether to buy a computer with 72 graphics processors. One can put it in a building on Earth. The other wants to send it into orbit. Give them the same boxes of documents to sort and count only work the customer will accept. An hour’s sorting by one ground processor buys us a unit of output we can call a *useful GPU-hour*. If the other machine has to spend two hours producing that much, it gets paid for one. I have no benchmark equating this unit to a B200-hour.

Both would pay \$4.375 million for the computer, use it for five years and require a 10% real return. The ground operator shares the building with others, paying for capacity in proportion to a 175 kW average load and buying electricity at seven cents a kilowatt-hour. A room wired exclusively for the machine’s 250 kW peak would be dearer. The orbital operator pays \$1.084 million for a spacecraft and \$665,000 to launch it. I’ve given the factory the benefit of a production run of a million vehicles.

Spread the purchase and the required return over the five years, add the running expenses and divide by 72. Each processor has to earn \$21,840 a year on Earth or \$22,923 in orbit. I’m keeping those bills fixed even when the calendar has holes in it. Sell four hours out of five, delivering a full hour’s work each time, and each has 7,008 hours to pay its way. The prices come to **\$3.12 on Earth and \$3.27 in orbit** per useful hour.

A difference of fifteen cents sounds like a small premium to ask of somebody in a hurry. How many hours can we count on selling to customers in that much of a hurry?

<a id="where-did-the-559-come-from"></a>

### How fifteen cents grows into two dollars and change

Suppose ordinary work fills 75% of the year at the ground rate. Using the unrounded ground rate, about \$3.1165, those 6,570 hours bring in \$20,475 for each orbital processor. There’s about **\$2,447** left to earn.

Two things have happened. For 438 hours of the 7,008 we counted on, we haven’t got a customer at all. That accounts for \$1,365. And even if we find one at the ground rate, we’ll still be \$1,082 short. The people in a hurry must buy the unsold hours *and* make up the difference on a whole year’s business.

Let them ask for precisely those 438 hours, in convenient gaps between regular jobs. With no warning, the first fifteen minutes of every call go on setup. If they will pay only for the work we finish inside their window, how much must we charge? For comparison, give the ground operator exactly the same calls and setup time.

| Calls in a year | Paid hours per GPU | Orbit | Earth |
| --- | ---: | ---: | ---: |
| One 438-hour booking | 437.75 | \$5.59 | \$3.12 |
| 146 three-hour calls | 401.50 | \$6.10 | \$3.40 |
| 438 one-hour calls | 328.50 | \$7.45 | \$4.16 |
| 1,752 quarter-hour calls | 0 | No sale | No sale |

One customer booking the whole stretch leaves us 437.75 hours to earn the \$2,447. That takes **\$5.59 per useful hour**. Divide the very same demand into calls lasting a quarter of an hour and the customers have all gone home by the time we’re ready. Keeping a popular model loaded could change the last row completely.

Suppose the owner gets an offer of \$4 an hour for the long booking. That would bring in \$1,751. If the machines are already up there, the time is empty and serving the customer costs nothing extra, I’d be delighted to take it. If that’s the best booking I can count on every year, I’d be \$696 short each year. I’d be very sorry to have ordered the machine.

The greatest risk is the price of ordinary work. At \$2 an hour, the long booking needs **\$22.35** an hour. With no ordinary sales it needs **\$52.36**. The jobs that are easiest to interrupt may also pay the least.

<details>
<summary>What goes into the two annual bills?</summary>

In the [production scenario](https://rharriszzz.github.io/ai-economics/orbit/scale.html), power and cooling get 10% cheaper each time production doubles after the first 13,888 spacecraft. A million vehicles then cost an average of **\$1,083,788** each to build, before the computer and launch. That is \$33,788 more than the allowance in the [first cost comparison](https://rharriszzz.github.io/ai-economics/orbit/cost.html). Each satellite carries 72 GPUs, lasts five years and loses none permanently. Launch costs \$200/kg. The [100 MW campus](https://rharriszzz.github.io/ai-economics/#campus) and the fleet both have to earn a 10% real return.

The ground installation serves 175 kW of computers. Its share of a building at \$11.3 million per MW lasts fifteen years. Allow 15% extra electricity for cooling and other loads. In orbit the launch mass is 3,325 kg. Budget \$35,000 a year for operations in either place. Each processor has 7,008 paid hours at 80% utilization. The extra \$33,788 for the spacecraft adds just under two cents to the original orbital estimate of \$3.253 per hour.

</details>

---

## What if everybody on Earth is booked?

The lab need only exhaust the suppliers that can run **this job by tomorrow**. An idle chip in a region the customer cannot use is no help. Neither are 64 scattered GPUs if the job needs one fast network. [Microsoft told investors in October](https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1) that Azure demand exceeded available supply. That tells us about one supplier. I have no count of days a buyer struck out everywhere.

### How much is tomorrow worth?

Return to the lab that wants 64 B200s for three weeks. The purchasing agent has a firm offer in my example. The machines can start a day late at \$7.69 per hour. The bill will be \$248,049. If the delay costs the lab \$50,000, it could spend as much as \$298,049 for an immediate start and come out even. Divide by the 32,256 hours’ worth of tests it needs and the **buyer’s ceiling is \$9.24** an hour. Only \$1.55 of that buys the day.

The lab need never tell a supplier either figure. If another supplier could do the same work starting tomorrow, a firm quote of \$6 would do wonders for the purchasing agent’s opinion of what was reasonable.

### Tuesday is taken

Now I’m the orbital supplier and the agent is offering **\$5**. For this experiment grant my processor the speed of a B200 on these tests. I get a day’s notice. I can find a spare quarter of an hour for setup tonight and earn \$5 for each of 504 hours starting tomorrow. This replaces all the other rush orders in my example. For the moment follow just one processor.

First open the calendar with 75% already sold. My ordinary customers will accept their sorted documents next month. I can fit everybody in, and the lab pays any expense peculiar to its job. Declining would leave me \$2,447 short for the year. Accepting adds the whole \$2,520 and puts me **\$73 ahead**. A recurring order like that would have to pay \$2,447 divided by 504, or **\$4.86** an hour, to cover this processor’s annual bill.

For a ground operator with the same calendar the missing \$1,365 would be enough. Spread it over the three weeks and the answer is **\$2.71**, less than the ordinary price. A tenant already committed to a lease might take less still. [SF Compute](https://sfcompute.com/news/realized-discount) operates a market in which renters can resell time they have bought.

Here’s another calendar, already 80% sold. The regular customer needs these very three weeks and will go elsewhere if I give them to the lab. Assume I’m free to let the work go. The \$2,520 check now costs me **\$1,571 in lost sales**. I’m better off accepting by \$949. That’s a useful sum, but I was \$1,082 short to begin with. I end the year **\$133 short**.

At what price would I turn the lab down? Below about \$3.12 I’d keep Tuesday for the regular customer. That is the *opportunity cost* of supplying the lab for an hour, even if switching customers costs me nothing at all. To earn my original return I’d need the \$3.12 **plus** enough to collect \$1,082 in 504 hours, or **\$5.26** in all.

Now let me move the regular customer to next month again. I’m still 80% booked before the phone rings. I still need \$1,082. This time the lab need pay only \$2.15 an hour to supply it. A year with 1,752 empty hours can be short of a Tuesday.

| Ordinary business without the order | Sales lost by taking it | Change at \$5 | Year against target |
| --- | ---: | ---: | ---: |
| 75%, work can move | \$0 | +\$2,520 | +\$73 |
| 80%, same dates | \$1,571 | +\$949 | −\$133 |
| 80%, work can move | \$0 | +\$2,520 | +\$1,438 |

Each row is one processor for one year. An extra expense, say a special link costing \$1,000 for the order per participating processor, would come straight out of the last two columns. It would make me decline the second offer and take the other two.

### What did the buyer get?

We’ve quietly given the two machines equal speed. Suppose instead my processor finishes half as many accepted tests per hour as a B200. The lab needs 128 to finish on time. Even if I can find them and quote the first calendar’s minimum of \$4.86 apiece, the cost per B200-hour’s work, using unrounded prices, is **\$9.71**. Waiting a day wins. Waiting two days at the same daily loss raises the ceiling to \$10.79. Now orbit could win.

That calculation gives the lab perfect freedom to split the tests and assumes the supplier has already qualified the software. Two days spent qualifying a new provider would consume the entire head start. A lab able to ship with fewer tests has another choice again.

---

<a id="who-would-keep-a-satellite-free"></a>

## What happens when the second satellite arrives?

I’ve been rather generous to the person selling time on the first one. The laboratory wants 64 processors. The manufacturer supplies them in lots of 72.

Take the most encouraging feature of that first calendar. The \$5 order in spare hours more than pays the way of each processor on it, counting its ordinary sales. But the other eight still have to earn their \$2,447 apiece. Give all 72 the same 75% ordinary business. There is \$176,212 left to earn on the satellite and the lab pays \$161,280. To carry all eight passengers on this one order I’d have to ask **\$5.46** per hour.

Now use the calendar with 80% ordinary business and a customer for those very dates. We can keep all 72 busy for 7,008 hours and still need **\$1,082 extra per processor**. What would a sole supplier have to hope for?

<details>
<summary>What the urgent customer pays when somebody else has to wait</summary>

| Hours of premium sales per GPU each year | Required total price per premium hour |
| --- | ---: |
| One day, 24 hours | \$48.21 |
| One week, 168 hours | \$9.56 |
| Three weeks, 504 hours | \$5.26 |

The price is the ordinary \$3.12 plus the gap spread over those hours, before rounding. The earlier \$4.86 used slack after 75% ordinary sales. At a hypothetical \$7.69 for equivalent work, the new case needs **237 premium hours per GPU per year**, rounded up.

</details>

### One order, two bidders

Suppose there is just one suitable rush order in this market each year, for 64 GPUs for 504 hours. Give the two kinds of machine equal performance again. This time suppose the buyer will pay \$7.69, an invented orbital bid at the price we saw on the terrestrial list. The difference between \$7.69 and the ordinary rate of about \$3.12, or \$4.57, is the part that helps pay for being in orbit. Across all 32,256 hours the most it adds is **\$147,523**.

A single 72-GPU satellite needs **\$77,930** extra a year at the unrounded rates. It could fill the order and have \$69,593 to spare above its required return. Eight GPUs would continue with ordinary work. Put a second identical satellite into that market. The fleet now needs **\$155,860**. Even if the customer pays the full \$7.69 and the suppliers share every dollar, they fall **\$8,337 short** between them. To keep both in business on that one order the customer would have to pay at least **\$7.95** an hour.

That is before any bidding. At \$7.69 the loser of the auction can offer \$7.68. What a bargain for the loser. It can give up \$3.12 worth of work to get an hour at \$7.68. The new loser sees virtually the same bargain at \$7.67. Neither needs to reason badly for the customer to walk off with much of the value of getting started tomorrow. A provider can make money taking that particular order and still regret launching the satellite.

<a id="a-better-way-to-sell-insurance"></a>

There is one respect in which a satellite supplier might usefully imitate the electricity business. The [regional grid operator PJM](https://learn.pjm.com/three-priorities/buying-and-selling-energy/capacity-markets.aspx) buys commitments to deliver when needed. A supplier can owe a substantial penalty for failing to perform in an emergency. The ability to call on the plant has a price of its own.

Suppose the operator can still keep all 72 processors earning the ordinary rate for 80% of the year, with first call on those hours going to one lab. The lab could pay the ordinary ground rate for work and **\$78,000 a year per satellite** for first call. That would cover the modeled gap once. The lab would owe the fee even in a year when it never called. A credible guarantee might take a second satellite, extra links and a way to compensate the people who get bumped. Two customers calling at once would discover what their agreements were worth.

I would try local scheduling first for grid relief. For an unexpected rush I would want the model already aboard. For an outside buyer I would bet on days or weeks of independent work. A log of real orders with competing bids, earliest start times and the last accepted answer would tell us what the Azure trace cannot. **How often would the satellite actually finish first, and what was that time worth?**

*Independent analysis by Richard Harris, prepared with AI assistance.*

<!-- calculator -->

<!-- repository -->

[Booking calculator](https://rharriszzz.github.io/ai-economics/capacity/#calculate) · [Sources and downloads](https://rharriszzz.github.io/ai-economics/capacity/#sources) · [Minute counts](minutes.csv)
