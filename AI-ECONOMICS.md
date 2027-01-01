# Who pays for the next AI data center?

*The economics of artificial intelligence · Revised 31 December 2026*

[Interactive edition](https://rharriszzz.github.io/ai-economics/) · [Print edition](ai-economics.pdf) · [References for citation managers](references.bib) · [Reproduce the calculations](analysis.py)

In December, Oracle announced it had finished a gigawatt-scale AI campus in Abilene, Texas, ahead of schedule. Customers got their computers sooner. Cloud sales rose. The same quarter produced **\$7.4 billion in operating income and \$24.4 billion in negative free cash flow**. Opening early brought some construction payments forward. [Oracle’s fiscal second-quarter report](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/default.aspx) puts all three facts in the same place.

**I expect several large AI businesses to earn durable profits. Some data centers now being ordered will probably disappoint their owners.** The company selling a computer can make money on delivery. The buyer has years of work ahead to earn back the price. The company renting that computer has to find someone who will pay for its answers.

## Who is making money already?

Here is one quarter of operating results in billions of US dollars. Each link goes to the report. The scope column matters more than the ranking.

| Business | Revenue | Operating profit | What the figures cover |
| --- | ---: | ---: | --- |
| [NVIDIA](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx) | \$115.8 | \$77.5 | Whole company. Data Center sales alone were \$107.6 billion. |
| [Microsoft](https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast) | \$92.3 | \$45.9 | Whole company, including established software products. |
| [Meta](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/) | \$64.6 | \$13.0 | Whole company, including a \$9.9 billion legal charge. |
| [Amazon Web Services](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/) | \$46.0 | \$17.8 | Cloud segment, including conventional computing. |
| [Google Cloud](https://abc.xyz/investor/events/event-details/2026/2026-Q3-Earnings-Call-2026-Ujou16CTw9/default.aspx) | \$30.7 | \$11.1 | Cloud segment, including software and hardware sales. |
| [SpaceX Super Intelligence](https://www.sec.gov/Archives/edgar/data/1181412/000162828026066482/spaceexplorationtechnologi.htm) | \$7.6 | \$0.43 | Segment including cloud contracts, Cursor and Grok. |

NVIDIA’s quarter ended October 25. The others ended September 30. These figures overlap economically. A model provider’s cloud bill is a cloud operator’s sale. Adding all the revenue would count the same end customer’s spending several times.

**Which firms have the best odds?** NVIDIA earns a large margin today, although [Amazon’s Trainium](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/) and [Google’s TPUs](https://abc.xyz/investor/events/event-details/2026/2026-Q3-Earnings-Call-2026-Ujou16CTw9/default.aspx) could erode that advantage. I favor firms with several uses for the same investment. Google can improve search advertising, sell subscriptions and rent infrastructure. Microsoft can move capacity between software, customer workloads and research. Each has a way to earn money even if the price of a model response collapses. The catch is real. Alphabet reported a separate \$7.7 billion operating loss in central activities, driven by shared AI research. Its cloud margin alone cannot tell us what Gemini earns.

---

## Can the model builders catch up?

[Anthropic’s prospectus, pp. 165–168](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm), gives us an unusually good experiment. Between June and September, sales rose by \$5.40 billion, yet operating profit fell by \$1.54 billion. What happened to the new money?

| Anthropic, billions of dollars | June quarter | September quarter | Change |
| --- | ---: | ---: | ---: |
| Revenue | \$11.555 | \$16.956 | +\$5.401 |
| Compute and infrastructure | \$5.558 | \$9.863 | +\$4.305 |
| All other operating expenses | \$5.023 | \$7.660 | +\$2.637 |
| Operating profit or loss | +\$0.974 | −\$0.567 | −\$1.541 |

Compute absorbed **80 cents of each additional dollar of sales** over those two quarters. The company incurred \$5 billion in relatively expensive short-term compute costs in the September quarter and recorded a \$2 billion noncash charge for donation matching. Those amounts are already in the table. The second item alone exceeds the loss. Extrapolating that quarter’s cost growth would be a poor forecast.

The company also reported a \$23.3 billion net loss. A \$21.9 billion charge from revaluing financial instruments explains most of the difference from operating results. For judging what it costs to run models and develop their successors, I start with operations. For shareholders, dilution and financing still matter.

**OpenAI has a larger gap.** [CFO Sarah Friar reported](https://finance.yahoo.com/technology/article/openai-cfo-q3-was-a-blockbuster-quarter-revenue-jumped-50-225023234.html) about \$10 billion in September-quarter sales. [Reuters, reporting on investor documents reviewed by the Wall Street Journal](https://www.investing.com/news/stock-market-news/openai-posts-steep-losses-even-as-quarterly-revenue-rises-to-10-billion-wsj-reports-5017353), put the operating loss at \$10.9 billion and the adjusted operating margin at −109%. I use that reported adjusted margin for the exercise below. The two companies’ accounting bases differ.

### What would it take by September 2028?

| Annual growth in operating expenses | Anthropic sales growth needed each year | OpenAI sales growth needed each year |
| --- | ---: | ---: |
| 0% | 1.7% | 44.6% |
| 30% | 32.2% | 87.9% |
| 60% | 62.7% | 131.3% |

For each row I compound current operating costs for two years and ask what annual growth would bring quarterly sales up to that level. In the middle row, Anthropic would need \$29.6 billion in that quarter and OpenAI \$35.3 billion. A single break-even quarter still leaves the question of funding the next model.

**My forecast** is that Anthropic has the better chance of posting four consecutive quarters of operating profit by the end of 2028. I would expect OpenAI to need longer unless its cost growth slows sharply or its revenue per customer rises. Neither has demonstrated that it can fund a full replacement cycle from operations.

---

## Who will be the most valuable customer?

A programmer who uses AI all day may generate a large bill. A retailer that pays a few cents for each of millions of successful transactions may leave the AI company more profit. I would rank customers by the money left after serving and supporting them, the likelihood of renewal and the computing capacity they tie up at peak times.

### For the model builders, start with businesses

My first choices are software companies embedding AI in products and large employers with repeatable, verifiable work. Customer service, software maintenance, insurance paperwork and financial reconciliation all have an outcome a buyer can inspect. A business that can measure the saving has a reason to renew.

[Anthropic’s prospectus, pp. 155–156](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm), reports that accounts generating at least \$100,000 over the preceding twelve months supplied **74% of revenue** in the first nine months of 2026. Its top five customers supplied about 25%. That leaves a substantial business between the five giants and the small accounts. A very large customer can also demand a discount or switch providers.

At OpenAI, [Friar described the revenue split](https://finance.yahoo.com/technology/article/openai-cfo-q3-was-a-blockbuster-quarter-revenue-jumped-50-225023234.html) as roughly even between consumers and businesses in November. [OpenAI describes](https://openai.com/index/the-work-now-within-reach/) how individual use feeds workplace adoption. A light subscriber paying a fixed monthly fee can be attractive. An intensive user running agents around the clock on the same plan can be expensive. I expect heavy use to move toward metering, quotas or premium plans.

### How much could a support department pay?

[A study of 5,172 support agents](https://academic.oup.com/qje/article/140/2/889/7990658) found a 15% average increase in issues resolved per hour, with much larger benefits for less experienced staff. Imagine labor costs \$40 an hour and a worker handles ten cases. At 11.5 cases an hour, labor per resolution falls from \$4.00 to \$3.48.

That frees **52 cents per case**. If AI costs 20 cents and implementation and checking cost another 10 cents, the employer keeps 22 cents when it can use all the released time. If it can use only half, it loses about four cents. The AI vendor receives 20 cents either way, until renewal.

Software buyers face the same problem. In a [study of more than 500,000 developers](https://www.nber.org/papers/w35275), the authors estimated a 240% cumulative increase in code commits across generations of tools but only 30% in releases. It was an observational study. I would ask how many changes reached customers safely.

### For cloud and advertising companies, the answer changes

Cloud providers value creditworthy buyers willing to reserve capacity for years. [Oracle](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/default.aspx) reported \$42 billion of new infrastructure contracts with Google, Meta and others. At Meta, [advertisers supplied \$63.1 billion](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/) of \$64.6 billion in quarterly sales. A better recommendation can earn money even if the person watching never buys an AI subscription.

---

## Would you build another 100 megawatts?

Suppose a customer offers \$1,000 a month for each kilowatt of installed computing capacity it reserves. This is an illustrative price for access to equipped servers. Buying only building space and power would be a different deal.

A 100 MW computer installation has 100,000 of those kilowatts to sell. At 80% sold, the annual revenue is \$960 million. At 60%, it is \$720 million. Has the customer offered enough?

### A \$3.63 billion decision

[JLL’s 2026 outlook, p. 25](https://www.jll.com/content/dam/jllcom/en/global/documents/reports/research-reports/26-research-global-data-center-outlook-new.pdf#page=25), forecasts \$11.3 million per MW for the building and core systems and describes AI equipment fit-out costing as much as \$25 million per MW. I combine those two figures for a test case. A specific high-density installation could cost substantially more or less.

| Annual requirement | Assumption | Millions per year |
| --- | --- | ---: |
| Computing equipment and network | \$2.50 billion, replaced every 5 years | \$659.5 |
| Building and core systems | \$1.13 billion, 15 years of use | \$148.6 |
| Electricity | 115 MW at 7 cents/kWh all year | \$70.5 |
| Other site operations | \$200,000 per MW of computing | \$20.0 |
| **Total** | **Includes a 10% real return on capital** | **\$898.6** |

I use the [same assumptions as our ground comparison](https://rharriszzz.github.io/ai-economics/orbit/methods.html). The facility consumes 1.15 units of energy for every unit used by the computers. Power stays constant even if some capacity goes unsold. The model treats capital like a loan repaid in equal annual installments, with zero resale value. The 10% return is an assumption. Land, taxes, grid upgrades, construction delays and model development would need separate budgets.

**The offer works if the operator can sell about 75% of capacity.** At 80%, it clears the annual requirement by \$61 million. At 60%, it misses by \$179 million. The operator should care as much about the buyer’s minimum commitment as the price on the contract.

### What would change the decision?

| Change one assumption at a time | Required monthly revenue per sold IT kilowatt |
| --- | ---: |
| Free electricity | \$863 |
| Original case | \$936 |
| Electricity doubles to 14 cents/kWh | \$1,009 |
| Only 60% sold | \$1,248 |
| Equipment competitive for only three years | \$1,296 |

Shortening the equipment life adds **\$346 million** a year. Doubling the power price adds **\$71 million**. Electricity still has an absolute veto. Without a connection or an alternative generator, there is nothing to sell.

<!-- calculator -->

---

## When will they want to build but be unable to?

**Already, in particular places and on particular schedules.** A company can afford another campus and have customers waiting while the utility cannot deliver its first megawatt by the promised date. Elsewhere, an operator can open early, as Oracle did in Texas.

### Today and through 2027

[Microsoft’s October earnings call](https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1) described customers asking for more Azure capacity than was available and delays to third-party GPU contracts. In December, [Microsoft said](https://www.microsoft.com/en-us/investor/events/fy-2027/ubs-global-tech-conference) it was still on course to double capacity in two years. [Alphabet](https://abc.xyz/investor/events/event-details/2026/2026-Q3-Earnings-Call-2026-Ujou16CTw9/default.aspx) expected significant capital spending growth in 2027. I expect both to keep building. Some of those dollars replace computers in existing buildings.

In Northern Virginia, [CBRE measured](https://www.cbre.com/insights/reports/global-data-center-trends-2026) first-quarter 2026 vacancy of just 0.3% even after the market added more than 1,100 MW over a year. A shortage of rentable space says little about the number of idle chips inside an already leased building.

### The 2027–2030 test in the eastern United States

On December 22, the [regional grid operator PJM reported](https://insidelines.pjm.com/pjm-capacity-auction-underscores-urgent-need-for-new-electricity-supply/) that capacity secured for its 2029–30 delivery year fell **16,313 MW short of its reliability requirement**. The previous two auctions fell short by roughly 6,500 and 6,800 MW. PJM still expects to serve normal demand in 2029–30. The shortfall concerns the safety margin for difficult conditions. It does not identify a date at which construction stops.

What could a developer actually sign? Under [AEP Ohio’s tariff](https://www.aepohio.com/company/about/rates/data-center-tariff/), service dates can depend on transmission upgrades. Once fully ramped, a 100 MW contract can carry a minimum billing demand of 85 MW even when the site uses much less. That is a demand charge. The electric meter still measures actual energy. The tariff moves some of the risk of an empty building to the developer.

### Can an operator go somewhere else?

Training a model can move to a distant site if the whole cluster fits there. Interactive services have response-time and data-location constraints. Developers can phase a project, agree to curtail work during peaks, or bring generation. The [International Energy Agency](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary) estimates that reliable local gas generation can require 30–70% more generating capacity than the load. Turbines, pipelines and permits can set another deadline.

[Ireland’s regulator](https://www.cru.ie/about-us/news/the-cru-publishes-its-decision-on-new-electricity-connection-policy-for-data-centres/) requires new data centers covered by its policy to arrange matching local generation or storage and meet additional renewable supply obligations. A grid connection increasingly comes with a question about who pays for the next power plant.

---

## What could end the building boom?

Imagine the next generation of chips and software does twice as much useful work per megawatt. If the number of paid jobs rises by 50%, the same business needs only 75% of its earlier power. If paid work triples, it needs 150%. A chart of tokens generated cannot tell us which future we are in. A job may consume more tokens simply because the model tries more steps.

The [IEA’s central projection](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary) puts worldwide data center electricity consumption at about 950 TWh in 2030, up from 485 TWh in 2025. That includes conventional computing. My expectation is continued overall expansion alongside local gluts, especially where developers build for one large tenant and cannot readily replace it.

### Who carries the risk?

[Anthropic disclosed](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) roughly \$900.9 billion of purchase and lease commitments spanning many years, including about \$70.7 billion due in the twelve months after September 2026. The total includes agreements made after the quarter. It is a schedule of obligations, with much of it extending into the 2030s and beyond. Comparing the entire amount with one year’s sales would give a misleading picture.

Long commitments can make a supplier willing to build and give the lab cheaper computing. If users migrate to a less expensive competitor, the lab may still owe the supplier. If the lab cannot pay, the risk returns to the owner and its lenders. [Oracle’s arrangements](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/default.aspx) include customer prepayments, customer-provided hardware and supplier financing. They change who advances the cash. The final user still has to find the work worth paying for.

### What I would check each quarter

1. **Are customers renewing?** Follow usage after discounts expire, prices after credits, and the cost of a completed, checked job. A company can gain customers while losing money on the busiest ones.
2. **Are older machines still earning?** Look for resale values, rental rates, actual retirements and changes in depreciation lives. An accounting change alone cannot make an old machine competitive.
3. **What has actually opened?** Track permitted sites, firm power dates, energized megawatts, installed servers and paying occupants separately. [PJM vets proposed loads](https://insidelines.pjm.com/pjm-kicks-off-annual-process-of-vetting-large-load-requests/) partly because early requests may never become real projects.
4. **Can the next build pay for itself?** Compare operating cash with purchases, leases, financing and replacement costs across several years. A growing profitable company can consume cash. A company that continually borrows to replace worn-out equipment has a different problem.

### Does this strengthen the case for space?

For a customer on Earth, the strongest case is an earlier start. Electricity accounts for about 8% of annual cost at the 100 MW campus. An [orbital supplier](https://rharriszzz.github.io/ai-economics/orbit/scale.html) still has to buy and replace computers. Ask whether it can finish the job before another ground site could.

**What about Lunarlink?** [SpaceX proposes 605 satellites](https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/3866ecc03ba957507491fcc964e45a2c#page=2) to serve lunar missions. A team may pay to reach a rover, but the filing specifies no AI capacity for a campus tenant. [Count relay sales separately](https://rharriszzz.github.io/ai-economics/orbit/lunarlink.html). Credit grid relief when a site cuts or cancels demand.

*Prepared with AI assistance. The Lunarlink update leaves the December 23, 2026 figures and forecasts unchanged.*
