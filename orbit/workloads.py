"""Compare independent requests, weight refreshes and synchronized updates."""

from argparse import ArgumentDefaultsHelpFormatter, ArgumentParser
from dataclasses import dataclass
from math import isfinite

from economics import Case, SITES
from latency import LIGHT_KM_S


def positive(value):
    if not isfinite(value) or value <= 0:
        raise ValueError("Use positive finite inputs")
    return value


@dataclass(frozen=True)
class Training:
    replicas: int = 200
    billion_params: float = 70
    million_tokens: float = 4
    petaflops: float = 36

    def __post_init__(self):
        if not isinstance(self.replicas, int) or self.replicas < 2:
            raise ValueError("The ring needs at least two replicas")
        for value in (self.billion_params, self.million_tokens, self.petaflops):
            positive(value)

    @property
    def model_gb(self):
        return 2 * self.billion_params  # two bytes per parameter or gradient

    @property
    def sent_gb(self):
        return 2 * (self.replicas - 1) / self.replicas * self.model_gb

    @property
    def compute_s(self):
        # 10^9 parameters × 10^6 tokens cancels 10^15 operations per second.
        return 6 * self.billion_params * self.million_tokens / (self.replicas * self.petaflops)

    @property
    def equal_time_tbps(self):
        return self.sent_gb * 8 / 1000 / self.compute_s

    def step(self, tbps):
        """Usable outgoing rate, with simultaneous reception at the same rate."""
        send_s = self.sent_gb * 8 / (1000 * positive(tbps))
        serial = self.compute_s + send_s
        ideal = max(self.compute_s, send_s)
        return dict(send_s=send_s, serial_s=serial, ideal_s=ideal,
                    serial_fraction=self.compute_s / serial,
                    ideal_fraction=self.compute_s / ideal)

    def refresh_s(self, gbps):
        return self.model_gb * 8 / positive(gbps)

    def separate_copies_s(self, gbps):
        """A single source sends the full model once to each worker, serially."""
        return self.replicas * self.refresh_s(gbps)

    def ring_light_s(self, hop_km):
        """Propagation alone for a ring with a barrier at every one-hop round."""
        return 2 * (self.replicas - 1) * positive(hop_km) / LIGHT_KM_S


def request_mbps(requests_per_s, kilobytes):
    """One direction, decimal units, payload only."""
    return positive(requests_per_s) * positive(kilobytes) * 8 / 1000


