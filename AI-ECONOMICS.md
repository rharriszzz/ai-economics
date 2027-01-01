# Who pays for the next AI data center?

*Richard Harris · 23 December 2026 · Revised 1 January 2027*

[Web article](https://rharriszzz.github.io/ai-economics/) · [References](references.bib) · [PDF snapshot of 31 December 2026](ai-economics.pdf)

The catalog of a [German auction house](https://auktionspunkt.de/auction/218-high-performance-hardware/) gave prospective buyers the serial number of each of eight NVIDIA A100 graphics cards in Munich. On the interesting question of whether they worked, it had very little to say. A data center had finished a project, taken the cards out of service and put them in storage. The cards came without their original boxes.

On April 1, 2026, [lot 4](https://auktionspunkt.de/auction/218-high-performance-hardware/lot-4-nvidia-tesla/) fetched **€8,750**. For [lot 7](https://auktionspunkt.de/auction/218-high-performance-hardware/lot-7-nvidia-tesla/), another 80 GB card with the same specifications and condition report, the price was **€4,600**. The eight went for €52,900.

Five months later [CoreWeave told investors about another use for an A100](https://www.sec.gov/Archives/edgar/data/1769628/000176962826000429/crwv2026convertpresentat.htm). A scientific research company had agreed to rent time on these processors for three years, into 2029. It uses them to prepare data and adapt models for scientific discovery. CoreWeave said the price was in line with a typical one-year agreement. It gave neither the rate nor the age of the particular machines. The design dates from 2020.

For anyone spending billions on AI computers, the scientist is a welcome customer. Here is someone who might want the machines when the big labs have finished with them. Suppose the scientist is already in the building and would like to stay. Why might the owner want the machine out?

<a id="who-is-making-money-already"></a>

<a id="one-purchase-several-sets-of-accounts"></a>

## The scientist’s bargain

Consider the choice on [another supplier’s price list](https://lambda.com/pricing). In December, Lambda offered an 80 GB A100 for \$3.19 an hour and a newer 180 GB B200 for \$7.69. Those are prices per graphics processor, or GPU, in servers rented eight GPUs at a time. They buy the use of a working computer. The bidder in Munich had to supply the rest of the machine.

If the scientist has a long list of independent jobs, the older processor need only finish **41.5% as many good jobs per hour** to earn its keep. Suppose it manages half. Two hours on the old design do the work of one on the new for \$6.38, saving \$1.31. If the job won’t fit in the smaller memory, or takes three hours there, the bargain disappears.

Now give the owner of the building just enough spare electricity to run either two old processors or one new one. Suppose for the moment that both arrangements would sell out at Lambda’s prices. The scientist’s \$1.31 saving is precisely the extra hourly revenue the owner could get by installing the newer machine.

It would be premature to order it. The owner has to buy the new server, may have to change the cooling and has to find enough customers at \$7.69. Even the assumed ratio of two machines to one needs testing at the electricity meter. If three old processors will run on that allowance, they can earn \$9.57 an hour between them.

**I expect several large AI businesses to earn durable profits. Some data centers now being ordered will probably disappoint their owners.** The company selling a computer can make money on delivery. The buyer may have to collect rent for years to earn back the price. A lab that promises to pay that rent is making a bet of its own on how long its customers will keep paying for answers.

How much of that rent can the owner count on when ordering the computers?

---

## Would you build another 100 megawatts?

<a id="a-363-billion-decision"></a>

Consider a hypothetical offer to take 80% of a new campus for three years. The tenant will pay \$1,000 a month for each kilowatt of computing capacity it reserves, including the servers. The tenant can leave a machine idle all Tuesday and the rent will still be due. Measuring the reservation in kilowatts tells the owner how much of the building’s electrical capacity to set aside.

With 100 megawatts of computers, the owner can sell 100,000 such kilowatts. Rent on 80,000 comes to **\$960 million a year**. The owner would like the computers to earn money for five years. The tenant is keeping its options open on the last two.

[JLL’s 2026 outlook, p. 25](https://www.jll.com/content/dam/jllcom/en/global/documents/reports/research-reports/26-research-global-data-center-outlook-new.pdf#page=25), forecasts \$11.3 million per MW for the shell and core of an air-cooled facility and describes AI equipment fit-out costing as much as \$25 million per MW. Combining those figures gives a **\$3.63 billion** test case. A particular high-density installation could cost considerably more or less.

Here is the annual bill if the computers get their five years and the building houses three successive generations of them. I’ve kept the meter at 115 MW all year, including cooling, even when some of the work goes unsold. The figures allow nothing extra for land, taxes, grid upgrades or construction delays.

| Annual requirement | Assumption | Millions per year |
| --- | --- | ---: |
| Computing equipment and network | \$2.50 billion, 5 years | \$659.5 |
| Building and core systems | \$1.13 billion, 15 years | \$148.6 |
| Electricity | 115 MW at 7 cents/kWh all year | \$70.5 |
| Other site operations | \$200,000 per MW of computing | \$20.0 |
| **Total** | **Includes a 10% real return on capital** | **\$898.6** |

Capital is charged like a loan repaid in equal annual installments. Dividing \$2.5 billion by five would allow \$500 million a year for the computers. The extra \$159.5 million a year pays for tying up the money while the machines earn back their cost. The model gives them no resale value at the end.

<a id="what-would-change-the-decision"></a>

At the offered rent the owner needs to sell about **75% of the capacity**. At 80% the cushion is \$61 million a year. At 60% there’s a \$179 million shortfall. An extra ten percentage points of occupancy brings in \$120 million, enough to pay the entire electricity bill with almost \$50 million left.

### A second life for the first computers

The owner has a five-year plan and a three-year promise. If the machines have to pay for themselves in those three years, the annual requirement rises by **\$346 million**. Doubling the electricity price would add only \$71 million.

How much would the owner need from a second tenant to save the investment? Keep paying for the building, power and operations out of the rent as they come due. Together they take \$239 million a year, leaving **\$721 million** to pay for the computers and the money tied up in them.

Think of the \$2.5 billion equipment purchase as a loan at 10%. In the first year \$250 million of the \$721 million goes on interest. The remaining \$471 million brings the balance down to \$2.03 billion. In the second year the interest bill is smaller and the same payment brings the balance down to \$1.51 billion. On the day the tenant leaves, after the third payment, the owner still has **\$941 million** to recover.

A dealer could settle the matter with a check for that amount, net of removal and selling costs. That’s 38% of the original bill, assuming someone else will cover the continuing cost of the building. Even if we knew exactly what the cards would fetch in Munich, imagine offering a whole campus of them at once. Then there’s the question of finding a buyer for the racks, the network and the work that went into installing them.

A second tenant could settle it too. Two more annual payments of \$542 million would clear the balance with interest. Add back the \$239 million in annual expenses, divide by the same 80,000 kilowatts and twelve months, and the new tenant can pay **\$814 per sold kilowatt per month**. At the end of year five the owner can give the machines away.

Here is the curious thing about that \$814. Suppose the best offer is **\$700**. Should the owner turn it down?

At \$700 the machines will still earn \$433 million a year after site expenses. Allowing for the year we have to wait for one payment and two years for the other, they’re worth \$751 million on the day the first tenant leaves. If a dealer offers \$600 million and the next use of the room would just cover its own costs, the owner should take the lease. The original investment has disappointed. Renting out the old computers salvages \$151 million more than selling them. Give the owner a sufficiently lucrative use for the same electricity and the decision goes the other way.

<details>
<summary>What the first lease would have to cover on its own</summary>

| Change one assumption at a time | Monthly revenue needed per sold IT kilowatt |
| --- | ---: |
| Free electricity | \$863 |
| Original case | \$936 |
| Electricity doubles to 14 cents/kWh | \$1,009 |
| Only 60% sold | \$1,248 |
| Equipment competitive for only three years | \$1,296 |

The last row makes a severe assumption. On the third anniversary the servers, their memory and their network all become worthless at once.

These are the [same ground assumptions used in the orbital comparison](https://rharriszzz.github.io/ai-economics/orbit/methods.html). Computers draw 100 MW even when some work goes unsold. Cooling and other equipment bring the meter to 115 MW. Land, taxes, grid upgrades, construction delays and developing the models would need separate budgets.

The sale and renewal examples use year-end payments in constant dollars. After a sale, a successor covers the building’s continuing charge. Any surplus from a new use of the room would add to the value of selling.

</details>

---

<a id="when-will-they-want-to-build-but-be-unable-to"></a>

## How can an eight-percent expense stop a project?

The \$71 million electricity bill is less than a twelfth of the annual cost. If the first tenant stayed for five years at the original rent, the owner could pay **13.1 cents per kWh** before its \$61 million cushion disappeared. I’d be more interested in another figure the electricity company can give the developer. On what date will the power come on?

Consider the order in which the checks are written. If all \$3.63 billion has been spent and the entire earning life slips by one year, a 10% return requires another **\$363 million** of value at opening to compensate for waiting. If only the building has been paid for, the corresponding sum is \$113 million. Delaying the computer order until the connection is firm saves a year’s carrying cost on \$2.5 billion. It risks losing the delivery slot. Both examples let the computers start their full working lives at opening, a generous assumption in a fast-moving industry.

### The electricity contract can outlast the tenant

[AEP Ohio’s data center tariff](https://www.aepohio.com/company/about/rates/data-center-tariff/) allows up to four years to reach full load, followed by a commitment of at least eight years. The utility may need transmission upgrades before it can supply the customer. Once it does, the developer can owe for capacity through several generations of computers.

Imagine that the first tenant has left and the meter, which reached 115 MW last month, now peaks at 60 MW. The bill for energy falls with the kilowatt-hours used. Under [Ohio Power’s schedule for large data centers](https://www.aepohio.com/lib/docs/ratesandtariffs/Ohio/January_2027_Ohio_Power_Tariff_Book.pdf#page=116), the utility can still charge for keeping **97.75 MW** available. Someone had to pay for lines big enough to serve the original tenant.

Even the [early exit provision](https://www.aepohio.com/lib/docs/ratesandtariffs/Ohio/January_2027_Ohio_Power_Tariff_Book.pdf#page=118) requires completing five years after the ramp to full load and paying another 36 months of minimum charges. The first computers may be ready for the auction house before the owner can exercise that option. The Ohio charges illustrate a separate risk beyond the flat electricity price in the campus example.

<details>
<summary>How a 60 MW peak can produce a bill for 97.75 MW</summary>

Take a customer with a single new 115 MW contract after that ramp. Under [Schedule DCT, p. 116](https://www.aepohio.com/lib/docs/ratesandtariffs/Ohio/January_2027_Ohio_Power_Tariff_Book.pdf#page=116), the minimum for a customer this large starts at 57.5 MW plus everything above 75 MW. That makes **97.5 MW**, just below the 85% cap of 97.75 MW. A second rule looks back eleven months. If the highest previous billing demand was 115 MW, its 85% floor wins at **97.75 MW**.

These are separate demand charges. The campus example uses a flat price per unit of energy throughout.

</details>

<details>
<summary>How scarce is a connection? Evidence from Virginia, PJM and Ireland</summary>

<a id="today-and-through-2027"></a>

In Northern Virginia, [CBRE measured](https://www.cbre.com/insights/reports/global-data-center-trends-2026) just 0.3% vacancy in the first quarter of 2026. A shortage of rentable space says little about idle chips in a building already leased. [Microsoft](https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1) described demand for Azure exceeding available supply and delays in third-party GPU contracts. It also said engineering improvements had freed capacity for customers. In [December](https://www.microsoft.com/en-us/investor/events/fy-2027/ubs-global-tech-conference) the company still expected to double capacity in two years.

<a id="the-20272030-test-in-the-eastern-united-states"></a>

On December 22 the regional grid operator [PJM reported](https://insidelines.pjm.com/pjm-capacity-auction-underscores-urgent-need-for-new-electricity-supply/) that its auction for 2029–30 fell **16,313 MW short of its reliability requirement**. PJM still expected to serve normal demand. The shortage concerned the reserve for difficult conditions. Meanwhile [PJM asks utilities to check](https://insidelines.pjm.com/pjm-kicks-off-annual-process-of-vetting-large-load-requests/) whether a developer seeking a connection is also in the queue elsewhere. A company shopping among three sites may intend to build only one.

<a id="can-an-operator-go-somewhere-else"></a>

Training can move if the whole cluster fits at another site. Interactive services may have limits on response time or where data can go. Building local generation brings new constraints. The [International Energy Agency](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary) estimates that reliable on-site gas generation may require 30–70% more capacity than the load. [Ireland’s regulator](https://www.cru.ie/about-us/news/the-cru-publishes-its-decision-on-new-electricity-connection-policy-for-data-centres/) requires covered new data centers to arrange matching local generation or storage and meet additional renewable supply obligations.

<a id="does-this-strengthen-the-case-for-space"></a>

An [orbital supplier](https://rharriszzz.github.io/ai-economics/orbit/scale.html) could have a valuable selling point if it could start before the next ground site opens. It too has to replace its computers. The evidence for relief on Earth would be a smaller power contract or a canceled expansion.

</details>

---

<a id="can-the-model-builders-catch-up"></a>

<a id="what-became-of-another-54-billion-in-sales"></a>

## Why pay more for a short lease?

An owner who has made an eight-year promise to the utility would dearly like a promise from the tenant. [CoreWeave describes the bargain in its annual report](https://www.sec.gov/Archives/edgar/data/1769628/000176962826000104/crwv-20251231.htm). Its big customers generally agree to pay for a specified amount of computing capacity over several years even if they don’t use it all. The company can borrow against those contracts to buy the machines.

Why would a tenant ever prefer to pay the higher rate for a short lease? Consider [Anthropic’s prospectus, pp. 165–168](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm). In the three months to September 2026 the maker of Claude spent **\$5 billion on short-term computing**. It says comparable capacity bought for years at a time was considerably cheaper. A discount of **11.34%** on the \$5 billion, if available on every hour with no other costs, would have covered its entire \$567 million operating loss that quarter. The arithmetic makes a long lease look irresistible.

It’s January. Suppose I offer you a computer for twelve months for the price of nine. There’s also a monthly rate at which you can send it back whenever you like. If your experiment ends in June, the expensive rate costs you six months’ rent. The bargain costs you nine. Now suppose you have half a dozen other experiments waiting for the machine.

That offer is imaginary. To know what Anthropic could have saved we would need to know both how much of the year it could fill and when the cheaper machines could actually be delivered. A reservation for next year is of little help to a lab whose customers are waiting this afternoon. Anthropic expects to replace some of the expensive rentals as its dedicated facilities open.

Anthropic has already made an extraordinary bet on having work for those machines. [Counting agreements made after September](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm), it disclosed about \$900.9 billion of commitments, almost all for computing and infrastructure. Some extend to 2045. A more immediate test is the **\$70.7 billion due in the twelve months after September 30, 2026**. That’s a little more than four times sales of \$16.96 billion in the September quarter.

<details>
<summary>Where another $5.4 billion in quarterly sales went</summary>

| Billions of dollars | June quarter | Sept. quarter | Change |
| --- | ---: | ---: | ---: |
| Revenue | \$11.555 | \$16.956 | +\$5.401 |
| Compute and infrastructure | \$5.558 | \$9.863 | +\$4.305 |
| All other operating expenses | \$5.023 | \$7.660 | +\$2.637 |
| Operating profit or loss | +\$0.974 | −\$0.567 | −\$1.541 |

Compute absorbed **80 cents of each additional dollar of sales** between those quarters. It would be a mistake to conclude that the next dollar costs 80 cents to serve. The bill includes work on future models. It also reflects how urgently Anthropic needed machines.

The \$5 billion was the entire short-term bill. Only a fraction could be saved by changing contracts. A separate \$2 billion noncash charge for matching employee donations, already included in expenses, also more than accounts for the operating loss. Taking either expense out of one quarter tells us little about normal profits.

The reported net loss was much larger, \$23.3 billion. A \$21.9 billion charge from revaluing financial instruments explains most of the difference. For judging what it costs to run models and develop their successors, I start with operations. For shareholders, dilution and financing still matter.

</details>

<details>
<summary>Could Anthropic or OpenAI break even by September 2028?</summary>

Anthropic’s quarterly costs exceeded sales by 3.3%. **OpenAI has a larger gap.** [CFO Sarah Friar reported](https://ca.finance.yahoo.com/news/openai-cfo-q3-was-a-blockbuster-quarter-revenue-jumped-50-225023234.html) about \$10 billion in September-quarter sales. [Reuters, citing Wall Street Journal reporting on investor documents](https://www.investing.com/news/stock-market-news/openai-posts-steep-losses-even-as-quarterly-revenue-rises-to-10-billion-wsj-reports-5017353), put the operating loss at \$10.9 billion and the adjusted operating margin at −109%. I use that adjusted margin here. The two companies’ accounting bases differ.

<a id="what-would-it-take-by-september-2028"></a>

Start with quarterly operating costs of \$17.523 billion on \$16.956 billion in sales at Anthropic. At OpenAI the reported adjusted margin implies about \$20.9 billion in costs. Let those costs grow at the rates in the first column for two years. The other columns show the sales growth needed to catch up.

| Annual growth in operating costs | Anthropic sales growth needed each year | OpenAI sales growth needed each year |
| --- | ---: | ---: |
| 0% | 1.7% | 44.6% |
| 30% | 32.2% | 87.9% |
| 60% | 62.7% | 131.3% |

In the middle row, two years of 30% growth multiply costs by 1.69. Anthropic would need \$29.6 billion of sales in that quarter and OpenAI \$35.3 billion to cover them. A single break-even quarter still leaves the question of funding the next model.

My December 2026 forecast is that Anthropic has the better chance of posting four consecutive quarters of operating profit by the end of 2028. I would expect OpenAI to need longer unless its cost growth slows sharply or its revenue per customer rises.

</details>

---

<a id="who-will-be-the-most-valuable-customer"></a>

## Who will keep paying?

<a id="how-much-could-a-support-department-pay"></a>

Go one step further down the line. A lab that has reserved computers for years may be selling the use of its model to a business that can cancel next month. What would persuade that business to stay?

Imagine a support department that pays \$40 for an hour of an agent’s time. The agent resolves ten cases in that hour. A [study of 5,172 support agents](https://academic.oup.com/qje/article/140/2/889/7990658) found that AI assistance raised the number of issues resolved per hour by 15% on average. Apply that gain to our hypothetical department and labor per resolution falls from \$4.00 to \$3.48.

That frees **52 cents per case**. If AI costs 20 cents and implementation and checking cost another 10 cents, the employer keeps 22 cents when it can use all the released time. If it can use only half, it loses about four cents. The AI vendor receives 20 cents either way, until renewal.

A department with a queue stretching around the block can put the time to work immediately. One that must staff the night shift however seldom the phone rings may still have the same payroll. At these prices the employer needs to put about **58% of the saved time** to productive use. Even that assumes quality holds up. In the study, the least experienced workers gained substantially. Among the most experienced, the authors found small declines in measures of quality and customer satisfaction.

Software buyers face the same problem. In a [study of more than 500,000 developers](https://www.nber.org/papers/w35275), the authors estimated a 240% cumulative increase in code commits across generations of tools but only 30% in releases. It was an observational study. I would ask how many changes reached customers safely.

<a id="for-the-model-builders-start-with-businesses"></a>

If I were selling a model, the customers I’d want first are software companies embedding AI in products and large employers doing repeatable work whose results they can inspect. A business that can measure the saving has a reason to renew. [Anthropic, pp. 155–156](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm), says accounts generating at least \$100,000 in the preceding twelve months supplied 74% of revenue in the first nine months of 2026. Its top five customers supplied about 25%. Roughly half its revenue thus came from substantial accounts outside the top five.

At OpenAI, [chief financial officer Sarah Friar described the revenue split](https://ca.finance.yahoo.com/news/openai-cfo-q3-was-a-blockbuster-quarter-revenue-jumped-50-225023234.html) as roughly even between consumers and businesses in November. [Individual use can spread into work](https://openai.com/index/the-work-now-within-reach/). A light subscriber paying a fixed monthly fee can be attractive. An intensive user running agents around the clock on the same plan can be expensive. I expect heavy use to move toward metering, quotas or premium plans.

<a id="for-cloud-and-advertising-companies-the-answer-changes"></a>

A person who never pays for an AI subscription can still be a valuable user. At [Meta](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/), advertisers supplied \$63.1 billion of \$64.6 billion in quarterly sales. A better recommendation can earn money from the advertiser.

I favor firms with several uses for the same investment. Google can improve advertising, sell subscriptions and rent infrastructure. Microsoft can move capacity between software, customer workloads and research. NVIDIA earns a large margin today, though some of its best customers also design competing processors, including Amazon’s Trainium and Google’s TPUs.

<details>
<summary>What the sellers of chips, software and cloud services earned</summary>

Here is a quarter’s operating performance across the industry, in billions of US dollars. NVIDIA’s quarter ended October 25, 2026. The others ended September 30.

| Business | Sales | Operating profit | What the figures include |
| --- | ---: | ---: | --- |
| [NVIDIA](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx) | \$115.8 | \$77.5 | Whole company. Data Center sales alone were \$107.6 billion. |
| [Microsoft](https://www.microsoft.com/en-us/Investor/earnings/FY-2027-Q1/press-release-webcast) | \$92.3 | \$45.9 | Whole company, including established software. |
| [Meta](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/) | \$64.6 | \$13.0 | Whole company, including a \$9.9 billion legal charge. |
| [Amazon Web Services](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/) | \$46.0 | \$17.8 | Cloud segment, including conventional computing. |
| [Google Cloud](https://abc.xyz/investor/events/event-details/2026/2026-Q3-Earnings-Call-2026-Ujou16CTw9/default.aspx) | \$30.7 | \$11.1 | Cloud segment, including software and hardware sales. |
| [SpaceX Super Intelligence](https://www.sec.gov/Archives/edgar/data/1181412/000162828026066482/spaceexplorationtechnologi.htm) | \$7.6 | \$0.43 | Segment including cloud contracts, advertising, Cursor and Grok. |

A model provider’s cloud bill is a cloud operator’s sale. Adding the sales would count the same customer’s money several times. Even a single division’s profit can give a misleading impression of the return on AI. Alphabet reported a separate **\$7.7 billion operating loss** in central activities, driven by shared AI research. How much of that research belongs to Cloud, how much to Search and how much to a successor to Gemini?

</details>

---

<a id="what-could-end-the-building-boom"></a>

## Who is left holding the reservation?

<a id="who-carries-the-risk"></a>

A cloud company can have a fine quarter and still need a great deal of help paying for its next delivery of machines.

In December 2026 [Oracle reported](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/default.aspx) that it had completed its gigawatt-scale campus at Abilene, Texas, early. Customers got their computers sooner. Cloud sales rose. The same quarter produced **\$7.4 billion in operating income and negative free cash flow of \$24.4 billion**.

The cash arithmetic is straightforward. Operations generated \$6.4 billion. Capital spending, some of it brought forward by early deliveries, absorbed about \$30.8 billion. In the income statement the cost of a new machine is spread over years. In the bank account a check to the supplier clears now. Neither figure tells us how much the last computer installed in Abilene will earn.

[Oracle expected to defer about \$110 billion of cash outlays](https://investor.oracle.com/investor-news/news-details/2026/Oracle-announces-Strong-Q2-Results-beating-revenue-guidance-by-nearly-1-billion/default.aspx) through \$40 billion of customer prepayments, \$45 billion of customer-provided hardware and \$25 billion of vendor financing. Consider the middle item. A tenant bringing its own computers has taken the problem of the Munich auction off the landlord’s hands. Now it’s the tenant who needs a use for the machines in year four.

There are limits to how far the risk can travel. If customers find a cheaper way to do the work, the lab may still owe the rent. If it cannot pay, the owner and the lenders have a problem again. Even a spectacular improvement in the machines can make this predicament worse.

What could end the boom? Suppose the next generation of chips and software does twice as much useful work per megawatt. If the number of paid jobs rises by half, the business needs only 75% of its former power. If paid work triples, it needs 150%. Even a count of tokens, the pieces of text a model generates, cannot tell us which future we are in. A model may produce more tokens simply because it tries more steps.

The [International Energy Agency’s central projection](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary) puts worldwide data center electricity consumption at about 950 TWh in 2030, up from 485 TWh in 2025, including conventional computing. My expectation is continued overall expansion alongside local gluts, especially where developers build for one large tenant and cannot readily replace it.

<a id="what-i-would-check-each-quarter"></a>

The most revealing piece of news about a new campus may come years after the ribbon cutting. When its first big tenant moves on, who signs the second lease, at what rent, and whose computers are still in the room?

*Independent analysis by Richard Harris, prepared with AI assistance. Company results and forecasts refer to the December 2026 review. Campus prices and returns are illustrative.*

<!-- calculator -->

<!-- repository -->

[Campus calculator](https://rharriszzz.github.io/ai-economics/#test) · [Python calculations](analysis.py) · [Annual cost chart](costs.svg)
