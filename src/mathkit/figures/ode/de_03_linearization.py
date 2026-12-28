"""Арнольд, §13 — околи рівноваг маятника під лупою, границя x_ε/ε, інваріантність лінеаризації, що вона ховає,
поле швидкостей обертання; тектонічна плита, мікроакселерометр, обледенілий траулер, наліт камери на стіну."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Polygon, Rectangle
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from mathkit.core import linearization as L
from mathkit.core.trajectories import trajectory
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.13"
GREY = "#bbbbbb"
PALE = "#cfcaba"
SAND = "#e6dfca"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


def _pendulum(x):
    return np.stack([x[1], -np.sin(x[0])])


@figure(
    f"{NODE}-zoom",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Лупа над двома рівновагами маятника: ліворуч нижня, праворуч верхня. Сірі лінії — рівні енергії маятника, іржаві — лінеаризованого рівняння. На початку, при великому вікні, вони різні; що дужче збільшення, то точніше збігаються. Лінеаризація — це те, що видно в нескінченно сильну лупу.",
)
def zoom(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 4.2), layout="constrained")
    s = np.linspace(-1, 1, 161)
    gx, gy = np.meshgrid(s, s)
    marks = [
        ax.text(
            0.03,
            0.95,
            "",
            transform=ax.transAxes,
            va="top",
            fontsize=11,
            bbox={"fc": "#fbfaf5", "ec": "none", "pad": 2},
        )
        for ax in axes
    ]
    drawn: list = []
    levels = ((0.06, 0.2, 0.42, 0.72), (-0.4, -0.2, -0.06, 0, 0.06, 0.2, 0.4))
    for ax, name in zip(axes, ("$x_0=0$", "$x_0=\\pi$"), strict=True):
        ax.plot(0, 0, "o", color=INK, ms=7, zorder=5)
        ax.set(xlim=(-1, 1), ylim=(-1, 1), xlabel=name)
        ax.set_aspect("equal")
        _bare(ax)

    def draw(k):
        while drawn:
            drawn.pop().remove()
        r = 3.0 * 0.05 ** ((1 - math.cos(TAU * k / 100)) / 2)
        for ax, sign, lev, mark in zip(axes, (1, -1), levels, marks, strict=True):
            true = (r * gy) ** 2 / 2 + sign * (1 - np.cos(r * gx))
            drawn.append(
                ax.contour(
                    gx, gy, true / r**2, levels=lev, colors=GREY, linewidths=3.4, linestyles="solid"
                )
            )
            drawn.append(
                ax.contour(
                    gx,
                    gy,
                    (gy**2 + sign * gx**2) / 2,
                    levels=lev,
                    colors=RUST,
                    linewidths=1.3,
                    linestyles="solid",
                )
            )
            mark.set_text(f"вікно $\\pm${r:.2f}".replace(".", ","))
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-ratio",
    node=NODE,
    caption="Маятник, відхилений на $\\varepsilon$ і відпущений; намальовано $\\varphi_\\varepsilon(t)/\\varepsilon$. На скінченному проміжку при $\\varepsilon\\to0$ криві лягають на розв'язок лінеаризованого рівняння $\\cos t$ (іржава). Але для кожного $\\varepsilon>0$ різниця фаз зрештою накопичується: при $\\varepsilon=0{,}8$ це видно вже за кілька коливань.",
)
def ratio(rng):
    fig, axes = plt.subplots(2, 1, figsize=(8.4, 4.2), layout="constrained", sharex=True)
    t = np.linspace(0, 12 * TAU, 2401)
    for ax, eps in zip(axes, (0.8, 0.3), strict=True):
        z = trajectory(_pendulum, [eps, 0.0], t)
        ax.plot(t, np.cos(t), color=RUST, lw=2.8, alpha=0.75)
        ax.plot(t, z[0] / eps, color=BLUE, lw=1.4)
        ax.set(
            ylim=(-1.25, 1.25),
            yticks=[-1, 0, 1],
            xlim=(0, t[-1]),
            ylabel=f"$\\varepsilon={eps:.1f}$".replace(".", "{,}"),
        )
    axes[1].set(
        xticks=[0, 4 * TAU, 8 * TAU, 12 * TAU],
        xticklabels=["$0$", "$8\\pi$", "$16\\pi$", "$24\\pi$"],
        xlabel="$t$",
    )
    return fig


@figure(
    f"{NODE}-charts",
    node=NODE,
    caption="Одне поле у двох координатних системах; нова сітка криволінійна. Малий квадрат біля нуля: криві в ньому відрізняються вже тільки лінійною заміною $H=h'(0)$, і матриці $A$ та $HAH^{-1}$ — той самий оператор у дотичному просторі.",
)
def charts(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.2), layout="constrained")

    def h(x):
        return np.stack([x[0] + 0.55 * x[1] + 0.35 * x[1] ** 2, x[1] - 0.3 * x[0] ** 2])

    t = np.linspace(0, 9, 361)
    grid = np.linspace(-1.2, 1.2, 9)
    line = np.linspace(-1.2, 1.2, 81)
    box = 0.24
    corner = np.array([[-box, box, box, -box, -box], [-box, -box, box, box, -box]])
    side = np.array([np.interp(np.linspace(0, 4, 161), np.arange(5), c) for c in corner])
    for ax, m in zip(axes, (lambda x: x, h), strict=True):
        for g in grid:
            ax.plot(*m(np.stack([np.full_like(line, g), line])), color=PALE, lw=0.8)
            ax.plot(*m(np.stack([line, np.full_like(line, g)])), color=PALE, lw=0.8)
        for start in ((1.1, 0), (-1.1, 0), (0.55, 0), (-0.55, 0), (0.2, 0), (-0.2, 0)):
            z = trajectory(lambda x: np.stack([x[1], -x[0] - 0.35 * x[1]]), start, t)
            ax.plot(*m(z), color=BLUE, lw=1.5)
        ax.fill(*m(side), color=GOLD, alpha=0.25, zorder=3)
        ax.plot(*m(side), color=RUST, lw=1.6, zorder=4)
        ax.plot(0, 0, "o", color=INK, ms=5, zorder=5)
        ax.set_aspect("equal")
        _bare(ax)
    axes[0].set(xlabel="$x_1$", ylabel="$x_2$")
    axes[1].set(xlabel="$y_1$", ylabel="$y_2$")
    return fig


@figure(
    f"{NODE}-hidden",
    node=NODE,
    caption="Три системи $\\dot x_1=-x_2+ax_1r^2$, $\\dot x_2=x_1+ax_2r^2$ з тією самою лінеаризацією — обертанням. При $a=-1$ точка повільно тоне в рівновазі, при $a=0$ ходить по колу, при $a=+1$ тікає. Відкинуті члени вирішили все.",
)
def hidden(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.0, 3.2), layout="constrained")
    t = np.linspace(0, 26, 1601)
    for ax, a, r0 in zip(axes, (-1, 0, 1), (0.95, 0.95, 0.136), strict=True):
        r = r0 / np.sqrt(1 - 2 * a * r0**2 * t)
        ax.plot(r * np.cos(t), r * np.sin(t), color=(GREEN, BLUE, RUST)[a + 1], lw=1.5)
        for q in (0.3, 0.6):
            if a == 0:
                ax.plot(q * np.cos(t), q * np.sin(t), color=BLUE, lw=1.5)
        ax.plot(r0, 0, "o", color=(GREEN, BLUE, RUST)[a + 1], ms=6)
        ax.plot(0, 0, "o", color=INK, ms=5)
        ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), xlabel=f"$a={a}$")
        ax.set_aspect("equal")
        _bare(ax)
    return fig


@figure(
    f"{NODE}-rigid",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Куб обертається навколо осі $\\omega$ (золота). Стрілки — швидкості вершин $v(x)=[\\omega,x]$: перпендикулярні і до осі, і до радіуса, а довжина пропорційна відстані до осі. Це поле лінійне, а його матриця кососиметрична.",
)
def rigid(rng):
    fig = plt.figure(figsize=(5.2, 5.0))
    ax = fig.add_axes([-0.12, -0.12, 1.24, 1.24], projection="3d", computed_zorder=False)
    w = np.array([0.35, 0.2, 1.0])
    w = w / np.linalg.norm(w)
    k = L.cross_matrix(w)
    cube = (
        np.array([[a, b, c] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], dtype=float) * 0.8
    )
    pairs = [
        (i, j)
        for i in range(8)
        for j in range(i)
        if np.isclose(np.abs(cube[i] - cube[j]).sum(), 1.6)
    ]
    edges = ax.add_collection3d(
        Line3DCollection([cube[list(p)] for p in pairs], colors=BLUE, linewidths=2.2)
    )
    arrows = ax.add_collection3d(
        Line3DCollection([cube[list(p)] for p in pairs[:8]], colors=RUST, linewidths=2.4)
    )
    tips = ax.plot(*cube.T, "o", color=RUST, ms=4)[0]
    dots = ax.plot(*cube.T, "o", color=INK, ms=6)[0]
    ax.plot(*np.outer(w, [-1.9, 1.9]), color=GOLD, lw=3)
    ax.plot(*np.outer(w, [1.9]), "^", color=GOLD, ms=11)
    ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), zlim=(-1.2, 1.2))
    ax.set_box_aspect((1, 1, 1), zoom=0.95)
    ax.set_axis_off()

    def draw(i):
        a = TAU * i / 120
        g = np.eye(3) + math.sin(a) * k + (1 - math.cos(a)) * k @ k
        p = cube @ g.T
        v = 0.55 * p @ k.T
        edges.set_segments([p[list(q)] for q in pairs])
        arrows.set_segments(np.stack([p, p + v], axis=1))
        tips.set_data_3d(*(p + v).T)
        dots.set_data_3d(*p.T)
        ax.view_init(20, 30 - 0.25 * 360 * math.sin(a) / TAU)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-plate",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Швидкості Тихоокеанської плити відносно Північної Америки. Поле $[\\omega,x]$ — кола навколо осі (золота точка — полюс Ейлера на $48{,}7^\\circ$ пн. ш., $78{,}2^\\circ$ зх. д., плита крутиться за годинниковою стрілкою). Дві іржаві стрілки виміряно, зелену — для Лос-Анджелеса — обчислено.",
)
def plate(rng):
    fig = plt.figure(figsize=(5.4, 5.2))
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.96])
    ax.add_patch(plt.Circle((0, 0), 1, fc=SAND, ec=INK, lw=1.2, zorder=0))
    ax.set(xlim=(-1.08, 1.08), ylim=(-1.08, 1.08))
    ax.set_aspect("equal")
    ax.set_axis_off()
    pole = L.on_globe(48.7, -78.2)
    w = -math.radians(0.749) * pole
    a = np.cross(pole, [0, 0, 1.0])
    a = a / np.linalg.norm(a)
    b = np.cross(pole, a)
    s = np.linspace(0, TAU, 181)
    items = []
    for lat in range(-60, 61, 30):
        items.append(
            (
                np.array([L.on_globe(lat, q) for q in np.linspace(0, 360, 181)]),
                {"color": PALE, "lw": 0.9, "zorder": 1},
            )
        )
    for lon in range(0, 360, 30):
        items.append(
            (
                np.array([L.on_globe(q, lon) for q in np.linspace(-88, 88, 91)]),
                {"color": PALE, "lw": 0.9, "zorder": 1},
            )
        )
    for angle in (20, 40, 60, 80, 100):
        c, d = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        items.append(
            (
                c * pole + d * (np.outer(np.cos(s), a) + np.outer(np.sin(s), b)),
                {"color": BLUE, "lw": 1.1, "zorder": 2, "alpha": 0.7},
            )
        )
    for (lat, lon), tone in (
        ((21.3, -157.9), RUST),
        ((28.9, -118.3), RUST),
        ((33.7, -118.4), GREEN),
    ):
        x = L.on_globe(lat, lon)
        v = np.cross(w, x)
        items.append((np.array([x, x + 28 * v]), {"color": tone, "lw": 3.0, "zorder": 5}))
        items.append((np.array([x]), {"color": tone, "marker": "o", "ms": 7, "zorder": 6}))
    items.append(
        (np.array([pole]), {"color": GOLD, "marker": "o", "ms": 11, "mec": INK, "zorder": 6})
    )
    art = [ax.plot([], [], **style)[0] for _, style in items]

    def draw(k):
        lon = math.radians(-118 + 38 * math.sin(TAU * k / 100))
        lat = math.radians(28)
        eye = np.array(
            [math.cos(lat) * math.cos(lon), math.cos(lat) * math.sin(lon), math.sin(lat)]
        )
        east = np.array([-math.sin(lon), math.cos(lon), 0])
        north = np.cross(eye, east)
        for (p, _), line in zip(items, art, strict=True):
            q = np.where((p @ eye > 0)[:, None], p, np.nan)
            line.set_data(q @ east, q @ north)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-pullin",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Пластина на пружині, напругу поволі підвищують. Праворуч: сила пружини (пряма) й електрична сила (крива); перетини — рівноваги, зелена стійка, іржава ні. На третині зазору вони зустрічаються й зникають, а пластина злипається з електродом. Знизу частота малих коливань: рівно в цю мить вона дійшла до нуля.",
)
def pullin(rng):
    fig = plt.figure(figsize=(8.2, 4.4), layout="constrained")
    grid = fig.add_gridspec(2, 2, width_ratios=(1, 1.25), height_ratios=(1.6, 1))
    left, force, freq = (
        fig.add_subplot(grid[:, 0]),
        fig.add_subplot(grid[0, 1]),
        fig.add_subplot(grid[1, 1]),
    )
    left.set(xlim=(-1.1, 1.1), ylim=(-0.25, 2.3))
    left.set_axis_off()
    left.add_patch(Rectangle((-0.9, -0.14), 1.8, 0.14, fc=INK))
    left.add_patch(Rectangle((-0.9, 2.1), 1.8, 0.1, fc=GREY))
    body = left.add_patch(Rectangle((-0.8, 1.0), 1.6, 0.16, fc=BLUE))
    spring = left.plot([], [], color=INK, lw=1.8)[0]
    left.axhline(2 / 3, color=GREY, ls=":", lw=1.2)
    left.text(0.98, 2 / 3 + 0.03, "$x=d/3$", ha="right", va="bottom", fontsize=10)
    u = np.linspace(0, 0.93, 400)
    force.plot(u, u, color=INK, lw=2)
    pull = force.plot([], [], color=BLUE, lw=2)[0]
    good = force.plot([], [], "o", color=GREEN, ms=8, zorder=5)[0]
    bad = force.plot([], [], "o", color=RUST, ms=8, zorder=5)[0]
    force.set(
        xlim=(0, 0.93),
        ylim=(0, 1),
        xlabel="$x/d$",
        ylabel="сила",
        xticks=[0, 1 / 3],
        xticklabels=["$0$", "$1/3$"],
        yticks=[],
    )
    q = np.linspace(0, 1 / 3, 300)
    freq.plot(np.sqrt(L.drive(q)), np.sqrt(L.stiffness(q)), color=GREEN, lw=2)
    spot = freq.plot([], [], "o", color=GREEN, ms=8, zorder=5)[0]
    freq.set(
        xlim=(0, 1.08),
        ylim=(0, 1.08),
        xlabel="напруга, у частках межі",
        ylabel="частота",
        xticks=[0, 0.5, 1],
        xticklabels=["$0$", "$0{,}5$", "$1$"],
        yticks=[0, 1],
    )

    def draw(k):
        volt = min(k / 75, 1.035)
        c = 4 / 27 * volt**2
        roots = np.sort(np.roots([1, -2, 1, -c]).real) if volt <= 1 else np.array([])
        x = roots[0] if volt <= 1 else min(0.985, 1 / 3 + 0.0009 * max(k - 77, 0) ** 3)
        y = 1 - x
        body.set_y(y)
        turns = np.linspace(0, 1, 161)
        spring.set_data(0.13 * np.sin(TAU * 7 * turns), y + 0.16 + (2.1 - y - 0.16) * turns)
        pull.set_data(u, c / (1 - u) ** 2)
        if volt <= 1:
            good.set_data([roots[0]], [roots[0]])
            bad.set_data([roots[1]], [roots[1]])
            spot.set_data([volt], [math.sqrt(max(L.stiffness(roots[0]), 0))])
        else:
            good.set_data([], [])
            bad.set_data([], [])
            spot.set_data([], [])
        return []

    return FuncAnimation(fig, draw, frames=105)


def _hull(angle, ice, base):
    c, s = math.cos(angle), math.sin(angle)
    turn = np.array([[c, -s], [s, c]])
    hull = np.array(
        [[-1, 0.45], [-0.93, -0.35], [-0.5, -0.62], [0.5, -0.62], [0.93, -0.35], [1, 0.45]]
    )
    house = np.array([[-0.42, 0.45], [-0.42, 1.0], [0.42, 1.0], [0.42, 0.45]])
    frost = np.array([[-0.5, 1.0], [-0.42, 1.0 + ice], [0.42, 1.0 + ice], [0.5, 1.0]])
    return [p @ turn.T + base for p in (hull, house, frost)]


@figure(
    f"{NODE}-trawler",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Те саме судно з $0$, $20$ і $28$ тоннами льоду на надбудові. Що ближче до перекидання, то *повільніше* й плавніше воно хитається. Знизу $1/T^2$ проти маси льоду — пряма: за двома вимірами видно, де вона дійде до нуля.",
)
def trawler(rng):
    fig, axes = plt.subplots(
        2, 1, figsize=(7.6, 5.2), layout="constrained", height_ratios=(1.15, 1)
    )
    ax = axes[0]
    ax.set(xlim=(-1.6, 7.8), ylim=(-0.9, 1.75))
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax.fill_between([-1.6, 7.8], -0.9, 0, color=BLUE, alpha=0.18, lw=0)
    ax.plot([-1.6, 7.8], [0, 0], color=BLUE, lw=1.2)
    full = L.critical_load(8, 14, 20)
    masses = (0.0, 20.0, 28.0)
    ships = []
    for i, m in enumerate(masses):
        base = np.array([3.1 * i, 0.0])
        shapes = [
            ax.add_patch(Polygon(p, closed=True, fc=c, ec=INK, lw=1.2, zorder=3))
            for p, c in zip(_hull(0, 0.012 * m, base), (RUST, SAND, "#ffffff"), strict=True)
        ]
        ships.append((base, m, 8 / math.sqrt(1 - m / full), shapes))
    ax = axes[1]
    x = np.array([0, full])
    ax.plot(x, [1 / 64, 0], color=INK, lw=1.8)
    ax.plot([0, 20], [1 / 64, 1 / 196], "o", color=BLUE, ms=9, zorder=5)
    ax.plot(full, 0, "X", color=RUST, ms=12, zorder=5, clip_on=False)
    ax.annotate("$T=8$ с", (0, 1 / 64), (12, 0), textcoords="offset points", va="center")
    ax.annotate("$T=14$ с", (20, 1 / 196), (10, 6), textcoords="offset points", va="center")
    ax.set(
        xlim=(-1, 33),
        ylim=(0, 0.0175),
        xlabel="лід, т",
        ylabel="$1/T^2$, с$^{-2}$",
        xticks=[0, 10, 20, full],
        xticklabels=["$0$", "$10$", "$20$", "$29{,}7$"],
        yticks=[0, 0.005, 0.01, 0.015],
        yticklabels=["$0$", "$0{,}005$", "$0{,}010$", "$0{,}015$"],
    )

    def draw(k):
        t = k / 128 * 56
        for base, m, period, shapes in ships:
            n = max(1, round(56 / period))
            for shape, p in zip(
                shapes, _hull(0.2 * math.sin(TAU * n * t / 56), 0.012 * m, base), strict=True
            ):
                shape.set_xy(p)
        return []

    return FuncAnimation(fig, draw, frames=128)


@figure(
    f"{NODE}-collision",
    node=NODE,
    caption="Рух зображення, коли камера наближається до стіни. Ліворуч виміряне поле й точка, де воно дорівнює нулю, — туди летить дрон; три великі стрілки — дані задачі. Далі те саме поле, розкладене на два лінійні: розтяг $\\frac1\\tau E$ (іржавий) й обертання навколо осі зору (зелене, стрілки збільшено).",
)
def collision(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.2, 3.3), layout="constrained")
    points = np.array([(-100, 60), (140, -20), (40, -120)], dtype=float)
    speed = np.array([(-64, 18), (40, 10), (10, -40)], dtype=float)
    b, a = L.fit_affine(points, speed)
    focus = np.linalg.solve(a, -b)
    gx, gy = np.meshgrid(np.linspace(-150, 210, 10), np.linspace(-150, 110, 8))
    p = np.stack([gx.ravel(), gy.ravel()])
    parts = (a, np.trace(a) / 2 * np.eye(2), (a - a.T) / 2)
    for ax, m, tone, size in zip(axes, parts, (BLUE, RUST, GREEN), (1.9, 1.9, 0.8), strict=True):
        v = m @ (p - focus[:, None])
        ax.quiver(
            *p, *v, color=tone, angles="xy", scale_units="xy", scale=size, width=0.006, alpha=0.75
        )
        ax.plot(*focus, "o", color=INK, ms=7, zorder=5)
        ax.set(xlim=(-205, 265), ylim=(-200, 160))
        ax.set_aspect("equal")
        _bare(ax)
    axes[0].quiver(
        *points.T,
        *speed.T,
        color=INK,
        angles="xy",
        scale_units="xy",
        scale=1.0,
        width=0.013,
        zorder=6,
    )
    axes[0].plot(*points.T, "o", color=INK, ms=5, zorder=6)
    return fig
