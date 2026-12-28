"""Арнольд, §30 — павутинка трьох відображень, пристосована метрика; мапа на підлозі, хвилі від заряду,
магнетик, шторм повторів."""

from __future__ import annotations

import cmath
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import contractions as C
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.04.30"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


@figure(
    f"{NODE}-cobweb",
    node=NODE,
    caption="Чотири випадки. $\\frac{1}{2}\\sin x+1$ — стиск, павутинка збігається геометрично. $\\sin x$: нахил у нулі $1$, збіжність є, але дедалі повільніша. $\\sqrt{x^2+1}$: відстані строго зменшуються, а нерухомої точки немає. $1{,}6\\cos x$: нахил біля точки понад $1$, ітерації не збігаються.",
)
def cobweb(rng):
    fig, axes = plt.subplots(1, 4, figsize=(9.6, 2.7), layout="constrained")
    cases = [
        (lambda x: 0.5 * np.sin(x) + 1, -0.5, (-0.8, 2.6), 12),
        (np.sin, 1.5, (-0.3, 1.7), 40),
        (lambda x: np.sqrt(x * x + 1), 0.0, (-0.3, 4.2), 14),
        (lambda x: 1.6 * np.cos(x), 0.95, (-0.3, 1.8), 40),
    ]
    for ax, (f, x, lim, n), tone in zip(axes, cases, (GREEN, BLUE, RUST, PURPLE), strict=True):
        s = np.linspace(*lim, 300)
        ax.plot(s, s, color=GREY, lw=1.2)
        ax.plot(s, f(s), color=INK, lw=2)
        path = [(x, lim[0])]
        for _ in range(n):
            y = float(f(x))
            path += [(x, y), (y, y)]
            x = y
        ax.plot(*np.array(path).T, color=tone, lw=1.1)
        ax.set(xlim=lim, ylim=lim, xticks=[], yticks=[])
        ax.set_aspect("equal")
    return fig


@figure(
    f"{NODE}-metric",
    node=NODE,
    caption="Матриця $A$ з власними числами $0{,}7$ і $0{,}6$. Ліворуч звичайні відстані: точка спершу відлітає, і коло переходить у витягнутий еліпс, що стирчить за його межі. Праворуч та сама точка в метриці Ляпунова: образ (заповнений) лежить строго всередині свого еліпса.",
)
def metric(rng):
    a = np.array([[0.7, 2.0], [0, 0.6]])
    p, _ = C.adapted(a)
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.6), layout="constrained")
    t = np.linspace(0, TAU, 300)
    ring = np.stack([np.cos(t), np.sin(t)])
    own = np.linalg.solve(np.linalg.cholesky(p).T, ring) * 2.6
    for ax, shape, top in ((axes[0], ring, 2.9), (axes[1], own, 2.9)):
        ax.plot(*shape, color=INK, lw=2)
        ax.fill(*(a @ shape), color=BLUE, alpha=0.4, lw=0)
        ax.plot(0, 0, "o", color=INK, ms=4)
        ax.set(xlim=(-top, top), ylim=(-1.45, 1.45), xticks=[], yticks=[])
        ax.set_aspect("equal")
    x = np.array(C.iterate(lambda v: a @ v, np.array([-0.2, 0.98]), 9))
    axes[0].plot(*x.T, "o-", color=RUST, ms=5, lw=1.2)
    y = np.array(C.iterate(lambda v: a @ v, own[:, 60], 9))
    axes[1].plot(*y.T, "o-", color=RUST, ms=5, lw=1.2)
    return fig


