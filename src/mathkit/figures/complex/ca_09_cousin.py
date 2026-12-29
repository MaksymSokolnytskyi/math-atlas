"""Шабат, ч. 2, §10 — мероморфні функції та проблеми Кузена: точка невизначеності, склеювання,
годинники, число Черна, вітер, інтегратор."""

from __future__ import annotations

from itertools import pairwise

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import cousin as C
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.09.10"
GREY = "#bbbbbb"
PALE = "#e3e8e6"
TIMES = np.array([0, -26, -7, 66, 26, -66, 0, -25.0])
LINKS = [
    (0, 1),
    (0, 2),
    (0, 3),
    (1, 2),
    (1, 4),
    (2, 3),
    (2, 4),
    (2, 5),
    (3, 5),
    (3, 6),
    (4, 5),
    (4, 7),
    (5, 6),
    (5, 7),
    (6, 7),
]
PLACES = np.array(
    [
        [0, 0.5],
        [0.7, 1.15],
        [1, 0.35],
        [0.75, -0.5],
        [1.8, 1.1],
        [2, 0.1],
        [1.75, -0.75],
        [2.8, 0.4],
    ]
)
INTERVALS = ((-2, -0.2), (-0.9, 0.9), (0.2, 2))


def pieces():
    return (
        lambda x: 0.25 / (x + 1.2) + 1.6 + 0.4 * x,
        lambda x: 0.12 / x - 1.2 * x**2 - 0.4,
        lambda x: 0.1 / (x - 1.3) ** 2 - 1.8 + 0.5 * np.sin(3 * x),
    )


@figure(
    f"{NODE}-indeterminacy",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Функція $\\frac wz$ біля точки невизначеності, дійсний переріз: висота — кут $\\operatorname{arctg}\\frac wz$. Уздовж кожної прямої через початок значення стале, але для кожної прямої своє. У самій точці (іржава вісь) сходяться *всі* значення відразу.",
)
def indeterminacy(rng):
    r, t = np.meshgrid(np.linspace(-1, 1, 41), np.linspace(-np.pi / 2, np.pi / 2, 61))
    fig = plt.figure(figsize=(4.4, 4.4))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    ax.plot_surface(
        r * np.cos(t),
        r * np.sin(t),
        t,
        facecolors=plt.cm.YlGnBu(0.15 + 0.7 * (t / np.pi + 0.5)),
        linewidth=0.2,
        edgecolor="#55555533",
        rstride=2,
        cstride=2,
        shade=False,
    )
    ax.plot([0, 0], [0, 0], [-np.pi / 2, np.pi / 2], color=RUST, lw=4)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1.6, 1.6))
    ax.set_box_aspect((2, 2, 2.2), zoom=1.3)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=18, azim=3.6 * n)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-glue",
    node=NODE,
    caption="Склеювання. Ліворуч три локальні функції з правильними полюсами, які на перекриттях (сірі смуги) розходяться на гладку різницю. Праворуч кожну виправлено на $h_\\alpha=\\sum_ie_ih_{i\\alpha}$: полюси ті самі, а шматки збіглися.",
)
def glue(rng):
    x = np.linspace(-1.999, 1.999, 1600)
    f = pieces()
    h = C.corrections(x, INTERVALS, f)
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.3), layout="constrained", sharey=True)
    for a, ((left, right), color) in enumerate(zip(INTERVALS, (BLUE, RUST, GREEN), strict=True)):
        with np.errstate(divide="ignore"):
            y = np.where((x > left) & (x < right), f[a](x), np.nan)
        for ax, curve, width in ((axes[0], y, 2.2), (axes[1], y + h[a], 6 - 2 * a)):
            curve = np.where(np.abs(curve) < 6, curve, np.nan)
            ax.plot(x, curve, color=color, lw=width)
    for ax in axes:
        for (_, right), (left, _) in pairwise(INTERVALS):
            ax.axvspan(left, right, color=GREY, alpha=0.25, lw=0)
        ax.set(xlim=(-2, 2), ylim=(-4, 4))
    return fig


