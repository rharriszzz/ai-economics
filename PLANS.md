# Who would rent an AI satellite, and for how long?

Research questions · 26 December 2026, revised 31 December 2026

The [first study](capacity/README.md) includes a price comparison, an Azure traffic sample and [reproducible calculations](capacity/METHODS.md). The tests below extend that work. For spacecraft engineering see the [orbital research plan](orbit/PLANS.md).

Imagine an AI lab that needs more computers by tomorrow morning for the next
three weeks. A utility in the same city needs its biggest customers to cut
power this afternoon for three hours. Could one fleet in orbit make money
serving either need? Would the two customers ever call at the same time?

**Start with outside customers.** Test whether an operator could sell a
dependable start time and a promised amount of work by a deadline. Compare
that with using the fleet internally and with selling whatever capacity is
left over. We still need matched offers for the same workload and date.

The next measurement is a comparison of three orders for the same amount
of computing. One customer wants it immediately, a second can give a day's
notice and a third will accept interruptions. For each, find the cheapest
terrestrial offer that meets the terms. Then ask what extra cost the orbital
operator incurs to serve that order and whether the customer would pay it.

## 1. Find out what buyers actually purchase

Build a dated table of offers, signed contracts and observed use. Keep those
three kinds of evidence separate. Record who buys, what they can run, minimum
order, notice, duration, price unit, interruption rights, remedies for missed
delivery and the next best alternative. Leave undisclosed terms blank.

