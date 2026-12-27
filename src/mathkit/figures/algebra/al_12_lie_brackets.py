"""Вінберг, гл. 12 §3 — комутатор двох поворотів, дрон, що тремтить, куля на столі,
кабелі, які не закручуються, поворот від двох розгонів."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import lie_brackets as B
from mathkit.core.exponential_map import turn
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.12.03"
GREY = "#bbbbbb"
TAU = 2 * np.pi
AXES = np.eye(3)


def _stage(size=(5.6, 4.4), zoom=1.5, box=(1, 1, 1)):
    fig = plt.figure(figsize=size)
    ax = fig.add_axes((-0.12, -0.12, 1.24, 1.24), projection="3d", computed_zorder=False)
    ax.set_axis_off()
    ax.set_box_aspect(box, zoom=zoom)
    return fig, ax


def _ball(m=24, n=14):
    u, v = np.meshgrid(np.linspace(0, TAU, m), np.linspace(0, np.pi, n))
    return np.stack([np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v)])


@figure(
    f"{NODE}-bracket",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чотири однакові повороти: навколо $x$, навколо $y$, назад навколо $x$, назад навколо $y$. Сліди кінців трійки векторів не замикаються: лишився поворот навколо третьої осі. Його кут — приблизно квадрат кута одного кроку.",
)
def bracket(rng):
    fig, ax = _stage((5.2, 4.6), 1.2)
    ax.plot_surface(*_ball(36, 20), color=GREY, alpha=0.16, lw=0, shade=False, zorder=1)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    size, per = 0.55, 24
    path = [np.eye(3)]
    for axis, sign in ((0, 1), (1, 1), (0, -1), (1, -1)):
        step = turn(sign * size / per * AXES[axis])
        path += [path[-1]]
        for _ in range(per):
            path.append(step @ path[-1])
    path = np.array(path[1:] + [path[-1]] * 24)
    tones = (RUST, GREEN, BLUE)
    for tone, e in zip(tones, AXES, strict=True):
        ax.plot(*np.array([0 * e, e]).T, color=tone, lw=1.6, alpha=0.4, zorder=2)
    arrows = [ax.plot([], [], [], color=t, lw=3.4, zorder=5)[0] for t in tones]
    dots = [ax.plot([], [], [], "o", color=t, ms=8, zorder=6)[0] for t in tones]
    trails = [ax.plot([], [], [], color=t, lw=1.8, zorder=4)[0] for t in tones]

    def draw(k):
        for i in range(3):
            tip = path[k][:, i]
            arrows[i].set_data_3d(*np.array([0 * tip, tip]).T)
            dots[i].set_data_3d(*tip[:, None])
            trails[i].set_data_3d(*path[: k + 1, :, i].T)
        ax.view_init(28, 32 + 14 * np.sin(TAU * k / len(path)))
        return []

    return FuncAnimation(fig, draw, frames=len(path))


@figure(
    f"{NODE}-coning",
    node=NODE,
    caption="Скільки насправді повернувся дрон за хвилину тремтіння на один градус, якщо гіроскоп каже «в середньому нуль». Чорна пряма — точна відповідь. Кольорові — те, що порахує бортовий комп'ютер за різної частоти зчитування.",
)
def coning(rng):
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(7.6, 3.3), layout="constrained", width_ratios=(1, 1.7)
    )
    t = np.linspace(0, TAU, 100)
    left.fill(np.sin(t), 1 - np.cos(t), color=GOLD, alpha=0.4, lw=0)
    left.plot(np.sin(t), 1 - np.cos(t), color=INK, lw=2)
    left.annotate(
        "",
        (np.sin(1.0), 1 - np.cos(1.0)),
        (np.sin(0.8), 1 - np.cos(0.8)),
        arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 2},
    )
    left.set(
        aspect="equal",
        xticks=[],
        yticks=[],
        xlabel="кут навколо $x$",
        ylabel="кут навколо $y$",
        xlim=(-1.2, 1.2),
        ylim=(-0.2, 2.2),
    )
    minute = np.linspace(0, 60, 2)
    for rate, tone in ((100, RUST), (200, GOLD), (500, GREEN), (1000, BLUE)):
        speed = np.degrees(B.rotation_vector(B.gyro_track(np.radians(1), 50, 1, rate))[2])
        right.plot(minute, speed * minute, color=tone, lw=2.2, label=f"{rate} разів за секунду")
    right.plot(minute, 2.7415 * minute, color=INK, lw=1.4, ls="--")
    right.set(
        xlabel="секунди",
        ylabel="поворот, градуси",
        xlim=(0, 60),
        ylim=(-6, 185),
        xticks=[0, 30, 60],
        yticks=[0, 90, 180],
    )
    right.legend(frameon=False, loc="upper left", fontsize=9)
    return fig


@figure(
    f"{NODE}-ball",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Куля котиться по квадрату без ковзання і без закручування навколо вертикалі. Повернулася в ту саму точку, а розфарбування — ні: сам шлях повернув її.",
)
def ball(rng):
    fig, ax = _stage((5.8, 4.4), 1.12, (1, 1, 0.62))
    side, per = 2.0, 20
    corners = np.array([(0, 0), (side, 0), (side, side), (0, side), (0, 0)]) - side / 2
    route = np.concatenate(
        [np.linspace(a, b, per, endpoint=False) for a, b in itertools.pairwise(corners)]
        + [np.repeat(corners[-1:], 18, 0)]
    )
    turns = [np.eye(3)]
    for k in range(1, len(route)):
        turns.append(B.roll(route[k - 1 : k + 1]) @ turns[-1])
    ax.plot(*corners.T, 0 * corners[:, 0], color=INK, lw=2, zorder=1)
    ax.plot(*corners[0], 0, "o", color=GOLD, mec=INK, ms=9, zorder=1)
    ax.set(xlim=(-2.1, 2.1), ylim=(-2.1, 2.1), zlim=(0, 2.6))
    ax.view_init(34, -62)
    body = _ball(25, 13)
    centre = (body[:, :-1, :-1] + body[:, 1:, 1:]) / 2
    paint = np.where(centre[0] * centre[1] > 0, BLUE, "#e9dfc6")
    paint = np.where(centre[2] > 0.86, RUST, paint)
    skins = []

    def draw(k):
        while skins:
            skins.pop().remove()
        skin = np.einsum("ij,j...->i...", turns[k], body)
        x, y = route[k]
        skins.append(
            ax.plot_surface(
                skin[0] + x,
                skin[1] + y,
                skin[2] + 1,
                facecolors=paint,
                lw=0,
                shade=True,
                rstride=1,
                cstride=1,
                zorder=3,
            )
        )
        return []

    return FuncAnimation(fig, draw, frames=len(route))


@figure(
    f"{NODE}-belt",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Куб у центрі обертається безперервно, а кабелі йдуть від нього до нерухомих стін і ніколи не закручуються. За два оберти куба вся картина повторюється. За один — ні: кабелі ще перехрещені.",
)
def belt(rng):
    fig, ax = _stage((5.2, 4.8), 1.2)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    depth = np.linspace(0, 1, 40)
    reach = 0.26 + 0.86 * depth
    ends = [s * e for e in AXES for s in (1, -1)]
    tones = (RUST, "#d9a58c", GREEN, "#a8c08f", BLUE, "#8fb3d6")
    cables = [
        ax.plot([], [], [], color=t, lw=4, zorder=3, solid_capstyle="round")[0] for t in tones
    ]
    for e, tone in zip(ends, tones, strict=True):
        ax.plot(*(1.12 * e)[:, None], "s", color=tone, mec=INK, ms=9, zorder=2)
    grid = np.array([[-1, 1], [-1, 1]]) * 0.2
    a, b = np.meshgrid(*grid)
    faces = []
    for i in range(3):
        for s in (1, -1):
            face = np.zeros((3, 2, 2))
            face[i], face[(i + 1) % 3], face[(i + 2) % 3] = s * 0.2, a, b
            faces.append(face)
    skins = []
    high, side = np.radians(22), np.radians(28)
    eye = np.array([np.cos(high) * np.cos(side), np.cos(high) * np.sin(side), np.sin(high)])
    ax.view_init(22, 28)

    def draw(k):
        while skins:
            skins.pop().remove()
        phase = TAU * k / 120
        spins = np.array([B.belt(phase, s) for s in depth])
        for line, e, face, tone in zip(cables, ends, faces, tones, strict=True):
            line.set_data_3d(*(spins @ e * reach[:, None]).T)
            front = eye @ spins[0] @ e > 0
            line.set_zorder(5 if front else 3)
            if front:
                skins.append(
                    ax.plot_surface(
                        *np.einsum("ij,j...->i...", spins[0], face),
                        color=tone,
                        shade=False,
                        lw=0.8,
                        edgecolor=INK,
                        zorder=4,
                    )
                )
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-thomas",
    node=NODE,
    caption="Простір швидкостей: центр — спокій, край круга — швидкість світла. Корабель розганяється праворуч, потім ліворуч від себе, потім гальмує прямо до спокою. Жодного повороту керма не було, а корабель повернутий на $43^\\circ$.",
)
def thomas(rng):
    fig, ax = plt.subplots(figsize=(5.0, 4.8), layout="constrained")
    t = np.linspace(0, TAU, 200)
    ax.plot(np.cos(t), np.sin(t), color=INK, lw=1.6)
    first, second = B.boost(0.9, 0), B.boost(0, 0.9)
    corner = first @ second
    back = -corner[1:, 0] / corner[0, 0]
    rapid = np.arctanh(np.linalg.norm(back))
    unit = back / np.linalg.norm(back)
    grow = np.arctanh(0.9)
    legs = [
        (np.eye(3), lambda s: B.boost(np.tanh(grow * s), 0), BLUE),
        (first, lambda s: B.boost(0, np.tanh(grow * s)), GREEN),
        (corner, lambda s: np.eye(3) if s == 0 else _own(unit, rapid * s, corner), RUST),
    ]
    ship = np.array([(0.15, 0), (-0.08, 0.075), (-0.04, 0), (-0.08, -0.075)])

    def spot(g):
        return g[1:, 0] / (1 + g[0, 0])

    for start, leg, tone in legs:
        frames = [start @ leg(s) for s in np.linspace(0, 1, 40)]
        ax.plot(*np.array([spot(g) for g in frames]).T, color=tone, lw=2.4, zorder=2)
        for g in (frames[13], frames[27]):
            _ship(ax, ship, g, spot, tone, 0.85)
    end = corner @ _own(unit, rapid, corner)
    _ship(ax, ship * 1.3, np.eye(3), spot, GREY, 0.9)
    _ship(ax, ship * 1.3, end, spot, RUST, 0.95)
    ax.set(aspect="equal", xlim=(-0.35, 1.03), ylim=(-0.35, 1.03))
    ax.set_axis_off()
    return fig


def _own(unit, amount, corner):
    """Розгін у системі спокою, переписаний у системі корабля: g⁻¹·b·g."""
    space = B.boost(*(np.tanh(amount) * unit))
    return np.linalg.inv(corner) @ space @ corner


def _ship(ax, shape, g, spot, tone, alpha):
    e = 1e-5
    p = spot(g)
    near = np.array([spot(g @ B.boost(e, 0)) - p, spot(g @ B.boost(0, e)) - p])
    near = near / np.linalg.norm(near, axis=1, keepdims=True)
    ax.fill(*(p + shape @ near).T, color=tone, alpha=alpha, lw=0.8, ec=INK, zorder=4)


@figure(
    f"{NODE}-foucault",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Доба маятника на широті Києва. Чорна стрілка — напрям на північ, іржава — площина хитання, яку просто переносять без закручування. Земля зробила оберт, а площина не повернулася до півночі: заважає площа, яку обмежує паралель.",
)
def foucault(rng):
    fig, ax = _stage((5.2, 4.6), 1.4)
    lat = np.radians(50.45)
    points, plane = B.pendulum(lat, 120)
    ax.plot_surface(
        *(0.985 * _ball(40, 22)),
        color="#b9cfe4",
        alpha=0.75,
        lw=0.25,
        edgecolor="#8fb3d6",
        shade=False,
        zorder=1,
    )
    ax.plot(*points.T, color=GOLD, lw=2.6, zorder=2)
    ax.plot([0, 0], [0, 0], [1, 1.25], color=INK, lw=1.6, zorder=2)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-0.7, 1.3))
    ax.view_init(62, -60)
    north = ax.plot([], [], [], color=INK, lw=2.4, zorder=4)[0]
    swing = ax.plot([], [], [], color=RUST, lw=4, zorder=5)[0]
    dot = ax.plot([], [], [], "o", color=RUST, ms=7, zorder=6)[0]

    def draw(k):
        k = min(k, 120)
        p = points[k]
        up = np.array([0, 0, 1]) - p[2] * p
        up /= np.linalg.norm(up)
        north.set_data_3d(*np.array([p, p + 0.42 * up]).T)
        swing.set_data_3d(*np.array([p - 0.3 * plane[k], p + 0.3 * plane[k]]).T)
        dot.set_data_3d(*p[:, None])
        return []

    return FuncAnimation(fig, draw, frames=140)
