"""Арнольд, §16 — визначник як об'єм, лінійний член det(E + εA), площі в потоці маятника, стиск із розтягом;
трикутник Белламі, пробка й гума, аркуш Лоренца, трикутники графа."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.collections import LineCollection
from scipy.linalg import expm

from mathkit.core import linearization as L
from mathkit.core import volume_flow as V
from mathkit.core.trajectories import trajectory
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.16"
GREY = "#bbbbbb"
PALE = "#cfcaba"
SAND = "#e6dfca"


def _bare(ax):
    ax.set(xticks=[], yticks=[])


def _cat(n: int = 30) -> np.ndarray:
    """Контур котячої голови (стовпці — точки), розмір ≈ 1."""
    s = np.linspace(-np.pi - 0.45, 0.45, 3 * n)
    chin = np.stack([0.5 * np.cos(s), 0.42 * np.sin(s)])
    ears = np.array(
        [[0.47, 0.5, 0.2, 0.0, -0.2, -0.5, -0.47], [0.2, 0.62, 0.38, 0.4, 0.38, 0.62, 0.2]]
    )
    return np.concatenate([chin, ears], axis=1)


@figure(
    f"{NODE}-bodies",
    node=NODE,
    caption="Чому коефіцієнт зміни площі один для всіх фігур. Перетворення розтягує кожну клітинку сітки однаково — у $\\det A=1{,}5$ раза. Будь-яка фігура складена з клітинок, тож і її площа множиться на те саме число, хоч як змінилася форма.",
)
def bodies(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.6), layout="constrained")
    a = np.array([[1.3, 0.6], [-0.2, 1.0615]])
    cat = 1.5 * _cat() + np.array([[1.25], [1.1]])
    g = np.arange(0, 2.51, 0.25)
    for ax, m, tone in zip(axes, (np.eye(2), a), (BLUE, RUST), strict=True):
        lines = [m @ np.array([[u, u], [0, 2.5]]) for u in g] + [
            m @ np.array([[0, 2.5], [u, u]]) for u in g
        ]
        ax.add_collection(LineCollection([p.T for p in lines], colors=GREY, linewidths=0.8))
        ax.fill(*(m @ cat), color=tone, alpha=0.35)
        ax.plot(*(m @ np.c_[cat, cat[:, 0]]), color=tone, lw=2)
        cell = np.array([[0, 0.25, 0.25, 0], [0, 0, 0.25, 0.25]])
        ax.fill(*(m @ cell), color=INK)
        ax.set(xlim=(-0.1, 4.9), ylim=(-0.65, 2.75))
        ax.set_aspect("equal")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-epsilon",
    node=NODE,
    caption="Квадрат, трохи змінений оператором $E+\\varepsilon A$. Ребро, витягнуте вздовж себе, додає смужку площею $\\varepsilon a_{ii}$ (зелені). Зсув ребра вбік (іржаві трикутники, $\\varepsilon a_{12}$ і $\\varepsilon a_{21}$) міняє площу лише на $\\varepsilon^2a_{12}a_{21}$.",
)
def epsilon(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.9), layout="constrained")
    p, q = 0.13, 0.17
    ax = axes[0]
    ax.fill([0, 1, 1, 0], [0, 0, 1, 1], color=SAND)
    ax.fill([1, 1 + p, 1 + p, 1], [0, 0, 1, 1], color=GREEN, alpha=0.5)
    ax.fill([0, 1, 1, 0], [1, 1, 1 + q, 1 + q], color=GREEN, alpha=0.5)
    ax.fill([1, 1 + p, 1 + p, 1], [1, 1, 1 + q, 1 + q], color=INK, alpha=0.6)
    ax.text(0.5, 1 + q / 2, r"$\varepsilon a_{22}$", ha="center", va="center", fontsize=13)
    ax.text(
        1 + p / 2, 0.5, r"$\varepsilon a_{11}$", ha="center", va="center", fontsize=13, rotation=90
    )
    ax = axes[1]
    u, w = np.array([1, 0.16]), np.array([0.2, 1])
    ax.fill([0, 1, 1, 0], [0, 0, 1, 1], color=SAND)
    ax.fill([0, 1, 1], [0, 0, 0.16], color=RUST, alpha=0.45)
    ax.fill([0, 0, 0.2], [0, 1, 1], color=RUST, alpha=0.45)
    z = np.array([[0, 0], u, u + w, w, [0, 0]])
    ax.plot(*z.T, color=INK, lw=2.4)
    ax.text(1.04, 0.05, r"$\varepsilon a_{21}$", fontsize=13)
    ax.text(0.02, 1.05, r"$\varepsilon a_{12}$", fontsize=13)
    for ax in axes:
        ax.set(xlim=(-0.05, 1.32), ylim=(-0.05, 1.25))
        ax.set_aspect("equal")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-pendulum",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Потік маятника $\\ddot x=-x+k\\dot x$ на фазовій площині: тертя ($k<0$), без тертя, «від'ємне тертя» ($k>0$). Площа кота множиться на $e^{kt}$ (смуга внизу) — незалежно від того, де він і як спотворений.",
)
def pendulum(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.8, 3.4), layout="constrained")
    cat = 0.62 * _cat() + np.array([[-0.95], [0.35]])
    sets = []
    for ax, k, tone in zip(axes, (-0.3, 0.0, 0.16), (BLUE, INK, RUST), strict=True):
        a = V.damped_pendulum(k)
        for r in (0.35, 0.7, 1.05):
            tr = np.array([expm(u * a) @ [-r, 0] for u in np.linspace(0, 2 * np.pi, 120)]).T
            ax.plot(*tr, color=PALE, lw=1)
        body = ax.fill(*cat, color=tone, alpha=0.4)[0]
        edge = ax.plot([], [], color=tone, lw=1.8)[0]
        bar = ax.plot([], [], color=tone, lw=9, solid_capstyle="butt")[0]
        ax.plot([-0.55, -0.55], [-2.32, -2.08], color=INK, lw=1.4)
        ax.set(
            xlim=(-2.2, 2.2),
            ylim=(-2.4, 2.1),
            xlabel={-1: "$k<0$", 0: "$k=0$", 1: "$k>0$"}[int(np.sign(k))],
        )
        ax.set_aspect("equal")
        _bare(ax)
        sets.append((k, a, body, edge, bar))

    def draw(j):
        t = 2 * np.pi * j / 110
        for k, a, body, edge, bar in sets:
            now = expm(t * a) @ cat
            body.set_xy(now.T)
            edge.set_data(*np.c_[now, now[:, 0]])
            bar.set_data([-1.8, -1.8 + 1.25 * math.exp(k * t)], [-2.2, -2.2])
        return []

    return FuncAnimation(fig, draw, frames=110)


@figure(
    f"{NODE}-squeeze",
    node=NODE,
    caption="Площа зменшується, а розв'язки тікають: $\\dot x=x$, $\\dot y=-3y$, слід $-2$. Круг площею $1$ стає ниткою, у якої площа $e^{-2t}$, а довжина росте як $e^t$. Від'ємний слід — ще не стійкість.",
)
def squeeze(rng):
    fig, ax = plt.subplots(figsize=(7.6, 2.8), layout="constrained")
    s = np.linspace(0, 2 * np.pi, 200)
    ring = 0.9 * np.stack([np.cos(s), np.sin(s)])
    for t, tone in ((1.5, RUST), (0.9, GOLD), (0.4, GREEN), (0.0, BLUE)):
        p = np.diag(np.exp(t * np.array([1.0, -3.0]))) @ ring
        ax.fill(*p, color=tone, alpha=0.3)
        ax.plot(*p, color=tone, lw=2, label=f"$t={t:g}$".replace(".", "{,}"))
    ax.set(xlim=(-4.2, 4.2), ylim=(-1.1, 1.1))
    ax.set_aspect("equal")
    ax.legend(frameon=False, loc="upper right", fontsize=9)
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-rain",
    node=NODE,
    caption="Три метеостанції й вітер на них. За годину повітряний трикутник стиснувся б до іржавого: площа меншає на $6\\cdot10^{-5}$ частки за секунду. Праворуч куди воно дівається: унизу збігається, угорі розходиться, посередині підіймається — і йде дощ.",
)
def rain(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.8), layout="constrained", width_ratios=(1, 1.15))
    p = np.array([[0, 0], [120, 0], [40, 100.0]])
    v = np.array([[6.0, 3.0], [1.2, 9.0], [7.4, 3.0]])
    b, a = L.fit_affine(p * 1e3, v)
    ax = axes[0]
    gx, gy = np.meshgrid(np.linspace(-15, 145, 9), np.linspace(-15, 125, 8))
    w = b[:, None] + a @ (np.stack([gx.ravel(), gy.ravel()]) * 1e3)
    ax.quiver(gx.ravel(), gy.ravel(), *w, color=GREY, scale=130, width=0.004)
    ax.fill(*p.T, color=BLUE, alpha=0.15)
    ax.plot(*np.r_[p, p[:1]].T, color=BLUE, lw=2)
    later = p + v * 3.6
    ax.fill(*later.T, color=RUST, alpha=0.2)
    ax.plot(*np.r_[later, later[:1]].T, color=RUST, lw=2)
    ax.quiver(*p.T, *v.T, color=INK, scale=60, width=0.009, zorder=5)
    ax.plot(*p.T, "o", color=INK, ms=6)
    ax.set(xlim=(-25, 160), ylim=(-25, 140), xlabel="км")
    ax.set_aspect("equal")
    _bare(ax)
    ax = axes[1]
    x, z = np.meshgrid(np.linspace(-1, 1, 41), np.linspace(0, 1, 31))
    ax.streamplot(
        x,
        z,
        -np.sin(np.pi * x / 1.05) * np.cos(np.pi * z),
        1.05 * np.cos(np.pi * x / 1.05) * np.sin(np.pi * z) * 0.9,
        color=BLUE,
        density=0.9,
        linewidth=1.3,
        arrowsize=1.3,
    )
    ax.plot([-1, 1], [0, 0], color=INK, lw=3)
    ax.set(xlim=(-1, 1), ylim=(-0.03, 1.02), xlabel="відстань", ylabel="висота")
    _bare(ax)
    return fig


@figure(
    f"{NODE}-cork",
    node=NODE,
    caption="Ті самі три зразки під тим самим розтягом (угорі) і стиском (унизу). Гума: слід тензора деформації нульовий, об'єм сталий, бік помітно змінюється. Сталь — посередині. Корок: лише довжина, ширина не міняється — тому його й можна втиснути в шийку.",
)
def cork(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.4, 3.6), layout="constrained")
    for ax, nu, tone, name in zip(
        axes, (0.5, 0.3, 0.0), (RUST, BLUE, GOLD), ("гума", "сталь", "корок"), strict=True
    ):
        for y0, e in ((1.75, 0.35), (0.0, -0.35)):
            w, h = 1 / 1.0, 1.1
            ax.plot(
                [-w / 2, w / 2, w / 2, -w / 2, -w / 2],
                [y0, y0, y0 + h, y0 + h, y0],
                color=GREY,
                lw=1.6,
                ls="--",
            )
            # для великої деформації: ширина (1+e)^(-ν)
            ww, hh = w * (1 + e) ** (-nu), h * (1 + e)
            ax.fill(
                [-ww / 2, ww / 2, ww / 2, -ww / 2],
                [y0, y0, y0 + hh, y0 + hh],
                color=tone,
                alpha=0.35,
            )
            ax.plot(
                [-ww / 2, ww / 2, ww / 2, -ww / 2, -ww / 2],
                [y0, y0, y0 + hh, y0 + hh, y0],
                color=tone,
                lw=2,
            )
            tip = y0 + hh + (0.24 if e > 0 else 0.04)
            tail = y0 + hh + (0.04 if e > 0 else 0.3)
            ax.annotate(
                "", (0, tip), (0, tail), arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.6}
            )
        ax.set(xlim=(-0.95, 0.95), ylim=(-0.08, 3.55), xlabel=name)
        ax.set_aspect("equal")
        _bare(ax)
        for side in ax.spines.values():
            side.set_visible(False)
    return fig


@figure(
    f"{NODE}-lorenz",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Система Лоренца: хмара з $3000$ точок, що спершу заповнює кулю. Її об'єм щосекунди меншає в мільйон разів. Проте хмара не стягується в точку: вона розпливається по тонкому аркушу — атрактору (сіра траєкторія).",
)
def lorenz(rng):
    fig = plt.figure(figsize=(5.6, 5.2))
    ax = fig.add_axes([-0.14, -0.14, 1.28, 1.28], projection="3d", computed_zorder=False)
    long = trajectory(V.lorenz, [1.0, 1, 1], np.linspace(0, 45, 6001), 4)[:, 400:]
    ax.plot(*long, color=GREY, lw=0.35, alpha=0.55)
    d = rng.normal(size=(3, 3000))
    ball = np.array([[-2.0], [6], [32]]) + 9 * d / np.linalg.norm(d, axis=0) * rng.random(3000) ** (
        1 / 3
    )
    t = np.concatenate([np.linspace(0, 0.9, 80), np.linspace(0.92, 3.0, 60)])
    cloud = trajectory(V.lorenz, ball, t, 4)
    tones = np.where(ball[0] < -2, RUST, BLUE)
    dots = ax.scatter(*ball, c=tones, s=3, alpha=0.8, linewidths=0, depthshade=False, zorder=4)
    ax.set(xlim=(-19, 19), ylim=(-24, 24), zlim=(2, 47))
    ax.set_box_aspect((1, 1.15, 1.15), zoom=1.0)
    ax.set_axis_off()

    def draw(k):
        dots._offsets3d = tuple(cloud[..., k])
        ax.view_init(12, -70 + 1.6 * k)
        return []

    return FuncAnimation(fig, draw, frames=len(t))


@figure(
    f"{NODE}-triangles",
    node=NODE,
    caption="Клуб карате: $34$ людини, $78$ дружб, $45$ трикутників. Ліворуч ребро тим товстіше, чим у більшій кількості трикутників воно бере участь. Праворуч частинні суми $\\frac16\\sum\\lambda_i^3$: кількох найбільших за модулем власних чисел досить для доброї оцінки.",
)
def triangles(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 4.0), layout="constrained", width_ratios=(1.25, 1))
    a = V.adjacency(V.KARATE, 34)
    lap = np.diag(a.sum(0)) - a
    scale = np.diag(a.sum(0) ** -0.5)
    _, vec = np.linalg.eigh(scale @ lap @ scale)
    pos = (scale @ vec[:, 1:3]).T
    pos = pos / np.abs(pos).max(1, keepdims=True)
    # кілька кроків пружинного розкладання, щоб вершини не злипалися
    for _ in range(300):
        d = pos[:, :, None] - pos[:, None, :]
        r = np.sqrt((d**2).sum(0)) + 1e-3
        np.fill_diagonal(r, 1.0)
        push = (d / r**3 * 0.012).sum(2) - (d * r * a * 0.6).sum(2)
        pos = pos + 0.05 * np.clip(push, -0.5, 0.5)
    count = a * (a @ a)
    ax = axes[0]
    i, j = np.triu_indices(34, 1)
    keep = a[i, j] > 0
    i, j = i[keep], j[keep]
    ax.add_collection(
        LineCollection(
            np.stack([pos[:, i].T, pos[:, j].T], 1),
            linewidths=0.5 + 0.65 * count[i, j],
            colors=BLUE,
            alpha=0.55,
        )
    )
    ax.scatter(*pos, s=18 + 14 * a.sum(0), color=RUST, zorder=4, edgecolors="white", linewidths=0.8)
    ax.autoscale_view()
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax = axes[1]
    s = V.spectral_triangles(a)
    ax.axhline(45, color=RUST, lw=1.4, ls="--")
    ax.plot(np.arange(1, 35), s, "o-", color=BLUE, ms=4, lw=1.3)
    ax.set(
        xlabel="скільки $\\lambda$ взято",
        ylabel="оцінка",
        ylim=(0, 80),
        xticks=[1, 10, 20, 34],
        yticks=[0, 45, 80],
    )
    return fig
