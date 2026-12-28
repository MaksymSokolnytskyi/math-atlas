"""Арнольд, §31 — наближення Пікара, циліндр і конуси, ламані Ейлера, вуса сідла; межі часу, раунди Пікара,
дисторсія камери, вуса точки Лагранжа."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle
from scipy.integrate import solve_ivp

from mathkit.core import picard as P
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.04.31"
GREY = "#bbbbbb"
PALE = "#cfcaba"


@figure(
    f"{NODE}-steps",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Наближення Пікара для маятника: кожна наступна крива (іржава) бере нахили поля вздовж попередньої. Точна крива — синя. Правильний шматок росте зліва направо, а далеко від початку перші наближення безнадійно помиляються.",
)
def steps(rng):
    t = np.linspace(0, 11, 1101)
    run = [r[:, 0] for r in P.picard(P.pendulum, [2.0, 0.0], t, 26)]
    s = solve_ivp(P.pendulum, (0, 11), [2.0, 0.0], t_eval=t, rtol=1e-10, atol=1e-12)
    fig, ax = plt.subplots(figsize=(7.8, 3.6), layout="constrained")
    ax.plot(t, s.y[0], color=BLUE, lw=4, alpha=0.35)
    old = [ax.plot([], [], color=GREY, lw=0.9)[0] for _ in range(26)]
    line = ax.plot([], [], color=RUST, lw=2.2)[0]
    ax.set(
        xlim=(0, 11), ylim=(-4, 4), xticks=[0, 5, 10], yticks=[-2, 0, 2], xlabel="$t$", ylabel="$x$"
    )

    def draw(k):
        n, s = divmod(k / 8, 1)
        n = int(n)
        if n >= 25:
            n, s = 25, 0.0
        s = s * s * (3 - 2 * s)
        line.set_data(t, (1 - s) * run[n] + s * run[n + 1])
        for j, c in enumerate(old):
            c.set_data(t, run[j]) if j < n else c.set_data([], [])
            c.set_alpha(min(1.0, max(0.0, 1 - 0.25 * (n - j))))
        return []

    return FuncAnimation(fig, draw, frames=215)


@figure(
    f"{NODE}-cones",
    node=NODE,
    caption="Чотири числа. У циліндрі (рамка) швидкість не більша за $C$, тому розв'язок із $(t_0,x)$ не вийде з конуса розхилу $C$. Час $a'$ і відхилення $b'$ беремо такими, щоб усі конуси лишилися всередині: тоді всі розв'язки з близькими початками живуть принаймні $a'$.",
)
def cones(rng):
    fig, ax = plt.subplots(figsize=(7.4, 3.9), layout="constrained")
    a, b, c, bb = 2.0, 1.5, 1.0, 0.35
    aa = b - bb
    ax.add_patch(Rectangle((-a, -b), 2 * a, 2 * b, fill=False, ec=INK, lw=2))
    for x, tone, alpha in ((0, BLUE, 0.4), (bb, GREY, 0.25), (-bb, GREY, 0.25)):
        for side in (-1, 1):
            ax.fill(
                [0, side * aa, side * aa],
                [x, x + c * aa, x - c * aa],
                color=tone,
                alpha=alpha,
                lw=0,
            )

    def field(t, y):
        return [math.sin(1.7 * t + 2 * y[0]) * 0.95]

    for x in np.linspace(-bb, bb, 5):
        for side in (-1, 1):
            s = solve_ivp(field, (0, side * aa), [x], max_step=0.02)
            ax.plot(s.t, s.y[0], color=RUST, lw=1.6)
    ax.plot(0, 0, "o", color=INK, ms=6)
    ax.set(
        xlim=(-2.2, 2.2),
        ylim=(-1.7, 1.7),
        xticks=[-a, -aa, 0, aa, a],
        xticklabels=["", "", "$t_0$", "$t_0+a'$", "$t_0+a$"],
        yticks=[-b, -bb, 0, bb, b],
        yticklabels=["$x_0-b$", "", "$x_0$", "$x_0+b'$", "$x_0+b$"],
    )
    return fig


@figure(
    f"{NODE}-polygons",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Ламані Ейлера для маятника у фазовій площині, крок щоразу менший. Вони збігаються до розв'язку (синій), та завжди розкручуються назовні: кожен крок іде по дотичній і трохи додає енергії.",
)
def polygons(rng):
    s = solve_ivp(
        P.pendulum, (0, 13), [1.6, 0.0], t_eval=np.linspace(0, 13, 1200), rtol=1e-10, atol=1e-12
    )
    fig, ax = plt.subplots(figsize=(5.6, 4.6), layout="constrained")
    ax.plot(*s.y, color=BLUE, lw=4, alpha=0.4)
    line = ax.plot([], [], "o-", color=RUST, lw=1.4, ms=3.4)[0]
    ax.set(
        xlim=(-3.3, 3.3), ylim=(-2.7, 2.7), xticks=[], yticks=[], xlabel="$x$", ylabel="$\\dot x$"
    )
    ax.set_aspect("equal")
    counts = [26, 36, 52, 75, 110, 165, 260, 420, 800]
    runs = [P.euler(P.pendulum, [1.6, 0.0], np.linspace(0, 13, n + 1)) for n in counts]

    def draw(k):
        j, r = divmod(k, 18)
        x = runs[j][: max(2, round(len(runs[j]) * min(1, (r + 1) / 12)))]
        line.set_data(x[:, 0], x[:, 1])
        line.set_markersize(3.6 if j < 4 else 1.2)
        return []

    return FuncAnimation(fig, draw, frames=18 * len(counts))


@figure(
    f"{NODE}-whisker",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Вихідний вус сідла відображення Енона. Беремо крихітний відрізок уздовж власного напряму (точка — сідло) і застосовуємо відображення знову й знову: $\\Gamma_N=A^N\\Gamma_0$. Лінія видовжується майже вдвічі за крок, складається й заповнює дивний атрактор.",
)
def whisker(rng):
    p, _, _ = P.henon_saddle()
    runs = [P.whisker(n, 9000, 2e-3) for n in range(18)]
    fig, ax = plt.subplots(figsize=(6.6, 4.4), layout="constrained")
    line = ax.plot([], [], color=BLUE, lw=0.9)[0]
    ax.plot(*p, "o", color=RUST, ms=7)
    ax.set(xlim=(-1.4, 1.4), ylim=(-0.42, 0.42), xticks=[], yticks=[])

    def draw(k):
        n, r = divmod(k, 9)
        s = r / 9
        x = runs[n] if n == 17 else (1 - s) * runs[n] + s * runs[n + 1]
        x = runs[min(17, n + (s > 0.5))] if n > 5 else x
        line.set_data(x[:, 0], x[:, 1])
        return []

    return FuncAnimation(fig, draw, frames=9 * 18)


@figure(
    f"{NODE}-clocks",
    node=NODE,
    caption="Годинник вузла: справжня похибка (сіра) невідома, але вона не вийде з конуса розхилу $200$ мкс/с, що відкривається після кожної синхронізації. Межа $\\varepsilon$ — пилка від $1$ до $7$ мс. Праворуч дві транзакції: друга починається після відповіді на першу, і мітки (риски) у правильному порядку.",
)
def clocks(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.3), layout="constrained", width_ratios=(1.4, 1))
    ax = axes[0]
    for j in range(4):
        t = np.linspace(0, 30, 61)
        e = 1 + 0.2 * t
        ax.fill_between(30 * j + t, -e, e, color=BLUE, alpha=0.3, lw=0)
        start, rate = rng.uniform(-0.8, 0.8), rng.uniform(-0.19, 0.19)
        ax.plot(30 * j + t, start + rate * t + 0.25 * np.sin(t / 4), color=INK, lw=1.2, alpha=0.6)
    ax.set(
        xlim=(0, 120),
        ylim=(-8, 8),
        xticks=[0, 30, 60, 90, 120],
        yticks=[-7, -1, 0, 1, 7],
        xlabel="секунди",
        ylabel="похибка, мс",
    )
    ax = axes[1]
    for y, t0, tone in ((1, 0.0, BLUE), (0, 16.5, RUST)):
        ax.plot([t0, t0 + 14.5], [y, y], color=tone, lw=9, alpha=0.4, solid_capstyle="butt")
        ax.plot([t0 + 7.8] * 2, [y - 0.22, y + 0.22], color=tone, lw=3)
        ax.plot(t0, y, "o", color=tone, ms=8)
        ax.plot(t0 + 14.5, y, "s", color=tone, ms=8)
    ax.set(
        xlim=(-2, 34),
        ylim=(-0.6, 1.6),
        xticks=[0, 10, 20, 30],
        yticks=[0, 1],
        yticklabels=["$T_2$", "$T_1$"],
        xlabel="мс",
    )
    return fig


@figure(
    f"{NODE}-rounds",
    node=NODE,
    caption="Ліворуч похибка наближень Пікара залежно від часу (маятник; лінії — після $2,4,\\dots,20$ раундів): фронт точності рухається праворуч. Праворуч скільки паралельних раундів треба на відрізок $[0,10]$ залежно від ширини вікна; покроково було б $1000$.",
)
def rounds(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.4), layout="constrained")
    t = np.linspace(0, 10, 1001)
    run = P.picard(P.pendulum, [2.0, 0.0], t, 40)
    for n in range(2, 21, 2):
        gap = np.linalg.norm(run[n] - run[40], axis=1)
        axes[0].plot(t, np.maximum(gap, 1e-12), color=plt.cm.viridis(n / 24), lw=1.6)
    axes[0].set(
        yscale="log",
        xlim=(0, 10),
        ylim=(1e-8, 100),
        xlabel="$t$",
        ylabel="похибка",
        xticks=[0, 5, 10],
        yticks=[1e-6, 1e-3, 1],
    )
    w = [0.1, 0.25, 0.5, 1, 2, 2.5, 5, 10]
    axes[1].plot(w, [P.rounds(10, v) for v in w], "o-", color=RUST, lw=2)
    axes[1].axhline(1000, color=INK, lw=1, ls="--")
    axes[1].set(
        xscale="log",
        yscale="log",
        ylim=(10, 1500),
        xlabel="ширина вікна",
        ylabel="раунди",
        xticks=[0.1, 1, 10],
        xticklabels=["$0{,}1$", "$1$", "$10$"],
        yticks=[10, 100, 1000],
    )
    axes[1].minorticks_off()
    return fig


@figure(
    f"{NODE}-camera",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Бочкоподібна дисторсія ширококутної камери. Обертаємо її ітерацією $p\\leftarrow q-\\varphi(p)$: центр виправляється відразу, а кути — повільно, бо там стала стиску $0{,}75$. Пунктир — правильна сітка.",
)
def camera(rng):
    fig, ax = plt.subplots(figsize=(5.8, 4.4), layout="constrained")
    s = np.linspace(-1, 1, 81)
    grid = [np.stack([0.8 * s, np.full(81, 0.6 * v)], 1) for v in np.linspace(-1, 1, 7)]
    grid += [np.stack([np.full(81, 0.8 * v), 0.6 * s], 1) for v in np.linspace(-1, 1, 9)]
    runs = [P.undistort(P.distort(g, -0.25), -0.25, 14) for g in grid]
    for g in grid:
        ax.plot(*g.T, color=GREY, lw=1, ls="--")
    lines = [ax.plot([], [], color=BLUE, lw=1.8)[0] for _ in grid]
    ax.set(xlim=(-0.86, 0.86), ylim=(-0.65, 0.65))
    ax.set_aspect("equal")
    ax.set_axis_off()

    def draw(k):
        n, r = divmod(max(0, k - 12), 9)
        v = r / 9
        v = v * v * (3 - 2 * v)
        for line, run in zip(lines, runs, strict=True):
            x = run[14] if n >= 14 else (1 - v) * run[n] + v * run[n + 1]
            line.set_data(x[:, 0], x[:, 1])
        return []

    return FuncAnimation(fig, draw, frames=12 + 9 * 14 + 12)


@figure(
    f"{NODE}-lagrange",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Вуса точки $L_1$ у системі, що обертається разом із Землею (ліворуч) і Місяцем (сірий). Апарат піднімається синьою кривою — вхідним вусом — майже до $L_1$, а звідти найменший поштовх спрямовує його іржавою до Місяця. Двигун майже не потрібен, зате потрібен час.",
)
def lagrange(rng):
    x0, *_ = P.lagrange()
    come, go = P.tube(-1, True, 9, n=900)[:2, ::-1], P.tube(1, False, 7.2, n=720)[:2]
    fig, ax = plt.subplots(figsize=(8.2, 5.0))
    ax.set_position([0, 0, 1, 1])
    ax.plot(-P.MOON, 0, "o", color=BLUE, ms=20)
    ax.plot(1 - P.MOON, 0, "o", color=GREY, ms=9)
    ax.plot(x0, 0, "x", color=INK, ms=10, mew=2.4)
    a = ax.plot([], [], color=BLUE, lw=1.7)[0]
    b = ax.plot([], [], color=RUST, lw=1.7)[0]
    ship = ax.plot([], [], "o", color=INK, ms=7)[0]
    ax.set(xlim=(-1.2, 1.45), ylim=(-0.95, 0.67))
    ax.set_aspect("equal")
    ax.set_axis_off()

    def draw(k):
        j = 7 * k
        i = min(j, 899)
        a.set_data(come[0, : i + 1], come[1, : i + 1])
        ship.set_data([come[0, i]], [come[1, i]])
        if j > 899:
            i = min(j - 900, 719)
            b.set_data(go[0, : i + 1], go[1, : i + 1])
            ship.set_data([go[0, i]], [go[1, i]])
        return []

    return FuncAnimation(fig, draw, frames=236)
