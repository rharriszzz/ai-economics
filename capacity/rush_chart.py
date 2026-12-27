"""Plot the share of excess arrivals remaining after each dispatch delay."""
from arrivals import load, episodes
from math import ceil


def curve(rows, column):
    values = [int(r[column]) for r in rows]
    threshold = sorted(values)[ceil(.9 * len(values))-1]
    runs = episodes(values, threshold)
    total = sum(map(sum, runs))
    return [sum(sum(run[d:]) for run in runs) / total for d in range(31)]


def chart():
    rows = load()
    def x(d):
        return 82 + 22*d
    def y(share):
        return round(288 - share*220, 2)
    parts = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 344" role="img" aria-labelledby="heading desc">
<title id="heading">How much of the rush is left?</title>
<desc id="desc">At a delay of 15 minutes, 43 percent of excess requests and 23 percent of excess output tokens remain. Each series uses its own 90th percentile.</desc>
<rect width="800" height="344" fill="#f0f5f2" rx="10"/>
<g font-family="Segoe UI, Arial, sans-serif" font-size="17" fill="#173b4e">
<text x="24" y="35" font-weight="bold" font-size="20">Share of the excess still to arrive</text>
<text x="470" y="35" font-weight="bold" fill="#006d69">Requests</text>
<path d="M572 29h29" stroke="#aa421b" stroke-width="4" stroke-dasharray="6 4"/>
<text x="610" y="35" fill="#aa421b" font-weight="bold">Output tokens</text>''']
    for p in (0,25,50,75,100):
        at = y(p/100)
        parts.append(f'<path d="M82 {at}H742" stroke="#c1d4d1"/><text text-anchor="end" x="68" y="{at+6}">{p}%</text>')
    for d in range(0,31,5):
        parts.append(f'<text text-anchor="middle" x="{x(d)}" y="315">{d}</text>')
    parts.append('<text x="412" y="338" text-anchor="middle">Minutes before help arrives</text><path d="M412 68V288" stroke="#788f95" stroke-dasharray="3 3"/>')
    for column,color,dash in [('requests','#006d69','none'),('output_tokens','#aa421b','9 6')]:
        data = curve(rows, column)
        points = ' '.join(f'{x(d)},{y(v)}' for d,v in enumerate(data))
        mark = y(data[15])
        parts.append(f'''<polyline points="{points}" fill="none" stroke="{color}" stroke-width="4" stroke-dasharray="{dash}"/>
<circle cx="412" cy="{mark}" r="6" fill="{color}"/>
<text x="425" y="{mark-9}" font-size="21" font-weight="bold" fill="{color}">{data[15]:.0%}</text>''')
    parts.append('</g></svg>')
    return '\n'.join(parts) + '\n'
