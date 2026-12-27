"""§11.2 Вінберга (с. 491–496) — усереднення за групою: нерухома точка, інваріантне доповнення,
інваріантна форма, решітка, магічний кут, точки на сфері, симетризована модель."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import averaging as A
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.11.02"
GREY = "#bbbbbb"
TAU = 2 * np.pi
SKEW = np.array([[1.25, 0.55], [0.0, 0.75]])


def _skew_turn(k: int, n: int) -> np.ndarray:
    t = TAU * k / n
    r = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
    return SKEW @ r @ np.linalg.inv(SKEW)


@figure(
    f"{NODE}-orbit",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Група з п'яти афінних перетворень площини. Точка (іржава) рухається, а разом із нею — решта її орбіти (сині). Орбіта не правильний п'ятикутник, відстані група не зберігає. Але центр ваги орбіти (чорний) щоразу в тому самому місці: це нерухома точка групи.",
)
def orbit(rng):
    fig, ax = plt.subplots(figsize=(5.2, 3.9), layout="constrained")
    centre = np.array([0.3, 0.1])
    group = [(g, centre - g @ centre) for g in (_skew_turn(k, 5) for k in range(5))]
    ax.set(xlim=(-1.75, 2.35), ylim=(-1.35, 1.6), aspect="equal")
    ax.set_axis_off()
    spokes = [ax.plot([], [], color=GREY, lw=1.2)[0] for _ in group]
    (ring,) = ax.plot([], [], color=BLUE, lw=1.4, alpha=0.6)
    (dots,) = ax.plot([], [], "o", color=BLUE, ms=9)
    (lead,) = ax.plot([], [], "o", color=RUST, ms=12)
    ax.plot(*A.orbit_centre(group, np.array([1.0, 0.3])), "o", color=INK, ms=10, zorder=5)

    def draw(k):
        t = TAU * k / 140
        p = centre + np.array(
            [0.95 * np.cos(t) + 0.35 * np.cos(3 * t), 0.55 * np.sin(2 * t) + 0.25]
        )
        q = np.array([a @ p + b for a, b in group])
        ring.set_data(*np.vstack([q, q[:1]]).T)
        dots.set_data(*q[1:].T)
        lead.set_data([p[0]], [p[1]])
        for s, w in zip(spokes, q, strict=True):
            s.set_data([centre[0], w[0]], [centre[1], w[1]])
        return []

    return FuncAnimation(fig, draw, frames=140)


@figure(
    f"{NODE}-complement",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Горизонтальна пряма U інваріантна відносно косого відбиття g. Кожне доповнення до неї — пряма, що перетинає верхню риску в одній точці. Довільне доповнення W (іржаве) переходить у gW (синє). Середина між точками перетину не рухається: через неї проходить інваріантне доповнення (чорне).",
)
def complement(rng):
    fig, ax = plt.subplots(figsize=(6.4, 3.5), layout="constrained")
    fixed = 0.45
    ax.set(xlim=(-2.1, 2.9), ylim=(-0.85, 1.5), aspect="equal")
    ax.set_axis_off()
    ax.plot([-2.05, 2.85], [0, 0], color=INK, lw=2.2)
    ax.plot([-2.05, 2.85], [1, 1], color=GREY, lw=1.4)
    ax.text(2.7, -0.28, "U", fontsize=14)

    def through(x):
        s = np.array([-0.6, 1.35])
        return x * s, s

    ax.plot(*through(fixed), color=INK, lw=3)
    ax.plot(fixed, 1, "o", color=INK, ms=10, zorder=5)
    (w,) = ax.plot([], [], color=RUST, lw=2.2)
    (gw,) = ax.plot([], [], color=BLUE, lw=2.2)
    (a,) = ax.plot([], [], "o", color=RUST, ms=9)
    (b,) = ax.plot([], [], "o", color=BLUE, ms=9)

    def draw(k):
        x = fixed + 1.45 * np.sin(TAU * k / 100)
        w.set_data(*through(x))
        gw.set_data(*through(2 * fixed - x))
        a.set_data([x], [1])
        b.set_data([2 * fixed - x], [1])
        return []

    return FuncAnimation(fig, draw, frames=100)


def _level(form: np.ndarray) -> np.ndarray:
    s = np.linspace(0, TAU, 200)
    return np.linalg.solve(np.linalg.cholesky(form).T, np.array([np.cos(s), np.sin(s)]))


@figure(
    f"{NODE}-ellipse",
    node=NODE,
    caption="Та сама п'ятірка перетворень, тепер лінійних. Ліворуч: сірі еліпси — коло та його образи; іржавий еліпс відповідає середньому їхніх квадратичних форм. Група переводить його в себе, і орбіта точки лежить на ньому. Праворуч: у координатах, де цей еліпс — коло, група складається зі звичайних поворотів.",
)
def ellipse(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.8, 3.6), layout="constrained")
    group = np.array([_skew_turn(k, 5) for k in range(5)])
    mean = A.invariant_form(group)
    for g in group:
        left.plot(*_level(g.T @ g), color=GREY, lw=1.3)
    curve = _level(mean)
    left.plot(*curve, color=RUST, lw=2.6)
    p = curve[:, 23]
    q = np.array([g @ p for g in group])
    s = A.square_root(mean)
    for ax, pts, c in ((left, q, curve), (right, q @ s.T, s @ curve)):
        ax.plot(*np.vstack([pts, pts[:1]]).T, color=BLUE, lw=1.3)
        ax.plot(*pts.T, "o", color=BLUE, ms=8, zorder=4)
        ax.plot(*c, color=RUST, lw=2.6)
        ax.set_aspect("equal")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-lattice",
    node=NODE,
    caption="Ліворуч — решітка за неточними вимірами (похибку збільшено): три сторони трикутника різні. Праворуч — вона ж після усереднення матриці Грама за групою порядку 3: усі сторони рівні середньому квадратичному, кути по 60°.",
)
def lattice(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.4), layout="constrained")
    group = A.closure([[[0, -1], [1, -1]]])
    measured = A.gram(2.6, 3.4, 113)
    i, j = np.meshgrid(np.arange(-8, 9), np.arange(-8, 9))
    index = np.stack([i.ravel(), j.ravel()])
    for ax, form in zip(axes, (measured, A.invariant_form(group, measured)), strict=True):
        basis = np.linalg.cholesky(form).T
        ax.plot(*(basis @ index), "o", color=BLUE, ms=6)
        corner = np.array([[0, 1, 1, 0], [0, 0, 1, 0]])
        ax.plot(*(basis @ corner), color=RUST, lw=2.6)
        for u, v in ((0, 1), (1, 2), (2, 3)):
            e = basis @ corner[:, [u, v]]
            d = e[:, 1] - e[:, 0]
            out = np.array([d[1], -d[0]]) / np.linalg.norm(d) * 0.62
            ax.text(
                *(e.mean(1) + out),
                f"{np.linalg.norm(d):.2f}",
                ha="center",
                va="center",
                fontsize=11,
                color=RUST,
                bbox={"fc": "#fbfaf5", "ec": "none", "pad": 1},
            )
        ax.set(xlim=(-4.4, 6.0), ylim=(-2.0, 4.4), aspect="equal")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-spinning",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Ліворуч: ампула крутиться навколо осі, нахиленої до магнітного поля (стрілка вгору) на 54.7°; у ній кристалики з різно напрямленими зв'язками. Праворуч: дипольний множник кожного зв'язку, усереднений від початку до цієї миті. Хоч би як був напрямлений зв'язок, середнє прямує до нуля.",
)
def spinning(rng):
    fig = plt.figure(figsize=(8.4, 3.8))
    ax = fig.add_axes((-0.06, -0.16, 0.56, 1.32), projection="3d", computed_zorder=False)
    plot = fig.add_axes((0.56, 0.16, 0.42, 0.74))
    tilt = math.acos(3**-0.5)
    axis = np.array([math.sin(tilt), 0, math.cos(tilt)])
    side, up = np.array([0, 1.0, 0]), np.cross(axis, [0, 1.0, 0])
    s = np.linspace(0, TAU, 60)
    for h in (-1.0, 1.0):
        c = h * axis[:, None] + 0.62 * (np.outer(side, np.cos(s)) + np.outer(up, np.sin(s)))
        ax.plot(*c, color=GREY, lw=1.6)
    for a in (np.pi / 2, -np.pi / 2):
        e = 0.62 * (side * np.cos(a) + up * np.sin(a))
        ax.plot(*np.array([e - axis, e + axis]).T, color=GREY, lw=1.6)
    ax.plot(*np.array([-1.5 * axis, 1.5 * axis]).T, color=INK, lw=1, ls="--")
    ax.quiver(-1.25, 0, -1.0, 0, 0, 2.0, color=INK, lw=2.2, arrow_length_ratio=0.12)
    bonds = np.array([[0.1, 0.0, 1.0], [1.0, 0.2, 0.0], [0.5, 1.0, 0.4], [-0.6, 0.5, 0.8]])
    bonds /= np.linalg.norm(bonds, axis=1)[:, None]
    colors = (RUST, BLUE, GREEN, PURPLE)
    turns, frames = 5, 150
    fine = np.linspace(0, TAU * turns, 10 * frames + 1)
    means = []
    for b in bonds:
        v = A.coupling([0, 0, 1], axis, b, fine)
        means.append(np.cumsum(v) / np.arange(1, len(v) + 1))
    sticks, curves = [], []
    for k, c in enumerate(colors):
        middle = axis * (-0.6 + 0.4 * k)
        sticks.append((middle, bonds[k], ax.plot([], [], [], "-o", color=c, lw=3, ms=6)[0]))
        curves.append(plot.plot([], [], color=c, lw=2)[0])
    plot.axhline(0, color=INK, lw=1)
    plot.set(
        xlim=(0, turns),
        ylim=(-0.65, 1.05),
        xlabel="оберти",
        ylabel="середній множник",
        xticks=range(turns + 1),
        yticks=(-0.5, 0, 0.5, 1),
    )
    ax.set(xlim=(-1.15, 1.15), ylim=(-1.15, 1.15), zlim=(-1.15, 1.15))
    ax.set_box_aspect((1, 1, 1), zoom=1.15)
    ax.view_init(14, -72)
    ax.set_axis_off()

    def draw(k):
        r = A.rotation(axis, TAU * turns * k / frames)
        for middle, bond, line in sticks:
            d = 0.27 * r @ bond
            line.set_data_3d(*np.array([middle - d, middle + d]).T)
        for line, m in zip(curves, means, strict=True):
            line.set_data(fine[: 10 * k + 1] / TAU, m[: 10 * k + 1])
        return []

    return FuncAnimation(fig, draw, frames=frames)


@figure(
    f"{NODE}-design",
    node=NODE,
    caption="Середнє за 12 точками замість середнього за всією сферою: типова похибка для сферичних функцій кожного степеня. Іржаві — вершини ікосаедра: похибка нульова скрізь, крім степенів 6, 10 і 12. Сірі — дванадцять випадкових точок: помиляються на всіх степенях.",
)
def design(rng):
    fig, ax = plt.subplots(figsize=(6.8, 3.2), layout="constrained")
    degrees = np.arange(1, 13)
    squares = np.zeros(12)
    for _ in range(200):
        p = rng.normal(size=(12, 3))
        p /= np.linalg.norm(p, axis=1)[:, None]
        squares += [A.design_error(p, d) ** 2 for d in degrees]
    ax.bar(degrees - 0.2, np.sqrt(squares / 200), width=0.38, color=GREY)
    ax.bar(
        degrees + 0.2, [A.design_error(A.icosahedron(), d) for d in degrees], width=0.38, color=RUST
    )
    ax.set(xlabel="степінь функції", ylabel="похибка", xticks=degrees, yticks=(0, 0.2, 0.4, 0.6))
    return fig


@figure(
    f"{NODE}-model",
    node=NODE,
    caption="Ліворуч — справжня функція, симетрична відносно восьми рухів квадрата. Посередині — модель, навчена на 40 зашумлених точках (білі): симетрію вона не вивчила. Праворуч — та сама модель, усереднена за вісьмома рухами. Нових даних не додано, а квадратична похибка майже вп'ятеро менша.",
)
def model(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.6, 3.0), layout="constrained")
    x, y = sample(0)
    fit = A.kernel_fit(x, y, 0.45, 0.05)
    grid = np.stack(np.meshgrid(*[np.linspace(-1, 1, 121)] * 2), -1)
    flat = grid.reshape(-1, 2)
    for ax, f in zip(axes, (truth, fit, A.symmetrized(fit, A.square_group())), strict=True):
        v = f(flat).reshape(121, 121)
        ax.imshow(v, extent=(-1, 1, -1, 1), origin="lower", cmap="cividis", vmin=-0.9, vmax=1.9)
        ax.contour(
            grid[..., 0],
            grid[..., 1],
            v,
            levels=np.arange(-0.6, 1.9, 0.4),
            colors="white",
            linewidths=0.9,
        )
        ax.set_axis_off()
    axes[1].plot(*x.T, "o", color="white", mec=INK, ms=4)
    return fig


def truth(u):
    u = np.asarray(u)
    return np.cos(3 * u[:, 0]) * np.cos(3 * u[:, 1]) + 0.6 * (u**2).sum(1)


def sample(seed: int, count: int = 40):
    rng = np.random.default_rng(seed)
    x = rng.uniform(-1, 1, (count, 2))
    return x, truth(x) + 0.2 * rng.normal(size=count)
