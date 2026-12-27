"""Арнольд, §9 — зсув у часі, перетин фазових кривих, три види кривих, замкнені підгрупи площини,
намотка тора, дві пружини; сарос, заставка, цикли генераторів, розділення кільця."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from mathkit.core import phase_curves as P
from mathkit.core.rectification import driven, transition
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.02.09"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


def _path(field, start, end, count, sub=8):
    z = [np.asarray(start, dtype=float)]
    t = np.linspace(0, end, count)
    for a, b in itertools.pairwise(t):
        z.append(transition(field, z[-1], a, b, sub))
    return t, np.array(z).T


def _pendulum(_t, z):
    return np.stack([z[1], -np.sin(z[0])])


@figure(
    f"{NODE}-shift",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Маятник пускають двічі, вдруге пізніше. Праворуч два різні розв'язки, зсунуті в часі. Ліворуч, у фазовому просторі, — одна й та сама крива, по якій дві точки біжать одна за одною.",
)
def shift(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.6), layout="constrained", width_ratios=(1, 1.6))
    t, z = _path(_pendulum, [2.0, 0.0], 25, 501)
    period = 8.35
    lag = 1.6

    def state(s):
        return np.array([np.interp(s % period, t, z[0]), np.interp(s % period, t, z[1])])

    axes[0].plot(*z, color=PALE, lw=2)
    s = np.linspace(-2, 11, 400)
    for shift_, tone in ((0, BLUE), (lag, RUST)):
        axes[1].plot(s, state(s - shift_)[0], color=tone, lw=2)
    dots = [axes[0].plot([], [], "o", color=c, ms=10, zorder=5)[0] for c in (BLUE, RUST)]
    marks = [axes[1].plot([], [], "o", color=c, ms=8, zorder=5)[0] for c in (BLUE, RUST)]
    now = axes[1].axvline(0, color=INK, lw=1)
    axes[0].set(xlabel="$x$", ylabel="$\\dot x$", xlim=(-2.4, 2.4), ylim=(-2.1, 2.1))
    axes[1].set(xlabel="$t$", ylabel="$x$", xlim=(-2, 11), ylim=(-2.4, 2.4))
    for ax in axes:
        _bare(ax)

    def draw(k):
        q = period * k / 110
        now.set_xdata([q, q])
        for dot, mark, d in zip(dots, marks, (0, lag), strict=True):
            x, y = state(q - d)
            dot.set_data([x], [y])
            mark.set_data([q], [x])
        return []

    return FuncAnimation(fig, draw, frames=110)


@figure(
    f"{NODE}-cross",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Кулька у двох ямах, яку розгойдують. Слід на площині $(x,\\dot x)$ (іржавий) перетинає сам себе: закон залежить від часу. Коли додати вісь часу, інтегральна крива (синя) ніде не перетинається.",
)
def cross(rng):
    fig = plt.figure(figsize=(5.8, 5.2))
    ax = fig.add_axes([-0.14, -0.12, 1.28, 1.24], projection="3d", computed_zorder=False)
    t, z = _path(driven, [1.3, 0.3], 22, 700, 4)
    floor = -7
    ax.plot(z[0], z[1], 0 * t + floor, color=RUST, lw=1.8, zorder=1)
    ax.plot(z[0], z[1], t, color=BLUE, lw=2.2, zorder=3)
    ends = [
        np.array([[z[0, i], z[1, i], floor], [z[0, i], z[1, i], t[i]]]) for i in range(0, 700, 50)
    ]
    ax.add_collection3d(
        Line3DCollection(ends, colors=GREY, linewidths=0.8, linestyles=":", zorder=2)
    )
    ax.set(xlim=(-1.6, 1.6), ylim=(-1.2, 1.2), zlim=(floor, 22))
    ax.set_box_aspect((1, 0.9, 1.5), zoom=0.74)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(22, 3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-kinds",
    node=NODE,
    caption="Фазові криві бувають лише трьох видів. Точка — рівновага; петля — цикл; решта ніде себе не перетинає, хоч і може вічно намотуватися (тут — на граничний цикл зсередини й ззовні).",
)
def kinds(rng):
    fig, ax = plt.subplots(figsize=(5.4, 4.6), layout="constrained")

    def field(_t, z):
        return np.stack([z[1], 0.35 * (1 - z[0] ** 2) * z[1] - z[0]])

    _, loop = _path(field, [2.0, 0.0], 60, 2400, 2)
    for start, tone in (([0.12, 0.0], BLUE), ([3.6, 2.6], GREEN)):
        _, z = _path(field, start, 32, 1300, 2)
        ax.plot(*z, color=tone, lw=1.5)
        for i in (150, 420):
            ax.annotate(
                "", z[:, i + 6], z[:, i], arrowprops={"arrowstyle": "-|>", "color": tone, "lw": 1.5}
            )
    ax.plot(*loop[:, -400:], color=RUST, lw=3.4, zorder=4)
    ax.plot(0, 0, "o", color=INK, ms=9, zorder=5)
    ax.set(xlabel="$x$", ylabel="$\\dot x$")
    _bare(ax)
    return fig


@figure(
    f"{NODE}-subgroups",
    node=NODE,
    caption="Замкнені підгрупи площини — прямі суми замкнених підгруп прямої: точка, послідовність точок, решітка, пряма, сім'я паралельних прямих. Шоста — уся площина.",
)
def subgroups(rng):
    fig, axes = plt.subplots(1, 5, figsize=(9.6, 2.2), layout="constrained")
    e, f = np.array([0.9, 0.3]), np.array([-0.15, 0.85])
    n = np.arange(-6, 7)
    s = np.linspace(-9, 9, 2)
    axes[1].plot(*np.outer(e, n), "o", color=BLUE, ms=5)
    grid = np.array([a * e + b * f for a in n for b in n]).T
    axes[2].plot(*grid, "o", color=BLUE, ms=5)
    axes[3].plot(*np.outer(e, s), color=BLUE, lw=2.4)
    for b in n:
        axes[4].plot(*(np.outer(e, s) + (b * f)[:, None]), color=BLUE, lw=2)
    for ax in axes:
        ax.plot(0, 0, "o", color=RUST, ms=8, zorder=5)
        ax.set(xlim=(-2.2, 2.2), ylim=(-2.2, 2.2), aspect="equal")
        _bare(ax)
        ax.spines[["top", "right"]].set_visible(True)
    return fig


@figure(
    f"{NODE}-torus",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Дві незалежні пружини: фазова крива живе на торі. Частоти відносяться як $1:\\sqrt2$, тож крива ніколи не замикається й не перетинає себе, але поволі заповнює тор щільно.",
)
def torus(rng):
    fig = plt.figure(figsize=(6.2, 4.6))
    ax = fig.add_axes([-0.16, -0.3, 1.32, 1.6], projection="3d", computed_zorder=False)
    u, w = np.meshgrid(np.linspace(0, TAU, 60), np.linspace(0, TAU, 30))
    r = 1 + 0.42 * np.cos(w)
    ax.plot_surface(
        r * np.cos(u),
        r * np.sin(u),
        0.42 * np.sin(w),
        color="#e6dfca",
        lw=0,
        rasterized=True,
        zorder=1,
        rstride=1,
        cstride=1,
    )
    t = np.linspace(0, 26 * TAU, 4000)
    x = P.torus_winding(t, math.sqrt(2))
    normal = np.stack(
        [
            np.cos(math.sqrt(2) * t) * np.cos(t),
            np.cos(math.sqrt(2) * t) * np.sin(t),
            np.sin(math.sqrt(2) * t),
        ]
    )
    line = ax.plot([], [], [], color=BLUE, lw=1.3, zorder=3)[0]
    dot = ax.plot([], [], [], "o", color=RUST, ms=8, zorder=5)[0]
    ax.set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.25), zlim=(-0.7, 0.7))
    ax.set_box_aspect((2.5, 2.5, 1.4), zoom=0.92)
    ax.set_axis_off()

    def draw(k):
        elev, azim = 38, 30 + 0.6 * k
        ax.view_init(elev, azim)
        a, b = math.radians(elev), math.radians(azim)
        eye = np.array([math.cos(a) * math.cos(b), math.cos(a) * math.sin(b), math.sin(a)])
        seen = (eye @ normal > 0.03) & ~(
            (x[2] < 0.05) & (np.hypot(x[0], x[1]) < 0.78) & (eye[:2] @ x[:2] > 0)
        )
        n = min(4000, 60 + int(4000 * (k / 130) ** 1.6))
        y = np.where(seen, x, np.nan)
        line.set_data_3d(*y[:, :n])
        dot.set_data_3d(*y[:, n - 1 : n])
        return []

    return FuncAnimation(fig, draw, frames=145)


@figure(
    f"{NODE}-springs",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Те саме очима спостерігача, який бачить лише положення $(x_1,x_2)$. Ліворуч відношення частот $2$: замкнена крива. Праворуч $\\sqrt2$: слід заповнює прямокутник. Самоперетини тут — тіні тора, а не справжні.",
)
def springs(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.8), layout="constrained")
    t = np.linspace(0, 150, 3000)
    arts = []
    for ax, ratio in zip(axes, (2.0, math.sqrt(2)), strict=True):
        z = P.two_springs(t, ratio, phase=0.9)
        line = ax.plot([], [], color=BLUE, lw=1.3)[0]
        dot = ax.plot([], [], "o", color=RUST, ms=8, zorder=5)[0]
        ax.add_patch(Rectangle((-1, -1), 2, 2, fill=False, ec=GREY, lw=1))
        ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), aspect="equal")
        ax.set_axis_off()
        arts.append((z, line, dot))

    def draw(k):
        n = min(2999, 20 + int(2980 * (k / 110) ** 1.5))
        for z, line, dot in arts:
            line.set_data(z[0, :n], z[2, :n])
            dot.set_data([z[0, n]], [z[2, n]])
        return []

    return FuncAnimation(fig, draw, frames=125)


@figure(
    f"{NODE}-saros",
    node=NODE,
    caption="Через скільки місяців Сонце, Місяць і вузол орбіти сходяться знову? Для кожного числа повних синодичних місяців показано, на скільки діб воно відрізняється від цілого числа драконічних. Рекорди — іржаві; $223$ місяці — сарос.",
)
def saros(rng):
    fig, ax = plt.subplots(figsize=(7.2, 3.7), layout="constrained")
    k = np.arange(1, 372)
    gap = np.abs(k * P.SYNODIC - np.round(k * P.SYNODIC / P.DRACONIC) * P.DRACONIC)
    ax.vlines(k, gap, 20, color=PALE, lw=0.8)
    ax.plot(k, gap, ".", color=BLUE, ms=4)
    for m, _, g in P.near_returns(P.SYNODIC, P.DRACONIC, 371)[2:]:
        ax.plot(m, abs(g), "o", color=RUST, ms=8, zorder=5)
        if m >= 35:
            ax.annotate(f"${m}$", (m, abs(g)), (6, -4), textcoords="offset points", color=RUST)
    ax.set(
        yscale="log",
        ylim=(0.02, 20),
        xlim=(0, 375),
        xlabel="синодичних місяців",
        ylabel="розбіжність, доби",
        yticks=[0.1, 1, 10],
        yticklabels=["$0{,}1$", "$1$", "$10$"],
        xticks=[0, 100, 200, 300],
    )
    ax.minorticks_off()
    return fig


@figure(
    f"{NODE}-logo",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Заставка на маленькому екрані, поле руху $24\\times15$. Синій логотип стартував так, що $x_0-y_0$ ділиться на $3$, і потрапляє в кут. Іржавий зсунуто на одну клітинку — він ходить своїм замкненим колом повз усі кути.",
)
def logo(rng):
    fig, ax = plt.subplots(figsize=(6.4, 4.2), layout="constrained")
    w, h = 24, 15
    n = np.arange(0, 2 * math.lcm(w, h) + 1)
    ax.add_patch(Rectangle((0, 0), w, h, fc="#f3efe2", ec=INK, lw=2))
    for c in ((0, 0), (w, 0), (0, h), (w, h)):
        ax.plot(*c, "s", color=INK, ms=8, zorder=6, clip_on=False)
    arts = []
    for (x0, y0), tone in (((9, 3), BLUE), ((10, 3), RUST)):
        x, y = P.bounce(n, x0, w), P.bounce(n, y0, h)
        arts.append(
            (
                x,
                y,
                ax.plot([], [], color=tone, lw=1.6, alpha=0.75)[0],
                ax.plot([], [], "s", color=tone, ms=13, zorder=5)[0],
            )
        )
    ax.set(xlim=(-0.7, w + 0.7), ylim=(-0.7, h + 0.7), aspect="equal")
    ax.set_axis_off()

    def draw(k):
        m = min(len(n) - 1, 2 * k)
        for x, y, line, dot in arts:
            line.set_data(x[: m + 1], y[: m + 1])
            dot.set_data([x[m]], [y[m]])
        return []

    return FuncAnimation(fig, draw, frames=130)


@figure(
    f"{NODE}-rho",
    node=NODE,
    caption="Послідовність $s\\mapsto f(s)$ на скінченній множині станів. Ліворуч $f$ довільна: хвіст, а тоді цикл, схоже на літеру $\\rho$. Праворуч $f$ оборотна: хвоста не може бути, як і в фазової кривої.",
)
def rho(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.6), layout="constrained")
    a = np.linspace(0, TAU, 12, endpoint=False)
    ring = np.stack([np.cos(a - np.pi / 2), np.sin(a - np.pi / 2)])
    tail = np.stack([np.linspace(-0.25, -0.02, 7) * 2.2 - 0.02, np.linspace(-3.4, -1.32, 7)])
    ax = axes[0]
    walk = np.concatenate([tail, ring, ring[:, :1]], axis=1)
    for i in range(walk.shape[1] - 1):
        ax.annotate(
            "",
            walk[:, i + 1],
            walk[:, i],
            arrowprops={
                "arrowstyle": "-|>",
                "color": BLUE if i >= 7 else RUST,
                "lw": 1.6,
                "shrinkA": 5,
                "shrinkB": 5,
            },
        )
    ax.plot(*tail, "o", color=RUST, ms=7)
    ax.plot(*ring, "o", color=BLUE, ms=7)
    ax.set(xlim=(-2.4, 2.4), ylim=(-3.6, 1.3), aspect="equal")
    ax = axes[1]
    for (cx, cy), radius, m, tone in (
        ((-0.9, -0.6), 1.35, 15, BLUE),
        ((1.7, 0.45), 0.8, 9, GREEN),
        ((1.5, -2.2), 0.55, 6, PURPLE),
        ((-0.7, -2.95), 0.0, 1, INK),
    ):
        b = np.linspace(0, TAU, m, endpoint=False)
        pts = np.stack([cx + radius * np.cos(b), cy + radius * np.sin(b)])
        ax.plot(*pts, "o", color=tone, ms=7)
        for i in range(m if m > 1 else 0):
            ax.annotate(
                "",
                pts[:, (i + 1) % m],
                pts[:, i],
                arrowprops={
                    "arrowstyle": "-|>",
                    "color": tone,
                    "lw": 1.6,
                    "shrinkA": 5,
                    "shrinkB": 5,
                },
            )
    ax.set(xlim=(-2.5, 2.7), ylim=(-3.6, 1.4), aspect="equal")
    for ax in axes:
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-ring",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Круг усередині кільця. Жоден потік на площині їх не роз'єднає: іржаві точки замкнені в синьому паркані. У третьому вимірі досить підняти точки за віддаллю від центра, і між класами проходить площина.",
)
def ring(rng):
    fig = plt.figure(figsize=(6.0, 5.0))
    ax = fig.add_axes([-0.14, -0.14, 1.28, 1.28], projection="3d", computed_zorder=False)
    a = rng.uniform(0, TAU, 420)
    r = np.concatenate([np.sqrt(rng.uniform(0, 1, 120)), np.sqrt(rng.uniform(4, 9, 300))])
    pts = np.stack([r * np.cos(a), r * np.sin(a)])
    low = ax.plot([], [], [], ".", color=RUST, ms=6, zorder=2)[0]
    high = ax.plot([], [], [], ".", color=BLUE, ms=6, zorder=5)[0]
    x, y = np.meshgrid(np.linspace(-3.2, 3.2, 2), np.linspace(-3.2, 3.2, 2))
    ax.plot_surface(x, y, 0 * x, color="#e6dfca", alpha=0.5, lw=0, zorder=3)
    ax.set(xlim=(-3, 3), ylim=(-3, 3), zlim=(-3, 6.5))
    ax.set_box_aspect((1, 1, 1), zoom=1.05)
    ax.set_axis_off()

    def draw(k):
        s = 0.5 - 0.5 * math.cos(TAU * k / 120)
        z = P.lift(pts, s)
        low.set_data_3d(*z[:, :120])
        high.set_data_3d(*z[:, 120:])
        ax.view_init(16 + 20 * (1 - s), 20 + 60 * math.sin(TAU * k / 120))
        return []

    return FuncAnimation(fig, draw, frames=120)