@figure(
    f"{NODE}-floor",
    node=NODE,
    kind="webp",
    fps=20,
    caption="План кімнати лежить на підлозі цієї ж кімнати, і на ньому намальовано план… Точка, у яку все стягується, — єдина, що лежить точно над собою. Наближення до неї нескінченне: через три витки картинка повторюється.",
)
def floor(rng):
    room = np.array([0, 9, 9, 5.2, 5.2, 0, 0]) + 1j * np.array([0, 0, 4.2, 4.2, 6.4, 6.4, 0])
    inner = [
        np.array([3.4, 3.4]) + 1j * np.array([0, 2.4]),
        np.array([0, 2.2]) + 1j * np.array([3.7, 3.7]),
        np.array([3.4, 5.2]) + 1j * np.array([4.2, 4.2]),
    ]
    table = np.array([6.4, 8.2, 8.2, 6.4, 6.4]) + 1j * np.array([0.7, 0.7, 1.7, 1.7, 0.7])
    a, b = 0.42 * cmath.exp(0.5j), 4.2 + 0.75j
    z = b / (1 - a)
    fig, ax = plt.subplots(figsize=(6.2, 4.6))
    ax.set_position([0, 0, 1, 1])
    ax.set(xlim=(-5.4, 5.4), ylim=(-4, 4))
    ax.set_axis_off()
    items = []
    for level in range(-1, 11):
        tone = (BLUE, RUST, GREEN)[level % 3]
        fill = ax.fill(
            [0],
            [0],
            color=("#fbfaf5", "#f1eee2", "#e9ecf2")[level % 3],
            ec=tone,
            lw=2,
            zorder=level,
        )[0]
        lines = [ax.plot([], [], color=tone, lw=1.5, zorder=level + 0.5)[0] for _ in range(4)]
        items.append((level, fill, lines))
    ax.plot(0, 0, "o", color=INK, ms=7, zorder=99)

    def draw(k):
        view = cmath.exp(-k / 45 * cmath.log(a))
        for level, fill, lines in items:
            m = view * a**level
            pts = (room - z) * m
            fill.set_xy(np.stack([pts.real, pts.imag], 1))
            size = abs(m)
            for line, curve in zip(lines, [*inner, table], strict=True):
                w = (curve - z) * m
                line.set_data(w.real, w.imag)
                line.set_linewidth(min(2.2, 0.4 + 1.4 * size))
            fill.set_linewidth(min(3.0, 0.5 + 1.8 * size))
        return []

    return FuncAnimation(fig, draw, frames=135)


@figure(
    f"{NODE}-waves",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Заряд кружляє зі швидкістю $0{,}6c$ і щомиті випускає сферичну хвилю. Кола ніде не перетинаються, тож до спостерігача (чорна точка) зараз приходить рівно одна хвиля: випущена з іржавої точки, а не з теперішнього місця заряду.",
)
def waves(rng):
    beta = 0.6
    path = C.circling(beta)
    period = TAU / beta
    where = np.array([3.4, 1.6])
    fig, ax = plt.subplots(figsize=(5.8, 4.8))
    ax.set_position([0, 0, 1, 1])
    ax.set(xlim=(-5.4, 5.4), ylim=(-4.5, 4.5))
    ax.set_axis_off()
    a = np.linspace(0, TAU, 160)
    ax.plot(np.cos(a), np.sin(a), color=PALE, lw=2)
    n, per = 120, 16
    rings = [ax.plot([], [], color=BLUE, lw=0.9, alpha=0.6)[0] for _ in range(per * 2)]
    hit = ax.plot([], [], color=RUST, lw=2)[0]
    ray = ax.plot([], [], color=RUST, lw=1.4, ls="--")[0]
    old = ax.plot([], [], "o", color=RUST, ms=9)[0]
    charge = ax.plot([], [], "o", color=BLUE, ms=11)[0]
    ax.plot(*where, "o", color=INK, ms=9)

    def draw(k):
        t = period * k / n
        gap = period / per
        first = math.floor(t / gap) * gap
        for j, ring in enumerate(rings):
            s = first - j * gap
            x, y = path(s)
            ring.set_data(x + (t - s) * np.cos(a), y + (t - s) * np.sin(a))
        s = C.retarded(path, t, where)[-1]
        x, y = path(s)
        hit.set_data(x + (t - s) * np.cos(a), y + (t - s) * np.sin(a))
        ray.set_data([x, where[0]], [y, where[1]])
        old.set_data([x], [y])
        charge.set_data([path(t)[0]], [path(t)[1]])
        return []

    return FuncAnimation(fig, draw, frames=n)


