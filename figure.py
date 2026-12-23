"""Draw the directory figure with the same assumptions as the calculator."""
from pathlib import Path
from analysis import Campus


def chart():
    costs = Campus().costs()
    data = (("Computers", "hardware"), ("Building", "facility"),
            ("Electricity", "energy"), ("Operations", "operations"))
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 600" width="960" height="600" role="img" aria-labelledby="title desc">',
           '<title id="title">The annual cost of a 100 MW AI data center</title>',
           '<desc id="desc">Of $899 million per year, computers account for about $659 million and electricity for $71 million.</desc>',
           '<rect width="960" height="600" fill="#0a2439"/>',
           '<g font-family="Arial, sans-serif" fill="#ecf6f4">',
           '<text x="54" y="78" font-size="33" letter-spacing="3" fill="#99e1d6">AI ECONOMICS  /  100 MW</text>',
           '<text x="52" y="166" font-size="60" font-family="Georgia, serif">Where the money goes</text>']
    for i, (label, key) in enumerate(data):
        y = 228 + 77*i
        width = costs[key] / costs["hardware"] * 425
        color = "#efbb7e" if key == "energy" else "#87dbcc"
        svg.extend([f'<text x="54" y="{y+26}" font-size="36">{label}</text>',
                    f'<rect x="297" y="{y}" height="27" width="425" rx="3" fill="#243f52"/>',
                    f'<rect x="297" y="{y}" height="27" width="{width:.1f}" rx="3" fill="{color}"/>',
                    f'<text x="905" y="{y+26}" text-anchor="end" font-size="36">${costs[key]/1e6:.1f}M</text>'])
    svg.extend(['<text x="54" y="553" font-size="28" fill="#c0d4e1">Annual costs including a 10% return on capital</text>',
                '</g></svg>'])
    return "\n".join(svg)+"\n"


if __name__ == "__main__":
    Path(__file__).with_name("costs.svg").write_text(chart(), encoding="utf-8")
