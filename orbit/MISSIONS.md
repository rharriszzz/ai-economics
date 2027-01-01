# What should an orbital computer observe?

[AI Economics](../README.md) · [Research guide](REFERENCES.md) · Revised 1 January 2027

On the evening of October 23, 2019, an infrared camera about 32 km from the origin of California’s Kincade Fire recorded a glow. Fifty-two seconds later a weather satellite had a picture in which researchers could make out a hot spot. It sounds like a remarkably fast alarm. By the time NOAA’s fire detection system flagged it, firefighters had already been dispatched.

[Todd Lindley and colleagues](https://repository.library.noaa.gov/view/noaa/29502/noaa_29502_DS1.pdf#page=4) put the ground camera and the GOES-17 satellite on the same clock. A separate [CAL FIRE incident report](https://lessonslearned-prod-media-bucket.s3.us-gov-west-1.amazonaws.com/s3fs-public/irdoc/Green_Sheet%20_Kincade_Fire_Shelter_Deployment.pdf#page=7) gives the dispatch time. All four times are Pacific daylight time.

| Time that evening | What the records show |
| --- | --- |
| 9:20:09 | First near-infrared glow on the ground camera. The exact instant of ignition is unknown. |
| 9:21:01 | A brightening visible in the satellite image on later inspection. |
| About 9:24 | The St. Helena command center dispatched a response. |
| About 9:26 | The operational fire product registered a detection. |

The researchers give two times for that last event, 9:26:19 in table 1 and 9:26:57 in the text. Either puts it after dispatch. Neither time tells us when a person saw the result. The paper reports that [the fire data generally took about three minutes](https://repository.library.noaa.gov/view/noaa/29502/noaa_29502_DS1.pdf#page=2) to reach the weather service’s display system, compared with about 25 seconds for the underlying one-minute images. What prompted the dispatch is a separate question.

GOES-17 could take pictures of the area once a minute. The operational fire product used a wider view updated every five minutes. When researchers went back and ran the algorithm on the one-minute data, it registered the fire at **9:24:57**. They could improve the answer without improving the computer, just by letting it see more of the pictures the satellite was already taking.

Suppose we could put a computer beside the camera and have it send a message the instant it was sure. How late could that message arrive and still be useful?

## Which side of the ridge?

On February 13, 2024, lightning probably started the [Bellfield fire in Victoria, Australia](https://www.ffm.vic.gov.au/__data/assets/pdf_file/0030/786180/major-fires-across-western-victoria-2023-24.pdf#page=16), at 10:11 in the morning. Somebody called the emergency number at 11:20 to report smoke. At 11:45 a radio report suggested it might be coming from the west side of a ridge. An observer flying over the ridge at noon confirmed the location.

That makes about 69 minutes from probable ignition to the first report and **40 more minutes to establish where the fire was**. The weather satellite was looking every ten minutes. Its first heat signature came at 1:50 in the afternoon, even before allowing for the time it took to process the picture.

A satellite that could have supplied reliable coordinates at 11:50 would have lost the race to the first alarm by half an hour and still beaten the aircraft by ten minutes. Could a sharper image have shown a fire that small? It would be worth finding out before paying for more frequent views from the same instrument.

## What the Swedish dispatchers received

Sometimes the satellite has the field to itself. On May 27, 2023, a satellite detected a fire in Gävle municipality at 02:00. At 02:22, on receipt of an alert from SOS Alarm, the local rescue service sent help. The firefighters found a fire measuring about 300 by 50 metres and called for reinforcements. They estimated that the satellite had brought detection forward by an hour and a half to two hours. [Sweden’s account of the incident](https://forest-fire.emergency.copernicus.eu/effis/reports-and-publications/annual-fire-reports/Annual_Report_2023.pdf#page=118) gives a 22-minute interval we can measure and a much larger saving we can only estimate.

[Adam Dybbroe and colleagues](https://doi.org/10.1016/j.pyro.2026.100004) followed detections in Sweden from 2022 through 2024. For one comparison they took just the wildfires that the satellites had seen and the rescue services had responded to. In **29%** of those cases the center heard from the satellite system first. The fraction tells us nothing about the fires the satellites missed. Even when a caller won the race, good coordinates could help a crew find the fire.

What would we buy if we wanted to make that service faster? The Swedish researchers had timing records going back to June 2020. The average interval from observation to alarm through the end of 2024 was just under **17 minutes**. More than four fifths went into turning the instrument readings into calibrated measurements located on a map. The search for fire came afterwards. Even an instantaneous search would have saved very little of that quarter-hour.

It is worth getting the map right. In 2022 a geographical filter caught **1,409 detections** at a single steelworks in Luleå. Investigators ruled out fire in **74 of the 627** distinct events that passed the filters in the three-year study. Reflected sunlight accounted for 50 and hot industrial sites for 24. Another 11% of the events remained unexplained. A real source of heat can make a perfectly useless call to the fire department.

<details>
<summary>How long does it take a person to check an alert?</summary>

Start the clock at ignition. There is a wait until the fire is visible to an instrument looking in the right place. Then come preparing the data, detecting the hot spot, getting the message out and checking whether anyone should act. In a [NOAA exercise](https://repository.library.noaa.gov/view/noaa/70901/noaa_70901_DS1.pdf#page=25) meteorologists checked candidate fires against the underlying imagery before passing verified detections to land managers. How long might that last check take?

One clue comes from a competitor on the ground. Pano AI uses cameras to watch for smoke and has an analyst check a suspected fire before alerting emergency services. [John Gale of Pano told Congress](https://docs.house.gov/meetings/SY/SY00/20260915/119556/HHRG-119-SY00-Wstate-GaleJ-20260915.pdf#page=3) that customers reported an average of three to three and a half minutes from detection to alert. That interval includes the check. It leaves out the wait for smoke to rise into view. We cannot add it to the Swedish average or tell from the two numbers which service would spot a given fire first.

</details>

## Buy a faster computer or another look?

Take round numbers from the Swedish study. If preparing the data takes 80% of 17 minutes, doing that part twice as fast saves **6.8 minutes**. Could a second satellite save more time?

Suppose a region comes into clear view once an hour. Fires start at random, are visible immediately and stay visible. A fire that starts just after the satellite passes will wait almost an hour. The average wait is half an hour. Send a second satellite along half an hour behind the first and the average wait falls to fifteen minutes.

Now suppose the second satellite follows the first by just five minutes. The fire service still gets two pictures an hour. How different can the result be?

| Illustrative service | Wait for a view | View to message | Mean time before review |
| --- | ---: | ---: | ---: |
| One view on the hour | 30 min | 17 min | 47 min |
| Same view, faster preparation | 30 min | 10.2 min | 40.2 min |
| Views on the hour and half hour | 15 min | 17 min | 32 min |
| Views on the hour and five past | 25.4 min | 17 min | 42.4 min |

Look at the last schedule from the fire’s point of view. The long gap lasts 55 minutes, so we’d expect eleven fires out of twelve to start in it. Those fires have a mean wait of 27½ minutes. Only one in twelve gets the benefit of the short gap, where the wait averages two and a half minutes. Put them together and we’re up to **25.4 minutes**. The second satellite saves less than five minutes. The faster computer wins.

Even a perfectly placed second view is worth less when the first satellite can already look often. At five-minute intervals an extra view halfway between saves just 75 seconds. Splitting a gap of 27.2 minutes exactly in half saves the same 6.8 minutes as the faster computer. This is a comparison of time saved. A purchase decision would also need prices, the probability of seeing anything at all and the time needed to verify the alarm.

## First choice for a 575 km dawn–dusk satellite

Suppose the computer is already going up. What would I put beside it? In an orbit 575 kilometres above Earth, crossing the equator at dawn and dusk, I would give a thermal infrared imager priority over computing jobs that can wait. A [Canadian study of what fire managers need](https://www.mdpi.com/1424-8220/20/18/5081) puts particular value on late afternoon, when burning often peaks. A spacecraft that crosses the equator near six in the evening has an attraction here. Even if the fire has been reported, its extent and intensity may be changing fast.

A 96-minute orbit does not mean a 96-minute revisit. Earth turns beneath the satellite. A sensor with a narrow field of view may miss a particular valley on many successive passes. Clouds can spoil the one pass that matters. A geostationary weather satellite keeps roughly the same continent in sight. [GOES can scan selected areas every 30–60 seconds](https://www.nesdis.noaa.gov/our-satellites/currently-flying/goes-east-west/advanced-baseline-imager-abi). At that distance a small fire can occupy a tiny fraction of a pixel.

### How much computer would fly?

[Rötzer and colleagues, table 5](https://arxiv.org/pdf/2605.06273#page=12), report 65 milliseconds for one model and 141 for a more accurate variant on a batch of eight small image tiles. Their system specifies a Jetson processor in 10 W mode. The objective of less than ten minutes runs from overpass to communication of the event. A batch timing covers only one part of one scene. It does not measure delivery, and the Swedish system uses a different instrument and processing chain.

I would fly the small processor first. Send coordinates, time, confidence and an image crop over the quickest available link. Keep the original data for checking. Even if the satellite’s bigger computer is busy with customers, a new fire need never wait for somebody’s text job to finish.

## What changes with the orbit?

The catch in hanging a camera on a large computing satellite is that the photographer and the computer operator may have quite different ideas about what time of day to be there.

Take a machine the size of [SpaceX’s proposed AI1](https://www.spacex.com/spacexai/starmind). Imagine 175 kW of computers with another 15 kW for the spacecraft. Give the vehicle a solar array that delivers 250 kW in sunlight. When the orbit carries it into Earth’s shadow a battery takes over. Of every ten kilowatt-hours used to charge it, nine come back. At dawn the array has to run the whole business and replace what was taken out at night.

Now add a camera and its electronics, drawing one kilowatt. Even on the longest night of the year in our dawn–dusk orbit, the computer’s power budget falls only from 175 to **174.3 kW**. For most of the year there’s room to spare.

[Sentinel-2](https://sentiwiki.copernicus.eu/web/s2-mission) crosses southbound at 10:30 in the morning for illumination and cloud conditions. Give our photographer that crossing time while keeping the altitude at 575 km. The longest night grows from 21 minutes to 35. There’s more to put back in the battery and less time to do it. With the same array, the computer is down to **137 kW** on that orbit.

To see the difference over a year, suppose each of 72 graphics processors could sell 80% of its hours at \$3.50. That’s 504,576 hours a year between them. Let sales fall in proportion to the computing energy lost, with no way to catch up later. In the dawn–dusk orbit the camera costs a little over **\$200 a year** in forgone sales. In the morning orbit the computer gets just 78.9% of its target energy. Relative to full service the shortfall is about **\$373,000 a year**. Almost all of that difference is the cost of being in the right place for the picture. A queue of jobs that could wait for otherwise idle hours would soften the loss.

### Generation and storage

Supporting both jobs through the longest night would take 111 kWh from the battery in the morning orbit, up from 67 kWh at dawn and dusk. To recharge it in time the morning design needs about 62 kW more sunlit generation, or 248 m² of array at an assumed 250 W/m². A continuous source could fill the same gap with about 38 kW because it works in shadow too. At 25% conversion efficiency, however, that generator alone would have to dispose of 114 kW of waste heat in addition to the heat coming from the computer. For a first design I would add solar area and storage or cut interruptible processing.

<details>
<summary>Compare the camera, a radar and a satellite above a fixed longitude</summary>

Fit tracking solar arrays, enough storage and a 160 m² radiator operating at 75°C on both faces. The middle columns show what full operation would require on the worst orbit. The last shows how much computing the 250 kW array can sustain then.

| Orbit and load | Shadow (min) | Solar (kW) | Battery (kWh) | IT (kW) |
| --- | ---: | ---: | ---: | ---: |
| 575 km dawn–dusk, no instrument | 21.2 | 249.6 | 67.1 | 175.0 |
| Same orbit, 1 kW imager | 21.2 | 250.9 | 67.4 | 174.3 |
| 693 km dawn–dusk, 3.87 kW radar | 18.9 | 245.1 | 61.2 | 175.0 |
| 575 km morning, 1 kW imager | 34.9 | 312.0 | 111.2 | 137.0 |
| 786 km morning, 1 kW imager | 34.4 | 301.4 | 109.6 | 142.4 |
| Geostationary, 1 kW imager | 72 | 202.2 | 229.2 | 175.0 |

The 1 kW allowance covers a hypothetical instrument and its electronics. [Sentinel-1](https://sentiwiki.copernicus.eu/web/s1-mission) supplied the radar orbit and 3.87 kW electrical draw in one imaging mode. Running it continuously is a stress test. Half an hour in that mode uses 1.94 kWh.

The [longest geostationary eclipse](https://www.nesdis.noaa.gov/our-satellites/currently-flying/goes-east-west/goes-eclipse-schedule) in the table needs the biggest battery but leaves most of a day to refill it. The low morning orbit has to do the job again about every hour and a half.

</details>

## First choice for a computer shared across instruments

There’s another way to let the photographer choose the orbit. Leave the big computer where it gets the sunshine and send it the pictures. The case for doing that gets more interesting when the pictures come from several cameras.

Take a flood map. What has changed since yesterday? A radar image, an earlier view of dry land and an optical picture taken when the clouds clear could come from three spacecraft. A shared computer has a job if it can assemble and compare those observations faster than the team on Earth.

In [DLR’s EO-ALERT laboratory tests](https://elib.dlr.de/188283/1/SO6P1P_DLR_Demonstrating_a_SAR_Satellite_Onboard_Processing-Breit-Helko.pdf#page=6), forming a radar image averaged 3.7 seconds. Finding ships took another 16 seconds on average. The team detected 18 of 21 ships in its test scenes. The three it missed were at most 21 metres long. The result shows how quickly a radar return can become a useful message and what can be lost in the process. Flood boundaries would need a test of their own.

Where should we keep yesterday’s picture? There’s a case for leaving it on Earth. [ESA relayed Sentinel-1 pictures by laser](https://www.esa.int/Newsroom/Press_Releases/Europe_s_SpaceDataHighway_relays_first_Sentinel-1_images_via_laser). Once a good route to Earth exists, the best place to combine images may be a ground archive that already holds yesterday’s map.

## What would a camera near the Moon send?

[SpaceX’s Lunarlink application](https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/3866ecc03ba957507491fcc964e45a2c#page=3) describes up to ten satellites less than 300 km above the Moon devoted to high-resolution imaging. I would test a map of changes near a landing site. A small picture showing new debris could be useful before the full frame arrives.

A 100-megabyte picture contains 800 megabits. At 100 megabits a second it takes eight seconds to send the whole thing and 0.08 seconds to send a one-megabyte detail. Both signals travel the same distance. The computer beside the camera has **7.92 seconds** to spend finding and cutting out the relevant detail before its lead disappears. If a reviewer always asks for the whole image, sending it promptly may be the quickest route to a decision. [Firefly and Starcloud](https://fireflyspace.com/news/firefly-aerospace-signs-starcloud-as-commercial-customer-demonstrating-data-center-capabilities-around-the-moon/) plan a separate experiment processing images aboard Elytra in lunar orbit.

What counts as the relevant detail? For the crew in Victoria a picture of smoke might have added very little. A few numbers giving the latitude and longitude of its source could have been worth a great deal. I’d ask the people ordering the camera and the computer to go back to the forty minutes between the first call at Bellfield and the aircraft crossing the ridge. What could they have told the crew while it was still trying to find the fire?

*Independent analysis by Richard Harris, prepared with AI assistance.*

<!-- interactive -->

## Reproduction

<details>
<summary>From ignition to a message, and from an orbit to a power budget</summary>

The timing comparison in `alert_times` uses a uniform ignition time in an
observation gap of T minutes. The mean wait is T/2. With an extra view in
the middle it is T/4. Saving half the time on a fraction p of an M-minute
processing chain saves pM/2. The two improvements tie at T = 2pM. Add
the same review time to each option. [Image transfer times](latency.py)
use decimal units and the same propagation delay in both cases.

For unequal gaps, weight each half-gap by its share of a cycle. In
`mean_wait(5, 55)` the wait is (5² + 55²) / (2 × 60) minutes. The
[Bellfield incident chronology](https://www.ffm.vic.gov.au/__data/assets/file/0030/786180/major-fires-across-western-victoria-2023-24.pdf#page=16) is in box 4 of the Victorian report.
The two annual sales examples multiply the fraction of computing
energy lost relative to full service by 72 × 8,760 × 0.80 × \$3.50.

Run [`python3 observation_power.py`](observation_power.py) from the `orbit` directory. The script extends the [Part 2 model](POWER.md) using the dot product of the orbit normal and the Sun direction. The two low-orbit crossing times refer to the 18:00 and 22:30 ascending nodes. The second crosses southbound at 10:30. The calculation samples 3,650 solar longitudes with a circular orbit, cylindrical shadow and constant local solar crossing time. It omits reserves, degradation, seasonal changes in solar intensity, time-varying pointing and orbital perturbations. The original 200 W/m² absorbed heat allowance is held fixed. A colder detector may need a dedicated cooling loop regardless of total heat rejection.

</details>
