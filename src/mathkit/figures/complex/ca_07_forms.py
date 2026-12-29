"""Шабат, ч. 2, §4 — многовиди й форми: дві карти сфери, шапочки, dz і dz̄; згинання катеноїда в гелікоїд,
рівні в потенціальній ямі, склеювання місцевих моделей, корені випадкових многочленів."""

from __future__ import annotations

from itertools import pairwise
from math import comb

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import complex_forms as F
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.07.04"
GREY = "#bbbbbb"
PALE = "#e3e8e6"
TURN = np.linspace(0, 2 * np.pi, 241)


@figure(
    f"{NODE}-charts",
    node=NODE,
    caption="Дві карти сфери. Та сама область на сфері в координаті $z$ (ліворуч) і в координаті $w=\\frac1z$ (праворуч). Співвідношення сусідства голоморфне: квадратики лишаються квадратиками, і обхід (стрілка) зберігає напрям. Одиничне коло (чорне) переходить у себе; порожній круг ліворуч відповідає далекій частині правої карти.",
)
def charts(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.8), layout="constrained")
    fine = np.linspace(-1.8, 1.8, 400)
    for level in np.arange(-1.75, 1.76, 0.25):
        for line, color in ((level + 1j * fine, BLUE), (fine + 1j * level, RUST)):
            keep = np.where((np.abs(line) > 0.5) & (np.abs(line) < 1.8), line, np.nan)
            for ax, w in zip(axes, (keep, 1 / keep), strict=True):
                ax.plot(w.real, w.imag, color=color, lw=1)
    for ax, name in zip(axes, ("$z$", "$w=1/z$"), strict=True):
        ax.plot(np.cos(TURN), np.sin(TURN), color=INK, lw=1.4)
        ax.set(xlim=(-2.05, 2.05), ylim=(-2.05, 2.05), aspect="equal", title=name)
        ax.set_axis_off()
    small = 1.12 + 0.62j + 0.16 * np.exp(1j * np.linspace(0, 1.7 * np.pi, 60))
    for ax, w in zip(axes, (small, 1 / small), strict=True):
        ax.plot(w.real, w.imag, color=GOLD, lw=3)
        ax.annotate(
            "",
            (w.real[-1], w.imag[-1]),
            (w.real[-4], w.imag[-4]),
            arrowprops={"arrowstyle": "-|>", "color": GOLD, "lw": 3, "mutation_scale": 18},
        )
    return fig


@figure(
    f"{NODE}-unity",
    node=NODE,
    caption="Розбиття одиниці на відрізку. Угорі гладкі шапочки $\\varphi_i$: рівно $1$ посередині, рівно $0$ за межами своєї карти. Унизу $e_i=\\varphi_i/\\sum\\varphi_j$: у кожній точці їхня сума дорівнює одиниці (чорна лінія).",
)
def unity(rng):
    x = np.linspace(0, 1, 1200)
    centres = (np.arange(5) + 0.5) / 5
    fig, axes = plt.subplots(2, 1, figsize=(7.0, 3.4), sharex=True, layout="constrained")
    bumps = np.array([F.cap(x - c, 0.05, 0.17) for c in centres])
    for values, ax in ((bumps, axes[0]), (F.partition(x, centres, 0.05, 0.17), axes[1])):
        for v, color in zip(values, PALETTE, strict=True):
            ax.fill_between(x, 0, v, color=color, alpha=0.35, lw=0)
            ax.plot(x, v, color=color, lw=1.8)
        ax.set(xlim=(0, 1), ylim=(0, 1.12), yticks=[0, 1])
    axes[1].plot([0, 1], [1, 1], color=INK, lw=2)
    axes[1].set_xticks([])
    return fig


