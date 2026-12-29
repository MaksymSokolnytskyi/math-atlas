"""Шабат, ч. 2, §7 — області голоморфності: теорема Гартогса про продовження, область, що накладається на
себе, оболонки; аномалії, межа екстраполяції, небачені значення, збіг власних чисел."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from scipy.ndimage import binary_fill_holes
from scipy.spatial import Delaunay

from mathkit.core import holomorphic_hulls as H
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.08.07"
GREY = "#bbbbbb"


@figure(
    f"{NODE}-cap",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Теорема Гартогса. Функцію задано лише біля кришки (для всіх $'z$, але $z_n$ на межі круга) та біля однієї голки (одне $'z^0$, зате весь круг за $z_n$). Цього досить: вона голоморфно продовжується на весь циліндр. Висота — це $|z_n|$.",
)
def cap(rng):
    fig = plt.figure(figsize=(4.8, 4.2))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    a, r = np.meshgrid(np.linspace(0, 2 * np.pi, 81), np.linspace(0, 1, 12))
    shape = 1 + 0.18 * np.cos(3 * a) + 0.08 * np.sin(2 * a)
    x, y = r * shape * np.cos(a), r * shape * np.sin(a)
    h = np.linspace(0, 1.5, 9)[:, None]
    ax.plot_surface(
        np.tile(x[-1], (9, 1)),
        np.tile(y[-1], (9, 1)),
        np.tile(h, (1, 81)),
        color=GREY,
        alpha=0.18,
        linewidth=0,
        shade=False,
    )
    ax.plot(x[-1], y[-1], 0 * a[-1], color=GREY, lw=1.2, ls="--")
    ax.plot([0.35, 0.35], [-0.3, -0.3], [0, 1.5], color=RUST, lw=6, solid_capstyle="butt")
    ax.plot_surface(x, y, 0 * x + 1.5, color=BLUE, alpha=0.75, linewidth=0, shade=False)
    ax.plot(x[-1], y[-1], 0 * a[-1] + 1.5, color=INK, lw=1.4)
    ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), zlim=(0, 1.6))
    ax.set_box_aspect((2.2, 2.2, 1.6), zoom=1.3)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=22, azim=3.6 * n)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-ramp",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Область, яка змушена накластися на себе. З циліндра вийнято дві стінки й чверть підлоги між поверхами. Крізь підлогу кожна функція продовжується, але єдина дорога *всередині* області з верхньої точки в нижню (золота) робить повний оберт навколо осі, і $\\sqrt{z_1}$ приходить з іншим знаком. Як паркінг: той самий майданчик, інший поверх.",
)
def ramp(rng):
    fig = plt.figure(figsize=(4.8, 4.6))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    t = np.linspace(0, 2 * np.pi, 100)
    for level in (0, 2):
        ax.plot(np.cos(t), np.sin(t), 0 * t + level, color=GREY, lw=1.6)
    u, v = np.meshgrid([0, 1], [0, 1])
    ax.plot_surface(u, 0 * u, v, color=BLUE, alpha=0.55, shade=False)
    r, q = np.meshgrid(np.linspace(0, 1, 8), np.linspace(0, np.pi / 2, 24))
    ax.plot_surface(
        r * np.cos(q), r * np.sin(q), 0 * r + 1, color=RUST, alpha=0.6, linewidth=0, shade=False
    )
    ax.plot_surface(0 * u, u, 1 + v, color=BLUE, alpha=0.55, shade=False)
    ax.plot([0, 0], [0, 0], [0, 2], color=INK, lw=1.2, ls=":")
    turn = np.radians(
        np.concatenate([np.linspace(45, -45, 30), np.full(12, -45), np.linspace(-45, -315, 80)])
    )
    high = np.concatenate([np.full(30, 1.45), np.linspace(1.45, 0.55, 12), np.full(80, 0.55)])
    ax.plot(0.65 * np.cos(turn), 0.65 * np.sin(turn), high, color=GOLD, lw=3.4)
    ax.scatter(
        0.65 * np.cos(turn[[0, -1]]),
        0.65 * np.sin(turn[[0, -1]]),
        high[[0, -1]],
        color=[GREEN, PURPLE],
        s=90,
        edgecolor=INK,
        depthshade=False,
    )
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(0, 2))
    ax.set_box_aspect((1, 1, 1), zoom=1.18)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=22, azim=20 + 3.6 * n)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-hulls",
    node=NODE,
    caption="Одна множина й три її оболонки на площині. Відносно всіх функцій, голоморфних поза діркою, вона вже опукла. Многочлени заклеюють дірку (іржаве). Лінійні функції заклеюють ще й виїмку (золоте). Що менший клас функцій, то більша оболонка.",
)
def hulls(rng):
    x, y = np.meshgrid(np.linspace(-1.2, 1.2, 481), np.linspace(-1.15, 1.15, 461))
    body = (
        (np.hypot(x, y) < 1)
        & (np.hypot(x + 0.35, y - 0.15) > 0.3)
        & ~((x > 0.05) & (np.abs(y + 0.1) < 0.65 * (x - 0.05)))
    )
    filled = binary_fill_holes(body)
    points = np.stack([x[body], y[body]], axis=1)[::7]
    convex = (
        Delaunay(points).find_simplex(np.stack([x.ravel(), y.ravel()], axis=1)).reshape(x.shape)
        >= 0
    )
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.3), layout="constrained")
    for ax, extra in zip(axes, ((), (filled,), (filled, convex)), strict=True):
        if len(extra) == 2:
            ax.contourf(x, y, convex | filled, levels=[0.5, 1.5], colors=[GOLD], alpha=0.7)
        if extra:
            ax.contourf(x, y, filled, levels=[0.5, 1.5], colors=[RUST], alpha=1)
        ax.contourf(x, y, body, levels=[0.5, 1.5], colors=["#7fa3c0"])
        ax.set(aspect="equal")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-anomaly",
    node=NODE,
    caption="Дані лежать на кільці. Колір — наскільки великим може бути в точці многочлен степеня $8$, що в середньому невеликий на даних; чорна лінія — поріг, який перевищує $1\\%$ самих даних. Ліворуч лише степені $z$: центр виглядає цілком нормальним. Праворуч многочлени від $z$ та $\\bar z$: дірку помічено.",
)
def anomaly(rng):
    z = np.sqrt(rng.uniform(0.8**2, 1, 3000)) * np.exp(2j * np.pi * rng.uniform(size=3000))
    x, y = np.meshgrid(np.linspace(-1.4, 1.4, 161), np.linspace(-1.4, 1.4, 161))
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 4.1), layout="constrained")
    for ax, basis in zip(axes, (H.powers, H.plane_monomials), strict=True):
        features = lambda q, b=basis: b(q, 8)  # noqa: E731
        limit = np.quantile(H.largest_square(features, z, z), 0.99)
        score = H.largest_square(features, z, x + 1j * y)
        ax.contourf(
            x, y, np.log10(score), levels=np.linspace(0, 6, 25), cmap="YlGnBu", extend="both"
        )
        ax.contour(x, y, score, levels=[limit], colors=[INK], linewidths=2)
        ax.plot(z.real[::12], z.imag[::12], ".", color=RUST, ms=3)
        ax.set(aspect="equal", xticks=[], yticks=[])
    return fig


@figure(
    f"{NODE}-reach",
    node=NODE,
    caption="Многочлени степеня $10$, підібрані до тих самих зашумлених точок з різним шумом. На відрізку з даними вони нерозрізненні, а за його кінцем розлітаються. Пунктир — межа, до якої шум зростає не більш як у $100$ разів: лише $14\\%$ за край.",
)
def reach(rng):
    x = np.linspace(-1, 1, 200)
    far = np.linspace(-1.3, 1.3, 500)
    fig, ax = plt.subplots(figsize=(6.6, 3.6), layout="constrained")
    for _ in range(40):
        c = np.polynomial.chebyshev.chebfit(x, np.sin(3 * x) + 0.05 * rng.normal(size=200), 10)
        ax.plot(far, np.polynomial.chebyshev.chebval(far, c), color=BLUE, lw=0.8, alpha=0.5)
    ax.plot(far, np.sin(3 * far), color=RUST, lw=2.4)
    ax.axvspan(-1, 1, color=GOLD, alpha=0.15, lw=0)
    for s in (-1, 1):
        ax.axvline(s * H.reach(10, 100), color=INK, lw=1.4, ls="--")
    ax.set(xlim=(-1.3, 1.3), ylim=(-3, 3), xlabel="$x$")
    return fig


@figure(
    f"{NODE}-unseen",
    node=NODE,
    caption="Скільки нових різних значень знайдеться, якщо переглянути ще $t$ таких самих вибірок. Чорне — правда. Іржаве — ряд Гуда — Тулміна: за $t=1$, межею круга збіжності, він вибухає. Синє — та сама функція, розкладена за $w=t/(t+2)$: сім членів, ті самі дані.",
)
def unseen(rng):
    size, n = 200_000, 40_000
    p = 1 / (np.arange(1, size + 1) + 50) ** 1.05
    s = rng.choice(size, size=5 * n, p=p / p.sum())
    seen = len(np.unique(s[:n]))
    phi = H.repeats(s[:n])
    t = np.linspace(0, 4, 81)
    truth = [len(np.unique(s[: int(n * (1 + q))])) - seen for q in t]
    fig, ax = plt.subplots(figsize=(6.4, 3.5), layout="constrained")
    ax.plot(t, np.array(truth) / 1000, color=INK, lw=3)
    ax.plot(t, [H.unseen_continued(phi, q) / 1000 for q in t], color=BLUE, lw=2.6)
    near = t[t < 1.3]
    ax.plot(near, [H.unseen_series(phi, q) / 1000 for q in near], color=RUST, lw=2)
    ax.set(
        xlim=(0, 4),
        ylim=(0, 42),
        xlabel="у скільки разів більше переглянути, $t$",
        ylabel="нових значень, тис.",
    )
    return fig


@figure(
    f"{NODE}-merge",
    node=NODE,
    caption="Відносна похибка поділеної різниці $\\frac{e^a-e^b}{a-b}$ залежно від відстані $|a-b|$. Іржаве — формула в лоб: що ближче числа, то гірше, а при $a=b$ ділення на нуль. Синє — інтеграл Коші: особливість усувна, і формула її не помічає.",
)
def merge(rng):
    d = np.geomspace(1e-17, 1, 100)
    exact = np.exp(0.3 + d / 2) * np.sinh(d / 2) / (d / 2)
    fig, ax = plt.subplots(figsize=(6.4, 3.4), layout="constrained")
    ax.loglog(
        d, np.abs(H.naive_difference(np.exp, 0.3, 0.3 + d) / exact - 1) + 1e-17, color=RUST, lw=2.2
    )
    ax.loglog(
        d,
        np.abs(H.cauchy_difference(np.exp, 0.3 + 0 * d, 0.3 + d) / exact - 1) + 1e-17,
        color=BLUE,
        lw=2.6,
    )
    ax.set(xlim=(1e-17, 1), ylim=(5e-18, 5), xlabel="$|a-b|$", ylabel="відносна похибка")
    return fig
