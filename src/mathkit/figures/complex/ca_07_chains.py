"""Шабат, ч. 2, §5 — ланцюги й теорема Коші — Пуанкаре: межа межі, цикли на торі, призма Морери;
зсув поверхні інтегрування, дірка в покритті, похідна комплексним кроком, магнітне поле на сітці."""

from __future__ import annotations

from itertools import pairwise

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import chains as C
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.07.05"
GREY = "#bbbbbb"
PALE = "#e3e8e6"


@figure(
    f"{NODE}-boundary",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чому $\\partial\\partial=0$. Межа тетраедра — чотири грані, кожна зі своїм обходом (колір). Грані розсунуто, щоб було видно: кожне ребро належить двом граням, і вони проходять його в протилежних напрямках.",
)
def boundary(rng):
    p = np.array([[0, 0, 1.2], [1.1, 0, -0.4], [-0.55, 0.95, -0.4], [-0.55, -0.95, -0.4]])
    fig = plt.figure(figsize=(4.8, 4.4))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d")
    for (face, sign), color in zip(
        C.boundary({(0, 1, 2, 3): 1}).items(), (BLUE, RUST, GREEN, GOLD), strict=True
    ):
        order = face if sign > 0 else (face[0], face[2], face[1])
        q = p[list(order)]
        centre = q.mean(axis=0)
        q = q + 0.45 * (centre - p.mean(axis=0))
        centre = q.mean(axis=0)
        ax.add_collection3d(
            Poly3DCollection([q], facecolor=color, alpha=0.3, edgecolor=color, lw=1)
        )
        loop = centre + 0.8 * (np.vstack([q, q[:1]]) - centre)
        for a, b in pairwise(loop):
            ax.quiver(
                *(a + 0.12 * (b - a)),
                *(0.76 * (b - a)),
                color=color,
                lw=2.4,
                arrow_length_ratio=0.2,
            )
    ax.set(xlim=(-1.1, 1.3), ylim=(-1.2, 1.2), zlim=(-0.8, 1.5))
    ax.set_box_aspect((1, 1, 1), zoom=1.35)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=20, azim=3 * n)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-cycles",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Цикли на торі. Зелений обмежує клаптик поверхні, тому гомологічний нулю. Синій (уздовж) та іржаві (поперек) нічого не обмежують. Два іржаві разом обмежують трубку між ними, отже, гомологічні один одному: інтеграли замкненої форми по них рівні.",
)
def cycles(rng):
    fig = plt.figure(figsize=(5.6, 3.8))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)

    def at(a, b, r=1.0):
        return (2.4 + r * np.cos(b)) * np.cos(a), (2.4 + r * np.cos(b)) * np.sin(a), r * np.sin(b)

    a, b = np.meshgrid(np.linspace(0, 2 * np.pi, 61), np.linspace(0, 2 * np.pi, 25))
    ax.plot_surface(
        *at(a, b),
        color=PALE,
        alpha=0.5,
        linewidth=0.2,
        edgecolor="#8a8a8a66",
        rcount=25,
        ccount=61,
        shade=False,
    )
    t = np.linspace(0, 2 * np.pi, 160)
    ax.plot(*at(t, 0 * t + 1.1, 1.02), color=BLUE, lw=3)
    for s in (0.4, 1.5):
        ax.plot(*at(0 * t + s, t, 1.02), color=RUST, lw=3)
    ax.plot(*at(3.6 + 0.3 * np.cos(t), 0.55 + 0.5 * np.sin(t), 1.02), color=GREEN, lw=3)
    ax.set(xlim=(-3.4, 3.4), ylim=(-3.4, 3.4), zlim=(-1.3, 1.3))
    ax.set_box_aspect((3.4, 3.4, 1.3), zoom=1.3)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=42, azim=3 * n)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-prism",
    node=NODE,
    caption="Призма з теореми Морери: трикутник у площині $z_\\nu$, помножений на відрізок (відрізки) за рештою змінних. На основах $z_\\nu$ не рухається лише по відрізку, а на них форма $dz$ нульова. Працює тільки бічна поверхня (синя).",
)
def prism(rng):
    fig = plt.figure(figsize=(4.4, 3.8))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d")
    base = np.array([[0, 0, 0], [1.4, 0.2, 0], [0.5, 1.2, 0]])
    lift = np.array([0.35, -0.15, 1.5])
    for i in range(3):
        a, b = base[i], base[(i + 1) % 3]
        ax.add_collection3d(
            Poly3DCollection(
                [[a, b, b + lift, a + lift]], facecolor=BLUE, alpha=0.3, edgecolor=INK, lw=1.2
            )
        )
        ax.quiver(
            *(a + 0.1 * (b - a)), *(0.8 * (b - a)), color=RUST, lw=2.6, arrow_length_ratio=0.18
        )
    for shift in (0, 1):
        ax.add_collection3d(
            Poly3DCollection(
                [base + shift * lift], facecolor=GREY, alpha=0.6, edgecolor=INK, lw=1.2
            )
        )
    ax.quiver(1.75, 0.2, 0, *lift, color=GREEN, lw=2.6, arrow_length_ratio=0.1)
    ax.set(xlim=(0, 1.9), ylim=(-0.3, 1.3), zlim=(0, 1.6))
    ax.set_box_aspect((1.9, 1.6, 1.6), zoom=1.3)
    ax.view_init(elev=16, azim=-62)
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-shift",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Той самий інтеграл хвилі по дедалі вищій поверхні. Ліворуч значення підінтегральної функції у випадкових точках: на дійсній осі вони розкидані по всьому колу, на висоті $k$ — усі в одній точці. Праворуч відносна похибка середнього з $4000$ точок; саме середнє (хрестик) стоїть на місці.",
)
def shift(rng):
    x = rng.normal(size=1500)
    k = 1.8
    share = np.linspace(0, 1, 41)
    exact = np.exp(-k * k / 2)

    def values(s):
        return np.exp(1j * k * (x + 1j * s * k) - ((x + 1j * s * k) ** 2 - x**2) / 2)

    spread = [np.std(values(s)) / np.sqrt(4000) / exact for s in share]
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.8), layout="constrained")

    def draw(n):
        s = 0.5 - 0.5 * np.cos(2 * np.pi * n / 80)
        v = values(s)
        for ax in axes:
            ax.clear()
        axes[0].plot(v.real, v.imag, "o", color=BLUE, ms=3, alpha=0.5)
        axes[0].plot([exact], [0], "x", color=RUST, ms=13, mew=3.5)
        axes[0].axhline(0, color=GREY, lw=0.8, zorder=0)
        axes[0].axvline(0, color=GREY, lw=0.8, zorder=0)
        axes[0].set(xlim=(-1.15, 1.15), ylim=(-1.15, 1.15), aspect="equal", xticks=[], yticks=[])
        axes[1].plot(share, spread, color=INK, lw=2)
        axes[1].plot([s], [np.interp(s, share, spread)], "o", color=RUST, ms=10, mec=INK)
        axes[1].set(
            xlim=(0, 1.03),
            ylim=(0, None),
            xlabel="висота, частка від $k$",
            ylabel="відносна похибка",
        )
        return []

    return FuncAnimation(fig, draw, frames=80)


