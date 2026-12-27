"""Арнольд, §8 — підняті графіки, пучок розв'язків, камінь крізь Землю, заглушка космонавта,
рівняння Клеро, поверхня p² = t, складка, перетворення Лежандра; стиковка, драбина, навігація, вежа."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Polygon
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from mathkit.core import higher_order as H
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.02.08"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


@figure(
    f"{NODE}-lift",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Графіки $\\sin t$ і $\\cos t$ перетинаються, хоч обидва — розв'язки $\\ddot x=-x$. Додаймо третю координату $\\dot x$: дві спіралі не мають спільних точок. Перетин — лише тінь на стіні.",
)
def lift(rng):
    fig = plt.figure(figsize=(6.4, 4.8))
    ax = fig.add_axes([-0.12, -0.18, 1.24, 1.36], projection="3d", computed_zorder=False)
    t = np.linspace(0, 2.2 * TAU, 260)
    for x, v, tone in ((np.sin(t), np.cos(t), BLUE), (np.cos(t), -np.sin(t), RUST)):
        ax.plot(t, v, x, color=tone, lw=2.6, zorder=4)
        ax.plot(t, 0 * t + 2.2, x, color=tone, lw=1.5, alpha=0.6, zorder=1)
    cross = TAU / 8 + np.arange(5) * np.pi
    cross = cross[cross < t[-1]]
    ax.plot(cross, 0 * cross + 2.2, np.sin(cross), "o", color=INK, ms=5, zorder=2)
    for c in cross:
        ax.plot(
            [c, c],
            [math.cos(c), -math.sin(c)],
            [math.sin(c)] * 2,
            color=INK,
            lw=1,
            ls=":",
            zorder=3,
        )
    ax.set(xlim=(0, t[-1]), ylim=(-1.2, 2.2), zlim=(-1.3, 1.3))
    ax.set_box_aspect((2.4, 1.2, 0.9), zoom=1.05)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(16, -90 + 42 * math.sin(TAU * k / 110))
        return []

    return FuncAnimation(fig, draw, frames=110)


@figure(
    f"{NODE}-fan",
    node=NODE,
    caption="Одна точка ще не визначає розв'язку рівняння другого порядку: з неї виходить ціле віяло, по одному графіку на кожен нахил. Для $\\ddot x=-x$ через час $\\pi$ віяло збирається знову, і тоді двох точок замало, щоб вибрати розв'язок.",
)
def fan(rng):
    fig, ax = plt.subplots(figsize=(6.8, 3.4), layout="constrained")
    t = np.linspace(-0.25, 1.35 * np.pi, 200)
    for v in np.linspace(-1.6, 1.6, 13):
        ax.plot(t, 0.6 * np.cos(t) + v * np.sin(t), color=BLUE, lw=1.3, alpha=0.8)
    ax.plot([0, np.pi], [0.6, -0.6], "o", color=RUST, ms=9, zorder=5)
    ax.axhline(0, color=GREY, lw=0.8, zorder=0)
    ax.set(
        xlim=(t[0], t[-1]),
        xlabel="$t$",
        ylabel="$x$",
        xticks=[0, np.pi],
        xticklabels=["$0$", "$\\pi$"],
        yticks=[],
    )
    return fig


@figure(
    f"{NODE}-shaft",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Камінь, кинутий у шахту крізь однорідну Землю (вигляд з-над полюса; обертання дуже перебільшене). Шахта крутиться разом із Землею, а камінь іде по еліпсу з центром у центрі Землі й випереджає її стінку: відхилення на схід.",
)
def shaft(rng):
    fig, ax = plt.subplots(figsize=(4.6, 4.6), layout="constrained")
    spin = 0.13
    ax.add_patch(Circle((0, 0), 1, fc="#dfe6da", ec=INK, lw=1.4))
    q = np.linspace(0, TAU, 200)
    ax.plot(*H.shaft_orbit(q, spin), color=PALE, lw=1.6, zorder=2)
    hole = Polygon(np.zeros((4, 2)), fc="#fbfaf5", ec=GREY, lw=1, zorder=1)
    ax.add_patch(hole)
    trail = ax.plot([], [], color=RUST, lw=2.4, zorder=3)[0]
    stone = ax.plot([], [], "o", color=RUST, ms=10, zorder=4)[0]
    ax.set(xlim=(-1.12, 1.12), ylim=(-1.12, 1.12), aspect="equal")
    ax.set_axis_off()

    def draw(k):
        s = TAU * k / 120
        a = spin * s
        e, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
        w, r = 0.045, 0.995
        hole.set_xy([r * e + w * n, -r * e + w * n, -r * e - w * n, r * e - w * n])
        trail.set_data(*H.shaft_orbit(np.linspace(0, s, 100), spin))
        stone.set_data(*H.shaft_orbit(np.array([s]), spin))
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-cap",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Заглушка, кинута до Землі. Ліворуч дві орбіти (різницю збільшено): кругова орбіта станції та ледь витягнута орбіта заглушки. Праворуч те саме очима космонавта: заглушка йде вниз, обганяє його, піднімається й повертається зверху.",
)
def cap(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.7), layout="constrained", width_ratios=(1, 1.25))
    q = np.linspace(0, TAU, 240)
    v = 0.16
    ax = axes[0]
    ax.add_patch(Circle((0, 0), 0.6, fc="#dfe6da", ec=GREY, lw=1))
    ax.plot(np.cos(q), np.sin(q), color=BLUE, lw=1.4)
    r, s = H.relative_motion(q, radial=-v)
    ax.plot((1 + r) * np.cos(q + s), (1 + r) * np.sin(q + s), color=RUST, lw=1.4)
    a_dot = ax.plot([], [], "s", color=BLUE, ms=8, zorder=5)[0]
    b_dot = ax.plot([], [], "o", color=RUST, ms=7, zorder=5)[0]
    ax.set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.25), aspect="equal")
    ax.set_axis_off()
    ax = axes[1]
    ax.plot(s / v, r / v, color=PALE, lw=1.6)
    trail = ax.plot([], [], color=RUST, lw=2.4)[0]
    dot = ax.plot([], [], "o", color=RUST, ms=9, zorder=5)[0]
    ax.plot(0, 0, "s", color=BLUE, ms=11, zorder=6)
    ax.annotate("", (0.2, 1.75), (-0.6, 1.75), arrowprops={"arrowstyle": "->", "color": INK})
    ax.text(0.3, 1.75, "напрям польоту", va="center")
    ax.annotate("", (4.75, -1.6), (4.75, -0.8), arrowprops={"arrowstyle": "->", "color": INK})
    ax.text(4.6, -1.75, "до Землі", ha="right", va="center")
    ax.set(xlim=(-0.8, 5), ylim=(-2, 2), aspect="equal")
    ax.set_axis_off()

    def draw(k):
        n = 2 * k % 240
        a_dot.set_data([math.cos(q[n])], [math.sin(q[n])])
        b_dot.set_data([(1 + r[n]) * math.cos(q[n] + s[n])], [(1 + r[n]) * math.sin(q[n] + s[n])])
        trail.set_data(s[: n + 1] / v, r[: n + 1] / v)
        dot.set_data([s[n] / v], [r[n] / v])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-clairaut",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рівняння Клеро $x=t\\dot x-\\frac{\\dot x^2}2$: через кожну точку під параболою йдуть дві дотичні. Кожна дотична складається з двох половин: синя належить одному рівнянню, іржава — другому. Сама парабола теж розв'язок.",
)
def clairaut(rng):
    fig, ax = plt.subplots(figsize=(6.4, 4.2), layout="constrained")
    t = np.linspace(-3, 3, 200)
    for p in np.linspace(-3, 3, 17):
        ax.plot(t, p * t - p**2 / 2, color=PALE, lw=0.8, zorder=1)
    ax.plot(t, t**2 / 2, color=INK, lw=2.6, zorder=4)
    left = ax.plot([], [], color=BLUE, lw=2.6, zorder=3)[0]
    right = ax.plot([], [], color=RUST, lw=2.6, zorder=3)[0]
    dot = ax.plot([], [], "o", color=INK, ms=7, zorder=5)[0]
    ax.set(xlim=(-3, 3), ylim=(-3.2, 3.4), xlabel="$t$", ylabel="$x$")
    _bare(ax)

    def draw(k):
        p = 1.9 * math.sin(TAU * k / 100)
        for line, s in ((left, np.array([-3, p])), (right, np.array([p, 3]))):
            line.set_data(s, p * s - p**2 / 2)
        dot.set_data([p], [p**2 / 2])
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-surface",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рівняння $\\dot x^2=t$ на поверхні $p^2=t$ у просторі $(t,x,p)$. На поверхні інтегральні криві гладкі (сині). Загострення мають лише їхні тіні на площині $(t,x)$ — там, де поверхня стоїть вертикально.",
)
def surface(rng):
    fig = plt.figure(figsize=(6.0, 5.0))
    ax = fig.add_axes([-0.15, -0.14, 1.3, 1.28], projection="3d", computed_zorder=False)
    p, x = np.meshgrid(np.linspace(-1.2, 1.2, 41), np.linspace(-1.5, 1.5, 21))
    ax.plot_surface(
        p**2,
        x,
        p,
        color="#c7d6e4",
        alpha=0.45,
        lw=0,
        rasterized=True,
        zorder=2,
        rstride=1,
        cstride=1,
    )
    q = np.linspace(-1.2, 1.2, 81)
    floor = -2.1
    up, down = [], []
    for c in np.linspace(-1.5, 1.5, 9):
        y = c + 2 * q**3 / 3
        ok = np.abs(y) <= 1.5
        up.append(np.stack([q[ok] ** 2, y[ok], q[ok]], 1))
        down.append(np.stack([q[ok] ** 2, y[ok], 0 * q[ok] + floor], 1))
    ax.add_collection3d(Line3DCollection(up, colors=BLUE, linewidths=2, zorder=3))
    ax.add_collection3d(Line3DCollection(down, colors=BLUE, linewidths=1.4, zorder=1))
    ax.plot([0, 0], [-1.5, 1.5], [0, 0], color=RUST, lw=2.6, zorder=4)
    ax.plot([0, 0], [-1.5, 1.5], [floor, floor], color=RUST, lw=2.6, zorder=1)
    ax.set(xlim=(0, 1.44), ylim=(-1.5, 1.5), zlim=(floor, 1.2))
    ax.set_box_aspect((1.1, 1.5, 1.6), zoom=0.9)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(20, -38 + 40 * math.sin(TAU * k / 110))
        return []

    return FuncAnimation(fig, draw, frames=110)


@figure(
    f"{NODE}-fold",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рівняння Клеро $x=t\\dot x-\\dot x^3$. Поверхня зіткана з прямих $p=\\text{const}$; згин (іржавий) — усі нерегулярні точки. Його тінь $4t^3=27x^2$ обгинає тіні прямих і має вістря.",
)
def fold(rng):
    fig = plt.figure(figsize=(6.0, 5.0))
    ax = fig.add_axes([-0.15, -0.14, 1.3, 1.28], projection="3d", computed_zorder=False)
    p, t = np.meshgrid(np.linspace(-1.1, 1.1, 45), np.linspace(-1.2, 3, 22))
    ax.plot_surface(
        t,
        p * t - p**3,
        p,
        color="#c7d6e4",
        alpha=0.45,
        lw=0,
        rasterized=True,
        zorder=2,
        rstride=1,
        cstride=1,
    )
    floor = -2.6
    ps = np.linspace(-1.1, 1.1, 17)
    ends = np.array([-1.2, 3.0])
    ax.add_collection3d(
        Line3DCollection(
            [np.stack([ends, q * ends - q**3, 0 * ends + q], 1) for q in ps],
            colors=BLUE,
            linewidths=1.2,
            zorder=3,
        )
    )
    ax.add_collection3d(
        Line3DCollection(
            [np.stack([ends, q * ends - q**3, 0 * ends + floor], 1) for q in ps],
            colors=BLUE,
            linewidths=0.8,
            zorder=1,
        )
    )
    q = np.linspace(-1, 1, 101)
    e = H.clairaut_envelope(lambda p: 3 * p**2, lambda p: p**3, q)
    ax.plot(*e, q, color=RUST, lw=3, zorder=4)
    ax.plot(*e, 0 * q + floor, color=RUST, lw=3, zorder=1.5)
    ax.set(xlim=(-1.2, 3), ylim=(-2.2, 2.2), zlim=(floor, 1.2))
    ax.set_box_aspect((1.5, 1.4, 1.5), zoom=0.82)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(24, -75 + 42 * math.sin(TAU * k / 110))
        return []

    return FuncAnimation(fig, draw, frames=110)


@figure(
    f"{NODE}-dual",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Перетворення Лежандра. Дотична котиться по кривій ліворуч; її нахил $a$ і перетин з віссю $-b$ стають точкою $(a,b)$ праворуч. Точка малює двоїсту криву. Кутові ліворуч відповідає прямий відрізок праворуч.",
)
def dual(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.8), layout="constrained")

    def f(p):
        return np.where(p > 0.4, 0.5 * p**2 + 0.35 * (p - 0.4), 0.5 * p**2)

    p = np.linspace(-2, 2, 801)
    axes[0].plot(p, f(p), color=INK, lw=2.4)
    path = (
        [(q, q) for q in np.linspace(-1.5, 0.4, 42)]
        + [(0.4, a) for a in np.linspace(0.4, 0.75, 14)]
        + [(q, q + 0.35) for q in np.linspace(0.4, 1.5, 26)]
    )
    path = np.array(path + path[::-1])
    b = path[:, 1] * path[:, 0] - f(path[:, 0])
    line = axes[0].plot([], [], color=RUST, lw=2)[0]
    touch = axes[0].plot([], [], "o", color=RUST, ms=8, zorder=5)[0]
    foot = axes[0].plot([], [], "o", color=BLUE, ms=7, zorder=5)[0]
    order = np.argsort(path[:, 1], kind="stable")
    axes[1].plot(path[order, 1], b[order], color=PALE, lw=2.4)
    trail = axes[1].plot([], [], color=BLUE, lw=2.6)[0]
    point = axes[1].plot([], [], "o", color=RUST, ms=8, zorder=5)[0]
    for ax in axes:
        ax.axvline(0, color=GREY, lw=0.8, zorder=0)
        ax.axhline(0, color=GREY, lw=0.8, zorder=0)
        _bare(ax)
    axes[0].set(xlim=(-2, 2), ylim=(-1.5, 2.3), xlabel="$p$", ylabel="$f$")
    axes[1].set(xlim=(-2, 2.3), ylim=(-0.6, 1.8), xlabel="$a$", ylabel="$b$")

    def draw(k):
        q, a = path[k]
        s = np.array([-2.0, 2.0])
        line.set_data(s, a * s - b[k])
        touch.set_data([q], [f(q)])
        foot.set_data([0], [-b[k]])
        n = min(k, 81) + 1
        trail.set_data(path[:n, 1], b[:n])
        point.set_data([a], [b[k]])
        return []

    return FuncAnimation(fig, draw, frames=len(path))


@figure(
    f"{NODE}-docking",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Станція попереду на $10$ км (квадрат), обидва апарати летять праворуч, Земля внизу. Синій *загальмував* на $0{,}6$ м/с: опустився, розігнався й через виток точно біля станції. Іржавий додав стільки ж і за виток опинився вдвічі далі від станції.",
)
def docking(rng):
    fig, ax = plt.subplots(figsize=(7.8, 3.2), layout="constrained")
    omega = TAU / (92 * 60)
    q = np.linspace(0, TAU, 181)
    v = 10_000 / (3 * 92 * 60) / omega / 1000
    paths = [H.relative_motion(q, along=s * v) for s in (-1, 1)]
    ax.axhline(0, color=GREY, lw=1, zorder=0)
    ax.plot(10, 0, "s", color=INK, ms=13, zorder=4)
    trails, dots = [], []
    for (r, s), tone in zip(paths, (BLUE, RUST), strict=True):
        ax.plot(s, r, color=PALE, lw=1.4, zorder=1)
        trails.append(ax.plot([], [], color=tone, lw=2.4, zorder=2)[0])
        dots.append(ax.plot([], [], "o", color=tone, ms=9, zorder=5)[0])
    ax.set(
        xlim=(-12, 12),
        ylim=(-3, 3),
        xlabel="уздовж орбіти, км",
        yticks=[-2, 0, 2],
        ylabel="висота, км",
        xticks=[-10, 0, 10],
    )

    def draw(k):
        n = min(180, 2 * k)
        for (r, s), trail, dot in zip(paths, trails, dots, strict=True):
            trail.set_data(s[: n + 1], r[: n + 1])
            dot.set_data([s[n]], [r[n]])
        return []

    return FuncAnimation(fig, draw, frames=112)


@figure(
    f"{NODE}-ladder",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Драбина ковзає кінцями по зовнішніх стінах. Її положення обгинають астроїду (іржава); пронести можна, доки внутрішній ріг (точка) лежить поза обвідною. Тут драбина найдовша: ріг точно на кривій.",
)
def ladder(rng):
    fig, ax = plt.subplots(figsize=(4.8, 4.8), layout="constrained")
    a, b = 1.2, 0.9
    size = H.longest_ladder(a, b)
    ax.add_patch(Polygon([(a, b), (4, b), (4, 4), (a, 4)], fc="#e6dfca", ec=INK, lw=1.4))
    ax.plot([0, 0, 4], [4, 0, 0], color=INK, lw=2.4)
    for q in np.linspace(0.02, np.pi / 2 - 0.02, 19):
        ax.plot([size * math.cos(q), 0], [0, size * math.sin(q)], color=PALE, lw=0.8, zorder=1)
    q = np.linspace(0, np.pi / 2, 100)
    ax.plot(size * np.cos(q) ** 3, size * np.sin(q) ** 3, color=RUST, lw=2.6, zorder=3)
    ax.plot(a, b, "o", color=INK, ms=8, zorder=6)
    bar = ax.plot([], [], color=BLUE, lw=5, solid_capstyle="round", zorder=4)[0]
    ax.set(xlim=(-0.08, 3.2), ylim=(-0.08, 3.2), aspect="equal")
    ax.set_axis_off()

    def draw(k):
        q = np.pi / 4 - np.pi / 4 * math.cos(TAU * k / 100)
        bar.set_data([size * math.cos(q), 0], [0, size * math.sin(q)])
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-schuler",
    node=NODE,
    caption="Похибка місця, коли акселерометр завищує прискорення на $10^{-4}g$. Пунктир — наївне $\\frac{bt^2}2$. Насправді хибне місце нахиляє платформу, тяжіння починає «виправляти» помилку, і вона лише гойдається з періодом $84{,}4$ хв.",
)
def schuler(rng):
    fig, ax = plt.subplots(figsize=(6.8, 3.6), layout="constrained")
    t = np.linspace(0, 5, 500)
    bias = 9.81e-4
    ax.plot(t, H.schuler_error(3600 * t, bias) / 1000, color=BLUE, lw=2.6)
    ax.plot(t, bias * (3600 * t) ** 2 / 2000, color=RUST, lw=1.8, ls="--")
    ax.set(
        xlim=(0, 5),
        ylim=(0, 4),
        xlabel="години польоту",
        ylabel="похибка, км",
        yticks=[0, 1, 2, 3, 4],
        xticks=range(6),
    )
    return fig


@figure(
    f"{NODE}-tower",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Два залізні ядра, $45$ і $0{,}45$ кг, падають із вежі $56$ м. Майже всю дорогу їх не розрізнити; праворуч відстань між ними в метрах. Вона росте як $t^4$ і біля землі майже метр.",
)
def tower(rng):
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 4.4), layout="constrained", width_ratios=(1, 1.7))
    g, h = 9.81, 56.0
    ks = [H.drag_rate(m) for m in (45.0, 0.45)]
    t = np.linspace(0, H.fall_time(h, ks[0]), 100)
    drop = [np.log(np.cosh(t * math.sqrt(k * g))) / k for k in ks]
    ax = axes[0]
    ax.add_patch(
        Polygon([(-1.6, 0), (-0.5, 0), (-0.5, 56), (-1.6, 56)], fc="#e6dfca", ec=INK, lw=1.2)
    )
    ax.axhline(0, color=INK, lw=2)
    big = ax.plot([], [], "o", color=INK, ms=17)[0]
    small = ax.plot([], [], "o", color=RUST, ms=8)[0]
    ax.set(xlim=(-1.8, 2), ylim=(-1, 60))
    ax.set_axis_off()
    ax = axes[1]
    gap = drop[0] - drop[1]
    ax.plot(t, gap, color=PALE, lw=1.6)
    line = ax.plot([], [], color=RUST, lw=2.6)[0]
    ax.set(
        xlim=(0, 3.6),
        ylim=(0, 1),
        xlabel="$t$, с",
        ylabel="відстань, м",
        xticks=[0, 1, 2, 3],
        yticks=[0, 0.5, 1],
    )

    def draw(k):
        n = min(k, 99)
        big.set_data([0.2], [h - drop[0][n]])
        small.set_data([1.2], [h - drop[1][n]])
        line.set_data(t[: n + 1], gap[: n + 1])
        return []

    return FuncAnimation(fig, draw, frames=118)
