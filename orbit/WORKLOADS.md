# Would satellites train AI models or answer questions?

[AI Economics](../README.md) · [Research guide](REFERENCES.md) · Revised 1 January 2027

One satellite learned to point itself at the Moon. Another wrote a haiku.

The poem came from [Google’s Gemma 4](https://blog.google/innovation-and-ai/models-and-research/google-research/project-suncatcher-satellite-response/), in reply to a prompt sent up from Earth. The answer came down as the satellite passed Svalbard. The more unusual feat of machine learning may have been the pointing.

[Elena Sorina Lupu and colleagues](https://arxiv.org/html/2610.19122v1) chose 40 pictures of the Moon taken by their little spacecraft. People on Earth marked where the Moon was and sent the labels back. Starting with an existing model, the computer on board spent about 13 minutes learning from the pictures in two bouts of training. The spacecraft could then use its camera to find the Moon and turn toward it.

Both training and answering questions have flown. Yet if I had to sell computer time in orbit, **I’d start with independent requests that can wait**. A batch of documents to process by morning would do nicely. So might a job for a laboratory training a new model. It depends on which part of the training the lab wants done.

The distinction that matters is how often one computer has to wait for another.

## 1. Ask a question

Give a satellite a trained language model that fits on its own computer. Suppose a request consists of 8 kilobytes of text and the answer takes 4. Even at a hundred requests a second the traffic comes to just **6.4 megabits a second up and 3.2 down**. Getting a connection when the customer wants one, and producing the answers fast enough, are separate accomplishments.

Now the customer asks for a shorter version of the answer. That request could fit in a few dozen bytes. By the time it arrives the satellite that wrote the original may have moved out of sight.

An expensive part of answering the first question was reading the conversation up to that point. A language model keeps some of the arithmetic it did on each little piece of text, or token, so it can refer back as it writes. This working memory, the *key-value cache*, can be remarkably bulky.

Take [Meta’s 70-billion-parameter Llama 3, table 3](https://arxiv.org/pdf/2407.21783#page=7). For each token, each of 80 layers keeps eight pairs of lists, a key and a value, with 128 numbers apiece. Allow two bytes per number. That’s 327,680 bytes per token. After 8,192 tokens the computer has **2.68 gigabytes** of notes about the conversation.

If the next satellite has the same model and wants those notes intact, copying them takes 215 milliseconds at a usable 100 gigabits per second. At 100 megabits per second it takes **over three and a half minutes**. Sending the text again and paying a second computer to reread it starts to look quite attractive. On the fast link the choice turns on whether the second computer can do that reading in less than 215 milliseconds. Compressing the notes, moving them in advance or routing the question back to the original computer would change the bargain.

[AsterMind’s designers](https://arxiv.org/pdf/2611.35599#page=21) tried three ways of assigning a day’s requests in a simulation. They measured both the time until the answer began and the time until it finished.

| Where to send the request | Typical start | Slow start, 99th percentile | Typical finish |
| --- | ---: | ---: | ---: |
| Nearest available group | 120 ms | 639 ms | 5.44 s |
| Same group throughout a conversation | 121 ms | 359 ms | 4.75 s |
| Least busy group | 163 ms | 387 ms | 3.79 s |

The typical times are medians. A reader watching the first word appear might scarcely distinguish the first two policies. Among the slowest starts, keeping a conversation together helped a great deal. It let 98% of follow-up requests reuse earlier work. The least busy group managed that trick only 7.6% of the time, yet **it had the shortest median time to finish**. An idle computer can be worth more than a good memory.

The simulation gives a customer a good reason to specify which end of the answer has a deadline.

<a id="what-if-the-user-is-on-the-moon"></a>

For a [rover on the Moon](LUNARLINK.md#which-decisions-can-wait-for-earth), even a perfect memory on Earth leaves a wait of about 2.56 seconds for a question and reply at the average distance. A computer aboard the rover could take two whole seconds longer to think and still answer first.

## 2. Generate answers that help train the next model

A lab sends thousands of math problems to independent workers. They try solutions. The lab scores the attempts and uses the results to improve the model. [NVIDIA describes such a division of labor](https://docs.nvidia.com/nemotron/latest/nemotron/super3/rl/rlvr.html). Suppose the workers generating solutions are in orbit and the lab updates the model on Earth.

Now the expensive message travels in the opposite direction. The lab has a new version of the model, and every worker needs it. A round 70 billion parameters at two bytes each make **140 GB per worker**, or 28 terabytes delivered to 200 workers. They could forward copies to one another to spare the ground station some of the work. Each worker still needs 11.2 seconds to receive a copy at 100 Gb/s.

How much is 11 seconds worth? Take the more generous of [two comparisons with a terrestrial data center](README.md). When the ground operator reserves the full 250 kW peak, one useful GPU-hour (the work a healthy graphics processor can do in an hour) costs \$3.337 on Earth and \$3.253 in orbit. Suppose the ground workers can keep busy throughout the change and the satellite workers have to stop.

| Time between starts of updates | Extra time lost in orbit | Orbital cost per useful hour |
| --- | ---: | ---: |
| Updates hidden by other work | 0% | \$3.25 |
| 10 minutes | 1.87% | \$3.32 |
| 1 minute | 18.67% | \$4.00 |

The bill is much the same whether the workers are busy or waiting. Divide \$3.253 by \$3.337. The satellite has to retain 97.48% of its formerly useful hours. It can spare **15.1 seconds in ten minutes**. With 11.2 seconds lost each time, full updates have to start at least **7 minutes 25 seconds apart**.

A second copy of the model in memory could let a worker carry on with the old one while the new one arrives. What counts then is how many of the old answers the lab will still accept. A saving in idle time is worth little if the lab throws away the work. And if the terrestrial operator can get away with reserving just 175 kW, Earth is cheaper even with every update hidden.

## 3. Update the model together

Suppose the lab offers to rent the same 200 computers for the job it kept on Earth. The machines have to agree on how to change the model at every step. Each gets a different share of four million tokens, works out how the model ought to change on the evidence of its own 20,000 and shares its findings. These proposed adjustments, the gradients, are as bulky as the model itself in this example.

There’s a clever way of avoiding 199 deliveries of the whole thing per worker. Arrange the machines in a ring and divide the gradients into 200 parcels. Each machine passes a parcel to its neighbor, adding its own contribution to the one it receives. After 199 rounds each has a different parcel containing everybody’s contributions. In a second circuit the machines pass round the completed parcels. Each worker sends **2 × 199/200 × 140 GB**, or **278.6 GB**, and can receive as much at the same time.

That’s only about twice the size of the update the satellite could just afford every seven and a half minutes. The trouble is that this one falls due **several times a second** if the processors are to keep up their pace.

At 36 million billion arithmetic operations per second per worker and [roughly six operations per parameter per token](https://arxiv.org/pdf/2001.08361#page=7), the computation takes 0.233 seconds. To move 278.6 GB in that time takes **9.55 terabits per second out of each satellite**, with as much coming in.

![The share of each training step spent computing rises with outgoing bandwidth. At 9.55 Tb/s, computation and transfer take equal time.](bandwidth.svg)

At 1 Tb/s the transfer takes 2.23 seconds. Even if the entire computation takes place while data are moving, the processors spend at most 10.5% of the step computing. At 10 Tb/s the transfer takes 0.223 seconds. If the work has to happen in sequence the computers are still busy only 51% of the time.

[Google’s Project Suncatcher team](https://arxiv.org/pdf/2511.19468v2#page=3) demonstrated 800 Gb/s in each direction on a laboratory bench with a single pair of transceivers. They describe how to combine many channels. The test for this job would be to keep all 200 workers supplied simultaneously. One slow participant can hold up the step.

### Could a different training design win?

Doubling the number of tokens between updates halves the equal-time bandwidth to 4.78 Tb/s. The lab would want to know whether that change also increases the number of tokens it must buy to reach the same quality. Divide the layers of one model among satellites and entirely different messages pass between them. Ground clusters pay for their networks and wait for stragglers too.

The little spacecraft pointing itself at the Moon had an enviable customer. The customer already had the pictures, needed the result where the computer was, and had no reason to wait for 199 other opinions. A lab on Earth could ask for a price per usable solution to a math problem and a separate bid to train the model to the same standard. A satellite operator who could make money on the first contract might have excellent reasons to sit out the second.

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