@figure(
    f"{NODE}-holes",
    node=NODE,
    caption="Датчики знають лише, хто кого чує. Де троє чують одне одного, трикутник зафарбовано. Ліворуч $b_1=1$: є цикл, який нічого не обмежує, — дірка. Праворуч додано три датчики, і $b_1=0$. Координат для цього висновку не треба.",
)
def holes(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 4.1), layout="constrained")
    points = _sensors()
    more = np.vstack([points, [[0.5, 0.38], [0.38, 0.6], [0.62, 0.6]]])
    for ax, p in zip(axes, (points, more), strict=True):
        _, edges, triangles = C.network(p, 0.32)
        for t in triangles:
            ax.fill(*p[list(t)].T, color=BLUE, alpha=0.16, lw=0)
        for e in edges:
            ax.plot(*p[list(e)].T, color=BLUE, lw=0.8)
        ax.plot(*p.T, "o", color=INK, ms=5)
        ax.set(aspect="equal", xlim=(-0.03, 1.03), ylim=(-0.03, 1.03))
        ax.set_axis_off()
    axes[1].plot(*more[-3:].T, "o", color=RUST, ms=10, mec=INK)
    return fig


def _sensors():
    """Тремтлива сітка 6 × 6 без середини."""
    r = np.random.default_rng(5)
    g = np.stack(np.meshgrid(np.linspace(0, 1, 6), np.linspace(0, 1, 6)), axis=-1).reshape(-1, 2)
    g = np.clip(g + r.uniform(-0.025, 0.025, g.shape), 0, 1)
    return g[np.hypot(*(g - 0.5).T) > 0.22]


@figure(
    f"{NODE}-step",
    node=NODE,
    caption="Похибка похідної залежно від кроку. Звичайна різниця (іржаве): спершу менший крок кращий, далі віднімання близьких чисел усе псує, і точніше за $10^{-11}$ не вийде. Комплексний крок (синє) нічого не віднімає: похибка спадає до межі машинної точності й там лишається.",
)
def step(rng):
    fig, ax = plt.subplots(figsize=(6.4, 3.6), layout="constrained")
    h = np.geomspace(1e-16, 1, 120)
    p, v = np.array([1.0, 0.7]), np.array([0.6, 0.8])
    exact = C.complex_step(C.sample_function, p, v)
    ax.loglog(
        h, [abs(C.central(C.sample_function, p, v, q) - exact) + 1e-17 for q in h], color=RUST, lw=2
    )
    ax.loglog(
        h,
        [abs(C.complex_step(C.sample_function, p, v, q) - exact) + 1e-17 for q in h],
        color=BLUE,
        lw=2.4,
    )
    ax.set(xlim=(1e-16, 1), ylim=(5e-18, 2), xlabel="крок $h$", ylabel="похибка")
    return fig


@figure(
    f"{NODE}-field",
    node=NODE,
    caption="Сумарні «магнітні заряди», що накопичуються під час моделювання. Якщо поля зберігати на ребрах і гранях, то потік із кожного куба лишається нулем до машинної точності (синє). Якщо ж тримати все в центрах комірок із різними шаблонами похідних, заряди ростуть щокроку (іржаве).",
)
def field(rng):
    fig, ax = plt.subplots(figsize=(6.4, 3.4), layout="constrained")
    good, bad = C.monopoles(rng, 12, 200)
    t = np.arange(1, 201)
    ax.semilogy(t, bad, color=RUST, lw=2.4)
    ax.semilogy(t, np.maximum(good, 1e-18), color=BLUE, lw=2.4)
    ax.set(
        xlim=(0, 200), ylim=(1e-18, 1e3), xlabel="крок за часом", ylabel="найбільший заряд комірки"
    )
    return fig
