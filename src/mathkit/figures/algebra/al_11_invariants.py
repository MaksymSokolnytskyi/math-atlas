"""§11.5 Вінберга (с. 516–523) — інваріанти відокремлюють орбіти, конус як простір орбіт,
рідкий кристал, дві кульки, код Ґолея, різні фігури з однаковими відстанями."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import LinearSegmentedColormap

from mathkit.core import invariants as I
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.11.05"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi
SIGNS = LinearSegmentedColormap.from_list("signs", [BLUE, PAPER, RUST])


@figure(
    f"{NODE}-orbits",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Група симетрій правильного п'ятикутника. Дві орбіти — іржава й синя, по десять точок; пунктирні кола — лінії рівня першого інваріанта, кольорове тло — другий. Праворуч ті самі орбіти на площині двох інваріантів: кожна стала однією точкою. Різні орбіти ніколи не потрапляють у ту саму точку.",
)
def orbits(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.6, 3.7), layout="constrained")
    x, y = np.meshgrid(np.linspace(-1.35, 1.35, 240), np.linspace(-1.35, 1.35, 240))
    z = x + 1j * y
    left.imshow(
        np.tanh(1.3 * (z**5).real),
        extent=(-1.35, 1.35, -1.35, 1.35),
        origin="lower",
        cmap=SIGNS,
        alpha=0.5,
        vmin=-1.4,
        vmax=1.4,
    )
    left.set_axis_off()
    group = I.dihedral(5)
    ring = np.exp(1j * np.linspace(0, TAU, 200))
    circles = [left.plot([], [], color=c, lw=0.9, ls="--")[0] for c in (RUST, BLUE)]
    dots = [left.plot([], [], "o", color=c, mec=INK, ms=8)[0] for c in (RUST, BLUE)]
    s = np.linspace(0, 1.75, 200)
    right.fill_between(s, -(s**2.5), s**2.5, color=GREY, alpha=0.3, lw=0)
    images = [right.plot([], [], "o", color=c, mec=INK, ms=11)[0] for c in (RUST, BLUE)]
    right.set(
        xlim=(0, 1.75),
        ylim=(-2.6, 2.6),
        xticks=[],
        yticks=[],
        xlabel=r"$x^2+y^2$",
        ylabel=r"$\mathrm{Re}\,(x+iy)^5$",
    )

    def draw(k):
        t = TAU * k / 120
        points = (
            (0.95 + 0.25 * np.cos(t)) * np.exp(1j * 0.5 * np.sin(t)),
            0.85 * np.exp(1j * (0.35 + 0.6 * np.cos(t))),
        )
        for p, circle, dot, image in zip(points, circles, dots, images, strict=True):
            circle.set_data((abs(p) * ring).real, (abs(p) * ring).imag)
            dot.set_data(*(group @ np.array([p.real, p.imag])).T)
            image.set_data([abs(p) ** 2], [(p**5).real])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-cone",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Група з двох елементів: $v$ і $-v$ вважаються однією точкою. Три інваріанти $x^2,y^2,xy$ відображають площину на конус. Поки пара протилежних точок (ліворуч) робить пів оберта, її образ на конусі робить повний.",
)
def cone(rng):
    fig = plt.figure(figsize=(7.4, 3.7))
    flat = fig.add_axes((0.02, 0.06, 0.42, 0.88))
    ring = np.linspace(0, TAU, 200)
    for r, c in ((0.5, GREY), (1.0, GREY)):
        flat.plot(r * np.cos(ring), r * np.sin(ring), color=c, lw=0.9)
    (pair,) = flat.plot([], [], "o-", color=RUST, ms=12, lw=1.4)
    flat.set(xlim=(-1.15, 1.15), ylim=(-1.15, 1.15), aspect="equal")
    flat.set_axis_off()
    ax = fig.add_axes((0.42, -0.2, 0.62, 1.4), projection="3d", computed_zorder=False)
    r, t = np.meshgrid(np.linspace(0, 1.12, 12), np.linspace(0, TAU, 49))
    ax.plot_surface(
        r**2 * np.cos(2 * t),
        r**2 * np.sin(2 * t),
        r**2,
        color=BLUE,
        alpha=0.35,
        shade=False,
        linewidth=0.3,
        edgecolor="white",
        rasterized=True,
        rcount=49,
        ccount=12,
    )
    ax.plot(np.cos(ring), np.sin(ring), 1 + 0 * ring, color=GREY, lw=1.2)
    (ray,) = ax.plot([], [], [], color=RUST, lw=1.6)
    (dot,) = ax.plot([], [], [], "o", color=RUST, ms=12)
    ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), zlim=(0, 1.3))
    ax.set_box_aspect((1.2, 1.2, 0.75), zoom=1.15)
    ax.set_axis_off()

    def draw(k):
        a = np.pi * k / 90
        pair.set_data([np.cos(a), -np.cos(a)], [np.sin(a), -np.sin(a)])
        end = np.array([np.cos(2 * a), np.sin(2 * a), 1])
        ray.set_data_3d(*np.array([0 * end, end]).T)
        dot.set_data_3d(*end[:, None])
        ax.view_init(24, -60 + 12 * np.sin(TAU * k / 90))
        return []

    return FuncAnimation(fig, draw, frames=90)


def _tilt(order):
    """cos θ для квантилів u розподілу exp(β cos²θ), у якого середнє P₂ дорівнює order."""
    c = np.linspace(0, 1, 2001)
    betas = np.concatenate([[0], np.geomspace(0.05, 60, 160)])
    w = np.exp(betas[:, None] * (c**2 - 1))
    mean = (w * (3 * c**2 - 1) / 2).sum(1) / w.sum(1)
    b = np.interp(order, mean, betas)
    total = np.cumsum(np.exp(b * (c**2 - 1)))
    return lambda u: np.interp(u, total / total[-1], c)


@figure(
    f"{NODE}-nematic",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рідкий кристал охолоджують і знову нагрівають. Ліворуч — молекули, праворуч — енергія як функція впорядкованості. У точці переходу друга яма стає глибшою за першу, і стан перестрибує: молекули враз вишиковуються.",
)
def nematic(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.6, 3.6), layout="constrained")
    n = 15
    x, y = np.meshgrid(np.arange(n), np.arange(n))
    centre = np.stack([x.ravel(), y.ravel()], -1) + rng.uniform(-0.22, 0.22, (n * n, 2))
    u, phi = rng.uniform(0, 1, n * n), rng.uniform(0, TAU, n * n)
    rods = [left.plot([], [], color=BLUE, lw=2.6, solid_capstyle="round")[0] for _ in range(n * n)]
    left.set(xlim=(-0.8, n - 0.2), ylim=(-0.8, n - 0.2), aspect="equal")
    left.set_axis_off()
    s = np.linspace(-0.25, 1.05, 200)
    right.axhline(0, color=GREY, lw=0.8)
    (curve,) = right.plot([], [], color=INK, lw=2.4)
    (ball,) = right.plot([], [], "o", color=RUST, ms=13)
    right.set(
        xlim=(-0.25, 1.05),
        ylim=(-0.045, 0.045),
        xticks=[0, 1],
        yticks=[],
        xlabel="впорядкованість",
        ylabel="енергія",
    )
    level = [0.0]

    def draw(k):
        a = 0.2 + 0.085 * np.cos(TAU * k / 150)
        target = I.order_parameter(a)
        level[0] = target if k == 0 else level[0] + 0.35 * (target - level[0])
        cos = _tilt(min(level[0], 0.95))(u)
        sin = np.sqrt(1 - cos**2)
        for rod, p, c, q in zip(rods, centre, cos, sin * np.cos(phi), strict=True):
            d = 0.42 * np.array([q, c])
            rod.set_data(*np.array([p - d, p + d]).T)
        curve.set_data(s, I.landau(s, a))
        ball.set_data([level[0]], [I.landau(level[0], a) + 0.0018])
        return []

    return FuncAnimation(fig, draw, frames=150)


@figure(
    f"{NODE}-balloon",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Дві однакові кульки з'єднано трубкою. Ліва надута трохи більше. На кривій тиску обидві лежать праворуч від вершини, де більша кулька має менший тиск. Тому повітря тече з меншої в більшу, доки менша не перевалить через вершину.",
)
def balloon(rng):
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(7.8, 3.5), layout="constrained", width_ratios=(1.3, 1)
    )
    path = I.two_balloons(1.95, 1.9, 0.1, 0.1, 4000)
    x = np.linspace(1, 3, 300)
    right.plot(x, I.balloon_pressure(x), color=INK, lw=2.2)
    dots = [right.plot([], [], "o", color=c, mec=INK, ms=11)[0] for c in (RUST, BLUE)]
    right.set(
        xlim=(1, 3), ylim=(0, 0.85), xlabel="розтяг", ylabel="тиск", yticks=[0], xticks=[1, 2, 3]
    )
    ring = np.linspace(0, TAU, 200)
    left.plot([-2.2, 2.2], [0, 0], color=GREY, lw=7, zorder=0)
    skins = [left.fill([0], [0], color=c, alpha=0.85, ec=INK, lw=1.4)[0] for c in (RUST, BLUE)]
    left.set(xlim=(-5.9, 5.9), ylim=(-3, 3), aspect="equal")
    left.set_axis_off()

    def draw(k):
        row = path[int(min(k / 100, 1) ** 2 * (len(path) - 1))]
        for i, side in enumerate((-1, 1)):
            skins[i].set_xy(
                np.stack([side * (1.0 + row[i]) + row[i] * np.cos(ring), row[i] * np.sin(ring)], -1)
            )
            dots[i].set_data([row[i]], [I.balloon_pressure(row[i])])
        return []

    return FuncAnimation(fig, draw, frames=125)


@figure(
    f"{NODE}-golay",
    node=NODE,
    caption="Усі 759 слів ваги 8 коду Ґолея, кожне — вузький стовпець із 24 клітинок. Візерунок складний, а їхню кількість дає розв'язування одного лінійного рівняння: інваріантів потрібного степеня лише два. Праворуч — кількість слів кожної ваги.",
)
def golay(rng):
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(8.8, 2.8), layout="constrained", width_ratios=(2.4, 1)
    )
    words = I.extended_code(*I.GOLAY)
    light = np.sort([int(w) for w in words if int(w).bit_count() == 8])
    bits = (light[:, None] >> np.arange(24)) & 1
    left.imshow(
        bits.T,
        aspect="auto",
        interpolation="nearest",
        cmap=LinearSegmentedColormap.from_list("c", [PAPER, BLUE]),
    )
    left.set(xticks=[], yticks=[])
    table = I.gleason(24, 8)
    bars = right.bar(
        [str(k) for k in table], list(table.values()), color=[GREY, RUST, BLUE, RUST, GREY]
    )
    right.bar_label(bars, fontsize=9)
    right.set(yticks=[], xlabel="вага", ylim=(0, 2900))
    return fig


@figure(
    f"{NODE}-twins",
    node=NODE,
    caption="Дві фігури з чотирьох точок. Колір відрізка — його довжина. Набір шести відстаней той самий (стовпчики внизу), а фігури різні: жоден рух не суміщає одну з іншою. Якщо модель бачить лише список відстаней, вона їх не розрізнить.",
)
def twins(rng):
    fig, axes = plt.subplots(2, 2, figsize=(6.2, 4.6), layout="constrained", height_ratios=(2.2, 1))
    tones = dict(zip([1, 2, 4, 5, 10], (GOLD, GREEN, BLUE, PURPLE, RUST), strict=True))
    for (ax, low), points in zip(axes.T, I.TWINS, strict=True):
        for a, b in itertools.combinations(points, 2):
            d = round(float(((a - b) ** 2).sum()))
            bend = 0.16 if a[0] == b[0] and abs(a[1] - b[1]) > 1.5 else 0
            t = np.linspace(0, 1, 40)[:, None]
            line = (
                a
                + t * (b - a)
                + bend * np.sin(np.pi * t) * np.array([-1.0 if a[0] == 0 else 1.0, 0])
            )
            ax.plot(line[:, 1], line[:, 0], color=tones[d], lw=3)
        ax.plot(points[:, 1], points[:, 0], "o", color=INK, ms=11)
        ax.set(aspect="equal", xlim=(-0.3, 3.3), ylim=(-0.4, 1.4))
        ax.set_axis_off()
        d = I.distances(points)
        low.bar(range(6), d, color=[tones[round(float(v * v))] for v in d])
        low.set(xticks=[], yticks=[], ylim=(0, 3.4))
    return fig
