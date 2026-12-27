"""Вінберг, гл. 12 §1 — група як поверхня, оптика променів, платформа на шести ногах,
рукавичка й визначник, оптичний чип."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import lie_groups as L
from mathkit.core.linear import axis_angle_quat, quat_rotate
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.12.01"
GREY = "#bbbbbb"
TAU = 2 * np.pi


def _stage(size=(5.6, 4.4), zoom=1.5, box=(1, 1, 1)):
    fig = plt.figure(figsize=size)
    ax = fig.add_axes((-0.12, -0.12, 1.24, 1.24), projection="3d", computed_zorder=False)
    ax.set_axis_off()
    ax.set_box_aspect(box, zoom=zoom)
    return fig, ax


@figure(
    f"{NODE}-surface",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Двовимірна група: матриці з рядками $(a,b)$ і $(0,1/a)$, намальовані як точки $(a,b,1/a)$. Це поверхня з двох шматків. Золота точка — одиниця, золотий листок — дотична площина в ній. Лише синій шматок, що містить одиницю, сам є групою.",
)
def surface(rng):
    fig, ax = _stage((5.2, 4.4), 1.3, (1, 1, 1))
    s, b = np.meshgrid(np.linspace(-0.9, 0.9, 20), np.linspace(-1.6, 1.6, 9))
    a = np.exp(s)
    for sign, tone in ((1, BLUE), (-1, RUST)):
        ax.plot_surface(
            sign * a,
            b,
            sign / a,
            color=tone,
            alpha=0.42,
            shade=False,
            edgecolor=tone,
            lw=0.35,
            zorder=1,
        )
    p, q = np.meshgrid([-0.8, 0.8], [-0.8, 0.8])
    ax.plot_surface(1 + p, q, 1 - p, color=GOLD, alpha=0.6, shade=False, zorder=3)
    ax.plot([1], [0], [1], "o", color=GOLD, mec=INK, ms=9, zorder=5)
    ax.plot([-1], [0], [-1], "o", color=INK, ms=6, zorder=5)
    ax.set(xlim=(-2.4, 2.4), ylim=(-2.4, 2.4), zlim=(-2.4, 2.4))

    def draw(k):
        ax.view_init(18, -60 + 360 * k / 96)
        return []

    return FuncAnimation(fig, draw, frames=96)


def _trace(ax, elements, y, angle, colour, **style):
    """Промінь крізь проміжки (d > 0) та лінзи (кортеж ('lens', f))."""
    x, xs, ys = 0.0, [0.0], [y]
    for piece in elements:
        if isinstance(piece, tuple):
            angle -= y / piece[1]
        else:
            x, y = x + piece, y + angle * piece
            xs.append(x)
            ys.append(y)
    ax.plot(xs, ys, color=colour, **style)


@figure(
    f"{NODE}-lens",
    node=NODE,
    caption="Угорі — труба з двох лінз: пучок звужується вп'ятеро, але нахилений пучок (іржавий) виходить уп'ятеро крутішим. Унизу ті самі пучки на площині «висота — кут»: фігура стискається в один бік і розтягується в другий, а площа не змінюється.",
)
def lens(rng):
    fig = plt.figure(figsize=(7.8, 4.6), layout="constrained")
    grid = fig.add_gridspec(2, 2, height_ratios=(1.1, 1))
    top = fig.add_subplot(grid[0, :])
    path = [1.2, ("lens", 2.5), 3.0, ("lens", 0.5), 1.0]
    for angle, tone in ((0.0, BLUE), (0.05, RUST)):
        for y in np.linspace(-0.8, 0.8, 7):
            _trace(top, path, y - 1.2 * angle, angle, tone, lw=1.1, alpha=0.85)
    for x, h in ((1.2, 1.0), (4.2, 0.45)):
        top.annotate("", (x, h), (x, -h), arrowprops={"arrowstyle": "<|-|>", "color": INK, "lw": 2})
    top.set(xlim=(0, 5.25), ylim=(-1.15, 1.15), xticks=[], yticks=[])
    m = L.lens(0.5) @ L.gap(3.0) @ L.lens(2.5)
    square = np.array([[-0.8, 0.8, 0.8, -0.8], [-0.1, -0.1, 0.1, 0.1]])
    for col, (shape, name) in enumerate(((square, "на вході"), (m @ square, "на виході"))):
        ax = fig.add_subplot(grid[1, col])
        ax.fill(*shape, color=GREEN, alpha=0.55, lw=0)
        ax.axhline(0, color=GREY, lw=0.8)
        ax.axvline(0, color=GREY, lw=0.8)
        ax.set(
            xlim=(-1, 1),
            ylim=(-0.6, 0.6),
            xticks=[],
            yticks=[],
            xlabel="висота",
            ylabel="кут",
            title=name,
        )
    return fig


@figure(
    f"{NODE}-stewart",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Платформа авіасимулятора: шість ніг змінюють лише довжину, а платформа сама зсувається й нахиляється в усіх шести незалежних напрямках. Ноги сходяться попарно — рівномірно розставити їх не можна.",
)
def stewart(rng):
    fig, ax = _stage((5.4, 4.2), 1.28, (1, 1, 0.72))
    base, plate = L.stewart()
    ax.plot_trisurf(*base.T[:2], base.T[2], color=GREY, alpha=0.5, shade=False, zorder=1)
    ax.plot(*np.vstack([base, base[:1]]).T, color=INK, lw=1.4, zorder=2)
    low = [
        ax.plot([], [], [], color=INK, lw=6, solid_capstyle="round", zorder=3)[0] for _ in range(6)
    ]
    high = [ax.plot([], [], [], color=RUST, lw=3, zorder=4)[0] for _ in range(6)]
    top = []
    ax.set(xlim=(-1.9, 1.9), ylim=(-1.9, 1.9), zlim=(-0.6, 2.5))
    order = np.argsort(np.arctan2(plate[:, 1], plate[:, 0]))

    def draw(k):
        while top:
            top.pop().remove()
        t = TAU * k / 120
        q = axis_angle_quat([np.cos(t), np.sin(2 * t), 0.7 * np.sin(t)], 0.33)
        arms = np.array([quat_rotate(q, p) for p in plate])
        shift = np.array([0.35 * np.sin(t), 0.35 * np.cos(2 * t), 1.75 + 0.25 * np.sin(2 * t)])
        ends = arms + shift
        for a, b, one, two in zip(base, ends, low, high, strict=True):
            way = (b - a) / np.linalg.norm(b - a)
            one.set_data_3d(*np.array([a, a + 1.05 * way]).T)
            two.set_data_3d(*np.array([a + 1.05 * way, b]).T)
        ring = ends[order]
        top.append(
            ax.plot_trisurf(*ring.T[:2], ring.T[2], color=BLUE, alpha=0.75, shade=False, zorder=6)
        )
        top.append(ax.plot(*np.vstack([ring, ring[:1]]).T, color=INK, lw=1.6, zorder=7)[0])
        ax.view_init(20, -60 + 40 * np.sin(t))
        return []

    return FuncAnimation(fig, draw, frames=120)


LETTER = np.array(
    [
        (-0.6, -1),
        (-0.2, -1),
        (-0.2, -0.15),
        (0.45, -0.15),
        (0.45, 0.2),
        (-0.2, 0.2),
        (-0.2, 0.62),
        (0.7, 0.62),
        (0.7, 1),
        (-0.6, 1),
    ]
)


@figure(
    f"{NODE}-glove",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Мережа вчиться перевернути літеру в дзеркальну (сірий контур). Ліворуч лише площина: літера сплющується на лінію й застрягає. Праворуч додано третю координату: літера теж спершу сплющується, але потім розгортається вже дзеркальною.",
)
def glove(rng):
    fig = plt.figure(figsize=(7.4, 3.7))
    left = fig.add_axes((0.0, 0.0, 0.46, 1.0))
    right = fig.add_axes((0.40, -0.14, 0.66, 1.28), projection="3d", computed_zorder=False)
    flat = L.train_layers(np.diag([1.0, -1.0]), steps=2400)
    deep = L.train_layers(np.diag([1.0, -1.0, -1.0]), steps=2400)
    steps = np.concatenate(
        [np.linspace(0, 160, 24), np.linspace(180, 1500, 44), np.full(12, 2399)]
    ).astype(int)
    goal = LETTER * [1, -1]
    left.fill(*goal.T, facecolor="none", edgecolor=GREY, lw=2)
    left.set(xlim=(-1.45, 1.45), ylim=(-1.45, 1.45), aspect="equal")
    left.set_axis_off()
    right.set_axis_off()
    right.set_box_aspect((1, 1, 1), zoom=1.45)
    right.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), zlim=(-1.2, 1.2))
    right.view_init(38, -72)
    right.plot(*np.vstack([goal, goal[:1]]).T, 0 * np.arange(11), color=GREY, lw=2)
    solid = np.column_stack([LETTER, 0 * LETTER[:, 0]])
    shapes = []

    def draw(k):
        while shapes:
            shapes.pop().remove()
        n = steps[k]
        shapes.extend(left.fill(*(LETTER @ flat[n][1].T).T, color=RUST, alpha=0.8, lw=2.5, ec=RUST))
        ring = solid @ deep[n][1].T
        ring = np.vstack([ring, ring[:1]])
        shapes.append(right.add_collection3d(_poly(ring)))
        shapes.append(right.plot(*ring.T, color=BLUE, lw=2.2, zorder=5)[0])
        return []

    return FuncAnimation(fig, draw, frames=len(steps))


def _poly(ring):
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    return Poly3DCollection([ring], facecolor=BLUE, alpha=0.6, lw=0, zorder=4)


@figure(
    f"{NODE}-mesh",
    node=NODE,
    caption="Чип на шість каналів, налаштований на перетворення Фур'є. Світло входить в один канал; товщина лінії — частка потужності. П'ятнадцять дільників променя (золоті) розподіляють його порівну між усіма виходами.",
)
def mesh(rng):
    n = 6
    k = np.arange(n)
    u = np.exp(2j * np.pi * np.outer(k, k) / n) / np.sqrt(n)
    gates, phases = L.split_unitary(u)
    states = L.apply_mesh(gates, phases, np.eye(n)[1])
    fig, ax = plt.subplots(figsize=(8.0, 3.3), layout="constrained")
    free = np.zeros(n)
    last = np.zeros(n)
    for (i, _, _), before in zip(gates, states, strict=False):
        depth = max(free[i], free[i + 1]) + 1
        for j in (i, i + 1):
            ax.plot(
                [last[j], depth - 0.25],
                [j, j],
                color=BLUE,
                lw=1 + 13 * abs(before[j]) ** 2,
                solid_capstyle="butt",
            )
            free[j], last[j] = depth, depth + 0.25
        ax.fill_between(
            [depth - 0.25, depth + 0.25], i - 0.22, i + 1.22, color=GOLD, lw=0, zorder=4
        )
    end = free.max() + 1
    for j in range(n):
        ax.plot(
            [last[j], end],
            [j, j],
            color=BLUE,
            lw=1 + 13 * abs(states[-1][j]) ** 2,
            solid_capstyle="butt",
        )
    ax.set(xlim=(0, end), ylim=(n - 0.4, -0.6))
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-coil",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Частинка (синя траєкторія) у полі, яке тягне до гвинтової лінії (золота). Праворуч: момент імпульсу і поздовжній імпульс стрибають, а їхня комбінація — чорна пряма — не змінюється зовсім.",
)
def coil(rng):
    fig = plt.figure(figsize=(7.6, 4.0))
    ax = fig.add_axes((-0.1, -0.2, 0.66, 1.4), projection="3d", computed_zorder=False)
    side = fig.add_axes((0.56, 0.14, 0.41, 0.78))
    pitch = 3.0
    r, v = L.coil_motion((0.6, 0.2, 0), (0.3, 1.1, 0.9), pitch, 6000)
    spin = r[:, 0] * v[:, 1] - r[:, 1] * v[:, 0]
    time = 0.004 * np.arange(len(r))
    side.plot(time, spin, color=BLUE, lw=1.8)
    side.plot(time, v[:, 2], color=RUST, lw=1.8)
    side.plot(time, spin + pitch / TAU * v[:, 2], color=INK, lw=2.6)
    side.text(24.3, spin[-1], "$L_z$", color=BLUE, va="center")
    side.text(24.3, v[-1, 2], "$p_z$", color=RUST, va="center")
    side.set(xlim=(0, 27), xticks=[], yticks=[0], xlabel="час")
    ax.set_axis_off()
    z = np.linspace(r[:, 2].min() - 0.5, r[:, 2].max() + 0.5, 400)
    ax.plot(
        np.cos(TAU * z / pitch), np.sin(TAU * z / pitch), z, color=GOLD, lw=5, alpha=0.6, zorder=1
    )
    ax.plot(*r[::10].T, color=BLUE, lw=1.6, zorder=3)
    ax.set_box_aspect((1, 1, 1.9), zoom=1.15)

    def draw(k):
        ax.view_init(12, 360 * k / 90)
        return []

    return FuncAnimation(fig, draw, frames=90)
