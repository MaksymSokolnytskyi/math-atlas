"""Арнольд, §24 — намотка тора, карта, повтори повороту, супремум, кінь і кукурудза, перші цифри;
троянські астероїди, розклад завдань, решітчасті клітини, перевірка звітності."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from mathkit.core import torus_winding as W
from mathkit.core.trajectories import trajectory
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.24"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


@figure(
    f"{NODE}-torus",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Дві незалежні коливальні системи — рух по тору. Ліворуч $\\omega_2:\\omega_1=3:2$: крива замикається. Праворуч відношення ірраціональне: крива не замкнеться ніколи й пройде як завгодно близько від кожної точки поверхні.",
)
def torus(rng):
    fig = plt.figure(figsize=(8.6, 3.7))
    n = 1500
    sets = []
    mesh = []
    s = np.linspace(0, TAU, 60)
    for u in np.arange(18) * TAU / 18:
        mesh += [
            W.doughnut(np.stack([np.full(60, u), s])).T,
            W.doughnut(np.stack([s, np.full(60, u)])).T,
        ]
    for j, (ratio, tone) in enumerate(((1.5, BLUE), ((math.sqrt(5) - 1) / 2 + 1, RUST))):
        ax = fig.add_axes(
            [-0.06 + 0.5 * j, -0.32, 0.62, 1.64], projection="3d", computed_zorder=False
        )
        ax.add_collection3d(Line3DCollection(mesh, colors=PALE, linewidths=0.4))
        p = W.doughnut(np.stack([np.linspace(0, TAU * 22, n), ratio * np.linspace(0, TAU * 22, n)]))
        line = ax.plot([], [], [], color=tone, lw=1.4)[0]
        dot = ax.plot([], [], [], "o", color=INK, ms=6, zorder=6)[0]
        ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), zlim=(-1.2, 1.2))
        ax.set_box_aspect((1, 1, 1), zoom=1.0)
        ax.set_axis_off()
        sets.append((ax, p, line, dot))

    def draw(k):
        j = min(n - 1, 12 * (k + 1))
        for ax, p, line, dot in sets:
            line.set_data_3d(*p[:, : j + 1])
            dot.set_data_3d(*p[:, j : j + 1])
            ax.view_init(42, 3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-chart",
    node=NODE,
    caption="Ті самі намотки на карті тора: квадрат зі склеєними протилежними сторонами, рух — пряма. При $3:2$ — п'ять відрізків, і більше нічого. При золотому відношенні після $5$, $20$ і $60$ обертів відрізки дедалі щільніше заповнюють карту.",
)
def chart(rng):
    fig, axes = plt.subplots(1, 4, figsize=(9.2, 2.5), layout="constrained")
    gold = (math.sqrt(5) - 1) / 2
    for ax, (ratio, turns, tone) in zip(
        axes, ((1.5, 2, BLUE), (gold, 5, RUST), (gold, 20, RUST), (gold, 60, RUST)), strict=True
    ):
        t = np.linspace(0, turns, 400 * turns + 1)
        x, y = np.mod(t, 1.0), np.mod(ratio * t + 0.13, 1.0)
        cut = np.flatnonzero((np.abs(np.diff(x)) > 0.5) | (np.abs(np.diff(y)) > 0.5)) + 1
        ax.plot(
            np.insert(x, cut, np.nan),
            np.insert(y, cut, np.nan),
            color=tone,
            lw=1.5 if turns < 20 else 0.9,
        )
        ax.set(xlim=(0, 1), ylim=(0, 1))
        ax.set_aspect("equal")
        for side in ax.spines.values():
            side.set_visible(True)
        _bare(ax)
    return fig


@figure(
    f"{NODE}-steps",
    node=NODE,
    caption="Лема. Ліворуч перші $13$ точок $\\varphi+k\\alpha$ (золотий кут): дві з них (іржаві) мусять бути близько — ящиків менше, ніж точок. Праворуч: різниця їхніх номерів $s$ дає *малий* крок $s\\alpha$, і, повторюючи його, обходимо все коло без великих прогалин.",
)
def steps(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.6), layout="constrained")
    gold = (math.sqrt(5) - 1) / 2
    s = np.linspace(0, TAU, 200)
    p = W.rotation_orbit(gold, 13)
    q = np.argsort(p)
    gaps = np.diff(p[q], append=p[q[0]] + 1)
    i = int(np.argmin(gaps))
    pair = (q[i], q[(i + 1) % 13])
    step = abs(int(pair[0]) - int(pair[1]))
    many = W.rotation_orbit(step * gold, 18)
    for ax, pts in ((axes[0], p), (axes[1], many)):
        ax.plot(np.cos(s), np.sin(s), color=GREY, lw=1.4)
        ax.plot(np.cos(TAU * pts), np.sin(TAU * pts), "o", color=BLUE, ms=6)
        ax.set(xlim=(-1.35, 1.35), ylim=(-1.35, 1.35))
        ax.set_aspect("equal")
        ax.set_axis_off()
    for k, a in enumerate(p):
        axes[0].text(
            1.18 * math.cos(TAU * a),
            1.18 * math.sin(TAU * a),
            f"${k}$",
            ha="center",
            va="center",
            fontsize=9,
            color=RUST if k in pair else INK,
        )
    for k in pair:
        axes[0].plot(math.cos(TAU * p[k]), math.sin(TAU * p[k]), "o", color=RUST, ms=9)
    axes[1].plot(1, 0, "o", color=RUST, ms=9)
    axes[1].text(0, 0, f"$s={step}$", ha="center", va="center")
    return fig


@figure(
    f"{NODE}-beats",
    node=NODE,
    caption="Функція $\\cos t+\\sin\\sqrt2\\,t$ не періодична, але «майже». Вона як завгодно близько підходить до $2$ (іржаві точки — нові рекорди), проте самого числа $2$ не досягає ніколи.",
)
def beats(rng):
    fig, ax = plt.subplots(figsize=(8.4, 2.9), layout="constrained")
    t = np.linspace(0, 150, 6000)
    y = np.cos(t) + np.sin(math.sqrt(2) * t)
    ax.plot(t, y, color=BLUE, lw=1.1)
    ax.axhline(2, color=GREY, lw=1.2, ls="--")
    top = np.flatnonzero((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])) + 1
    best = -9.0
    for j in top:
        if y[j] > best:
            best = y[j]
            ax.plot(t[j], y[j], "o", color=RUST, ms=5.5)
    ax.set(
        xlim=(0, 150), ylim=(-2.1, 2.25), xlabel="$t$", yticks=[-2, 0, 2], xticks=[0, 50, 100, 150]
    )
    return fig


@figure(
    f"{NODE}-horse",
    node=NODE,
    caption="Кінь стрибає на $(\\sqrt2,\\sqrt3)$, кущі кукурудзи стоять у цілих точках. Ліворуч стежка; праворуч те саме, зведене до однієї клітинки: стрибки лягають рівномірно, і рано чи пізно потрапляють у кущ (золотий) — тут уперше на кроці, позначеному іржавим.",
)
def horse(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.8), layout="constrained")
    n = np.arange(400)
    p = np.stack([math.sqrt(2) * n + 0.45, math.sqrt(3) * n + 0.35])
    near = np.hypot(*(p - np.rint(p)))
    hit = int(np.argmax(near < 0.09))
    gx, gy = np.meshgrid(np.arange(0, 12), np.arange(0, 12))
    axes[0].plot(gx.ravel(), gy.ravel(), "o", color=GOLD, ms=5)
    axes[0].plot(*p[:, :7], "o-", color=BLUE, lw=1.2, ms=4)
    axes[0].set(xlim=(-0.5, 9.5), ylim=(-0.5, 11))
    q = np.mod(p + 0.5, 1.0) - 0.5
    s = np.linspace(0, TAU, 60)
    axes[1].fill(0.09 * np.cos(s), 0.09 * np.sin(s), color=GOLD, alpha=0.8, lw=0)
    axes[1].plot(*q[:, :120], "o", color=BLUE, ms=3.4)
    axes[1].plot(*q[:, hit], "o", color=RUST, ms=8)
    axes[1].text(0.13, 0.05, f"${hit}$", color=RUST)
    axes[1].set(xlim=(-0.5, 0.5), ylim=(-0.5, 0.5))
    for side in axes[1].spines.values():
        side.set_visible(True)
    for ax in axes:
        ax.set_aspect("equal")
        _bare(ax)
    return fig


@figure(
    f"{NODE}-digits",
    node=NODE,
    caption="Перша цифра чисел $2^n$. Ліворуч коло логарифмів: $\\lg2^n$ обертається на $\\lg2$, а цифрі $d$ відповідає дуга довжини $\\lg(1+\\frac{1}{d})$. Праворуч частки серед перших $46$ (сірі) і перших $3000$ степенів (сині); риски — довжини дуг.",
)
def digits(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.6), layout="constrained", width_ratios=(1, 1.7))
    ax = axes[0]
    tones = [BLUE, RUST, GREEN, PURPLE, GOLD]
    for d in range(1, 10):
        a = np.linspace(math.log10(d), math.log10(d + 1), 40)
        ax.plot(
            np.cos(TAU * a),
            np.sin(TAU * a),
            color=tones[d % 5],
            lw=9,
            solid_capstyle="butt",
            alpha=0.75,
        )
        m = TAU * (math.log10(d) + math.log10(d + 1)) / 2
        ax.text(1.2 * math.cos(m), 1.2 * math.sin(m), f"${d}$", ha="center", va="center")
    p = W.rotation_orbit(math.log10(2), 46)
    ax.plot(0.88 * np.cos(TAU * p), 0.88 * np.sin(TAU * p), "o", color=INK, ms=2.6)
    ax.set(xlim=(-1.35, 1.35), ylim=(-1.35, 1.35))
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax = axes[1]
    d = np.arange(1, 10)
    ax.bar(d - 0.2, W.leading_digits(2, 46) / 46, width=0.36, color=GREY)
    ax.bar(d + 0.2, W.leading_digits(2, 3000) / 3000, width=0.36, color=BLUE)
    for k in d:
        ax.plot([k - 0.42, k + 0.42], [W.benford(int(k))] * 2, color=RUST, lw=2)
    ax.set(
        xlim=(0.4, 9.6),
        ylim=(0, 0.33),
        xticks=d,
        yticks=[0, 0.1, 0.2, 0.3],
        yticklabels=["$0$", "$0{,}1$", "$0{,}2$", "$0{,}3$"],
        xlabel="перша цифра",
    )
    return fig


@figure(
    f"{NODE}-trojans",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Троянські астероїди в системі, що обертається разом із Юпітером. Сонце — золоте, Юпітер — іржавий. Два табори — на $60^\\circ$ попереду й позаду. Кожен астероїд повільно ходить уздовж орбіти (період близько $148$ років) і дрібно тремтить з періодом $11{,}9$ року.",
)
def trojans(rng):
    mu = 9.537e-4
    n = 90
    side = np.where(np.arange(n) < n // 2, 1.0, -1.0)
    a = side * np.radians(60 + rng.normal(0, 7, n))
    pull = rng.normal(0, 0.035, n)
    start = np.stack([np.cos(a) - mu, np.sin(a), pull * np.cos(a), pull * np.sin(a)])
    t = np.linspace(0, TAU * 12.43, 121)
    p = trajectory(W.three_body(mu), start, t, 90)
    fig, ax = plt.subplots(figsize=(5.0, 4.9), layout="constrained")
    s = np.linspace(0, TAU, 200)
    ax.plot(np.cos(s), np.sin(s), color=PALE, lw=1.2)
    ax.plot(-mu, 0, "o", color=GOLD, ms=18)
    ax.plot(1 - mu, 0, "o", color=RUST, ms=11)
    for q in (1, -1):
        ax.plot([0, 0.5, 1], [0, q * math.sqrt(3) / 2, 0], color=GREY, lw=0.9, ls="--")
        ax.plot(0.5, q * math.sqrt(3) / 2, "+", color=INK, ms=11, mew=1.6)
    one = trajectory(
        W.three_body(mu),
        [math.cos(math.radians(70)) - mu, math.sin(math.radians(70)), 0, 0],
        np.linspace(0, TAU * 12.43, 3000),
        4,
    )
    ax.plot(one[0], one[1], color=BLUE, lw=0.8, alpha=0.6)
    dots = ax.plot([], [], "o", color=BLUE, ms=3)[0]
    ax.set(xlim=(-1.2, 1.25), ylim=(-1.2, 1.2))
    ax.set_aspect("equal")
    ax.set_axis_off()

    def draw(k):
        dots.set_data(p[0, :, k], p[1, :, k])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-schedule",
    node=NODE,
    caption="Два нічні завдання. Угорі «через годину після завершення»: періоди $72{,}3$ і $55{,}1$ хв несумірні, фази блукають по всьому тору, і накладання (іржаві) неминучі. Унизу «щогодини» і «щотри чверті години» зі зсувом: спільний дільник $15$ хв уміщує обидва, накладань немає ніколи.",
)
def schedule(rng):
    fig, axes = plt.subplots(2, 1, figsize=(8.8, 3.0), layout="constrained", sharex=True)
    span = 900.0
    t = np.arange(0, span, 0.1)
    for ax, jobs in zip(
        axes,
        (((72.3, 12.3, 0.0), (55.1, 10.1, 20.0)), ((60.0, 8.0, 0.0), (45.0, 7.0, 8.0))),
        strict=True,
    ):
        on = []
        for row, ((p, d, s), tone) in enumerate(zip(jobs, (BLUE, GREEN), strict=True)):
            for k in range(-1, int(span / p) + 1):
                ax.fill_between(
                    [s + k * p, s + k * p + d], row + 0.1, row + 0.85, color=tone, alpha=0.75, lw=0
                )
            on.append(np.mod(t - s, p) < d)
        both = on[0] & on[1]
        ax.fill_between(t, 0, 1.95, where=both, color=RUST, alpha=0.55, lw=0)
        ax.set(xlim=(0, span), ylim=(0, 1.95), yticks=[])
    axes[1].set(
        xlabel="години",
        xticks=[0, 180, 360, 540, 720, 900],
        xticklabels=["$0$", "$3$", "$6$", "$9$", "$12$", "$15$"],
    )
    return fig


@figure(
    f"{NODE}-grid",
    node=NODE,
    caption="Як щур знає, де він. Ліворуч шлях на карті тора: дві фази решітчастих клітин із кроками $40$ і $57$ см; смуга — неточність. Поки смуга не перетнула себе, місце визначене однозначно (тут $117$ см). Праворуч: кожен новий модуль клітин множить відстань однозначності.",
)
def grid(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.6), layout="constrained")
    ax = axes[0]
    x = np.linspace(0, 117, 1171)
    u, v = np.mod(x / 40 + 0.0, 1.0), np.mod(x / 57, 1.0)
    cut = np.flatnonzero((np.abs(np.diff(u)) > 0.5) | (np.abs(np.diff(v)) > 0.5)) + 1
    for width, alpha in ((17, 0.16), (1.8, 1.0)):
        ax.plot(
            np.insert(u, cut, np.nan),
            np.insert(v, cut, np.nan),
            color=BLUE,
            lw=width,
            alpha=alpha,
            solid_capstyle="butt",
        )
    ax.plot([0], [0], "o", color=INK, ms=7, clip_on=False)
    ax.plot(u[-1], v[-1], "o", color=RUST, ms=8, zorder=5)
    ax.set(xlim=(0, 1), ylim=(0, 1), xlabel="фаза, 40 см", ylabel="фаза, 57 см")
    for side in ax.spines.values():
        side.set_visible(True)
    _bare(ax)
    ax.set_aspect("equal")
    m = np.arange(1, 6)
    reach = [W.typical_range(int(k), 0.1, np.random.default_rng(3)) / 100 for k in m]
    axes[1].plot(m, reach, "o-", color=BLUE, lw=2, ms=8)
    axes[1].set(
        yscale="log",
        xlim=(0.7, 5.3),
        xticks=m,
        xlabel="модулів",
        ylabel="метри",
        yticks=[1, 10, 100],
        yticklabels=["$1$", "$10$", "$100$"],
    )
    axes[1].minorticks_off()
    return fig


@figure(
    f"{NODE}-audit",
    node=NODE,
    caption="Перші цифри двох тисяч сум. Сині — чесні суми, розкидані на кілька порядків: частки лягають на закон (риски). Іржаві — вигадані «випадкові» суми від $100$ до $999$: усі цифри однаково часті, і це видно відразу.",
)
def audit(rng):
    honest, _ = W.digit_misfit(np.exp(rng.normal(7, 2.0, 2000)))
    fake, _ = W.digit_misfit(rng.integers(100, 1000, 2000))
    fig, ax = plt.subplots(figsize=(7.2, 3.1), layout="constrained")
    d = np.arange(1, 10)
    ax.bar(d - 0.2, honest, width=0.36, color=BLUE)
    ax.bar(d + 0.2, fake, width=0.36, color=RUST, alpha=0.8)
    for k in d:
        ax.plot([k - 0.42, k + 0.42], [W.benford(int(k))] * 2, color=INK, lw=1.8)
    ax.set(
        xlim=(0.4, 9.6),
        ylim=(0, 0.34),
        xticks=d,
        yticks=[0, 0.1, 0.2, 0.3],
        yticklabels=["$0$", "$0{,}1$", "$0{,}2$", "$0{,}3$"],
        xlabel="перша цифра суми",
    )
    return fig
