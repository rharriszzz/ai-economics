"""Small-screen article figures. Use the same model inputs as the full-size SVGs."""
from html import escape


INK, MUTED, TEAL, RUST = "#102f44", "#425b6b", "#006760", "#a43e18"


def plot(title, axis, xticks, yticks, series, *, guide=None, marks=()):
    """Two series with separate line styles, optional horizontal guide and labeled points.

    Ticks are (coordinate, label). Callers transform logarithmic x values
    before plotting. Mark labels are offset in pixels from the data point.
    """
    left, right, top, bottom = 62, 324, 77, 238

    def position(value, ticks, start, end):
        fraction = (value - ticks[0][0]) / (ticks[-1][0] - ticks[0][0])
        return start + fraction * (end - start)

    def x(value):
        return position(value, xticks, left, right)

    def y(value):
        return position(value, yticks, bottom, top)

    svg = ['<svg xmlns="http://www.w3.org/2000/svg" class="compact-chart" '
           'viewBox="0 0 352 300" aria-hidden="true" focusable="false">',
           '<rect width="352" height="300" rx="5" fill="#eef4f1"/>',
           '<g font-family="Segoe UI, Arial, sans-serif" font-size="13">']

    def label(u, v, text, color=MUTED, anchor="start", weight=400, size=13):
        svg.append(f'<text x="{u:.1f}" y="{v:.1f}" fill="{color}" text-anchor="{anchor}" '
                   f'font-weight="{weight}" font-size="{size}">{escape(text)}</text>')

    label(16, 26, title, INK, weight=600, size=16)
    label(176, 286, axis, INK, "middle", 600)
    for val, name in yticks:
        svg.append(f'<path d="M{left} {y(val):.1f}H{right}" stroke="#c3d4d1"/>')
        label(left - 9, y(val) + 4, name, anchor="end")
    for val, name in xticks:
        svg.append(f'<path d="M{x(val):.1f} {bottom}v5" stroke="#7c9198"/>')
        label(x(val), bottom + 21, name, anchor="middle")
    if guide:
        value, name, align = guide
        svg.append(f'<path d="M{left} {y(value):.1f}H{right}" stroke="{MUTED}" '
                   'stroke-width="1.4" stroke-dasharray="3 3"/>')
        label(left if align == "start" else right, y(value) - 6, name, MUTED, align, 600)
    styles = ((TEAL, "none"), (RUST, "6 3"))
    for i, ((name, points), (color, dash)) in enumerate(zip(series, styles, strict=True)):
        start = 16 + i * 154
        stroke = f'stroke="{color}" stroke-dasharray="{dash}" stroke-width="2.4"'
        svg.append(f'<path d="M{start} 49h23" {stroke}/>')
        label(start + 29, 53, name, color, weight=600)
        coordinates = " ".join(f"{x(u):.1f},{y(v):.1f}" for u, v in points)
        svg.append(f'<polyline points="{coordinates}" fill="none" {stroke}/>')
    for which, u, v, text, dx, dy in marks:
        color = styles[which][0]
        svg.append(f'<circle cx="{x(u):.1f}" cy="{y(v):.1f}" r="4" fill="{color}" '
                   'stroke="white" stroke-width="1.25"/>')
        label(x(u) + dx, y(v) + dy, text, color, "end" if dx < 0 else "start", 700)
    return "".join(svg + ["</g></svg>"])