@figure(
    f"{NODE}-clocks",
    node=NODE,
    caption="Вісім серверів; ребро — виміряна різниця годинників. У справній мережі сума вздовж кожного трикутника нульова. Два трикутники (іржаві) не замикаються, і спільне ребро в них одне: саме цей зв'язок бреше.",
)
def clocks(rng):
    measured = {(a, b): TIMES[b] - TIMES[a] + rng.normal(0, 0.05) for a, b in LINKS}
    measured[2, 5] += 8
    fig, ax = plt.subplots(figsize=(6, 3.8), layout="constrained")
    for t, s in C.triangle_sums(measured).items():
        ax.fill(
            *PLACES[list(t)].T,
            color=RUST if abs(s) > 0.5 else BLUE,
            alpha=0.3 if abs(s) > 0.5 else 0.13,
            lw=0,
        )
        ax.text(
            *PLACES[list(t)].mean(axis=0),
            f"{s:+.1f}".replace(".", ",").replace("-", "−") if abs(s) > 0.05 else "0",
            ha="center",
            va="center",
            fontsize=9,
        )
    bad = C.suspect(measured, 0.5)
    for a, b in LINKS:
        ax.plot(
            *PLACES[[a, b]].T,
            color=RUST if (a, b) == bad else INK,
            lw=4 if (a, b) == bad else 1.3,
            zorder=2,
        )
    ax.scatter(*PLACES.T, s=330, color="white", edgecolor=INK, zorder=3)
    for i, p in enumerate(PLACES):
        ax.text(*p, str(i), ha="center", va="center", zorder=4)
    ax.set(aspect="equal")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-chern",
    node=NODE,
    caption="Ліворуч: фаза, яку набирає стан електрона при обході кожної клітинки зони Бріллюена, $m=1$; сума по всіх клітинках дорівнює рівно $2\\pi$. Праворуч: те саме число, поділене на $2\\pi$, для різних $m$. Стрибає лише тоді, коли закривається щілина між зонами (пунктир).",
)
def chern(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.6), layout="constrained")
    f = C.fluxes(1, 24)
    k = np.pi
    axes[0].imshow(f.T, origin="lower", extent=(-k, k, -k, k), cmap="YlGnBu")
    axes[0].set(xlabel="$k_x$", ylabel="$k_y$")
    axes[0].set_xticks([-k, 0, k], ["$-\\pi$", "0", "$\\pi$"])
    axes[0].set_yticks([-k, 0, k], ["$-\\pi$", "0", "$\\pi$"])
    m = np.linspace(-3, 3, 61) + 0.021
    for wall in (-2, 0, 2):
        axes[1].axvline(wall, color=GREY, lw=1.2, ls="--")
    axes[1].plot(m, [C.chern(v, 20) for v in m], "o", color=BLUE, ms=5)
    axes[1].set(xlabel="$m$", ylabel="$C$", yticks=[-1, 0, 1], ylim=(-1.4, 1.4))
    return fig


def storm(n=128, half=8.0):
    h = 2 * half / n
    x = -half + h * np.arange(n)
    a, b = np.meshgrid(x, x, indexing="ij")
    bump = lambda p, q, w: np.exp(-((a - p) ** 2 + (b - q) ** 2) / w)  # noqa: E731
    vorticity = 2.4 * bump(-1.8, 0.5, 0.8) - 1.5 * bump(2.6, -1.6, 1.5)
    divergence = -1.4 * bump(-1.8, 0.5, 0.8) + 0.9 * bump(1.8, 2.6, 1.0)
    return x, h, divergence, vorticity


@figure(
    f"{NODE}-wind",
    node=NODE,
    caption="Ліворуч дано: де повітря закручується (кольори: синє — проти годинникової стрілки, іржаве — за нею) і де воно стікається чи розтікається (контури; штрихові — стікається). Праворуч відповідь — вітер, знайдений одним інтегралом $\\frac1\\pi\\iint\\frac{g\\,d\\sigma}{z-\\zeta}$.",
)
def wind(rng):
    x, h, div, curl = storm()
    u, v = C.wind(div, curl, h)
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 4), layout="constrained")
    axes[0].contourf(x, x, curl.T, levels=np.linspace(-2.4, 2.4, 18), cmap="RdBu")
    axes[0].contour(x, x, div.T, levels=[-1, -0.5, -0.2, 0.2, 0.5], colors=INK, linewidths=1.1)
    speed = np.hypot(u, v)
    axes[1].streamplot(
        x, x, u.T, v.T, color=speed.T, cmap="YlGnBu", density=1.5, linewidth=1.1, arrowsize=0.8
    )
    for ax in axes:
        ax.set(aspect="equal", xlim=(-5, 5), ylim=(-5, 5))
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-energy",
    node=NODE,
    caption="Зоря в полі галактики. Енергії їй не вистачає, щоб покинути трикутник. Звичайна схема другого порядку (іржаве) потроху додає енергії, і зоря «тікає». Схема з розкладом Хефера (синє) з тим самим кроком зберігає енергію до останньої цифри.",
)
def energy(rng):
    z = np.array([0.1, -0.1, 0, 0])
    z[2] = np.sqrt(2 * (0.125 - C.henon_heiles(z)))
    good, bad = C.conserve(z, 0.2, 1000), C.heun(z, 0.2, 1000)
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.8), layout="constrained")
    s = np.linspace(-1.3, 1.3, 200)
    a, b = np.meshgrid(s, s)
    v = (a * a + b * b) / 2 + a * a * b - b**3 / 3
    axes[0].contourf(
        a,
        b,
        np.where((b > -0.5) & (b < 1 - np.sqrt(3) * np.abs(a)), v, np.nan),
        levels=12,
        cmap="Greys",
        alpha=0.25,
    )
    axes[0].contour(a, b, v, levels=[1 / 6], colors=INK, linewidths=1)
    axes[0].plot(*bad[:, :2].T, color=RUST, lw=0.9)
    axes[0].plot(*good[:700, :2].T, color=BLUE, lw=0.7)
    axes[0].set(aspect="equal", xlim=(-1.2, 1.2), ylim=(-0.9, 1.3))
    axes[0].set_axis_off()
    for path, color in ((bad, RUST), (good, BLUE)):
        axes[1].plot(
            0.2 * np.arange(len(path)), [C.henon_heiles(p) for p in path], color=color, lw=2
        )
    axes[1].axhline(1 / 6, color=INK, lw=1, ls="--")
    axes[1].set(xlabel="час", ylabel="енергія", xlim=(0, 200), ylim=(0.1, 0.2))
    return fig
