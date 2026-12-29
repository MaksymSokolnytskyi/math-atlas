"""Шабат, ч. 2, §13 — багатовимірні лишки: тор між двома площинами, трубка Лере, нитки ДНК, чотири рівноваги,
маятник, таблиці з підсумками."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import multivariable_residues as M
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.10.13"
GREY = "#bbbbbb"
CONVEX = ([(0, 0), (2, 0), (2.2, 1.6), (-0.2, 1.8)], ((1, 0.35), (-0.3, 1)))
INNER = ([(0, 0), (3, 0), (1.4, 2.6), (1.4, 0.8)], ((1, 0.5), (0.4, -1)))
ROWS, COLUMNS = (5, 4, 3), (6, 3, 3)


def turning(size, limits, zoom, elev=22, base=0):
    fig = plt.figure(figsize=size)
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d")
    ax.set(xlim=limits[0], ylim=limits[1], zlim=limits[2])
    ax.set_box_aspect([b - a for a, b in limits], zoom=zoom)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=elev, azim=base + 3.6 * n)
        return []

    return fig, ax, draw


@figure(
    f"{NODE}-torus",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Приклад зі с. 491 у тривимірній сфері $|z|^2+|w|^2=2$ (стереографічна проєкція). Площини $z=2w$ і $w=2z$ перетинають її по двох зчеплених колах. Тор $|z|=|w|=1$ стоїть між ними: стягнути його, не зачепивши жодного кола, не можна.",
)
def torus(rng):
    fig, ax, draw = turning((4.8, 4.4), ((-2.4, 2.4), (-2.4, 4.3), (-1.7, 1.7)), 1.2, 24, 20)
    flat = lambda z, w: (z.real / (1 - w.imag), z.imag / (1 - w.imag), w.real / (1 - w.imag))  # noqa: E731
    a, b = np.meshgrid(np.linspace(0, 2 * np.pi, 49), np.linspace(0, 2 * np.pi, 49))
    ax.plot_surface(
        *flat(np.exp(1j * a) / np.sqrt(2), np.exp(1j * b) / np.sqrt(2)),
        color=BLUE,
        alpha=0.28,
        linewidth=0.2,
        edgecolor="#2f5d8a55",
        rstride=2,
        cstride=2,
    )
    e = np.exp(1j * np.linspace(0, 2 * np.pi, 300)) / np.sqrt(5)
    ax.plot(*flat(2 * e, e), color=RUST, lw=3.2)
    ax.plot(*flat(e, 2 * e), color=GREEN, lw=3.2)
    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-tube",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Кограничний оператор Лере. Цикл $\\sigma$ (синій) лежить на полярній множині; навколо кожної його точки проведено коло $\\delta z$. Разом кола складають трубку $\\delta\\sigma$ на одиницю вищої розмірності, і вона полярної множини не торкається.",
)
def tube(rng):
    fig, ax, draw = turning((4.8, 3.8), ((-2.5, 2.5), (-2.5, 2.5), (-1.1, 1.1)), 1.22, 28)
    t = np.linspace(0, 2 * np.pi, 241)

    def curve(s):
        return np.array(
            [
                (2 + 0.3 * np.cos(3 * s)) * np.cos(s),
                (2 + 0.3 * np.cos(3 * s)) * np.sin(s),
                0.45 * np.sin(2 * s),
            ]
        )

    ax.plot(*curve(t), color=BLUE, lw=3)
    for s in np.linspace(0, 2 * np.pi, 48, endpoint=False):
        along = curve(s + 1e-4) - curve(s - 1e-4)
        along /= np.linalg.norm(along)
        one = np.cross(along, [0, 0, 1])
        one /= np.linalg.norm(one)
        two = np.cross(along, one)
        circle = curve(s)[:, None] + 0.33 * (np.outer(one, np.cos(t)) + np.outer(two, np.sin(t)))
        ax.plot(*circle, color=RUST, lw=1.1, alpha=0.8)
    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-strands",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Модель кільцевої ДНК: дві нитки, кожна замкнена, з коефіцієнтом зачеплення $3$ (за модулем). Його можна порахувати одним подвійним інтегралом, і жодний рух без розрізання його не змінить.",
)
def strands(rng):
    fig, ax, draw = turning((4.8, 3.6), ((-2.5, 2.5), (-2.5, 2.5), (-1, 1)), 1.22, 35)
    a, b = (np.vstack([c, c[:1]]) for c in M.strands(6, thin=0.42))
    ax.plot(*a.T, color=BLUE, lw=4.5)
    ax.plot(*b.T, color=RUST, lw=4.5)
    for p, q in zip(a[::10], b[::10], strict=True):
        ax.plot(*np.array([p, q]).T, color=GREY, lw=1.2)
    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-equilibria",
    node=NODE,
    caption="Дві квадратичні системи, кожна з чотирма рівновагами. Квадратики — сідла, кола — решта (вузли, фокуси). Опуклий чотирикутник: сідла навпроти. Трикутник із точкою всередині: у вершинах один тип, усередині інший. Третього не буває.",
)
def equilibria(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.9), layout="constrained")
    for ax, (points, mix) in zip(axes, (CONVEX, INNER), strict=True):
        p = np.array(points)
        (x0, y0), (x1, y1) = p.min(axis=0) - 0.9, p.max(axis=0) + 0.9
        x, y = np.meshgrid(np.linspace(x0, x1, 120), np.linspace(y0, y1, 120))
        field = M.through(points, mix)
        u, v = field(x, y)
        ax.streamplot(x, y, u, v, color="#8fb0c9", density=1.5, linewidth=0.9, arrowsize=0.8)
        order = [0, 1, 2, 3, 0] if points is CONVEX[0] else [0, 1, 2, 0]
        ax.plot(*p[order].T, color=INK, lw=1, ls="--")
        for point in points:
            saddle = np.linalg.det(M.jacobian(field, point)) < 0
            ax.plot(
                *point,
                "s" if saddle else "o",
                color=RUST if saddle else BLUE,
                ms=11,
                mec="white",
                zorder=5,
            )
        ax.set(xlim=(x0, x1), ylim=(y0, y1), xticks=[], yticks=[])
    return fig


@figure(
    f"{NODE}-pendulum",
    node=NODE,
    caption="Маятник. Ліворуч: смужка між енергіями $E$ і $E+dE$; точки поставлено через рівні проміжки часу. Де смужка товща, там маятник повільніший, і точки густіші. Праворуч: площа всередині кривої як функція енергії; її нахил — період (штрихова крива).",
)
def pendulum(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), layout="constrained")
    q = np.linspace(-np.pi, np.pi, 801)
    x, y = np.meshgrid(q, np.linspace(-2.4, 2.4, 301))
    axes[0].contour(
        x, y, y**2 / 2 - np.cos(x), levels=[-0.6, 0.2, 1.0, 1.7], colors=GREY, linewidths=0.9
    )
    low, high = M.momentum(q, 0.8), M.momentum(q, 0.95)
    for s in (1, -1):
        axes[0].fill_between(q, s * low, s * high, color=GOLD, alpha=0.55, lw=0)
    axes[0].plot(*M.motion(0.87, 48).T, "o", color=RUST, ms=4)
    axes[0].set(xlabel="$q$", ylabel="$p$", xlim=(-np.pi, np.pi), ylim=(-2.4, 2.4))
    e = np.linspace(-0.999, 0.985, 160)
    axes[1].plot(e, [M.area(v) for v in e], color=BLUE)
    axes[1].plot(e, [M.period(v) for v in e], color=RUST, ls="--")
    axes[1].set(xlabel="$E$", ylim=(0, 17))
    axes[1].text(-0.75, 7, "період", color=RUST)
    axes[1].text(0.1, 9.5, "площа", color=BLUE, ha="right")
    return fig


@figure(
    f"{NODE}-tables",
    node=NODE,
    caption="Опубліковано лише підсумки (на полях). Таблиць із такими підсумками $79$. Праворуч — у скількох із них ліва верхня клітинка дорівнює $0,1,2,\\dots$ (синє). Якщо дізнатися ще одну клітинку, варіантів лишається $19$ (іржаве).",
)
def tables(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.2), layout="constrained", width_ratios=(1, 1.5))
    ax = axes[0]
    for i in range(3):
        for j in range(3):
            ax.add_patch(
                plt.Rectangle(
                    (j, -i - 1),
                    1,
                    1,
                    facecolor=GOLD if (i, j) == (0, 0) else "none",
                    alpha=0.35 if (i, j) == (0, 0) else 1,
                    edgecolor=INK,
                    lw=1,
                )
            )
            ax.text(j + 0.5, -i - 0.5, "?", ha="center", va="center", fontsize=14)
        ax.text(3.5, -i - 0.5, str(ROWS[i]), ha="center", va="center", fontsize=14, color=BLUE)
        ax.text(i + 0.5, -3.5, str(COLUMNS[i]), ha="center", va="center", fontsize=14, color=BLUE)
    ax.set(aspect="equal", xlim=(-0.1, 4), ylim=(-4, 0.1))
    ax.set_axis_off()
    for shift, known, color in ((-0.2, (), BLUE), (0.2, (2,), RUST)):
        n = M.cell(ROWS, COLUMNS, known)
        axes[1].bar(np.arange(len(n)) + shift, n, width=0.38, color=color)
    axes[1].set(xlabel="значення клітинки", ylabel="таблиць")
    return fig
