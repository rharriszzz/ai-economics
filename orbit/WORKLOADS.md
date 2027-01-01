# Would satellites train AI models or answer questions?

[AI Economics](../README.md) · [Research guide](REFERENCES.md) · Revised 1 January 2027

One satellite learned to point itself at the Moon. Another wrote a haiku.

The poem came from [Google’s Gemma 4](https://blog.google/innovation-and-ai/models-and-research/google-research/project-suncatcher-satellite-response/), in reply to a prompt sent up from Earth. The answer came down as the satellite passed Svalbard. The more unusual feat of machine learning may have been the pointing.

[Elena Sorina Lupu and colleagues](https://arxiv.org/html/2610.19122v1) picked 40 pictures of the Moon taken by their little spacecraft. They included different phases and even some overexposed pictures. People on Earth marked where the Moon was and sent the labels back. The spacecraft already had a model aboard. It spent about 13 minutes learning from the pictures in two sessions. For the second session it had to start from the work it had saved in orbit. Then it used its camera to find the Moon and turned toward it.

Both training and answering questions have flown. Yet if I had to sell computer time in orbit, **I’d start with independent requests that can wait**. A batch of documents to process by morning would do nicely. So might a job for a laboratory training a new model. It depends on which part of the training the lab wants done.

Follow a language model through three jobs. Each time, the question for the operator is who has to wait for whom.

## 1. Ask a question

Give a satellite a trained language model that fits on its own computer. Suppose a request consists of 8 kilobytes of text and the answer takes 4. Even at a hundred requests a second the traffic comes to just **6.4 megabits a second up and 3.2 down**. Getting a connection when the customer wants one, and producing the answers fast enough, are separate accomplishments.

Now the customer sends a second message.

> Make it shorter.

By the time those three words arrive, the satellite that wrote the first answer may have moved out of sight. What does the next one need in order to oblige?

One obvious answer is a copy of the conversation. The new computer could read the whole thing from the beginning and get on with the edit. That’s quite a lot of wasted effort if the first computer has just finished reading a long report. A language model keeps some of the arithmetic it did on each little piece of text, or token, so that it can refer back as it writes. Could the first satellite pass along its notes?

The notes have two parts. When the model writes another token, it compares what it’s looking for with a set of *keys* from earlier tokens. A close match gives the associated *values* more influence on the result. The model does this over and over again at different stages of the calculation. Keeping the keys and values handy saves having to work them out again. This is the *key-value cache*.

Consider the 70-billion-parameter version of [Meta’s Llama 3](https://arxiv.org/pdf/2407.21783#page=7). For each token, each of 80 layers keeps eight pairs of lists, a key and a value, with 128 numbers apiece. Allow two bytes per number. That’s 327,680 bytes per token. After 8,192 tokens the computer has **2.68 gigabytes** of notes about the conversation.

If the next satellite has the same model and wants those notes intact, copying them takes 215 milliseconds at a usable 100 gigabits per second. At 100 megabits per second it takes **over three and a half minutes**. Sending the text again and paying a second computer to reread it starts to look quite attractive. On the fast link the choice turns on whether the second computer can do that reading in less than 215 milliseconds. Compressing the notes, moving them in advance or routing the question back to the original computer would change the bargain.

[AsterMind’s designers](https://arxiv.org/pdf/2611.35599#page=21) tried three ways of assigning a day’s requests in a simulation. Compared with taking the route to the least busy group, one request from Guangzhou took an extra 27 milliseconds to reach the group of satellites that had handled the conversation so far. That group could pick up where it left off, with notes on 1,920 tokens. It got the first token of the answer back **26 milliseconds earlier**.

Suppose you’re watching the reply appear on your screen. Would you rather have the first word sooner or the whole paragraph sooner?

| Where to send the request | Typical start | Slow start, 99th percentile | Typical finish |
| --- | ---: | ---: | ---: |
| Nearest available group | 120 ms | 639 ms | 5.44 s |
| Same group throughout a conversation | 121 ms | 359 ms | 4.75 s |
| Least busy group | 163 ms | 387 ms | 3.79 s |

The typical times are medians. A reader watching the first word appear might scarcely distinguish the first two policies. Among the slowest starts, keeping a conversation together helped a great deal. It let 98% of follow-up requests reuse earlier work. The least busy group managed that trick only 7.6% of the time, yet **it had the shortest median time to finish**. An idle computer can be worth more than a good memory.

<details>
<summary id="what-if-the-user-is-on-the-moon">What if the reader is on the Moon?</summary>

For a [rover on the Moon](LUNARLINK.md#which-decisions-can-wait-for-earth), even a perfect memory on Earth leaves a wait of about 2.56 seconds for a question and reply at the average distance. A computer aboard the rover could take two whole seconds longer to think and still answer first.

</details>

## 2. Generate answers that help train the next model

A lab sends thousands of math problems to independent workers. They try solutions. The lab scores the attempts and uses the results to improve the model. [NVIDIA describes such a division of labor](https://docs.nvidia.com/nemotron/latest/nemotron/super3/rl/rlvr.html). Suppose the workers generating solutions are in orbit and the lab updates the model on Earth.

The workers can go for long stretches without knowing what any of the others are doing. A problem arises when the lab says it’s time for everybody to try again with the improved model.

A model is specified by a great many numbers, its parameters. At two bytes apiece, a round 70 billion of them make **140 GB**. Give a worker a connection carrying 100 gigabits a second and it can receive the new model in **11.2 seconds**.

Now stand at the lab’s end of the connection. If the lab has just one such link and has promised a separate copy to each of 200 workers, it has 28 terabytes to deliver. That takes **37 minutes and 20 seconds**. A lab updating the model every ten minutes would fall hopelessly behind.

A satellite that already has a copy could pass it on. A transmitter might reach many receivers at once. Perhaps only a small part of the model has changed. To give the proposal a good chance, suppose every worker can get a complete update in those 11.2 seconds and has to stop work only while it arrives.

What will that pause cost? Give the satellite a small advantage to start with. Suppose the computer averages 175 kW and sometimes draws 250. Give both operators five years to pay for the equipment and enough customers to sell 80% of its time. In a case where the ground operator has to build for the full peak, the extra cost of electrical equipment makes a useful processor-hour dearer on Earth, \$3.337 against \$3.253 in orbit, before any pauses. A useful hour buys as many good solutions as one healthy graphics processor produces in an hour. Suppose the ground operator can arrange for the change of model to take place while the computer is busy with other work.

| Time between starts of updates | Extra time lost in orbit | Orbital cost per useful hour |
| --- | ---: | ---: |
| Updates hidden by other work | 0% | \$3.25 |
| 10 minutes | 1.87% | \$3.32 |
| 1 minute | 18.67% | \$4.00 |

The spacecraft costs much the same whether the workers are busy or waiting. A saving of just over eight cents on \$3.337 buys about 2.5% of an hour of idleness. In ten minutes the satellite can afford **15.1 seconds**. An 11.2-second interruption fits, with just under four seconds to spare. Ask for full updates more often than once every **7 minutes 25 seconds** and the advantage goes to Earth.

A second copy of the model in memory could let a worker carry on with the old one while the new one arrives. What counts then is how many of the old answers the lab will still accept. A saving in idle time is worth little if the lab throws away the work. And if the terrestrial operator can get away with reserving just 175 kW, Earth is cheaper even with every update hidden.

<details>
<summary>Why give the satellite an eight-cent advantage?</summary>

This is the more favorable of [two comparisons with a terrestrial data center](README.md). Both operators buy a \$4.375 million computer with 72 processors, sell 80% of the hours for five years, allow \$35,000 a year for operations and require a 10% real return. The orbital operator pays \$1.05 million for a spacecraft and \$665,000 for launch. The ground operator pays seven cents per kWh on an average 175 kW of computing plus 15% for cooling and other loads.

The ground operator also reserves the full 250 kW the computer might draw. At \$11,300 per kW of construction recovered over fifteen years, that’s an expensive precaution. If the operator can share equipment and charge this tenant only for the 175 kW average, the ground cost falls to \$3.12 an hour. The orbital advantage disappears.

</details>

## 3. Update the model together

Suppose the lab offers to rent the same 200 computers for the job it kept on Earth. This time all 200 are jointly teaching the model. Give each the same starting model and a different 20,000 tokens to learn from. Together they’ve seen four million tokens. Each needs to know what the other 199 learned before they all take the next step.

A worker can report how a small change to each parameter would affect its errors on the text it just saw. These numbers, the *gradients*, take up as much room as the model in our example. The workers need the sum of their reports. One way to get it would be for every computer to send its entire 140 GB report to each of the other 199. That’s nearly 28 terabytes leaving each machine. There’s a clever way to save 99% of that traffic.

Arrange the computers in a ring. Divide each report into 200 parcels of 700 megabytes each. Follow the parcel for the first set of parameters. The first computer hands it to its neighbor, who adds in its own figures for those parameters and passes the running total along. After 199 handoffs the last computer has the sum for that parcel.

Meanwhile the other 199 parcels have made the same journey, each starting at a different computer. Each computer now holds a different piece of the answer. Send the completed parcels around once more, this time copying them as they pass, and everybody has the whole answer.

This way of adding and circulating the results is called a *ring all-reduce*. Each machine has sent 199 parcels on the first circuit and 199 more on the second. At 700 megabytes apiece that comes to **278.6 GB**, with just as much coming in.

That’s only about twice the size of the update the satellite could just afford every seven and a half minutes. The trouble is that this one falls due **several times a second** if the processors are to keep up their pace.

Assume each worker can sustain 36 million billion arithmetic operations a second. At [roughly six operations per parameter per token](https://arxiv.org/pdf/2001.08361#page=7), the computation takes 0.233 seconds. To move 278.6 GB in that time takes **9.55 terabits per second out of each satellite**, with as much coming in.

![The share of each training step spent computing rises with outgoing bandwidth. At 9.55 Tb/s, computation and transfer take equal time.](bandwidth.svg)

At 1 Tb/s the transfer takes 2.23 seconds. Even if the entire computation takes place while data are moving, the processors spend at most 10.5% of the step computing. At 10 Tb/s the transfer takes 0.223 seconds. If the work has to happen in sequence the computers are still busy only 51% of the time.

[Google’s Project Suncatcher team](https://arxiv.org/pdf/2511.19468v2#page=3) demonstrated 800 Gb/s in each direction on a laboratory bench with a single pair of transceivers. They describe how to combine many channels. The test for this job would be to keep all 200 workers supplied simultaneously. One slow participant can hold up the step.

<details>
<summary>Why put the satellites so close together?</summary>

The Google team illustrates a formation of 81 satellites within a radius of one kilometre. In a ring like ours, a short distance between neighbors would help for a reason quite apart from how much light reaches the receiver.

Suppose each of the 398 handoffs waits for the preceding one to finish. At 200 metres per hop, light travel adds just 0.27 milliseconds in all. At 100 kilometres it adds 133 milliseconds, over half the time we allowed for arithmetic. Faster transmitters can shorten the time it takes to put a parcel on the link. The last bit still has to get to the next machine.

</details>

### Could a different training design win?

Doubling the number of tokens between updates halves the equal-time bandwidth to 4.78 Tb/s. The lab would want to know whether that change also increases the number of tokens it must buy to reach the same quality. Divide the layers of one model among satellites and entirely different messages pass between them. Ground clusters pay for their networks and wait for stragglers too.

I’d ask for separate bids on the math problems. What would the satellite operator charge for each usable solution? What would it charge to train the model to the same standard as a lab on Earth? A company that could make money on the first contract might have excellent reasons to sit out the second.

The little spacecraft pointing itself at the Moon had the best arrangement of all. It already had the pictures, needed the answer right where the computer was and had no reason to wait for 199 other opinions.

*Independent analysis by Richard Harris, prepared with AI assistance.*

<details>
<summary>Equations, references and reproducible calculations</summary>

The [Python model](workloads.py) uses decimal units throughout. The cache
example fixes the architecture in Meta’s table 3. Each list has 8,192 / 64
= 128 elements. The examples of training use a round parameter count.

```text
cache bytes = tokens × 80 × 8 × 2 × 128 × 2
refresh seconds = model GB × 8 / receiver Gb/s
extra lost fraction = blocking refresh seconds / interval seconds
adjusted cost = baseline orbital cost / (1 − extra lost fraction)
maximum extra lost fraction = 1 − baseline orbital cost / ground cost

compute seconds = 6 × parameters × global tokens / (replicas × FLOP/s per replica)
transfer seconds = GB sent × 8 / (1,000 × outbound Tb/s)
serial step = compute seconds + transfer seconds
ideal overlap step = max(compute seconds, transfer seconds)
```

The chart omits travel time. The separate propagation example assumes
two sets of 199 sequential hops, at 299,792.458 km/s. The example with
one ground transmitter sends 200 complete updates in sequence at the
stated receiver rate, with no sharing among destinations.

The model omits per-message latency, optimizer time, memory limits, local
communication, checkpoints and failures. The 36 petaflops and link rates are
inputs for comparison. The six-operation estimate omits context-dependent
work. Faster processors need proportionally faster links at fixed batch size.

- [Kaplan et al., section 2.1](https://arxiv.org/pdf/2001.08361#page=7) gives the dense training approximation.
- [NVIDIA's collective communication notes](https://github.com/NVIDIA/nccl-tests/blob/master/doc/PERFORMANCE.md) derive the data volume.
- [NVIDIA's parallelism guide](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/parallelism-guide.html) distinguishes ways of splitting the work.

```sh
python3 workloads.py
python3 workloads.py --interval 60 --refresh-gbps 100
python3 workloads.py --million-tokens 8 --tbps 1 10
python3 figure.py
python3 -m unittest -v
```

</details>
