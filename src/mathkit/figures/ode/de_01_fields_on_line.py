"""Арнольд, §2 — чому гладке поле має єдині розв'язки, вузли й сідла, перевернутий маятник, чаша
Лотки — Вольтерра, цикли, атрактор Лоренца; водяний годинник, епідемія, Адріатика, олівець."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from mathkit.core import line_fields as L
from mathkit.core.ode import rk4
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.01.02"
GREY = "#bbbbbb"
PALE_BLUE, PALE_RUST = "#8fb3d6", "#dc9a78"
TAU = 2 * np.pi
POND = (1.0, 1.0, 1.0, 1.0)


def _bare(ax):
    ax.set(xticks=[], yticks=[])


def _arrow(ax, x, y, tone, size=11):
    """Стрілка посередині ламаної."""
    i = len(x) // 2
    ax.annotate(
        "",
        (x[i + 1], y[i + 1]),
        (x[i], y[i]),
        arrowprops={"arrowstyle": "-|>", "color": tone, "lw": 0, "mutation_scale": size},
    )


@figure(
    f"{NODE}-uniqueness",
    node=NODE,
    caption="Угорі — швидкість, унизу — розв'язки. Ліворуч $\\dot x=x^{2/3}$: швидкість біля нуля спадає повільно, точка встигає дійти до рівноваги й може зійти з неї будь-коли. Праворуч $\\dot x=-\\sin x$: графік затиснутий у кут між прямими $\\pm kx$, і до рівноваги потрібна вічність.",
)
def uniqueness(rng):
    fig, axes = plt.subplots(
        2, 2, figsize=(7.6, 5.2), layout="constrained", height_ratios=(1, 1.35)
    )
    x = np.linspace(-1.2, 1.2, 401)
    for ax, v in zip(axes[0], (np.cbrt(x) ** 2, -np.sin(x)), strict=True):
        ax.fill_between(x, -np.abs(x) * 1.05, np.abs(x) * 1.05, color="#e4ebd9", lw=0)
        ax.axhline(0, color=GREY, lw=0.8)
        ax.plot(x, v, color=GOLD, lw=2.4)
        ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), xlabel="$x$")
        _bare(ax)
    axes[0, 0].set(title="$v=x^{2/3}$", ylabel="$v$")
    axes[0, 1].set(title="$v=-\\sin x$")
    t = np.linspace(-6, 6, 500)
    low = axes[1, 0]
    for delay, tone in ((-6, PALE_BLUE), (-3, PALE_BLUE), (0, BLUE), (3, PALE_BLUE)):
        low.plot(
            t,
            np.where(t > delay, ((t - delay) / 3) ** 3, np.nan),
            color=tone,
            lw=2.2 if delay == 0 else 1.5,
        )
    for delay in (-3, 0, 3):
        low.plot(t, np.where(t < delay, ((t - delay) / 3) ** 3, np.nan), color=PALE_BLUE, lw=1.5)
    low.plot(t, 0 * t, color=RUST, lw=2.4, zorder=2)
    low.plot([0], [0], "o", color=INK, ms=7, zorder=5)
    low.set(xlim=(-6, 6), ylim=(-3, 3), xlabel="$t$", ylabel="$x$")
    _bare(low)
    low = axes[1, 1]
    for start in (-2.4, -1.2, -0.45, -0.15, -0.03, 0.03, 0.15, 0.45, 1.2, 2.4):
        low.plot(t, 2 * np.arctan(np.tan(start / 2) * np.exp(-0.8 * t)), color=BLUE, lw=1.5)
    low.plot(t, 0 * t, color=RUST, lw=2.4)
    low.set(xlim=(-6, 6), ylim=(-3, 3), xlabel="$t$")
    _bare(low)
    return fig


@figure(
    f"{NODE}-nodes",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Система $\\dot x_1=x_1$, $\\dot x_2=kx_2$, коли $k$ повільно зростає. Сідло випрямляється в горизонтальні прямі ($k=0$), ті згинаються у вузол, вузол проходить через промені ($k=1$) і далі притискається до осі $x_1$.",
)
def nodes(rng):
    fig, ax = plt.subplots(figsize=(4.8, 4.9), layout="constrained")
    ks = np.concatenate(
        [
            np.linspace(-1.5, 0, 30),
            np.full(8, 0.0),
            np.linspace(0, 1, 22),
            np.full(8, 1.0),
            np.linspace(1, 2.4, 26),
            np.full(8, 2.4),
        ]
    )
    ks = np.concatenate([ks, ks[::-3]])
    angles = np.linspace(0, TAU, 25)[:-1] + TAU / 48
    lines = [ax.plot([], [], color=BLUE, lw=1.6)[0] for _ in angles]
    axes_lines = [ax.plot([], [], color=RUST, lw=2)[0] for _ in range(2)]
    quiver = None
    seeds = 0.62 * np.stack([np.cos(angles), np.sin(angles)])
    quiver = ax.quiver(
        *seeds,
        *seeds,
        color=BLUE,
        pivot="mid",
        scale=26,
        width=0.011,
        headwidth=4.2,
        headlength=4.5,
        headaxislength=4,
        zorder=3,
    )
    ax.plot([0], [0], "o", color=INK, ms=7, zorder=5)
    title = ax.set_title("")
    ax.set(xlim=(-1, 1), ylim=(-1, 1), aspect="equal", xlabel="$x_1$", ylabel="$x_2$")
    _bare(ax)
    t = np.linspace(-9, 9, 721)

    def draw(i):
        k = ks[i]
        for line, seed in zip(lines, seeds.T, strict=True):
            path = L.product_flow(k, seed, t)
            line.set_data(*np.where(np.abs(path).max(0) < 1.3, path, np.nan))
        for line, way in zip(axes_lines, ((1, 0), (0, 1)), strict=True):
            line.set_data([-1.2 * way[0], 1.2 * way[0]], [-1.2 * way[1], 1.2 * way[1]])
        v = np.stack([seeds[0], k * seeds[1]])
        quiver.set_UVC(*(v / np.maximum(np.hypot(*v), 1e-9)))
        title.set_text(f"$k={k:.2f}$".replace(".", "{,}").replace("=-0{,}00", "=0{,}00"))
        return []

    return FuncAnimation(fig, draw, frames=ks.size)


@figure(
    f"{NODE}-inverted",
    node=NODE,
    caption="Перевернутий маятник: $\\dot x_1=x_2$, $\\dot x_2=x_1$. Для кожного відхилення $x_1$ є рівно одна швидкість — на зеленій прямій, — з якою він дійде до верхньої точки. Трохи слабший поштовх — і він падає назад, трохи сильніший — перевалюється.",
)
def inverted(rng):
    fig, ax = plt.subplots(figsize=(5.0, 4.8), layout="constrained")
    s = np.linspace(-3.2, 3.2, 200)
    for size in (0.3, 0.7, 1.15):
        for sign in (1, -1):
            for x, y in (
                (sign * size * np.cosh(s), sign * size * np.sinh(s)),
                (sign * size * np.sinh(s), sign * size * np.cosh(s)),
            ):
                ax.plot(x, y, color=PALE_BLUE, lw=1.4)
                _arrow(ax, x, y, BLUE)
    line = np.array([-2, 2])
    ax.plot(line, line, color=RUST, lw=2.2)
    ax.plot(line, -line, color=GREEN, lw=2.6)
    for sign in (1, -1):
        ax.annotate(
            "",
            (sign * 0.8, -sign * 0.8),
            (sign * 1.1, -sign * 1.1),
            arrowprops={"arrowstyle": "-|>", "color": GREEN, "lw": 2.4},
        )
        ax.annotate(
            "",
            (sign * 1.35, sign * 1.35),
            (sign * 1.05, sign * 1.05),
            arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2.2},
        )
    ax.plot([0], [0], "o", color=INK, ms=7, zorder=5)
    ax.set(
        xlim=(-1.7, 1.7),
        ylim=(-1.7, 1.7),
        aspect="equal",
        xlabel="відхилення $x_1$",
        ylabel="швидкість $x_2$",
    )
    _bare(ax)
    return fig


@figure(
    f"{NODE}-bowl",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чому карасі й щуки ходять по колу. Поверхня — графік $p(x)+q(y)$, чаша з одним дном. Величина $p+q$ не змінюється, тож точка котиться стінкою на сталій висоті й мусить повернутися. Унизу — її тінь, фазова крива.",
)
def bowl(rng):
    fig = plt.figure(figsize=(5.8, 4.8))
    ax = fig.add_axes((-0.12, -0.16, 1.24, 1.3), projection="3d", computed_zorder=False)
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 0.85), zoom=0.82)
    floor = 0.7
    levels = (2.12, 2.45, 2.95, 3.5)
    turn = np.linspace(0, TAU, 121)
    rings = []
    for height in np.concatenate([[2.0005], np.linspace(2.02, 3.5, 26)]):
        # радіус лінії рівня вздовж кожного напряму — бісекцією в опуклій ямі
        low, high = np.zeros(turn.size), np.full(turn.size, 6.0)
        for side in (np.cos(turn), np.sin(turn)):
            high = np.where(
                side < 0, np.minimum(high, -0.999999 / np.where(side < 0, side, -1)), high
            )
        for _ in range(50):
            mid = (low + high) / 2
            deep = L.prey_integral((1 + mid * np.cos(turn), 1 + mid * np.sin(turn)), *POND) < height
            low, high = np.where(deep, mid, low), np.where(deep, high, mid)
        rings.append((1 + low * np.cos(turn), 1 + low * np.sin(turn), np.full(turn.size, height)))
    grid = np.array(rings)
    ax.plot_surface(
        grid[:, 0],
        grid[:, 1],
        grid[:, 2],
        color="#e6e0cd",
        alpha=0.62,
        shade=False,
        lw=0.3,
        edgecolor="#cdc6b1",
        zorder=2,
        rstride=2,
        cstride=6,
    )
    movers = []
    for level, tone in zip(levels, (GREEN, BLUE, RUST, PURPLE), strict=True):
        low_y = np.linspace(1e-4, 1, 20001)
        start = low_y[int(np.argmax(L.prey_integral((1 + 0 * low_y, low_y), *POND) < level))]
        _, _, z = L.prey_orbit((1, start), *POND, n=240)
        ax.plot(*z, floor, color=tone, lw=1.8, zorder=1)
        ax.plot(*z, level, color=tone, lw=2.2, zorder=3)
        movers.append(
            (
                z,
                level,
                ax.plot([], [], [], "o", color=tone, ms=7, zorder=5)[0],
                ax.plot([], [], [], "o", color=tone, ms=4, zorder=1.5)[0],
            )
        )
    ax.plot([1], [1], [floor], "o", color=INK, ms=4, zorder=1.5)
    top = 3.6
    for way in ((top, 0), (0, top)):
        ax.plot([0, way[0]], [0, way[1]], [floor, floor], color=INK, lw=1.2, zorder=1)
    ax.text(top * 1.08, 0, floor, "карасі", ha="center", va="center", fontsize=10)
    ax.text(0, top * 1.08, floor, "щуки", ha="center", va="center", fontsize=10)
    ax.set(xlim=(0, 3.6), ylim=(0, 3.6), zlim=(floor, 3.5))

    def draw(k):
        ax.view_init(27, 225 + 40 * np.sin(TAU * k / 120))
        for z, level, dot, shade in movers:
            i = int(2 * k / 120 * 239) % 239
            dot.set_data_3d([z[0, i]], [z[1, i]], [level])
            shade.set_data_3d([z[0, i]], [z[1, i]], [floor])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-rough",
    node=NODE,
    caption="Модель Лотки — Вольтерра негруба. Посередині — сама модель, цикл замкнений. Ліворуч карасям трохи бракує корму, праворуч вони трохи допомагають одне одному. Поправки дрібні, а доля ставка інша: спокій або дедалі більший розмах. Рівновага лишається в усіх трьох.",
)
def rough(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.4, 3.1), layout="constrained", sharey=True)
    for ax, eps, tone, name in zip(
        axes,
        (-0.04, 0.0, 0.04),
        (GREEN, BLUE, RUST),
        ("$\\varepsilon<0$", "$\\varepsilon=0$", "$\\varepsilon>0$"),
        strict=True,
    ):
        field = L.predator_prey(*POND, extra=lambda x, y, e=eps: (e * x, 0.0))
        _, z = rk4(field, 0, [1, 0.45], 46, 6000)
        ax.plot(*z.T, color=tone, lw=1.4)
        ax.plot([1], [1 + eps], "o", color=INK, ms=6)
        ax.plot(*z[0], "o", color=tone, ms=6)
        ax.set(title=name, xlim=(0, 3.4), ylim=(0, 3.4), aspect="equal", xlabel="карасі")
        _bare(ax)
    axes[0].set_ylabel("щуки")
    return fig


@figure(
    f"{NODE}-cycles",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Система $\\dot r=cr-r^3+r^5$, $\\dot\\varphi=1$. При $c=0$ з рівноваги народжується стійкий цикл (зелений), росте назустріч нестійкому (іржавий), при $c=\\frac14$ вони зливаються і зникають. Відтоді рух іде в нескінченність. Праворуч — радіуси циклів залежно від $c$.",
)
def cycles(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.8, 3.9), layout="constrained")
    ring = np.linspace(0, TAU, 200)
    r = np.linspace(0, 1.15, 500)
    c = r**2 - r**4
    calm = r < math.sqrt(0.5)
    right.plot(c[calm], r[calm], color=GREEN, lw=2.6)
    right.plot(c[~calm], r[~calm], color=RUST, lw=2.6, ls="--")
    right.plot([-0.12, 0], [0, 0], color=GREEN, lw=2.6)
    right.plot([0, 0.32], [0, 0], color=RUST, lw=2.6, ls="--")
    marker = right.axvline(0, color=INK, lw=1.2)
    spots = [right.plot([], [], "o", color=tone, ms=8, zorder=5)[0] for tone in (GREEN, RUST)]
    right.set(
        xlim=(-0.12, 0.32),
        ylim=(-0.03, 1.12),
        xlabel="$c$",
        ylabel="$r$",
        xticks=[0, 0.25],
        xticklabels=["0", "1/4"],
        yticks=[0, 1],
    )
    paths = [left.plot([], [], color=BLUE, lw=1.1)[0] for _ in range(2)]
    rings = [left.plot([], [], color=tone, lw=2.6)[0] for tone in (GREEN, RUST)]
    middle = left.plot([0], [0], "o", ms=7, zorder=5)[0]
    left.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), aspect="equal", xlabel="$x$", ylabel="$y$")
    _bare(left)
    values = np.concatenate(
        [
            np.linspace(-0.1, 0.25, 80),
            np.full(8, 0.25),
            np.linspace(0.25, 0.31, 20),
            np.full(12, 0.31),
        ]
    )

    def draw(k):
        value = values[k]
        marker.set_xdata([value, value])
        middle.set_color(GREEN if value <= 0 else RUST)
        radii = L.cycle_radii(value)
        pair = (
            {0: (None, None), 1: (None, radii[0]) if value <= 0 else (radii[0],) * 2, 2: radii}[
                len(radii)
            ]
            if radii
            else (None, None)
        )
        for line, spot, radius in zip(rings, spots, pair, strict=True):
            line.set_data([], []) if radius is None else line.set_data(
                radius * np.cos(ring), radius * np.sin(ring)
            )
            spot.set_data([], []) if radius is None else spot.set_data([value], [radius])
        for path, start in zip(paths, (0.04, 0.97 * pair[1] if pair[1] else 0.5), strict=True):
            t, z = rk4(
                lambda _, q: value * q - q**3 + q**5 if abs(q[0]) < 1.3 else 0 * q,
                0,
                [start],
                60,
                1500,
            )
            keep = z[:, 0] < 1.25
            path.set_data((z[:, 0] * np.cos(t))[keep], (z[:, 0] * np.sin(t))[keep])
        return []

    return FuncAnimation(fig, draw, frames=values.size)


@figure(
    f"{NODE}-attractor",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Атрактор Лоренца. Дві точки стартують майже разом (відстань $10^{-3}$) і спершу йдуть невідрізненно, а потім розходяться по різних крилах. Обидві лишаються на тій самій фігурі: погоду на місяць не передбачити, а клімат — можна.",
)
def attractor(rng):
    fig = plt.figure(figsize=(5.6, 4.6))
    ax = fig.add_axes((-0.12, -0.12, 1.24, 1.24), projection="3d", computed_zorder=False)
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=1.12)
    _, long = rk4(L.lorenz, 0, [1, 1, 20], 60, 12000)
    line = long[1000:].copy()
    thin = line[::2]
    pieces = np.stack([thin[:-1], thin[1:]], 1)
    ax.add_collection3d(Line3DCollection(pieces, colors="#cdc7b5", linewidths=0.6, zorder=1))
    start = long[1000]
    span, steps = 24, 4800
    runs = [rk4(L.lorenz, 0, start + shift, span, steps)[1] for shift in (0, 1e-3)]
    tails = [ax.plot([], [], [], color=tone, lw=2, zorder=3)[0] for tone in (BLUE, RUST)]
    dots = [
        ax.plot([], [], [], "o", color=tone, ms=8 - 2 * i, zorder=4 + i)[0]
        for i, tone in enumerate((BLUE, RUST))
    ]
    center = line.mean(0)
    size = 23
    ax.set(
        xlim=(center[0] - size, center[0] + size),
        ylim=(center[1] - size, center[1] + size),
        zlim=(center[2] - size, center[2] + size),
    )
    frames = 150

    def draw(k):
        ax.view_init(18, -60 + 90 * k / frames)
        i = int((k + 1) / frames * steps)
        for run, tail, dot in zip(runs, tails, dots, strict=True):
            tail.set_data_3d(*run[max(0, i - 110) : i + 1].T)
            dot.set_data_3d(*run[i : i + 1].T)
        return []

    return FuncAnimation(fig, draw, frames=frames)


@figure(
    f"{NODE}-clepsydra",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Два водяні годинники, отвір унизу. У прямому циліндрі вода спершу падає швидко, а наприкінці ледь сочиться: поділки треба ставити нерівно. У посудині з $r\\sim x^{1/4}$ рівень спадає рівномірно.",
)
def clepsydra(rng):
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.6), layout="constrained")
    x = np.linspace(0, 1, 200)
    shapes = (np.full(x.size, 0.6), 0.75 * x**0.25)
    marks = ([(1 - h / 6) ** 2 for h in range(7)], [1 - h / 6 for h in range(7)])
    parts = []
    for ax, wall, ticks in zip(axes, shapes, marks, strict=True):
        for sign in (1, -1):
            ax.plot(sign * wall, x, color=INK, lw=2.4)
        ax.plot([-wall[0], wall[0]], [0, 0], color=INK, lw=2.4)
        for hour, mark in enumerate(ticks):
            edge = np.interp(mark, x, wall)
            ax.plot([edge + 0.03, edge + 0.11], [mark, mark], color=INK, lw=1)
            if hour in (0, 1, 2, 3, 6) if ax is axes[0] else hour < 6:
                ax.text(edge + 0.15, mark, str(hour), va="center", fontsize=9)
        ax.set(xlim=(-1.1, 1.1), ylim=(-0.25, 1.06), aspect="equal")
        ax.set_axis_off()
        water = ax.fill_betweenx(x, -wall, wall, color=PALE_BLUE, lw=0)
        jet = ax.plot([0, 0], [0, -0.22], color=PALE_BLUE, lw=3)[0]
        parts.append([ax, wall, water, jet])

    def draw(k):
        share = min(k / 84, 1)
        for part, level in zip(parts, (float(L.cylinder_level(share)), 1 - share), strict=True):
            ax, wall, water, jet = part
            water.remove()
            y = np.linspace(0, level, 100)
            w = np.interp(y, x, wall)
            part[2] = ax.fill_betweenx(y, -w, w, color=PALE_BLUE, lw=0)
            jet.set_linewidth(4 * level**0.25 if level > 1e-4 else 0)
        return []

    return FuncAnimation(fig, draw, frames=96)


@figure(
    f"{NODE}-epidemic",
    node=NODE,
    caption="Епідемія з $R_0=2{,}5$ у площині «здорові — хворі». Кожна крива починається майже в правому куті й іде ліворуч. Хворих стає менше лише після $S=\\frac1{R_0}$ (пунктир), але розгін несе далі. Зелена крива: контакти обмежили рівно так, щоб зупинитися на пунктирі.",
)
def epidemic(rng):
    fig, ax = plt.subplots(figsize=(6.6, 3.9), layout="constrained")
    r0 = 2.5
    ax.fill([0, 1, 0], [0, 0, 1], color="#f1eee2", lw=0)
    s = np.linspace(L.spared(r0), 1, 400)
    ax.plot(s, L.infected(s, r0), color=RUST, lw=2.6)
    i = 150
    ax.annotate(
        "",
        (s[i], L.infected(s[i], r0)),
        (s[i + 4], L.infected(s[i + 4], r0)),
        arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2},
    )
    limited = -math.log(1 / r0) / (1 - 1 / r0)
    s = np.linspace(1 / r0, 1, 300)
    ax.plot(s, L.infected(s, limited), color=GREEN, lw=2.6)
    ax.axvline(1 / r0, color=INK, lw=1.1, ls="--")
    ax.plot([L.spared(r0), 1 / r0], [0, 0], "o", ms=8, color=INK, clip_on=False, zorder=5)
    ax.text(L.spared(r0), 0.018, "11 %", ha="right", va="bottom")
    ax.text(1 / r0 - 0.012, 0.018, "40 %", ha="right", va="bottom")
    ax.set(
        xlim=(0, 1),
        ylim=(0, 0.3),
        xlabel="частка здорових $S$",
        ylabel="частка хворих $I$",
        xticks=[0, 0.5, 1],
        yticks=[0, 0.1, 0.2, 0.3],
    )
    return fig


@figure(
    f"{NODE}-adriatic",
    node=NODE,
    caption="Ліворуч — частка хижих риб в улові порту Фіуме; сірим позначено роки, коли через війну майже не рибалили. Праворуч — модель: рибальство пересуває середину циклу праворуч і вниз, до більшої кількості карасів і меншої — щук.",
)
def adriatic(rng):
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(8.0, 3.6), layout="constrained", width_ratios=(1.2, 1)
    )
    years = np.arange(1914, 1924)
    share = [11.9, 21.4, 22.1, 21.2, 36.4, 27.3, 16.0, 15.9, 14.8, 10.7]
    left.axvspan(1914.5, 1918.5, color="#e6e2d6", lw=0)
    left.bar(
        years,
        share,
        color=[PALE_RUST if 1915 <= y <= 1918 else PALE_BLUE for y in years],
        width=0.7,
        zorder=2,
    )
    left.set(
        xlabel="рік", ylabel="хижих, %", xticks=[1914, 1917, 1920, 1923], yticks=[0, 10, 20, 30]
    )
    k, l_, effort, b = 1.0, 0.5, 0.3, 0.185
    for (kk, ll), low, tone, name in (
        ((k, l_), 0.6, RUST, "без лову"),
        ((k - effort, l_ + effort), 0.42, BLUE, "з ловом"),
    ):
        _, _, z = L.prey_orbit((ll / b, low), kk, 1.0, ll, b)
        right.plot(*z, color=tone, lw=2.2)
        right.plot([ll / b], [kk], "o", color=tone, ms=7)
        i = z[1].argmax() if tone == RUST else z[0].argmax()
        right.text(z[0, i] + (0.8 if tone == RUST else 0.4), z[1, i], name, color=tone, va="center")
    right.annotate(
        "",
        ((l_ + effort) / b - 0.12, k - effort + 0.025),
        (l_ / b + 0.12, k - 0.025),
        arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.5},
    )
    right.set(xlim=(0, 9.4), ylim=(0, 1.65), xlabel="дрібна риба", ylabel="хижаки")
    _bare(right)
    return fig


@figure(
    f"{NODE}-pencil",
    node=NODE,
    caption="Скільки простоїть олівець на вістрі залежно від того, наскільки точно його поставили (шкала логарифмічна). Кожні десять разів точності додають лише чверть секунди. Там, де квантова механіка забороняє ставити точніше, пряма закінчується — на чотирьох секундах.",
)
def pencil(rng):
    fig, ax = plt.subplots(figsize=(6.8, 3.7), layout="constrained")
    omega, inertia = math.sqrt(3 * L.G / 0.36), 0.005 * 0.18**2 / 3
    limit = 2 * L.quantum_tilt(inertia, omega)
    ax.axvspan(1e-18, limit, color="#e6e2d6", lw=0)
    angle = np.geomspace(limit, 0.1, 100)
    ax.plot(angle, [L.fall_time(a / 2, omega) for a in angle], color=BLUE, lw=2.6)
    for start, name, way in (
        (math.radians(1), "око: $1^\\circ$", "left"),
        (1e-10 / 0.18, "один атом збоку", "left"),
        (limit, "невизначеність", "left"),
    ):
        y = L.fall_time(start / 2, omega)
        ax.plot([start], [y], "o", color=RUST, ms=8, zorder=5)
        ax.text(start * 3, y + 0.13, name, ha=way, va="bottom")
    ax.set(
        xscale="log",
        xlim=(1e-18, 30),
        ylim=(0, 4.8),
        xlabel="початкове відхилення, радіани",
        ylabel="час до падіння, с",
        xticks=[1e-15, 1e-10, 1e-5, 1],
    )
    ax.minorticks_off()
    return fig
