# Can a satellite keep a 175 kW computer running?

[AI Economics](../README.md) · [Research guide](REFERENCES.md) · Revised 1 January 2027

In April 2011 a satellite that could see through clouds acquired a peculiar limitation. It could work only by daylight. The instrument on [NASA’s CloudSat](https://www.jpl.nasa.gov/news/cloudsat-exits-the-a-train/) was radar. It made its own illumination. What it needed from the Sun was electricity.

A battery problem had left the spacecraft unable to supply enough current for all its systems in Earth’s shadow. Engineers worked out how to resume observations on the sunlit part of each orbit. The price of recovery is visible in the [scientific record](https://www.cloudsat.cira.colostate.edu/start-here). After the change in 2011, all the profiles are daytime profiles. [The mission lasted until 2024](https://www.jpl.nasa.gov/news/nasas-cloudsat-ends-mission-peering-into-the-heart-of-clouds/).

A computer operator has a freedom a weather scientist lacks. A document can wait until sunrise. The cloud that needed measuring at midnight will be gone. How much would it cost an operator to insist on working through the night?

## Why the battery needs a larger array

[SpaceX’s AI1 specifications](https://www.spacex.com/spacexai/starmind) list 175 kW average computing power and 250 kW peak. On the Solar tab the company gives 210 kW and 250 W per square metre. On the Thermal tab it lists a 160 m² liquid radiator. Try those figures on a circular dawn–dusk orbit 575 km up, inclined at 97.7° to the equator, within [one of the bands in the FCC order](https://eu-assets.contentstack.com/v3/assets/blt23eb5bbc4124baa6/bltf4cdf2af47159e12/6b071c5f5506bb38bca5b0ec/FCC_report_and_order_on_SpaceX_Starmind_AI_constellation_11-25-2026.pdf#page=2).

I take 210 kW as the usable total in sunlight and 160 m² as the footprint of a panel radiating from both faces. If 210 kW describes each of two wings, there is ample generation in this example. If 160 m² counts both emitting surfaces together, the cooling calculation changes drastically. The numbers below describe a test of those interpretations. They cannot settle how the flight hardware is built.

In a dawn–dusk orbit the spacecraft follows the boundary between night and day. For much of the year it can see the Sun all the way around. Earth’s tilt changes the angle between the orbital plane and the Sun with the seasons. Eventually even a spacecraft this high can slip behind the Earth.

![The modeled array needs 190 kW outside eclipse season and peaks near 250 kW. A 210 kW array falls short for about 89 days.](sunlight.svg)

The longest eclipse in the example lasts **21.18 minutes**. That leaves **74.99 minutes** to run the computer and pay back everything borrowed from the battery. Add 15 kW for pumps and other equipment to the computer’s 175 kW. The load is 190 kW.

| In one 96-minute orbit | Calculation | Result |
| --- | --- | ---: |
| Energy delivered in darkness | 190 kW for 21.18 minutes | 67.1 kWh |
| Energy put into storage | Allow 90% round-trip efficiency | 74.5 kWh |
| Charging power | Spread the refill over 74.99 minutes | 59.6 kW |
| Required solar output | 190 kW for work plus 59.6 kW for charging | **249.6 kW** |

A larger battery can get the computer through a longer night. It cannot make up an energy deficit that repeats every orbit. Even perfect storage and no auxiliary load would require 224.4 kW in sunlight to support 175 kW continuously that day.

The near coincidence of the **250 kW computer peak** and **250 kW solar requirement** is accidental. Running the computer at its peak for long periods would require a new calculation.

### Two ways to spend the same sunlight

Keep the smaller 210 kW array. One option is to slow the computer to **144.8 kW** all the way around the worst orbit. The lower daytime load leaves more power to charge the battery, and the lower nighttime load gives the battery less to do.

Another is to run at the full **175 kW** in sunlight. That leaves 20 kW for charging, enough for the battery to deliver 22.5 kWh in darkness. Over 21.18 minutes that supplies 63.7 kW, of which 15 kW is already spoken for. The computer gets **48.7 kW** in shadow.

| Computer load | In sunlight | In shadow | Orbit average |
| --- | ---: | ---: | ---: |
| Steady service | 144.8 kW | 144.8 kW | 144.8 kW |
| Favor sunlight | 175.0 kW | 48.7 kW | 147.2 kW |

The second schedule gets slightly more computing energy because less electricity takes a lossy trip through the battery. But a customer expecting steady service might prefer the first by a wide margin. The comparison assumes a computer that can vary its load promptly. The number of answers per kilowatt-hour at each setting needs measuring.

## What does a square metre of radiator mean?

The largest heat load in the continuous full-power case occurs **in sunlight**. Charging consumes 74.5 kWh to put back 67.1 kWh. Assign all that loss to charging and the panel must shed another 6 kW while the Sun is up. Almost all the 190 kW going to the computer and its support equipment ends up as heat too. That makes **196 kW** to dispose of.

A square metre of ideal black surface at 20°C emits 419 watts into cold space. That would give [Scott Manley’s 20 kW example](https://www.youtube.com/watch?v=FlQYU3m1e80&t=145s) about 48 m² of emitting surface. With two exposed faces the plate need occupy only 24 m².

This resolves an apparent puzzle in [Starcloud chief executive Philip Johnston’s estimate](https://www.youtube.com/watch?v=94b6i5jI1nE&t=320s) of 800 watts per square metre at 50°C. An ideal surface at that temperature emits at most 618 watts per square metre *per face*. Eight hundred watts per square metre of two-sided panel is quite plausible.

A real radiator both gives and receives. Suppose each face emits 90% as much infrared as a black surface and the panel, kept edge-on to the Sun, absorbs a total of 200 W/m² from its surroundings. A light-colored coating can reflect most of the sunlight bounced off Earth while absorbing much of Earth’s own infrared radiation. [NASA’s thermal guide](https://www.nasa.gov/smallsat-institute/sst-soa/thermal-control/) explains why those properties differ.

| Effective panel temperature | Net watts per m² of panel | Heat shed by 160 m² | Panel needed for 196 kW |
| ---: | ---: | ---: | ---: |
| 50°C | 913 | 146 kW | 215 m² |
| 60°C | 1,057 | 169 kW | 185 m² |
| 70°C | 1,215 | 194 kW | 161 m² |
| 75°C | 1,300 | 208 kW | 151 m² |
| 80°C | 1,388 | 222 kW | 141 m² |

Radiation rises with the fourth power of absolute temperature. The two-sided panel just manages at **70.6°C**. Give it only 160 m² of total emitting surface, represented here by a single face with the same total external heating, and the required temperature rises to **135.6°C**.

There is a further trap in those temperatures. A pump moves warm liquid from the computer to the panel. Without a heat pump, heat flows from a hotter chip into cooler liquid and on to a cooler radiator. If the far corners of a large panel stay cold, they contribute less than the area on a drawing might suggest.

[Redwire’s engineers modeled a 3.25 m square panel](https://rdw.com/wp-content/uploads/2026/05/RDW26-053-ODC-Power-Thermal-Study-White-Paper-R11-Digital.pdf#page=10) with heat pipes to spread the load. They counted both faces. Raising the load from 8 to 10 kW took the maximum temperature at the computer interface from 48°C to 66°C. Those are modeled temperatures where the computer meets the cooler. An 80°C *radiating surface* asks considerably more of the electronics behind it.

## Would it pay to build the extra array?

The 210 kW array falls short for about 89 days a year. With steady service within each orbit and the panel limited to 75°C, it delivers **96.9%** of the annual computing energy a continuous 175 kW service would have used. Earth’s shadow takes 4.6% of the time. The battery buys some of it back.

Suppose sales fall in proportion to computing energy. At the \$6.223 million discounted mission cost in the [original example](README.md), an hour of useful output rises from \$3.253 to **\$3.357**. Restoring all the lost hours is worth up to **\$199,000** in extra cost at that price. A ground operator reserving the full 250 kW peak can supply the work for \$3.337 an hour. Matching that competing offer leaves **\$161,000** to pay for the larger array and its delivery. A ground operator sharing peak capacity is cheaper already.

Now suppose the operator can postpone every job and would have sold only 80% of all hours. In a year with 96.9% of the energy available, there may be room for all the paying work. Then the extra panels earn nothing from those orders. The difference between a batch that can wait and a service that must respond now could pay for a good deal of hardware.

At 250 W/m², full power takes roughly 999 m² of array, against 160 m² of radiator. The two systems cost the same if each square metre of cooling costs 6.24 times as much as a square metre of generation. The comparison has to include batteries, pumps, deployment and the cost of launching their mass. The largest part in a drawing need not be the most expensive.

## What if the computer sits on the Moon?

The worst eclipse above calls for **67.1 kWh** from storage. A single day without generation on the Moon would require **4,560 kWh** at the same load, about 68 times as much. Two days take 9,120 kWh. These are amounts delivered, before sizing for losses and reserves.

The duration is a choice for the calculation. [NASA’s south polar plans](https://www.nasa.gov/moonbase-systems/) describe a low Sun and shadows cast by terrain and even neighboring equipment. A buyer needs the lighting record for the actual site. CloudSat’s engineers could turn off the radar in shadow. A lunar base could postpone a week’s worth of image processing. What would it have to keep running even on the darkest day?

*Independent analysis by Richard Harris, prepared with AI assistance.*

<details>
<summary>Orbit geometry, assumptions and reproducible calculations</summary>

The [calculator](power.py) samples 3,650 equally spaced solar longitudes.
It assumes a spherical Earth, cylindrical shadow, an orbit plane following
the dawn–dusk line, perfectly tracking arrays, sufficient usable battery
capacity, and a steady computing load within each orbit capped at 175 kW.
There is no seasonal storage. The worst Sun elevation above the orbital
plane is 90° − 7.7° − 23.44° = 58.86°. The shadow cutoff is 66.5°.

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
