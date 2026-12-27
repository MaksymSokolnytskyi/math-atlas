"""Арнольд, §7 — випрямлення без зміни часу, дві гілки, неінтегровне поле площин, трубка розв'язків,
лінійне наближення, продовження, випрямлення векторного поля; ряд Ейлера, годинник, дим, прогноз."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle
from mpl_toolkits.mplot3d.art3d import Line3DCollection, Poly3DCollection

from mathkit.core import rectification as W
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.02.07"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


def _ease(k, start, length):
    q = min(1.0, max(0.0, (k - start) / length))
    return q * q * (3 - 2 * q)


@figure(
    f"{NODE}-straight",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Випрямлення $\\dot x=x+t$ заміною $y=(x+t+1)e^{-t}$. Кожна точка їде лише вздовж своєї вертикалі, час не чіпаємо. Криві стають горизонтальними прямими, і питання про будь-який розв'язок стає питанням про сталу.",
)
def straight(rng):
    fig, ax = plt.subplots(figsize=(6.4, 4.0), layout="constrained")
    t = np.linspace(-1.6, 1.6, 200)
    curves = [(c * np.exp(t) - t - 1, c) for c in np.linspace(-1.6, 3.6, 14)]
    lines = [ax.plot([], [], color=BLUE, lw=1.6)[0] for _ in curves]
    walls = [ax.plot([], [], color=PALE, lw=0.8, zorder=0)[0] for _ in range(9)]
    ax.axvline(0, color=RUST, lw=1.8)
    ax.set(xlim=(-1.6, 1.6), ylim=(-2.6, 2.6), xlabel="$t$", ylabel="$x$")
    _bare(ax)
    for wall, q in zip(walls, np.linspace(-1.6, 1.6, 9), strict=True):
        wall.set_data([q, q], [-3, 3])

    def draw(k):
        s = _ease(k, 12, 40) - _ease(k, 75, 30)
        for line, (x, c) in zip(lines, curves, strict=True):
            line.set_data(t, (1 - s) * x + s * (c - 1))
        return []

    return FuncAnimation(fig, draw, frames=108)


@figure(
    f"{NODE}-branches",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чому не можна випрямити $\\dot x=-2tx^2$ на всій площині. Гладкі горби $x=\\frac1{t^2+C}$ ростуть і водночас притискаються до двох різних розв'язків, лівого й правого (іржаві). Дві паралельні прямі такої спільної границі не мають.",
)
def branches(rng):
    fig, ax = plt.subplots(figsize=(6.4, 4.0), layout="constrained")
    t = np.linspace(-3, 3, 1201)
    for c in (4, 1.5, 0.7, 0.35):
        ax.plot(t, W.two_branches(t, c), color=PALE, lw=1.3)
    for c in (0.4, 1.0, 2.0, 3.5):
        with np.errstate(divide="ignore"):
            x = 1 / (t**2 - c)
        ax.plot(t, np.where(np.abs(x) < 20, x, np.nan), color=PALE, lw=1.3)
    side = np.linspace(0.3, 3, 200)
    ax.plot(side, 1 / side**2, color=RUST, lw=2.6, zorder=4)
    ax.plot(-side, 1 / side**2, color=RUST, lw=2.6, zorder=4)
    ax.axhline(0, color=INK, lw=1)
    hot = ax.plot([], [], color=BLUE, lw=2.4, zorder=5)[0]
    ax.set(xlim=(-3, 3), ylim=(-2, 7), xlabel="$t$", ylabel="$x$")
    _bare(ax)

    def draw(k):
        c = 0.7 * math.exp(-6 * (1 - math.cos(TAU * k / 90)) / 2)
        hot.set_data(t, W.two_branches(t, c))
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-planes",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Поле площин $y\\,dx+dz=0$: уздовж осі $y$ площинки закручуються. Рушайте по іржавому квадрату, весь час лишаючись у площинах, — і повернетесь не туди, звідки вийшли, а вище. Тому жодна поверхня не дотикається до цього поля.",
)
def planes(rng):
    fig = plt.figure(figsize=(5.8, 5.0))
    ax = fig.add_axes([-0.1, -0.12, 1.2, 1.24], projection="3d", computed_zorder=False)
    tiles = []
    r = 0.17
    for x in np.linspace(-1.2, 1.2, 6):
        for y in np.linspace(-1.2, 1.2, 6):
            tiles.append(
                [
                    (x + a * r, y + b * r, -y * a * r)
                    for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))
                ]
            )
    ax.add_collection3d(
        Poly3DCollection(
            tiles, facecolor="#a9c3dc", edgecolor=BLUE, linewidths=0.7, alpha=0.75, zorder=2
        )
    )
    corners = [np.array([-0.7, -0.7, -0.98])]
    for step in ((1.4, 0), (0, 1.4), (-1.4, 0), (0, -1.4)):
        p = corners[-1]
        corners.append(p + np.array([step[0], step[1], -p[1] * step[0]]))
    path = np.array(corners)
    ax.plot(*path.T, color=RUST, lw=3, zorder=5)
    ax.plot(*path[0], "o", color=INK, ms=7, zorder=6)
    ax.plot(*path[-1], "o", color=RUST, ms=8, zorder=6)
    ax.plot(
        [path[0, 0], path[-1, 0]],
        [path[0, 1], path[-1, 1]],
        [path[0, 2], path[-1, 2]],
        color=INK,
        lw=1.4,
        ls="--",
        zorder=5,
    )
    ax.set(xlim=(-1.4, 1.4), ylim=(-1.4, 1.4), zlim=(-1.1, 1.1))
    ax.set_box_aspect((1, 1, 1.1), zoom=1.0)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(24, 40 + 3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-tube",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Перетворення $g_{t_0}^t$ для кульки у двох ямах, яку розгойдують. Диск початкових станів стає трубкою в розширеному фазовому просторі; кожен її зріз — дифеоморфний образ диска. Зрізи витягуються й згинаються, але ніколи не рвуться.",
)
def tube(rng):
    fig = plt.figure(figsize=(6.6, 4.6))
    ax = fig.add_axes([-0.12, -0.2, 1.24, 1.4], projection="3d", computed_zorder=False)
    ring = np.linspace(0, TAU, 145)
    z = np.stack([0.75 + 0.3 * np.cos(ring), 0.1 + 0.3 * np.sin(ring)])
    times = np.linspace(0, 5.2, 129)
    states = [z]
    for a, b in itertools.pairwise(times):
        states.append(W.transition(W.driven, states[-1], a, b, 6))
    states = np.array(states)
    tt = np.repeat(times[:, None], len(ring), 1)
    ax.plot_surface(
        tt,
        states[:, 0],
        states[:, 1],
        color="#b9cfe2",
        alpha=0.45,
        lw=0,
        rasterized=True,
        zorder=1,
        rstride=2,
        cstride=2,
    )
    strands = [np.stack([times, states[:, 0, j], states[:, 1, j]], 1) for j in range(0, 144, 12)]
    ax.add_collection3d(Line3DCollection(strands, colors=BLUE, linewidths=0.9, zorder=2))
    for i in range(0, 129, 32):
        disc = np.stack([tt[i], states[i, 0], states[i, 1]], 1)
        ax.add_collection3d(
            Poly3DCollection(
                [disc], facecolor=RUST, edgecolor=RUST, alpha=0.55, linewidths=1.6, zorder=3
            )
        )
    ax.set(xlim=(0, 5.2), ylim=(-1.7, 1.7), zlim=(-1.4, 1.4))
    ax.set_box_aspect((2.2, 1, 0.9), zoom=1.12)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(20, -62 + 38 * math.sin(TAU * k / 110))
        return []

    return FuncAnimation(fig, draw, frames=110)


@figure(
    f"{NODE}-linear",
    node=NODE,
    caption="Перше наближення та його межа. Ліворуч «м'який» маятник $\\ddot x=-x^3$: дотична пряма $x=at$ точна спершу й безглузда потім. Праворуч частоту змінено на $5\\,\\%$: наближення $\\cos t-\\varepsilon t\\sin t$ (іржаве) розгойдується без кінця, а справжній рух (синій) — ні.",
)
def linear(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.3), layout="constrained")
    a = 0.1
    times = np.linspace(0, 34, 341)
    z = [np.array([0.0, a])]
    for p, q in itertools.pairwise(times):
        z.append(W.transition(lambda _, z: np.array([z[1], -(z[0] ** 3)]), z[-1], p, q, 8))
    axes[0].plot(times, np.array(z)[:, 0], color=BLUE, lw=2.4)
    axes[0].plot(times, a * times, color=RUST, lw=1.8, ls="--")
    axes[0].set(ylim=(-0.5, 0.7), xlim=(0, 34))
    t = np.linspace(0, 60, 900)
    axes[1].plot(t, np.cos(1.05 * t), color=BLUE, lw=1.8)
    axes[1].plot(t, np.cos(t) - 0.05 * t * np.sin(t), color=RUST, lw=1.6, ls="--")
    axes[1].set(xlim=(0, 60), ylim=(-3.2, 3.2))
    for ax in axes:
        ax.axhline(0, color=GREY, lw=0.8, zorder=0)
        ax.set_xlabel("$t$")
        _bare(ax)
    return fig


@figure(
    f"{NODE}-exit",
    node=NODE,
    caption="Розв'язок доходить до межі компакта. Ліворуч $\\dot x=x^2+1$: кожна крива виходить із прямокутника, не через бік, то через верх. Праворуч поле напрямів у кільці, яке не є рівнянням $\\dot x=v(t,x)$: іржаве коло ніколи не дійде до межі.",
)
def leave(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.6), layout="constrained", width_ratios=(1.4, 1))
    ax = axes[0]
    ax.add_patch(Rectangle((-1.2, -1.6), 2.4, 3.2, fc="#efe9d8", ec=INK, lw=1.4))
    for c in np.linspace(-2.6, 2.6, 14):
        t = np.linspace(c - 1.5, c + 1.5, 300)
        ax.plot(t, np.tan(t - c), color=PALE, lw=1.1)
        inside = (np.abs(t) <= 1.2) & (np.abs(np.tan(t - c)) <= 1.6)
        if inside.any():
            ax.plot(t[inside], np.tan(t - c)[inside], color=BLUE, lw=2)
            for i in (np.argmax(inside), len(t) - 1 - np.argmax(inside[::-1])):
                ax.plot(t[i], np.tan(t[i] - c), "o", color=RUST, ms=5, zorder=5)
    ax.set(xlim=(-1.9, 1.9), ylim=(-2.4, 2.4), xlabel="$t$", ylabel="$x$")
    _bare(ax)
    ax = axes[1]
    ring = np.linspace(0, TAU, 200)
    ax.fill(1.42 * np.cos(ring), 1.42 * np.sin(ring), color="#efe9d8")
    ax.fill(np.cos(ring), np.sin(ring), color="#fbfaf5")
    for r, tone, w in (
        (1, INK, 1.4),
        (1.42, INK, 1.4),
        (0.8, PALE, 1.1),
        (0.6, PALE, 1.1),
        (1.62, PALE, 1.1),
        (1.1, BLUE, 1.6),
        (1.3, BLUE, 1.6),
        (1.2, RUST, 2.6),
    ):
        ax.plot(r * np.cos(ring), r * np.sin(ring), color=tone, lw=w)
    ax.set_aspect("equal")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-box",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Випрямлення векторного поля $x_1\\partial_1+(1-x_1^2)\\partial_2$. Нова координата $\\xi$ — час руху. Коли сітка розправляється, усі стрілки стають однаковими, а точки їдуть строєм.",
)
def box(rng):
    fig, ax = plt.subplots(figsize=(6.2, 4.4), layout="constrained")
    xi = np.linspace(-1.5, 1.5, 60)
    etas = np.linspace(-1.1, 1.1, 9)
    flat = [np.stack([xi, 0 * xi + e]) for e in etas]
    cross = [np.stack([0 * etas + q, np.linspace(-1.1, 1.1, 9)]) for q in np.linspace(-1.5, 1.5, 7)]
    fine = [
        np.stack([0 * np.linspace(-1.1, 1.1, 40) + q[0, 0], np.linspace(-1.1, 1.1, 40)])
        for q in cross
    ]
    lines = [ax.plot([], [], color=BLUE, lw=1.6)[0] for _ in flat]
    ribs = [ax.plot([], [], color=RUST, lw=1.1)[0] for _ in fine]
    dots = ax.plot([], [], "o", color=INK, ms=6, zorder=5)[0]
    ax.set(xlim=(-2.6, 2.6), ylim=(-2.0, 1.75))
    ax.set_axis_off()

    def place(w, s):
        return (1 - s) * W.unstraighten_box(w) + s * np.stack([1.5 * w[0], 1.35 * w[1]])

    def draw(k):
        s = _ease(k, 40, 35) - _ease(k, 125, 20)
        for art, curve in zip([*lines, *ribs], [*flat, *fine], strict=True):
            art.set_data(*place(curve, s))
        lead = (k % 40) / 40 * 0.5
        w = np.array([(q + lead, e) for q in np.arange(-1.5, 1.45, 0.5) for e in etas]).T
        dots.set_data(*place(w, s))
        return []

    return FuncAnimation(fig, draw, frames=160)


@figure(
    f"{NODE}-euler",
    node=NODE,
    caption="Помилка розбіжного ряду Ейлера залежно від числа доданків. Для кожного $t$ вона спершу зменшується, а тоді катастрофічно росте. Найкраще зупинитися біля $\\frac1t$-го доданка; що менше $t$, то глибше дно.",
)
def euler(rng):
    fig, ax = plt.subplots(figsize=(6.6, 3.9), layout="constrained")
    for t, tone, name in (
        (0.2, RUST, "$t=0{,}2$"),
        (0.1, BLUE, "$t=0{,}1$"),
        (0.05, GREEN, "$t=0{,}05$"),
    ):
        exact = W.euler_exact(t)
        n = np.arange(1, 33)
        err = np.array([abs(W.euler_partial(t, k) - exact) for k in n])
        ax.plot(n, err, "o-", color=tone, lw=1.6, ms=4)
        ax.text(
            {0.2: 15, 0.1: 26.5, 0.05: 29}[t],
            {0.2: 3e1, 0.1: 6e0, 0.05: 3e-8}[t],
            name,
            color=tone,
            ha="right" if t > 0.06 else "center",
        )
    ax.set(
        yscale="log",
        ylim=(1e-10, 1e3),
        xlim=(0, 33),
        xlabel="скільки доданків узято",
        ylabel="помилка",
        yticks=[1e-9, 1e-6, 1e-3, 1],
    )
    ax.minorticks_off()
    return fig


@figure(
    f"{NODE}-clock",
    node=NODE,
    caption="На скільки секунд за добу відстає маятниковий годинник через розмах. Синя крива — точний період, іржавий пунктир — перша поправка $\\frac{a^2}{16}$. До десяти градусів їх не розрізнити.",
)
def clock(rng):
    fig, ax = plt.subplots(figsize=(6.2, 3.7), layout="constrained")
    deg = np.linspace(0, 20, 60)
    a = np.radians(deg)
    ax.plot(deg, [86400 * (W.pendulum_period(q) / TAU - 1) for q in a], color=BLUE, lw=2.6)
    ax.plot(deg, 86400 * a**2 / 16, color=RUST, lw=1.6, ls="--")
    for d in (4, 5):
        ax.plot([d], [86400 * math.radians(d) ** 2 / 16], "o", color=INK, ms=7, zorder=5)
    ax.set(
        xlim=(0, 20),
        ylim=(0, 700),
        xlabel="розмах, градуси",
        ylabel="відставання, с за добу",
        xticks=[0, 5, 10, 15, 20],
        yticks=[0, 200, 400, 600],
    )
    return fig


@figure(
    f"{NODE}-smoke",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Дим із труби на мінливому вітрі. Стрілка — вітер зараз. Жодна порція диму не рухалася вздовж шлейфу: справжній шлях однієї з них (іржавий) зовсім інший. Шлейф — це запис вітру: що далі від труби, то давніший.",
)
def smoke(rng):
    fig, ax = plt.subplots(figsize=(7.6, 3.3), layout="constrained")
    wind, side, omega = 5.0, 2.4, TAU / 300
    age = np.linspace(0, 700, 500)
    ax.plot([0, 0], [-420, 0], color=INK, lw=6, solid_capstyle="butt")
    trail = ax.plot([], [], color=BLUE, lw=5, alpha=0.45, solid_capstyle="round")[0]
    puffs = ax.plot([], [], "o", color=BLUE, ms=7)[0]
    path = ax.plot([], [], color=RUST, lw=2)[0]
    lead = ax.plot([], [], "o", color=RUST, ms=9, zorder=5)[0]
    arrow = ax.quiver(
        [2900], [330], [1], [0], color=INK, scale=1, scale_units="xy", angles="xy", width=0.007
    )
    ax.set(xlim=(-120, 3500), ylim=(-420, 460))
    ax.set_axis_off()

    def draw(k):
        now = 5.0 * k
        trail.set_data(*W.plume(now, age, wind, side, omega))
        marks = np.arange(now % 50, 700, 50)
        puffs.set_data(*W.plume(now, marks, wind, side, omega))
        born = 60.0 + 600 * ((now - 60) // 600)
        q = np.linspace(born, now, 80)
        x, y = wind * (q - born), side / omega * (np.sin(omega * q) - np.sin(omega * born))
        path.set_data(x, y)
        lead.set_data([x[-1]], [y[-1]])
        arrow.set_UVC([wind * 90], [side * math.cos(omega * now) * 90])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-forecast",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чотириста прогнозів, що починаються майже з однієї точки (система Лоренца). Спершу хмара рухається як одна точка, далі витягується в нитку, а тоді розсипається по всьому атрактору: прогноз скінчився.",
)
def forecast(rng):
    fig = plt.figure(figsize=(5.8, 5.0))
    ax = fig.add_axes([-0.12, -0.14, 1.24, 1.28], projection="3d", computed_zorder=False)
    z = np.array([1.0, 1.0, 20.0])
    path = []
    for _ in range(2600):
        z = W.transition(W.lorenz, z, 0, 0.01, 1)
        path.append(z)
    ax.plot(*np.array(path)[600:].T, color=GREY, lw=0.4, zorder=1)
    cloud = np.array(path)[1137][:, None] + rng.normal(size=(3, 400)) * 0.06
    dots = ax.plot([], [], [], ".", color=RUST, ms=4, zorder=5)[0]
    states = [cloud]
    for _ in range(149):
        states.append(W.transition(W.lorenz, states[-1], 0, 0.06, 6))
    ax.set(xlim=(-20, 20), ylim=(-26, 26), zlim=(2, 48))
    ax.set_box_aspect((1, 1, 1), zoom=1.05)
    ax.set_axis_off()

    def draw(k):
        dots.set_data_3d(*states[k])
        ax.view_init(18, -60 + 0.8 * k)
        return []

    return FuncAnimation(fig, draw, frames=150)