@figure(
    f"{NODE}-magnet",
    node=NODE,
    caption="Ліворуч $m=\\mathrm{th}\\frac{m}{T/T_c}$: вище від точки Кюрі (синя) — стиск, єдиний розв'язок нуль; нижче (іржава) нахил у нулі понад $1$, і народжуються два нових. Посередині намагніченість. Праворуч кількість ітерацій до точності $10^{-6}$: біля $T_c$ стала стиску прямує до $1$, і збіжність гине.",
)
def magnet(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.1), layout="constrained")
    m = np.linspace(-1.2, 1.2, 300)
    axes[0].plot(m, m, color=GREY, lw=1.2)
    for r, tone in ((1.5, BLUE), (0.7, RUST)):
        axes[0].plot(m, np.tanh(m / r), color=tone, lw=2)
    end = C.magnet(0.7)[-1]
    axes[0].plot([-end, end], [-end, end], "o", color=RUST, ms=6)
    axes[0].plot(0, 0, "o", color=BLUE, ms=6)
    axes[0].set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), xticks=[0], yticks=[0], xlabel="$m$")
    r = np.concatenate([np.linspace(0.05, 0.98, 60), np.linspace(0.982, 1, 12)])
    top = np.array([C.magnet(s, steps=6000)[-1] for s in r])
    axes[1].plot(r, top, color=RUST, lw=2)
    axes[1].plot(r, -top, color=RUST, lw=2)
    axes[1].plot([1, 1.6], [0, 0], color=BLUE, lw=2)
    axes[1].plot([0, 1], [0, 0], color=BLUE, lw=1.2, ls="--")
    axes[1].set(
        xlim=(0, 1.6),
        ylim=(-1.1, 1.1),
        xticks=[0, 1],
        yticks=[-1, 0, 1],
        xlabel="$T/T_c$",
        ylabel="$m$",
    )
    s = np.geomspace(1.005, 2, 30)
    axes[2].plot(s, [C.patience(v) for v in s], color=INK, lw=2)
    axes[2].set(
        xlim=(1, 2),
        ylim=(0, 1500),
        xticks=[1, 1.5, 2],
        xticklabels=["$1$", "$1{,}5$", "$2$"],
        yticks=[0, 1000],
        xlabel="$T/T_c$",
    )
    return fig


@figure(
    f"{NODE}-storm",
    node=NODE,
    caption="Повторні спроби. Ліворуч: рівновага — перетин $y=ce^y$ з діагоналлю. При малому навантаженні їх дві (нижня стійка, верхня — поріг), при $c=\\frac{1}{e}$ вони зливаються, далі рівноваги немає. Праворуч спроб за секунду залежно від корисного навантаження: до $1839$ транзакцій за секунду — і обрив.",
)
def storm(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.4), layout="constrained")
    y = np.linspace(0, 2.6, 300)
    axes[0].plot(y, y, color=GREY, lw=1.4)
    for c, tone in ((0.3, BLUE), (1 / math.e, INK), (0.42, RUST)):
        axes[0].plot(y, c * np.exp(y), color=tone, lw=2)
    low, high = C.attempts(0.3)
    axes[0].plot([low, high], [low, high], "o", color=BLUE, ms=7)
    axes[0].plot(1, 1, "o", color=INK, ms=7)
    axes[0].set(xlim=(0, 2.4), ylim=(0, 2.4), xticks=[0, 1, 2], yticks=[0, 1, 2], xlabel="$y$")
    axes[0].set_aspect("equal")
    v = np.linspace(0.01, 2.6, 400)
    axes[1].plot((v * np.exp(-v) / 2e-4)[v <= 1], (v / 2e-4)[v <= 1], color=BLUE, lw=2.4)
    axes[1].plot((v * np.exp(-v) / 2e-4)[v >= 1], (v / 2e-4)[v >= 1], color=RUST, lw=1.6, ls="--")
    axes[1].plot([0, 1900], [0, 1900], color=GREY, lw=1.2)
    axes[1].axvline(C.limit_rate(0.02, 0.01), color=INK, lw=1, ls=":")
    axes[1].set(
        xlim=(0, 2300),
        ylim=(0, 13000),
        xticks=[0, 1000, 1839],
        yticks=[0, 5000, 10000],
        xlabel="успішних за секунду",
        ylabel="спроб за секунду",
    )
    return fig
