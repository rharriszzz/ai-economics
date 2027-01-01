# Can a satellite keep a 175 kW computer running?

[AI Economics](../README.md) · [Research guide](REFERENCES.md) · Revised 1 January 2027

A satellite that could see through clouds acquired a peculiar limitation in 2011. It could work only by daylight. The instrument on [NASA’s CloudSat](https://www.jpl.nasa.gov/news/cloudsat-exits-the-a-train/) was radar. It could illuminate the clouds with its own radio waves. What it needed from the Sun was electricity.

In April a battery problem left the spacecraft unable to supply enough current for all its systems in Earth’s shadow. The radar went silent. On [October 27 it came back to life](https://www.cloudsat.cira.colostate.edu/start-here), with orders to work only on the sunlit part of each orbit. [The mission lasted until 2024](https://www.jpl.nasa.gov/news/nasas-cloudsat-ends-mission-peering-into-the-heart-of-clouds/).

What did the scientists miss? A weather station on Macquarie Island in the Southern Ocean had a record of precipitation for every hour of the day. [Francisco Lang and colleagues](https://researchmgt.monash.edu/ws/portalfiles/portal/312394952/301436462_oa.pdf#page=9) took observations from 1998 to 2016 and asked what the island’s weather would have looked like to somebody sampling only at the hours of CloudSat’s passes. On average, more precipitation fell at night and in the early morning. The rate reached a low in the afternoon.

With both the afternoon and nighttime passes, the researchers estimated, the sampling schedule would have understated average daily precipitation by less than 1% over a year. With the afternoon pass alone it was about **9%**. That’s an estimate for one weather station. You could give the scientists twice as many afternoon observations there and they’d still miss the wet part of the day.

A computer operator has a freedom a weather scientist lacks. A document can wait until sunrise. The cloud that needed measuring at midnight will be gone. How much would it cost an operator to insist on working through the night?

## Why the battery needs a larger array

[SpaceX’s AI1 specifications](https://www.spacex.com/spacexai/starmind) list 175 kW average computing power and 250 kW peak. On the Solar tab the company gives 210 kW and 250 W per square metre. On the Thermal tab it lists a 160 m² liquid radiator. Try those figures on a circular dawn–dusk orbit 575 km up, inclined at 97.7° to the equator, within [one of the bands in the FCC order](https://eu-assets.contentstack.com/v3/assets/blt23eb5bbc4124baa6/bltf4cdf2af47159e12/6b071c5f5506bb38bca5b0ec/FCC_report_and_order_on_SpaceX_Starmind_AI_constellation_11-25-2026.pdf#page=2).

I take 210 kW as the usable total in sunlight and 160 m² as the footprint of a panel radiating from both faces. If 210 kW describes each of two wings, there is ample generation in this example. If 160 m² counts both emitting surfaces together, the cooling calculation changes drastically. The numbers below describe a test of those interpretations. They cannot settle how the flight hardware is built.

In a dawn–dusk orbit the spacecraft follows the boundary between night and day. For much of the year it can see the Sun all the way around. Earth’s tilt changes the angle between the orbital plane and the Sun with the seasons. Eventually even a spacecraft this high can slip behind the Earth.

Add 15 kW for pumps and other equipment to the computer’s 175 kW. That gives us a steady load of 190 kW. In this orbit the satellite would spend just 4.6% of the year in shadow. Even allowing for all those dark minutes the array generates an average of **200 kW**. Over the year there’s energy to spare.

Yet for **89 days** of that same year the satellite would have to slow down, draw on energy put away earlier in the season or find more power. A battery big enough to get through the longest night would barely get us started.

![The modeled array needs 190 kW outside eclipse season and peaks near 250 kW. A 210 kW array falls short for about 89 days.](sunlight.svg)

The longest eclipse lasts **21.18 minutes**. Start it with a full battery. An hour at 190 kW would take 190 kilowatt-hours of energy. In the time before sunrise the load draws 67.1. Now we have 74.99 minutes to refill the battery while continuing to run the computer.

| In one 96-minute orbit | Calculation | Result |
| --- | --- | ---: |
| Energy delivered in darkness | 190 kW for 21.18 minutes | 67.1 kWh |
| Energy put into storage | Allow 90% round-trip efficiency | 74.5 kWh |
| Charging power | Spread the refill over 74.99 minutes | 59.6 kW |
| Required solar output | 190 kW for work plus 59.6 kW for charging | **249.6 kW** |

The two figures near 250 kW have quite different meanings. The computer can draw that much at its peak. Here the array needs to supply almost that much while the computer is quietly drawing 175 kW.

The smaller array has just 20 kW left after daytime expenses. In 75 minutes that buys 25 kWh of charging, of which the battery can give back 22.5. We took out 67.1. Go around again and we’re another **44.6 kWh** in the hole.

A big enough battery really could carry energy from one season to another. Sum those deficits over the season, allowing for the shorter eclipses at either end. At full load the satellite would have to draw about **44,000 kWh** from its earlier savings, more than 650 times what it needs to get through a single night. There’s a good reason to look at the work schedule.

### Two ways to spend the same sunlight

Keep the smaller 210 kW array. One option is to slow the computer to **144.8 kW** all the way around the worst orbit. The lower daytime load leaves more power to charge the battery, and the lower nighttime load gives the battery less to do.

Another is to run at the full **175 kW** in sunlight and make the 22.5 kWh stretch through the eclipse. That supplies 63.7 kW for 21.18 minutes, of which 15 kW is already spoken for. The computer gets **48.7 kW** in shadow.

| Computer load | In sunlight | In shadow | Orbit average |
| --- | ---: | ---: | ---: |
| Steady service | 144.8 kW | 144.8 kW | 144.8 kW |
| Favor sunlight | 175.0 kW | 48.7 kW | 147.2 kW |

The second schedule gets slightly more computing energy because less electricity takes a lossy trip through the battery. But a customer expecting steady service might prefer the first by a wide margin. The comparison assumes a computer that can vary its load promptly. The number of answers per kilowatt-hour at each setting needs measuring.

## What does a square metre of radiator mean?

Say the owner wants to sell the same service round the clock and buys the larger array. Where does the extra energy go?

A computer on Earth can send warm air out of a vent. Our spacecraft has no outside air to warm up. Its panel sheds the heat as infrared light. The worst time for the radiator turns out to be **in sunlight**. Charging consumes 74.5 kWh to put back 67.1 kWh. Assign all that loss to charging and the panel must shed another 6 kW while the Sun is up. Almost all the 190 kW going to the computer and its support equipment ends up as heat too. That makes **196 kW** to dispose of.

A square metre of ideal black surface at 20°C emits 419 watts into cold space. That would give [the 20 kW example in Scott Manley’s video](https://www.youtube.com/watch?v=FlQYU3m1e80&t=145s) about 48 m² of emitting surface. With two exposed faces the plate need occupy only 24 m².

This resolves an apparent puzzle in [Starcloud chief executive Philip Johnston’s estimate](https://www.youtube.com/watch?v=94b6i5jI1nE&t=320s) of 800 watts per square metre at 50°C. An ideal surface at that temperature emits at most 618 watts per square metre *per face*. Eight hundred watts per square metre of two-sided panel is quite plausible.

A real radiator gives and receives heat. Suppose each face emits 90% as much infrared as a black surface and the panel, kept edge-on to the Sun, absorbs a total of 200 W/m² from its surroundings. A light-colored coating can reflect most of the sunlight bounced off Earth while absorbing much of Earth’s own infrared radiation. [NASA’s thermal guide](https://www.nasa.gov/smallsat-institute/sst-soa/thermal-control/) explains why those properties differ.

Watch the third column as the panel warms up. We’re looking for a way to dispose of 196 kW without buying another square metre of radiator.

| Effective panel temperature | Net watts per m² of panel | Heat shed by 160 m² | Panel needed for 196 kW |
| ---: | ---: | ---: | ---: |
| 50°C | 913 | 146 kW | 215 m² |
| 60°C | 1,057 | 169 kW | 185 m² |
| 70°C | 1,215 | 194 kW | 161 m² |
| 75°C | 1,300 | 208 kW | 151 m² |
| 80°C | 1,388 | 222 kW | 141 m² |

The heat emitted by a surface rises as the fourth power of its absolute temperature. Double the temperature in kelvins and it radiates sixteen times as much. Even the modest increase from 60°C to 75°C gets us comfortably over the line. The two-sided panel just manages at **70.6°C**. Give it only 160 m² of total emitting surface, represented here by a single face with the same total external heating, and the required temperature rises to **135.6°C**.

There is a further trap in those temperatures. A pump moves warm liquid from the computer to the panel. Without a heat pump, heat flows from a hotter chip into cooler liquid and on to a cooler radiator. If the far corners of a large panel stay cold, they contribute less than the area on a drawing might suggest.

[Redwire’s engineers modeled a 3.25 m square panel](https://rdw.com/wp-content/uploads/2026/05/RDW26-053-ODC-Power-Thermal-Study-White-Paper-R11-Digital.pdf#page=10) with heat pipes to spread the load. They counted both faces. Raising the load from 8 to 10 kW took the maximum temperature at the computer interface from 48°C to 66°C. Those are modeled temperatures where the computer meets the cooler. An 80°C *radiating surface* asks considerably more of the electronics behind it.

## Would it pay to build the extra array?

Return to the 210 kW array. Let the computer slow down in eclipse season, holding it at a steady speed within each orbit. Allow the radiator to reach 75°C. At year’s end the computer has had **96.9%** of the energy it would have used running flat out at 175 kW. The battery lets it recover some of the work it would have missed during the 4.6% of the year spent in darkness.

How much could the operator spend to get the missing 3.1% back? Consider a service that sells the same fraction of its computing capacity at every hour. Reduce the power by 10% for an hour and, by assumption, it loses 10% of that hour’s sales. A question that goes unanswered while the satellite is in shadow earns nothing later.

Take the [five-year cost comparison](README.md) and allow the same \$6.223 million in today’s money for the computer, spacecraft with its smaller array, launch and operations. Each of 72 graphics processors sells 80% of its hours, or 504,576 hours a year for the whole machine. Recover the cost in five annual payments at a 10% real return. At full power that works out to **\$3.253 per useful processor-hour**. With the smaller array the same bill is spread over fewer answers, raising the cost to **\$3.357**.

Restoring full power would let the operator sell 3.2% more answers than it does now. If customers will pay \$3.357, that allows an equal percentage increase in the budget, up to **\$199,000** in extra hardware and delivery costs. Would customers pay that? A competitor on Earth who buys electricity at seven cents a kilowatt-hour and pays for a building equipped to deliver this computer’s full 250 kW peak can match the work for \$3.337 an hour. At that price, even with all the lost output restored, there’s only **\$161,000** to spend. A competitor able to share the peak among several machines can already beat the satellite at full power.

Now give the operator exactly the same annual orders, all for documents due by the end of the year. The computer has 96.9% of its full output available to do work that takes only 80%. If the documents arrive in time and can wait their turn, the extra panels earn **nothing** from those orders.

## What if the computer sits on the Moon?

The worst eclipse above calls for **67.1 kWh** from storage. A single day without generation on the Moon would require **4,560 kWh** at the same load, about 68 times as much. Two days take 9,120 kWh. These are amounts delivered, before sizing for losses and reserves.

How much darkness to allow for depends on where the computer goes. [NASA’s south polar plans](https://www.nasa.gov/moonbase-systems/) describe a low Sun and shadows cast by terrain and even neighboring equipment. A buyer needs the lighting record for the actual site and a list of the jobs that absolutely have to go on in the dark.

Think of the scientists studying nineteen years of weather on Macquarie Island. They could wait until morning for a measurement to reach them. What they needed at night was for the radar to make it.

*Independent analysis by Richard Harris, prepared with AI assistance.*

<details>
<summary>Orbit geometry, assumptions and reproducible calculations</summary>

The [calculator](power.py) samples 3,650 equally spaced solar longitudes.
It assumes a spherical Earth, cylindrical shadow, an orbit plane following
the dawn–dusk line, perfectly tracking arrays, sufficient usable battery
capacity, and a steady computing load within each orbit capped at 175 kW.
The base service has no seasonal storage. The worst Sun elevation above the orbital
plane is 90° − 7.7° − 23.44° = 58.86°. The shadow cutoff is 66.5°.

Gross mean output is the sunlit fraction of the year times 210 kW. For
the seasonal test, each hour in shadow draws 190 kWh. Each hour in
sunlight replenishes 20 × 0.90 = 18 kWh of usable energy. Sum only the
orbits with a net deficit over a 365.25-day year. The total of 43,763 kWh
is the draw on an earlier reserve, before allowing for storage leakage,
any margin for a particular eclipse or equipment limits. The service
schedules instead assume the battery returns to its starting charge on
every orbit. Even perfect storage and no auxiliary load would require
224.4 kW in sunlight to support 175 kW on the shortest sunlit arc.

```text
R = 6,378.137 km              a = R + altitude
period = 2π √(a³ / 398600.4418) seconds
f = acos(√(1 − (R/a)²) / cos(Sun elevation)) / π
    or zero if the argument reaches or exceeds one
u = f / (1 − f)              η = round-trip efficiency
sunlit power = total load × (1 + u/η)
sunlit heat  = total load × (1 + u × (1/η − 1))
net radiator flux = faces × emissivity × σ × (panel °C + 273.15)⁴ − absorbed flux
```

For the daylight alternative alone, run at full load in sunlight. Multiply
the surplus after daytime loads by the sunlit hours and efficiency to get
energy available in eclipse. Divide by the hours in shadow and subtract
the auxiliary load. Charge only as far as the radiator allows and stop
at full storage for the coming eclipse. The annual figures use steady
service within each orbit.

The tighter limit on load wins each orbit. The calculation assigns all
electrical heat to the radiator. Absorbed heat is fixed even in shadow.
Actual orientation, obstruction, thermal storage, temperature gradients,
degradation and battery reserve margins need separate engineering checks.
The array powers the loads at its stated output after conversion. The
model assumes the array rejects its own unused solar heat separately.

At 250 W/m², full power takes roughly 999 m² of array, against 160 m² of radiator. The two systems cost the same if each square metre of cooling costs 6.24 times as much as a square metre of generation. The comparison has to include batteries, pumps, deployment and the cost of launching their mass. The largest part in a drawing need not be the most expensive.

The upgrade budgets use the original five-year economics with no permanent
loss. Multiply total discounted cost by `1 / 0.968985 − 1` for the first
budget. The second is the maximum build cost for the 250 kW ground case
less the original \$1.05 million build. Neither calculation prices new hardware.

```sh
python3 power.py
python3 power.py --auxiliary-kw 0 --efficiency 1
python3 power.py --faces 1
python3 power.py --solar-kw 250 --panel-c 70
python3 power.py --solar-kw 420 --panel-c 60
python3 economics.py --ground-capacity-kw 250
```

</details>
