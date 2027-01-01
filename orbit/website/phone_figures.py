"""Compact versions of the five orbital diagrams for phone readers."""
from math import log10, pi

from compact_chart import plot
from economics import Case, SITES
from hardware import Design, Study
from manufacturing import Run
from power import Satellite
from workloads import Training


def costs():
    site = SITES["reference"]
    ground = Case().evaluate(site)["ground"]

    def line(price):
        return [(i / 10, Case(launch=price, loss=i / 1000).evaluate(site)["space"])
                for i in range(81)]

    cheap, dear = line(100), line(200)
    return plot("Cost per useful GPU-hour", "Permanent loss per year",
                [(x, f"{x}%") for x in range(9)],
                [(i / 10, f"${i / 10:.2f}") for i in range(30, 39, 2)],
                [("Launch $100/kg", cheap), ("Launch $200/kg", dear)],
                guide=(ground, f"Earth ${ground:.2f}", "end"),
                marks=[(1, *dear[0], f"${dear[0][1]:.3f}", 0, -18),
                       (0, *cheap[30], f"${cheap[30][1]:.3f}", 5, 16)])


def power():
    sat = Satellite()
    days = [-180] + [i / 4 for i in range(-240, 241)] + [180]
    needed = [(d, sat.balance(2 * pi * d / 365.25)["required_solar_kw"]) for d in days]
    peak = sat.balance()["required_solar_kw"]
    return plot("Solar power in sunlight, kW", "Days from the longest eclipse",
                [(i, str(i)) for i in range(-180, 181, 60)],
                [(i, str(i)) for i in range(180, 261, 20)],
                [("Required", needed), ("Available", [(-180, sat.solar_kw), (180, sat.solar_kw)])],
                marks=[(0, 0, peak, f"{peak:.1f} kW", 10, -1)])


def training():
    ring = Training()
    rates = sorted([10**(i / 50) for i in range(-50, 151)] + [ring.equal_time_tbps])

    def line(key):
        return [(log10(rate), ring.step(rate)[key]) for rate in rates]

    return plot("Time spent computing per step", "Outgoing data per satellite, Tb/s",
                [(i, f"{10**i:,}") for i in range(-1, 4)],
                [(i / 4, f"{i * 25}%") for i in range(5)],
                [("Perfect overlap", line("ideal_fraction")), ("No overlap", line("serial_fraction"))],
                marks=[(1, 1, ring.step(10)["serial_fraction"], "51%", 10, 19)])


def hardware():
    study = Study()
    target = study.alternatives()["Standard in orbit"]

    def line(loss):
        return [(t, study.limits(Design(loss=loss, panel_c=t), target)["premium"])
                for t in range(60, 81)]

    return plot("Affordable premium at 95% speed", "Radiator temperature, °C",
                [(i, str(i)) for i in range(60, 81, 5)],
                [(v * 1000, f"{'−' if v < 0 else ''}${abs(v)}k" if v else "$0")
                 for v in range(-100, 151, 50)],
                [("No loss", line(0)), ("1% annual loss", line(.01))],
                guide=(Design().premium, "Extra price", "start"))


def scale():
    run = Run()
    sizes = [round(run.start * run.ratio**(i / 100)) for i in range(101)]

    def line(mean):
        return [(log10(n), Run(units=n).components(mean) + run.other) for n in sizes]

    return plot("Cost to build one spacecraft", "Spacecraft built, equal space per doubling",
                [(log10(n), name) for n, name in ((run.start, "13,888"), (60000, "60k"),
                                                    (250000, "250k"), (run.units, "1m"))],
                [(v * 100_000, f"${v / 10:.1f}m") for v in range(8, 17, 2)],
                [("Last built", line(False)), ("Run average", line(True))],
                guide=(Case().build, "Allowance $1.05m", "start"))


FIGURES = {"cost.svg": costs, "sunlight.svg": power, "bandwidth.svg": training,
           "hardware.svg": hardware, "scale.svg": scale}
