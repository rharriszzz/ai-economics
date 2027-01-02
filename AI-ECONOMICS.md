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

Consider the choice on [another supplier’s price list](https://lambda.com/pricing). In December, Lambda offered an 80 GB A100 for \$3.19 an hour and a newer 180 GB B200 for \$7.69. Those are prices per graphics processor, or GPU, in servers rented eight GPUs at a time. They buy the use of a working computer. The bidder in Munich had to supply the rest of the machine. Imagine the scientist can use all eight processors, so we can compare the cost of one without having to pay for seven idle companions.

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

Suppose the owner has the whole \$3.63 billion in the bank. A colleague with another project would like the same money. Which of them gets to write a check?

### The price of paying cash

Imagine the other project carries much the same risk and offers a 10% annual return after allowing for inflation. A dollar left in it for a year would be expected to buy what \$1.10 buys today. I’ll use dollars of today’s purchasing power throughout the example. If the general level of prices doubles, the tenant will have to write checks for twice as many dollars to pay the rent we’ve agreed on here.

That 10% is the owner’s *real cost of capital*. It’s a figure I’ve chosen for the exercise. A bank need never enter the picture. The owner who spends the money on computers gives up the chance to put it into the other business. To get this owner’s money, the computers will have to be at least as promising.

Take the \$2.5 billion for the equipment. We give the machines five years and expect them to fetch nothing at the end. If they bring in \$500 million a year after all other expenses, we get every dollar back. We have earned precisely nothing for waiting. Should we ask for another \$250 million a year, 10% of the original sum?

That would be a fine arrangement for the owner. By the start of the fifth year we’d have had \$2 billion of principal back to put to work elsewhere and would still be collecting a return on it here. With \$500 million of principal coming back each year, the return due in the last year would be just \$50 million.

The tenant would prefer the same bill every year. Let the colleague with the other project keep the \$2.5 billion for five years at 10%. If we put the earnings back to work each year we’d finish with \$4,026.275 million. What five equal year-end checks from our computers would leave us just as well off?

Try checks for a dollar. We could put the first dollar to work for four years, by which time it would be \$1.4641. The second has three years to earn and becomes \$1.331. Then come \$1.21, \$1.10 and the last dollar, which arrives just as we’re counting the money. That’s \$6.1051. Divide \$4,026.275 million by 6.1051 and each check has to be **\$659.5 million**.

To see what those checks do, imagine the owner had borrowed the money at 10% and had to pay it off by the day the machines retire. Settle the interest on the opening balance first, then use every remaining dollar to pay down the loan. Watch the last column.

| Year | Return on the balance | Money paid back | Still invested |
| ---: | ---: | ---: | ---: |
| 1 | \$250.0m | \$409.5m | \$2,090.5m |
| 2 | \$209.1m | \$450.4m | \$1,640.1m |
| 3 | \$164.0m | \$495.5m | \$1,144.6m |
| 4 | \$114.5m | \$545.0m | \$599.5m |
| 5 | \$60.0m | \$599.5m | \$0 |

In the first year less than \$410 million goes toward repaying the original sum. In the last year nearly \$600 million does. The checks are the same size. The payment that gets us to that last zero is \$659,493,702 to the nearest dollar. The table uses rounded figures.

What does the first tenant owe toward the building? With any luck the switchgear, pipes and walls will be there for the next two generations of servers. Give the \$1.13 billion building fifteen years of equal payments at the same 10% and the annual charge comes to \$148.6 million. That’s what each generation has to contribute for as long as it occupies the building. The owner is counting on finding uses for the room well beyond this computer order.

Here’s what the whole campus would have to earn. I’ve kept the meter at 115 MW all year, including cooling, even when some of the work goes unsold. That makes electricity an unusually stubborn expense. The figures allow nothing extra for land, taxes, grid upgrades or construction delays. Assume all the year’s payments change hands at year end, even where the price is quoted by the month.

| Annual requirement | Assumption | Millions per year |
| --- | --- | ---: |
| Computing equipment and network | \$2.50 billion, 5 years | \$659.5 |
| Building and core systems | \$1.13 billion, 15 years | \$148.6 |
| Electricity | 115 MW at 7 cents/kWh all year | \$70.5 |
| Other site operations | \$200,000 per MW of computing | \$20.0 |
| **Total** | **Includes a 10% real return on capital** | **\$898.6** |

At **\$898.6 million a year** the owner gets the money back and earns the full 10% on the amount outstanding, provided the charges keep coming in for the lives we’ve given the assets. An economist would call that breaking even. It could make for a very respectable set of company accounts.

<a id="what-would-change-the-decision"></a>

Consider one year at the offered \$960 million. After paying for electricity and site operations the owner has **\$869.5 million in cash** from that year’s trading. Suppose the accountant spreads the cost of each asset evenly over its life. Depreciation takes \$500 million for the equipment and another \$75.3 million for the building, leaving **\$294.1 million of operating profit**. No check for depreciation goes out that year. The supplier got the money at the beginning.

The investor has a different use for the \$869.5 million. Set aside the two capital payments in the table, which between them repay principal and provide the required return. About **\$61 million** remains. That’s the excess over the annual target during a year on these terms. We’ve charged for the assets in two different ways to answer two different questions. Deducting both depreciation and the capital payments from the same receipts would charge twice for the computers.

At the offered rent the owner needs to sell about **75% of the capacity**. At 60% there’s a \$179 million shortfall. An extra ten percentage points of occupancy brings in \$120 million, enough to pay the entire electricity bill with almost \$50 million left. What can we do with the \$61 million a year while we have it?

### A second life for the first computers

Put it toward the equipment. The tenant has promised us three years. If the machines have to pay for themselves in those three years instead of five, the annual requirement rises by **\$346 million**. Doubling the electricity price would add only \$71 million. I’d be very interested in what happens to the computers at the end of year three.

Let’s keep paying for the building, power and operations out of the rent as they come due. Together they take \$239.1 million a year. That leaves **\$721 million** of the \$960 million to pay for the computers and the money tied up in them. We’re now sending the equipment account a bigger check than the one in the first table.

In the first year the return on the original \$2.5 billion still takes \$250 million. The remaining \$471 million brings the balance down to \$2.03 billion. In the second year the interest bill is smaller and the same payment brings the balance down to \$1.51 billion. On the day the tenant leaves, after the third payment, the owner still has **\$941 million** to recover. Without those bigger checks the balance would have been \$1,145 million.

A dealer could settle the matter with a check for \$941 million, net of removal and selling costs. That’s 38% of the original bill, assuming someone else will cover the continuing cost of the building. Even if we knew exactly what the cards would fetch in Munich, imagine offering a whole campus of them at once. Then there’s the question of finding a buyer for the racks, the network and the work that went into installing them.

A second tenant could settle it too. At 10%, two more annual payments of \$542 million would clear the balance with interest. Add back the \$239 million in annual expenses, divide by the same 80,000 kilowatts and twelve months, and the new tenant can pay **\$814 per sold kilowatt per month**. At the end of year five the owner can give the machines away.

### The dealer makes an offer

It’s the third anniversary. The best offer from a tenant is **\$700**. A dealer will pay \$600 million for the equipment today, net of removal and selling costs. If the owner sells, a new use for the room will just cover its continuing costs. Either way the owner will have the room back in two years.

Suppose a new manager arrives this morning. The file containing the original purchase price has gone missing. Can the manager decide what to do?

The tenant wants the same 80,000 kilowatts for the remaining two years. At \$700 a month the annual rent is \$672 million. Hold the meter at 115 MW and allow the usual \$239.1 million for the building and running costs. That leaves \$432.9 million for the equipment at each of the next two year ends. The two checks add up to nearly \$866 million. The dealer, rather inconveniently for the comparison, pays today.

How much money would we have to set aside today to produce the first check? At 10%, **\$393.56 million** would do it. A year’s earnings of \$39.36 million would bring it up to the amount due. The second check is the same size, but we can start with less. Put away **\$357.78 million**. After one year we’ll have \$393.56 million, and we know what that will grow into a year later.

This is *discounting*. We’ve run the interest calculation backwards from each payment to a common date. The two sums we’d have to put away add up to **\$751.34 million**, the *present value* of the lease proceeds on the morning of the decision. We’re using the same 10% on the assumption that the risks of earning those sums elsewhere and collecting the rent are comparable. A doubtful tenant could make the dealer’s check look considerably better.

The manager can sign the lease. The \$2.5 billion purchase price is a *sunk cost*. Nothing the manager does today can change it. But the old machines are worth a great deal. Signing the lease means giving up the dealer’s \$600 million, which is the *opportunity cost* of keeping them in the room under these conditions.

### How low could the tenant bid?

Give the \$600 million to the colleague with the other business. Ask for two equal annual payments that exhaust the account. In year one it grows to \$660 million. Take out \$345.7 million and leave \$314.3 million. In year two that grows to \$345.7 million again. We’ve just priced the dealer’s offer in the tenant’s currency, an annual check.

The tenant must leave us \$345.7 million a year for the machines. Add the \$239.1 million a year it costs to house and run them, just once. Spread the \$584.8 million over 80,000 rented kilowatts and twelve months. At **\$609 per kilowatt a month** the manager would be about indifferent.

Now the missing file turns up. Did the company do well to build the campus? At \$700, the lease beats the dealer by **\$151 million** and misses the \$941 million target by **\$190 million**. Both comparisons use third-anniversary dollars. If we’d known at the outset that these would be the best terms available, the shortfall then would have been \$143 million, discounting the \$190 million back another three years. We could have declined to build and been better off. Today we’d make the loss bigger by declining the lease.

There is one more call I’d have the manager take before signing. Somebody wants to install new machines on the same power connection. Suppose this use of the room would leave \$200 million in present value over the two years **after** paying for the new equipment, the building and all other expenses. Clearing the floor is now worth \$800 million including the dealer’s check. That raises the rent we’d insist on to **\$729**. At \$700 the old machines are on their way to the auction house, however well they still work.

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

Give a utility two customers. One wants to draw 115 MW for an hour and shut down for an hour. The other will take a steady 57.5 MW and promises never to ask for more. After two hours they’ve each bought 115 megawatt-hours of *energy*. The first customer needs twice as much *capacity*. That’s why an electricity bill can have a price per kilowatt-hour delivered and a second price per kilowatt the supplier must stand ready to deliver.

Imagine that the first tenant has left. Last month the campus was billed for 115 MW. This month it never draws more than 60 MW and buys fewer kilowatt-hours. The charge for energy falls. Under [Ohio Power’s schedule for large data centers](https://www.aepohio.com/lib/docs/ratesandtariffs/Ohio/January_2027_Ohio_Power_Tariff_Book.pdf#page=116), 85% of the previous high can still count toward the bill for capacity. That’s **97.75 MW**. A replacement tenant might save the owner money simply by making use of power the owner is already paying to have available.

Even the [early exit provision](https://www.aepohio.com/lib/docs/ratesandtariffs/Ohio/January_2027_Ohio_Power_Tariff_Book.pdf#page=118) requires completing five years after the ramp to full load and paying another 36 months of minimum charges. The first computers may be ready for the auction house before the owner can exercise that option. The Ohio charges illustrate a separate risk beyond the flat electricity price in the campus example.

<details>
<summary>How a 60 MW peak can produce a bill for 97.75 MW</summary>

Take a customer with a single new 115 MW contract after that ramp. Under [Schedule DCT, p. 116](https://www.aepohio.com/lib/docs/ratesandtariffs/Ohio/January_2027_Ohio_Power_Tariff_Book.pdf#page=116), the minimum for a customer this large starts at 57.5 MW plus everything above 75 MW. That makes **97.5 MW**, just below the 85% cap of 97.75 MW. A second rule looks back eleven months. If the highest previous billing demand was 115 MW, its 85% floor wins at **97.75 MW**.

The two rules set floors on the same billing demand. The utility takes the higher applicable figure. Our campus example uses a flat price per unit of energy throughout.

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

Why would a tenant ever prefer to pay the higher rate for a short lease? Consider [Anthropic’s prospectus, pp. 165–168](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm). In the three months to September 2026 the maker of Claude recorded an expense of **\$5 billion on short-term computing**. It says comparable capacity bought for years at a time was considerably cheaper. A discount of **11.34%** on the \$5 billion, if available on every hour with no other costs, would have covered its entire \$567 million operating loss that quarter. The arithmetic makes a long lease look irresistible.

It’s January. Suppose I offer you a computer for twelve months for the price of nine. There’s also a monthly rate at which you can send it back whenever you like. If your experiment ends in June, the expensive rate costs you six months’ rent. The bargain costs you nine. Now suppose you have half a dozen other experiments waiting for the machine.

That offer is imaginary. To know what Anthropic could have saved we would need to know both how much of the year it could fill and when the cheaper machines could actually be delivered. A reservation for next year is of little help to a lab whose customers are waiting this afternoon. Anthropic expects to replace some of the expensive rentals as its dedicated facilities open.

Anthropic has already made an extraordinary bet on having work for those machines. [Counting agreements made after September](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm), it disclosed about \$900.9 billion of commitments, almost all for computing and infrastructure. Some extend to 2045. Of that total, **\$70.7 billion** was due in the twelve months after September 30, 2026. About \$4.2 billion of the nearer payments concerned arrangements subject to conditions or rights to cancel before they began.

How big a promise is that? Repeat the September quarter’s \$16.956 billion of sales four times and you get **\$67.824 billion**. A year of sales at that pace would be a little smaller than a year of payments already in prospect. It’s tempting to subtract the two and announce how much money the company will need to raise.

We’d be a long way from knowing. Sales could change quickly, and customers can pay in advance or long after the sale. Anthropic reported \$95.6 billion of cash and cash equivalents at September 30. It can also raise capital. Against that, it has salaries and plenty of other bills. Some of the commitments already buy the computing that will appear in the cost of doing business. Add the full payment schedule to a forecast of operating expenses and we could pay for the same machines twice on paper. I’d want a calendar showing when each check clears.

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

What do we do with the **52 cents per case**? Give the department 115 cases. At ten an hour they take eleven and a half hours of staff time. With the assistant, at eleven and a half an hour, they take ten. The department has found **90 minutes** worth as much as \$60.

Suppose the vendor gets 20 cents for every case and implementation and checking take another 10 cents. The 115 cases now carry a bill of \$34.50. How many minutes would the employer have to put to good use to pay it? At \$40 an hour, \$34.50 buys **51 minutes and 45 seconds**, or 57.5% of the time released.

A department with a queue stretching around the block might save all 90 minutes of paid overtime. It keeps \$25.50, about 22 cents per case. Save just 45 minutes and the employer loses \$4.50, about four cents a case. A department that must staff the night shift however seldom the phone rings may still have the same payroll. A customer might be delighted to have a problem settled sooner. The employer now has to decide what that’s worth. The vendor gets its 20 cents either way, until renewal.

Even that calculation assumes quality holds up. In the study, the least experienced workers gained substantially. Among the most experienced, the authors found small declines in measures of quality and customer satisfaction.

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

Follow one delivery. Suppose a machine due in January arrives in November. The supplier would like to be paid. If the machine goes straight to work, Oracle can start earning revenue sooner too. Only a small part of the price of the new machine will reach this quarter’s income statement as depreciation. A large part of its purchase price might leave the bank account before the quarter is out.

Oracle’s figures cover the whole company for the quarter ended November 30. Its **operating income** of \$7.43 billion is sales less the expenses assigned to that quarter, including depreciation. Take out interest expense, add other nonoperating income and allow for income taxes, and net income was \$4.96 billion.

To find **operating cash flow**, follow the payments. A customer billed in November who pays in January can contribute to November’s sales without putting any money in the bank that month. A customer who pays in advance can do the reverse. Starting from net income, Oracle adds back noncash expenses such as depreciation and accounts for these differences in timing and other adjustments. Operations generated \$6.407 billion in cash.

Now pay for the equipment and other capital purchases. Oracle subtracts \$30.825 billion of capital spending from that \$6.407 billion to get **free cash flow of minus \$24.418 billion**. Deliveries ahead of schedule moved some spending into this quarter. The company left its full-year capital spending forecast unchanged. An earlier opening could improve the return on a particular building even as the quarter’s free cash flow deteriorates. The accounts don’t tell us what the last computer installed in Abilene will earn.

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
