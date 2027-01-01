"""Aggregate Microsoft's CC BY Azure conversation sample and measure runs above a threshold.

See README.md for attribution and download. Rebuild with
python3 arrivals.py --aggregate PATH_TO_ORIGINAL_CSV
or run without arguments to analyze the distributed minute counts.
"""
import argparse
import csv
from datetime import datetime, timedelta, timezone
from hashlib import file_digest
from itertools import groupby
from math import ceil
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
COUNTS = HERE / 'minutes.csv'
SHA256 = 'a0cc9b969a9bbf0fd811802cbf4323edd3a209ace791e3799ad4f9207f213941'
START = datetime(2024, 5, 12, tzinfo=timezone.utc)
MINUTES = 7 * 24 * 60


def aggregate(path):
    with path.open('rb') as f:
        if file_digest(f, 'sha256').hexdigest() != SHA256:
            raise ValueError('Expected the May 2024 Azure conversation release')
        f.seek(0)
        next(f)
        totals = {(START + timedelta(minutes=i)).strftime('%Y-%m-%d %H:%M').encode():
                  [0, 0, 0] for i in range(MINUTES)}
        for line in f:
            _, context, generated = line.split(b',')
            row = totals[line[:16]]
            row[0] += 1
            row[1] += int(context)
            row[2] += int(generated)
    with COUNTS.open('w', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(['minute_utc', 'requests', 'input_tokens', 'output_tokens'])
        for minute, row in totals.items():
            out.writerow([minute.decode(), *row])


def load():
    with COUNTS.open(newline='') as f:
        return list(csv.DictReader(f))


def episodes(values, threshold):
    """Group consecutive strictly positive excesses, with no bridging of gaps."""
    return [list(g) for above, g in groupby((v - threshold for v in values),
                                           key=lambda x: x > 0) if above]


def measure(values, percentile, delay=15):
    threshold = sorted(values)[ceil(len(values)*percentile/100) - 1]
    runs = episodes(values, threshold)
    lengths = list(map(len, runs))
    excess = sum(sum(run) for run in runs)
    remaining = sum(sum(run[delay:]) for run in runs)
    return dict(threshold=threshold, runs=len(runs), minutes=sum(lengths),
                median=median(lengths) if runs else 0, longest=max(lengths, default=0),
                over_delay=sum(n > delay for n in lengths), excess=excess,
                remaining=remaining, share=remaining/excess if excess else 0)


def duration_groups(values, threshold, delay=15):
    """Count both arrivals and runs, with one vote per excess arrival or per run."""
    runs = episodes(values, threshold)
    for lo, hi in ((1, 2), (3, 15), (16, 60), (61, float('inf'))):
        group = [run for run in runs if lo <= len(run) <= hi]
        yield len(group), sum(map(sum, group)), sum(sum(run[delay:]) for run in group)


def dispatch(values, threshold, delay=15, grace=0, *, completed_only=False,
             limit=None):
    """Replay dispatch with the current or last completed minute as the signal.

    No queue. Keep setting up or standing ready for up to 'grace' consecutive
    quiet signals. Charge readiness and credit excess for the actual minute,
    even if a start or stop decision uses the last completed minute. A finite
    limit caps only the work accepted in each ready minute, never the signal.
    """
    if any(type(n) is not int or n < 0 for n in (delay, grace)):
        raise ValueError('Use nonnegative whole minutes')
    if limit is not None and (type(limit) is not int or limit < 0):
        raise ValueError('Use a nonnegative whole number of requests per minute')
    start = None
    previous = threshold  # Assume quiet immediately before the trace.
    starts = quiet = held = ready = captured = 0
    for minute, value in enumerate(values):
        signal = previous if completed_only else value
        previous = value
        if signal > threshold:
            if start is None:
                starts += 1
                start = minute
            quiet = 0
        else:
            quiet += 1
            if quiet > grace:
                start = None
        if start is not None and minute - start >= delay:
            ready += 1
            held += value <= threshold
            excess = max(0, value - threshold)
            captured += excess if limit is None else min(limit, excess)
    return dict(starts=starts, ready=ready, quiet=held, captured=captured)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--aggregate', type=Path)
    args = parser.parse_args()
    if args.aggregate:
        aggregate(args.aggregate)
    data = load()
    for column in ['requests', 'input_tokens', 'output_tokens']:
        series = [int(row[column]) for row in data]
        print(column, sum(series), min(series), max(series))
        for percentile in (75, 90, 95):
            print(percentile, measure(series, percentile))
    calls = [int(row['requests']) for row in data]
    line = measure(calls, 90)['threshold']
    print('Runs, excess, remaining by duration (1–2, 3–15, 16–60, 61+ min)')
    for row in duration_groups(calls, line):
        print(*row)
    for grace in (0, 1):
        replay = dispatch(calls, line, grace=grace)
        print('Quiet minutes allowed', grace, replay)
        # With no setup delay every minute diverted from ordinary work
        # is counted as ready. The signals and release policy are unchanged.
        diverted = dispatch(calls, line, grace=grace, delay=0)['ready']
        print('Minutes diverted, of which in setup:', diverted, diverted - replay['ready'])
        print('Using only completed minutes', dispatch(calls, line, grace=grace,
                                                       completed_only=True))
        print('With room for 100 extra starts per minute',
              dispatch(calls, line, grace=grace, completed_only=True, limit=100))
    dip = next(i for i, row in enumerate(data) if row['minute_utc'] == '2024-05-13 15:10')
    before, after = episodes(calls[:dip], line)[-1], episodes(calls[dip+1:], line)[0]
    print('Rush before the dip (min, excess), slack, next rush (min, excess):',
          len(before), sum(before), line-calls[dip], len(after), sum(after))
    print('Excess during restart, immediate signal vs completed minute:',
          sum(after[:15]), sum(after[:16]))
