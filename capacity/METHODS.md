# How to reproduce the capacity study

[Article](README.md) · [Calculator](https://rharriszzz.github.io/ai-economics/capacity/#calculate) · [Sources with page and figure notes](references.bib)

Run the following from the repository root with Python 3.11 or later. The
three numerical scripts use only the standard library.

```sh
python3 capacity/market.py
python3 capacity/arrivals.py
python3 orbit/latency.py
```

## A week of arrivals

The [Microsoft Azure Public Dataset](https://github.com/Azure/AzurePublicDataset/blob/master/AzureLLMInferenceDataset2024.md)
is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Please cite Stojkovic, Zhang, Goiri, Torrellas and Choukse,
[DynamoLLM](https://doi.org/10.1109/HPCA61900.2025.00102), HPCA 2025.
Richard Harris aggregated the conversation release by UTC minute and derived
the chart and run statistics. The derived [minute counts](minutes.csv) and
[chart](rush.svg) are shared under the same license. Each row counts requests
and sums their input and generated tokens. The times in this file span
May 12–18, within the longer collection period described by the provider.

To reproduce from scratch, download the
[one-week conversation CSV](https://github.com/Azure/AzurePublicDataset/releases/download/dataset-llm-2024/AzureLLMInferenceTrace_conv_1week.csv)
(about 1.1 GB) outside the repository and run the command below, substituting
the local path. The script verifies the source checksum before rewriting
`capacity/minutes.csv`.

```sh
python3 capacity/arrivals.py --aggregate /path/to/AzureLLMInferenceTrace_conv_1week.csv
git diff --exit-code -- capacity/minutes.csv
```

[The script](arrivals.py) takes the nearest-rank percentile across all
10,080 minutes, separately for each column. Subtract the threshold and keep
only positive differences. Restart the clock after any minute at or below
the line. For a delay of D whole minutes, divide the excess remaining after
omitting the first D minutes of each run by all the excess for that column.

| Arrival measure | Percentile | Threshold/min | Runs | Longer than 15 min | Excess | After 15 min |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Requests | 90 | 3,743 | 244 | 13 | 353,724 | 153,708 |
| Requests | 95 | 4,024 | 133 | 5 | 152,726 | 32,540 |
| Generated tokens | 90 | 386,013 | 301 | 11 | 31,172,082 | 7,114,860 |
| Generated tokens | 95 | 413,505 | 191 | 2 | 10,733,082 | 136,654 |

A tall spike can count more than several small ones. This calculation assumes
an immediate trigger, ignores carryover and assigns all generation to the
arrival minute. Output tokens alone omit context processing, batching and
cache state. These thresholds are experiments. The data supply no GPU
availability, power, prices, rejected orders or geographic matches to grid
events. No annual premium hours were inferred from this week.

The duration table in the article uses `duration_groups`. A run of 15
minutes contributes all its excess to the denominator and nothing to the
numerator. A run of 16 contributes the excess in minute 16 to the numerator.
The two runs over an hour supply 79,548 of the 153,708 late arrivals.

In `dispatch`, setup starts at the beginning of a busy minute, granting
the dispatcher knowledge of that minute’s total. An active dispatch
continues through at most `grace` consecutive minutes at or below the
line, whether setting up or ready. The next quiet minute releases it.
Each ready minute counts once, even if quiet. This first comparison has
no queue, price for setup or upper limit on help. The May 13 dip at 15:10 UTC
separates spells of 72 and 45 minutes in the first row.

| Quiet minutes tolerated | Starts | Ready minutes | Of which quiet | Excess while ready |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 244 | 258 | 0 | 153,708 |
| 1 | 142 | 533 | 44 | 248,133 |

Rerun each rule with `delay=0` to count all minutes away from ordinary
work. The signal and release rules are independent of setup. The totals
are 1,006 and 1,250 minutes. Subtract ready time to get 748 and 717
minutes spent setting up, including starts abandoned before completion.
The new rule adds 244 minutes away from ordinary work and saves 31
minutes of setup, making 275 extra ready minutes. It assumes an instant
return to ordinary work when the dispatcher releases the machines.

With `completed_only=True`, the decision at the start of each minute uses
the *previous* minute’s count for both starting and standing down. Treat
the minute before the sample as quiet. Excess always belongs to the
current minute. Starts and total ready minutes are unchanged in this week,
but the two policies now spend 13 and 55 ready minutes, respectively,
without excess. The counts while ready fall to 147,936 and 244,421.
The threshold in both tests still uses the entire sample. It is a fixed
capacity for this replay, not an estimate made live.

For May 13, use the 118 minutes from 13:58 through 15:55 UTC. Releasing
the spare machines at the dip misses the 5,854 excess starts from 15:11
through 15:25. With only completed counts available, restarting takes
through 15:26 inclusive and misses 6,367. Keeping the machines through
one quiet minute avoids that restart in both replays.

For a finite pool, `limit=100` caps extra starts per ready minute. Keep
the full week's 353,724 excess requests in the denominator and use the
unmodified count as the signal. With completed counts and no grace the
pool can take 24,165. With one quiet minute of grace it can take 46,027
(13.0%). Unserved work expires each minute. This test specifies neither
the size of a request nor the number of GPUs needed to handle it.

To price the change in policy, keep the completed-minute signal and
compare the extra 21,862 starts with the 244 extra minutes diverted
(including setup). At a hypothetical cent net per start, waiting earns
$218.62 before charging for work given up. The implied $0.896 per minute
is for the whole pool. The replay assumes each extra start can be served,
the same value per request, and no extra charge to change jobs.

## A buyer with a deadline

The four quotes are list-price scenarios recorded on December 26, 2026.
See [Lambda](https://lambda.com/pricing) under 8x instances and 64-GPU
1-Click Clusters, and [Nebius](https://nebius.com/prices) under HGX B200.
The spot floor can change immediately. Multiply each posted rate by
64 × 21 × 24. Exclude taxes, storage, failed runs and network charges.
There was no attempt to place an order. Compare the workload on actual
machines before treating any two hours as equivalent.

Divide the orbital rate by the ratio of orbital to ground accepted answers
per hour at the same quality. Ensure enough parallel workers are available
to meet the end date. For the delay example assume independent tests,
linear scaling, a fixed quantity of work and a hypothetical $50,000 per
day release penalty. Compare the whole bill with the least expensive of
waiting, reallocating existing capacity, reducing scope or buying elsewhere.
The delay penalty only applies to the options that incur it.

## The seller's annual accounts

[market.py](market.py) imports [Campus](../analysis.py) and
[Run](../orbit/manufacturing.py). The common baseline charges for a 175 kW
computer, 72 GPU equivalents, five years and 10% real cost of capital. The
ground facility shares peak capacity. The orbital case uses the mean of
one million units, 10% cheaper power and cooling per doubling after 13,888,
$300,000 for other systems, 3,325 kg at $200/kg, no permanent losses and
$35,000 per year in orbital operations. These are scenarios. See
[manufacturing](../orbit/SCALE.md) and [methods](../orbit/METHODS.md).

For each GPU and year let C be the annual cost, H the hours ordinary
customers would buy, R their net rate and B the scheduled hours including
advance setup. Rush bookings never overlap one another. Of the H ordinary
hours, D are tied to those dates and lost (`displaced`). The rest can
move. Ordinary sales are S = min(H − D, 8760 − B). Using the minimum
keeps us from deducting a lost sale twice when the year also runs out
of hours. D cannot exceed either H or B.

* Annual cost C equals the unrounded baseline hourly cost times 7,008.
* Let L be the lesser of setup time and notice. Add L to each occupied
  window. Setup after the requested start consumes part of that window.
* If the remaining delay exceeds the start tolerance, the order fails.
  Otherwise multiply the remaining window by the accepted fraction and
  number of calls. Convert minutes to hours to get A.
* Relative to declining, the job must earn `(H − S) × R + extra`.
  To reach the annual target it must earn `C − S × R + extra`.
  Divide the larger amount by A for the price that meets both tests.
  There is no sale when A is zero. Extra costs are incurred by taking
  the job and apply only to the orbital seller in the browser.
* The calculator and tables use the same unrounded ordinary price.
  Leave the price blank for the model rate (about $3.1165 per hour).
  All schedules repeat each year. The model
  ignores price changes and the timing of payments within a year.

For the three-week offer use one call, 30,240 minutes, 1,440 minutes'
notice and a 15-minute setup in a slack period. B = 504.25, A = 504.
Try (H, D) of (6,570, 0), (7,008, 504) and (7,008, 0). At $5, the gain
relative to declining is $2,520 less D × R. Add it to H × R − C for the
year. To use `Booking.offer` for the satellite, multiply the gain by 64
and the original balance by 72. This allows eight GPUs to have ordinary
work but no premium sales. The tests value a repeated annual pattern,
with no additional orders after taking or turning down this one.

For the final table, keep 7,008 paid hours and substitute premium work
for ordinary work one hour at a time. The difference in annual cost,
$1,082.36 per GPU, divided by premium hours gives the required **additional**
price. The same gap times 72 gives a flat reservation fee if every usage
hour earns the ground rate. These are different ways to collect one amount.

A guarantee also needs a calendar of claims. Two 72-GPU calls lasting
three hours each sell 432 GPU-hours if staggered. If simultaneous on one
satellite, only 216 GPU-hours can be supplied on time. Reserve another
machine or agree on which call may be refused. The calculator assumes
nonoverlapping bookings and estimates no probability of a collision.

In the final comparison, `single_order` holds paid hours at 80% and
assumes immediate switching. The annual shortfall for N satellites is
N × 72 × 7,008 × (orbital cost − ground rate). The one order contributes
64 × 504 × (premium price − ground rate) once across the whole fleet.
Divide the fleet shortfall by 32,256 and add the ground rate to find the
required premium price. At N = 2 this is about \$7.95. The exercise values
a fixed quantity of demand. It does not predict an auction clearing price.

## When the network is a small part of the job

The extra fractional elapsed time in the article is the number of serial
round trips times (additional latency plus payload transmission time)
divided by compute seconds. Use decimal units. At 100 Mb/s, 12 kB takes
0.00096 seconds. With an extra 0.040 seconds per exchange, the 5% boundary
is 0.04096 / 0.05 = 0.8192 seconds of computation per exchange. For a
flight computer with speed ratio r relative to the ground machine, add
`1/r − 1` to the fractional delay. Count the initial request and final
return as one exchange. Both ends have the same compute and external
tool times in the table. Bandwidth is dedicated, with no processing
overlap. These scenario times are separate from booking setup and
annual utilization. Bulk processing can overlap jobs but must still fit
the aggregate bandwidth and meet first-response deadlines.

**December 31 revision.** For the lunar column, the [shared timing model](../orbit/latency.py)
substitutes twice [384,400 km](https://science.nasa.gov/moon/facts/) divided
by [299,792.458 km/s](https://physics.nist.gov/cuu/Constants/Value/c.html)
for the 0.040 seconds. The 12 kB transfer still takes 0.00096 seconds.
The 5% boundary is 51.308 seconds per exchange. Use the unrounded delay
to reproduce all percentages. A 641.35% increase takes a ten-second job
to 74.14 seconds total. We assume mean center-to-center distance, no
additional routing delay at lunar distance and no change to the computer.
Actual endpoints, paths and distance vary. No lunar hardware or customer
revenue enters the annual price model.

## Training and evaluation

The [transfer calculation](../orbit/WORKLOADS.md) uses decimal gigabytes
and sustained payload Gb/s to one receiver. Subtract transfer seconds
from the interval, floor the result at zero and multiply the remaining
fraction by the share of accepted rollouts. This serial model assumes no
overlap, no compression, identical generation speed and a complete update.
Discarding 20% is a stress test. A stale answer can still teach the model.
The experiment to run on real hardware is time to a fixed quality target
with the same prompts, scorer, training budget and update rule.

## Review record

This is the author's own check with AI assistance. The first draft made
evaluation look especially promising. The low share of GPU time reported
in the Kalos cluster motivates treating it as a possible deadline purchase
and looking elsewhere for much of the ordinary work. A second check gave
the same setup and ordinary sales to a competing terrestrial operator.
The article now distinguishes adding orders in spare hours from displacing
paid work. Actual simultaneous shortages, accepted throughput in flight
and buyers' penalties for delays remain unmeasured.