def cache_bytes(tokens=8192):
    """Llama 3 70B uncompressed KV cache for one sequence, two bytes per number.

    Table 3 of The Llama 3 Herd of Models: 80 layers, eight KV heads,
    8192-wide hidden state and 64 query heads. Excludes allocation overhead.
    """
    if type(tokens) is not int or tokens < 0:
        raise ValueError("Use a nonnegative whole number of tokens")
    return tokens * 80 * 8 * 2 * (8192 // 64) * 2


def max_pause(ground_capacity_kw, interval_s):
    """Seconds per interval available for additional orbital stalls at parity."""
    case = Case(ground_capacity_kw=ground_capacity_kw)
    costs = case.evaluate(SITES["reference"])
    return positive(interval_s) * (1 - costs["space"] / costs["ground"])


def accepted_share(pause_s, interval_s, rejected=0):
    """Fraction of ordinary output after blocking updates and further rejects."""
    if not isfinite(pause_s) or pause_s < 0 or not 0 <= rejected <= 1:
        raise ValueError("Check transfer time and rejection fraction")
    return max(0., 1 - pause_s / positive(interval_s)) * (1 - rejected)


def cost_with_pauses(pause_s, interval_s, rejected=0):
    """Cost of the accepted work a ground processor produces in one hour."""
    delivered = accepted_share(pause_s, interval_s, rejected)
    if delivered == 0:
        raise ValueError("No accepted work remains")
    return Case().evaluate(SITES["reference"])["space"] / delivered


def main():
    parser = ArgumentParser(description=__doc__, formatter_class=ArgumentDefaultsHelpFormatter)
    parser.add_argument("--replicas", type=int, default=200, help="one training replica per satellite")
    parser.add_argument("--billion-params", type=float, default=70, help="dense parameters in billions")
    parser.add_argument("--million-tokens", type=float, default=4, help="global tokens per step in millions")
    parser.add_argument("--petaflops", type=float, default=36, help="sustained per replica during computation")
    parser.add_argument("--tbps", type=float, nargs="+", default=[.8, 1, 10, 40],
                        help="usable outbound training rates per replica in Tb/s")
    parser.add_argument("--refresh-gbps", type=float, default=100, help="model delivery rate per receiver")
    parser.add_argument("--interval", type=float, default=600, help="seconds between refresh starts")
    parser.add_argument("--rejected", type=float, default=.01,
                        help="additional fraction rejected after a blocking update")
    parser.add_argument("--requests", type=float, default=100, help="independent requests per second")
    parser.add_argument("--input-kb", type=float, default=8, help="input kB per request")
    parser.add_argument("--output-kb", type=float, default=4, help="output kB per request")
    args = parser.parse_args()
    try:
        ring = Training(args.replicas, args.billion_params, args.million_tokens, args.petaflops)
        arrival = request_mbps(args.requests, args.input_kb)
        departure = request_mbps(args.requests, args.output_kb)
        refresh = ring.refresh_s(args.refresh_gbps)
        budget = max_pause(250, args.interval)
        accepted = accepted_share(refresh, args.interval, args.rejected)
        steps = [(rate, ring.step(rate)) for rate in args.tbps]
    except ValueError as error:
        parser.error(str(error))
    print(f"Request payloads in Mb/s, up {arrival:g}, down {departure:g}")
    print(f"Llama 3 70B, 8,192 tokens: {cache_bytes():,} cache bytes,"
          f" {cache_bytes()*8/100e9:.3f} s at 100 Gb/s, {cache_bytes()*8/100e6:.2f} s at 100 Mb/s")
    print(f"Model {ring.model_gb:g} GB, full refresh per receiver {refresh:.2f} s")
    print(f"Sending separate copies on one link: {ring.separate_copies_s(args.refresh_gbps):.2f} s")
    print(f"Blocking refresh takes {refresh / args.interval:.2%} of the interval")
    if refresh < args.interval:
        print(f"At baseline costs, hourly rate after pauses = ${cost_with_pauses(refresh, args.interval):.4f}")
        limit = (budget - refresh) / (args.interval - refresh)
        if limit >= 0:
            print(f"Share of remaining work that can be rejected at 250 kW parity: {limit:.4%}")
        else:
            print("The pause alone loses the cost advantage.")
        print(f"After rejecting {args.rejected:.2%} of the rest, {accepted:.3%} of normal output remains")
        if accepted:
            price = cost_with_pauses(refresh, args.interval, args.rejected)
            print(f"At 1,000 attempts per productive hour: ${price:.4f} per 1,000 accepted attempts")
    else:
        print("No billable time remains between blocking refreshes.")
    print(f"With 250 kW reserved on Earth, maximum extra pause at parity {budget:.2f} s")
    print(f"Minimum time between refresh starts at parity {refresh / max_pause(250, 1):.2f} s")
    print(f"Ring sends {ring.sent_gb:g} GB per replica per step, compute {ring.compute_s:.4f} s")
    print(f"Equal compute and transfer durations at {ring.equal_time_tbps:.3f} Tb/s")
    for km in (.2, 100):
        print(f"Propagation alone at {km:g} km per synchronized hop: {ring.ring_light_s(km)*1000:.3f} ms")
    print("Outbound Tb/s   Transfer s   Compute share, serial   With ideal overlap")
    for rate, values in steps:
        print(f"{rate:13g} {values['send_s']:12.5f}"
              f" {values['serial_fraction']:23.2%} {values['ideal_fraction']:20.2%}")


if __name__ == "__main__":
    main()
