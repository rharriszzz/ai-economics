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