@figure(
    f"{NODE}-types",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чим $dz$ відрізняється від $d\\bar z$. Дотичний вектор (чорний) повертається. Значення $dz$ на ньому (синє) обертається в той самий бік, $d\\bar z$ (іржаве) — у протилежний, а довільна форма $a\\,dx+b\\,dy$ — сума обох, її слід — еліпс (золоте).",
)
def types(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.6), layout="constrained")
    a, b = 0.9 + 0.2j, 0.35 - 0.15j
    p, q = F.split_types(a, b)

    def draw(n):
        v = np.exp(2j * np.pi * n / 90)
        for ax in axes:
            ax.clear()
            ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), aspect="equal")
            ax.set_axis_off()
        axes[0].plot(np.cos(TURN), np.sin(TURN), color=GREY, lw=1)
        axes[0].annotate(
            "",
            (v.real, v.imag),
            (0, 0),
            arrowprops={
                "arrowstyle": "-|>",
                "color": INK,
                "lw": 2.6,
                "shrinkA": 0,
                "shrinkB": 0,
                "mutation_scale": 18,
            },
        )
        circle = np.exp(1j * TURN)
        axes[1].plot(
            np.real(p * circle + q * circle.conj()),
            np.imag(p * circle + q * circle.conj()),
            color=GOLD,
            lw=1.6,
        )
        first, second = p * v, q * v.conjugate()
        for start, end, color in ((0, first, BLUE), (first, first + second, RUST)):
            axes[1].annotate(
                "",
                (end.real, end.imag),
                (np.real(start), np.imag(start)),
                arrowprops={
                    "arrowstyle": "-|>",
                    "color": color,
                    "lw": 2.6,
                    "shrinkA": 0,
                    "shrinkB": 0,
                    "mutation_scale": 18,
                },
            )
        total = first + second
        axes[1].plot([total.real], [total.imag], "o", color=GOLD, ms=9, mec=INK)
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-film",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Катеноїд розрізано вздовж твірної й зігнуто в гелікоїд. Уздовж усього руху довжини на поверхні не змінюються, а сама вона лишається мінімальною: міняється тільки фаза голоморфної форми.",
)
def film(rng):
    u, v = np.meshgrid(np.linspace(-1.1, 1.1, 21), np.linspace(-np.pi, np.pi, 61))
    fig = plt.figure(figsize=(4.4, 5.0))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    shade = plt.get_cmap("YlGnBu")(0.25 + 0.6 * (v + np.pi) / (2 * np.pi))

    def draw(n):
        ax.clear()
        s = 0.5 - 0.5 * np.cos(2 * np.pi * n / 120)
        x = F.film(u + 1j * v, s * np.pi / 2)
        ax.plot_surface(
            *x,
            facecolors=shade,
            rcount=61,
            ccount=21,
            linewidth=0.3,
            edgecolor="#22334488",
            shade=False,
        )
        for edge in (0, -1):
            ax.plot(*x[:, edge, :], color=RUST, lw=3)
        ax.set(xlim=(-1.7, 1.7), ylim=(-1.7, 1.7), zlim=(-3.2, 3.2))
        ax.set_box_aspect((1.7, 1.7, 3.2), zoom=1.12)
        ax.set_axis_off()
        ax.view_init(elev=22, azim=1.5 * n - 60)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-levels",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Розв'язок $y'=V-E-y^2$ на циліндрі: уздовж осі $x$, по колу всі значення $y$ разом із нескінченністю (золота твірна), а нуль навпроти. Іржаві ділянки пораховано в карті $y$, сині — в карті $1/y$. Кривій нема де «вибухнути»: вона тричі обходить коло, отже, нижче від $E=-1$ рівно три рівні.",
)
def levels(rng):
    def draw_at(t, q, r):
        return t, r * np.sin(q), -r * np.cos(q)

    x, far, value, _ = F.log_derivative(lambda t: F.well(t, 3.5), -1.0, span=4.5, steps=3000)
    y = np.where(far, 1 / np.where(value == 0, 1e-12, value), value)
    angle = 2 * np.arctan(y)
    fig = plt.figure(figsize=(6.6, 3.6))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    a, b = np.meshgrid(np.linspace(-4.5, 4.5, 25), np.linspace(0, 2 * np.pi, 41))
    ax.plot_surface(
        *draw_at(a, b, 1.0),
        color=PALE,
        alpha=0.45,
        linewidth=0.2,
        edgecolor="#88888855",
        shade=False,
    )
    ax.plot(*draw_at(np.array([-4.5, 4.5]), np.pi, 1.0), color=GOLD, lw=3)
    edges = np.concatenate([[0], np.where(np.diff(far.astype(int)) != 0)[0] + 1, [len(x)]])
    for p, q in pairwise(edges):
        part = slice(p, min(q + 1, len(x)))
        ax.plot(*draw_at(x[part], angle[part], 1.02), color=BLUE if far[p] else RUST, lw=3)
    ax.set(xlim=(-4.5, 4.5), ylim=(-1.2, 1.2), zlim=(-1.2, 1.2))
    ax.set_box_aspect((3.2, 1.2, 1.2), zoom=1.5)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=24, azim=-90 + 38 * np.sin(2 * np.pi * n / 100), roll=0)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-glue",
    node=NODE,
    caption="Профіль із різким фронтом (чорне). Угорі: один многочлен степеня $59$ (іржаве) і десять місцевих многочленів степеня $5$, склеєних розбиттям одиниці (синє). Унизу похибка в логарифмічній шкалі: у єдиного многочлена фронт псує все, у склеєної моделі — лише свою ділянку.",
)
def glue(rng):
    x = np.linspace(0, 1, 3001)
    centres = (np.arange(10) + 0.5) / 10
    y = F.glue(x, F.local_fits(F.front, centres, 0.07, 5), centres, 0.03, 0.07)
    s = 0.5 + 0.5 * np.cos(np.pi * (np.arange(400) + 0.5) / 400)
    whole = np.polynomial.chebyshev.Chebyshev.fit(s, F.front(s), 59, domain=(0, 1))(x)
    fig, axes = plt.subplots(
        2,
        1,
        figsize=(7.4, 4.6),
        sharex=True,
        gridspec_kw={"height_ratios": (1.5, 1)},
        layout="constrained",
    )
    axes[0].plot(x, F.front(x), color=INK, lw=3.5, alpha=0.35)
    axes[0].plot(x, whole, color=RUST, lw=1.3)
    axes[0].plot(x, y, color=BLUE, lw=1.6)
    for v, color in ((whole, RUST), (y, BLUE)):
        axes[1].semilogy(x, np.abs(v - F.front(x)) + 1e-9, color=color, lw=1.2)
    axes[1].set(xlim=(0, 1), ylim=(1e-7, 2), xlabel="$x$", ylabel="похибка")
    return fig