| Starting evidence | Question to investigate |
| --- | --- |
| [SpaceX September 2026 10-Q, p. 11, Cloud Services Arrangements](https://www.sec.gov/Archives/edgar/data/1181412/000162828026066880/spcx-20260930.htm) describes continuous reserved compute for a fixed monthly fee. Its [June prospectus, PDF p. 98](https://content.spacex.com/cms-assets/FINAL_Documents%20and%20Updates/SpaceX%20-%20EU%20Prospectus%20%28Approved%20by%20Bafin%29%20-%20June%205%2C%202026.pdf#page=98) discusses terrestrial sales and orbital plans separately. | Is there an actual orbital buyer, and what service did they agree to buy? |
| [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/service-tiers-inference.html) offers both reserved throughput and priority requests. [EC2 Capacity Blocks](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-blocks-how.html) sell scheduled time on machines. | Would the buyer accept a hosted model, or need to load private weights, data and software? |
| [SF Compute](https://sfcompute.com/news/realized-discount) describes customers reselling unused capacity. | Could an existing terrestrial renter undersell the orbital operator on the same deadline? |
| [Lunarlink’s filing](orbit/LUNARLINK.md) describes connectivity. [Firefly’s agreement with Starcloud](https://fireflyspace.com/news/firefly-aerospace-signs-starcloud-as-commercial-customer-demonstrating-data-center-capabilities-around-the-moon/) describes flying a processor. | Who pays to use the processor in flight, for which result and on what terms? Record launch, relay and processing revenue separately. |

Look first for a cloud provider with many customers, an AI lab racing a
release date and a business with a recurring processing deadline. Compare a
large advance booking, a monthly fee for the right to call, and a premium
paid only when spare capacity is available. A buyer promised immediate access
needs evidence that the operator can honor simultaneous calls.

## 2. Measure how long the shortage and the job each last

Record four times for each event. When did the customer know? When must work
start? How long must capacity last? When does the result lose its value?
Compare those with time to obtain a link, load a model, switch customers,
finish useful work and return the result.

| Event | Evidence and comparison |
| --- | --- |
| Local electrical peak | Start with the [Phoenix field trial](https://arxiv.org/abs/2507.00909) that cut a 256-GPU cluster's power by 25% for three hours. Compare pausing jobs locally, moving them to another region and moving them to orbit. Only a fall in metered demand helps the grid. |
| Inference rush | Replay arrivals from [Azure's public inference traces](https://github.com/Azure/AzurePublicDataset#azure-llmlmm-inference-traces). Compare sending urgent work directly with moving a flexible queue to free local GPUs. A busy queue alone says nothing about the price a buyer paid. |
| Training or release deadline | Start with [Microsoft's study of training queues](https://www.microsoft.com/en-us/research/wp-content/uploads/2018/05/gpu_sched_tr.pdf) for the effect of needing many GPUs together. Seek recent job logs for actual wait and run times. Test whether extra workers shorten the critical part of a run. |
| Delayed campus opening | Estimate the months between the promised and actual connection dates. Compare a temporary lease elsewhere, local generation with installed servers and a block of orbital service. |

Measure overlap only for records with comparable dates and locations. Where
the data are missing, simulate staggered and simultaneous calls explicitly.
Report how much capacity must be held back to meet a delivery promise.

## 3. Give reinforcement learning a fair test

My first comparison would be **running a fixed model through a large set of
tests before release** versus **generating practice answers during training**.
Both split into independent jobs. A test can remain useful for the entire
life of that version. A practice answer can become obsolete while the lab
updates the model on Earth.

Use [AReaL](https://arxiv.org/abs/2505.24298) to examine how asynchronous
reinforcement learning (RL) handles older answers. Vary the time between
updates, bytes transferred per update, link interruptions, allowable model
lag and time spent waiting for the slowest answer. Count accepted answers
and time to reach the same quality target. Check whether generation,
verification or updating the model actually limits progress.

Include fixed-model document processing, synthetic data generation, live
inference and tightly synchronized training. Use [onboard image analysis](orbit/MISSIONS.md)
as a case where the inputs already start in orbit. Rank work by value delivered
on time. Identify separately what earns a premium and what can be interrupted
without much loss.

## 4. Price the promise

Reconcile the [campus model](analysis.py) with the [orbital production model](orbit/SCALE.md).
Reproduce the earlier 438-hour example, then vary the shape of demand.

**First check.** Hold annual premium demand at 438 hours per GPU. Assume 15
minutes of unpaid setup inside every call, no advance loading and payment
only for usable time. The delay is illustrative. Measure it on a flight
before promising a start time.

| Calls in a year | Billable premium hours | Required price per useful GPU-hour |
| --- | ---: | ---: |
| One 438-hour booking | 437.75 | $5.59 |
| 146 three-hour calls | 401.50 | $6.10 |
| 438 one-hour calls | 328.50 | $7.45 |
| 1,752 fifteen-minute calls | 0 | No service delivered |

Use the million-unit case with 10% savings per doubling on the parts subject to learning,
$200/kg launch, five years and no permanent loss. At 80% sold, the two
models give $3.27094 in orbit and $3.11650 on Earth per useful GPU-hour.
Assume ordinary sales fill 75% of the year at the ground rate. Divide
`8,760 × (0.80 × 3.27094 − 0.75 × 3.11650)` by the hours in the middle
column. A missed start deadline could disqualify an entire call.

Next, price the alternative of keeping popular models ready. Charge for
displaced sales, idle reserves, links, retries, failed hardware and late
delivery. Count deferred work once if it later finishes. Repeat with $2
ordinary sales, several competing customers and a fleet already busy with
the owner's jobs. Test who would pay for a reservation and how often the
operator could sell it safely.

For each case compare the operator's minimum price with the buyer's cheapest
way to meet the same deadline, including the cost of waiting. If the two
prices never overlap, say so. Publish the thresholds when transaction prices
are unknown.

## 5. Find out when every suitable ground supplier is booked

For each inquiry preserve the submitted job size, network topology, acceptable
regions, privacy constraints, price, lead time and proposed finish time.
Record refusals as well as successful rentals. A busy region and a buyer who
has exhausted all alternatives are different observations.

Repeat the exercise with enough competing satellites to see whether filling
the first orders removes the price premium. Separate years of grid delay
from a few hours of shortage. Compare those results with the [illustrative
thresholds](https://rharriszzz.github.io/ai-economics/capacity/#decision).

For each candidate workload publish a timing breakdown on identical hardware.
Count bytes, serial exchanges, loading time, local verification, the first and
last answer, restarts and the portion of useful work completed by the deadline.
Revisit the conclusion if a real order clears at a different price or if
generation for reinforcement learning tolerates more delay than expected.