@figure(
    f"{NODE}-stars",
    node=NODE,
    caption="Корені сорока випадкових многочленів степеня $30$. Ліворуч усі коефіцієнти одного розміру: корені тиснуться до одиничного кола. Праворуч дисперсія $k$-го коефіцієнта $\\binom{30}k$: на сфері Рімана корені розкидані рівномірно.",
)
def stars(rng):
    n = 30
    fig = plt.figure(figsize=(8.0, 3.8))
    fig.subplots_adjust(0.02, 0.02, 0.98, 0.98)
    ax = fig.add_subplot(121)
    z = F.random_roots(np.ones(n + 1), rng, 40)
    ax.plot(np.cos(TURN), np.sin(TURN), color=INK, lw=1)
    ax.plot(z.real, z.imag, "o", color=RUST, ms=3, alpha=0.7)
    ax.set(xlim=(-1.9, 1.9), ylim=(-1.9, 1.9), aspect="equal")
    ax.set_axis_off()
    ax = fig.add_subplot(122, projection="3d", computed_zorder=False)
    z = F.random_roots(np.array([comb(n, k) for k in range(n + 1)], dtype=float), rng, 40)
    p = F.to_sphere(z)
    a, b = np.meshgrid(np.linspace(0, 2 * np.pi, 49), np.linspace(-np.pi / 2, np.pi / 2, 25))
    ax.plot_surface(
        np.cos(b) * np.cos(a),
        np.cos(b) * np.sin(a),
        np.sin(b),
        color=PALE,
        alpha=0.9,
        linewidth=0.2,
        edgecolor="#99999955",
        shade=False,
    )
    eye = np.array([np.cos(0.35) * np.cos(-1.0), np.cos(0.35) * np.sin(-1.0), np.sin(0.35)])
    q = p[:, eye @ p > 0.02]
    ax.plot(*(1.01 * q), "o", color=BLUE, ms=3.2, alpha=0.9)
    ax.view_init(elev=np.degrees(0.35), azim=np.degrees(-1.0))
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    ax.set_box_aspect((1, 1, 1), zoom=1.55)
    ax.set_axis_off()
    return fig
