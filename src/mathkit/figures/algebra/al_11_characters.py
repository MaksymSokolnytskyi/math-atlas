"""§11.4 Вінберга (с. 504–516) — таблиця характерів як ортогональна матриця, блоки групової алгебри,
функції на гранях куба, коливання метану, d-орбіталі в октаедрі, рідкий водень, тасування."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import LinearSegmentedColormap, to_rgb
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import characters as C
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.11.04"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"
TAU = 2 * np.pi
SIGNS = LinearSegmentedColormap.from_list("signs", [BLUE, PAPER, RUST])
AMOUNT = LinearSegmentedColormap.from_list("amount", [PAPER, BLUE])


def _grid(ax, n):
    ax.set_xticks(np.arange(-0.5, n), minor=True)
    ax.set_yticks(np.arange(-0.5, n), minor=True)
    ax.grid(which="minor", color=GREY, lw=0.5)
    ax.tick_params(which="both", length=0, labelbottom=False, labelleft=False)


@figure(
    f"{NODE}-table",
    node=NODE,
    caption="Таблиці характерів трьох груп: $S_4$, $A_5$ і циклічної порядку 12 (дійсна частина). Кожен стовпець помножено на корінь із частки його класу в групі. Після цього рядки й стовпці — ортонормовані базиси. Іржаве — плюс, синє — мінус.",
)
def table(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8, 2.8), layout="constrained")
    cyclic = [tuple((np.arange(12) + 1) % 12)]
    groups = ([(1, 0, 2, 3), (1, 2, 3, 0)], [(1, 2, 0, 3, 4), (1, 2, 3, 4, 0)], cyclic)
    for ax, generators in zip(axes, groups, strict=True):
        group = C.permutation_group(generators)
        t, sizes = C.character_table(group)
        t = (t * np.sqrt(sizes / len(group))).real
        ax.imshow(t, cmap=SIGNS, vmin=-abs(t).max(), vmax=abs(t).max())
        _grid(ax, len(t))
    return fig


@figure(
    f"{NODE}-blocks",
    node=NODE,
    caption="Множення на випадковий елемент групової алгебри $\\mathbb R S_4$, матриця 24×24. Ліворуч — у базисі з елементів групи. Праворуч — у базисі з матричних елементів незвідних представлень: два блоки 1×1, два однакові 2×2 і двічі по три однакові 3×3.",
)
def blocks(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.6), layout="constrained")
    group, _, _ = C.s4()
    place = {g: k for k, g in enumerate(group)}
    a = rng.normal(size=24)
    m = np.zeros((24, 24))
    for g, value in zip(group, a, strict=True):
        for k, h in enumerate(group):
            m[place[C.multiply(g, h)], k] += value
    basis = np.concatenate(
        [
            np.sqrt(r.shape[1] / 24) * r.transpose(2, 1, 0).reshape(-1, 24)
            for r in C.s4_irreducibles().values()
        ]
    )
    for ax, v in zip(axes, (m, basis @ m @ basis.T), strict=True):
        ax.imshow(np.sqrt(np.abs(np.round(v, 9))), cmap=AMOUNT, vmin=0)
        _grid(ax, 24)
    return fig


@figure(
    f"{NODE}-faces",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Функція на гранях куба — шість чисел. Під дією обертань куба вона розпадається на три незалежні частини: стала (1 число), однакова на протилежних гранях із нульовою сумою (2 числа), протилежна на протилежних гранях (3 числа). Колір — значення.",
)
def faces(rng):
    fig = plt.figure(figsize=(7.8, 2.9))
    samples = ([1] * 6, [1, -0.8, -0.2, 1, -0.8, -0.2], [0.9, -0.5, 0.35, -0.9, 0.5, -0.35])
    square = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]]) * 0.97
    views = []
    for i, values in enumerate(samples):
        ax = fig.add_axes((i / 3 - 0.01, -0.02, 0.35, 1.04), projection="3d")
        polygons = []
        for k in range(6):
            axis, side = k % 3, 1 if k < 3 else -1
            polygons.append(np.insert(square, axis, side, axis=1))
        ax.add_collection3d(
            Poly3DCollection(
                polygons,
                facecolors=SIGNS((np.array(values) + 1.15) / 2.3),
                edgecolors=INK,
                linewidths=1.2,
            )
        )
        ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
        ax.set_box_aspect((1, 1, 1), zoom=0.88)
        ax.set_axis_off()
        views.append(ax)

    def draw(k):
        for ax in views:
            ax.view_init(28 * np.sin(TAU * k / 120 + 0.6), 3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-methane",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Чотири типи коливань метану. Іржава стрілка — електричний дипольний момент, що виникає під час руху. У двох перших типах він тотожно нульовий, і світло такого коливання не помічає. Два останні поглинають інфрачервоне проміння: вони й роблять метан парниковим газом.",
)
def methane(rng):
    fig = plt.figure(figsize=(8.4, 2.9))
    _, modes = C.methane_modes(5.05, 0.466)
    rest = np.vstack([np.zeros(3), C.DIAGONALS / np.sqrt(3)])
    charge = np.kron([-4, 1, 1, 1, 1], np.eye(3))
    picks = []
    for block in (modes[:, 11:12], modes[:, 9:11], modes[:, 6:9], modes[:, 12:15]):
        v = block[:, 0]
        if block.shape[1] == 3:  # коливання вздовж вертикалі
            v = block @ np.linalg.solve(charge @ block, np.array([0, 0, 1.0]))
        picks.append(v / np.abs(v).max())
    names = ("дихання · 2917", "скручування · 1534", "згин · 1306", "розтяг · 3019")
    parts = []
    for i, name in enumerate(names):
        ax = fig.add_axes((i / 4 - 0.05, -0.22, 0.35, 1.3), projection="3d")
        bonds = [ax.plot([], [], [], color=GREY, lw=3)[0] for _ in range(4)]
        (hydrogen,) = ax.plot([], [], [], "o", color="white", mec=INK, ms=10)
        (carbon,) = ax.plot([], [], [], "o", color=INK, ms=15)
        (arrow,) = ax.plot([], [], [], color=RUST, lw=5, zorder=9)
        ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
        ax.set_box_aspect((1, 1, 1), zoom=1.02)
        ax.set_axis_off()
        fig.text(i / 4 + 0.125, 0.93, name, ha="center", fontsize=11)
        parts.append((ax, bonds, hydrogen, carbon, arrow))

    def draw(k):
        phase = np.sin(TAU * k / 20)
        for v, (ax, bonds, hydrogen, carbon, arrow) in zip(picks, parts, strict=True):
            q = rest + 0.2 * phase * v.reshape(5, 3)
            for bond, p in zip(bonds, q[1:], strict=True):
                bond.set_data_3d(*np.array([q[0], p]).T)
            hydrogen.set_data_3d(*q[1:].T)
            carbon.set_data_3d(*q[:1].T)
            dipole = 0.13 * phase * (charge @ v)
            arrow.set_data_3d(*np.array([q[0], q[0] + dipole]).T)
            ax.view_init(16, 25 + 3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-orbitals",
    node=NODE,
    kind="webp",
    fps=12,
    caption="П'ять d-орбіталей іона металу; чорні точки — шість молекул води довкола. Дві верхні орбіталі тягнуться просто до води, три нижні проходять поміж. Тому електрону зверху дорожче. У вільному іоні всі п'ять мали однакову енергію.",
)
def orbitals(rng):
    fig = plt.figure(figsize=(6.3, 4.4))
    t, f = np.meshgrid(np.linspace(0, np.pi, 41), np.linspace(0, TAU, 57), indexing="ij")
    p = np.stack([np.sin(t) * np.cos(f), np.sin(t) * np.sin(f), np.cos(t)], -1)
    shapes = C.d_orbitals(p)
    spots = [(0.12, 0.44), (0.5, 0.44), (-0.05, -0.06), (0.31, -0.06), (0.67, -0.06)]
    views = []
    for i, (where, values) in enumerate(zip(spots, shapes, strict=True)):
        ax = fig.add_axes((*where, 0.38, 0.62), projection="3d", computed_zorder=False)
        surface = np.abs(values)[..., None] / np.abs(shapes).max() * p * 1.15
        base = np.array(to_rgb(RUST if i < 2 else BLUE))
        shade = np.where(values[..., None] > 0, base, 0.55 * base + 0.45)
        ax.plot_surface(
            *np.moveaxis(surface, -1, 0),
            facecolors=shade[:-1, :-1],
            shade=False,
            linewidth=0.15,
            edgecolor="white",
            rasterized=True,
            rcount=41,
            ccount=57,
            antialiased=True,
        )
        for a in 1.35 * np.eye(3):
            ax.plot(*np.array([-a, a]).T, color=GREY, lw=0.7, zorder=0)
        ax.plot(*(1.35 * C.OCTAHEDRON).T, "o", color=INK, ms=5)
        ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), zlim=(-1.1, 1.1))
        ax.set_box_aspect((1, 1, 1), zoom=1.05)
        ax.set_axis_off()
        views.append(ax)

    def draw(k):
        for ax in views:
            ax.view_init(22, 4 * k + 10)
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-hydrogen",
    node=NODE,
    caption="Ліворуч: скільки ортоводню має бути в рівновазі за різних температур. За кімнатної — три чверті, за температури кипіння — майже нічого. Праворуч: рідкий водень у бездоганно ізольованому баку. Він повільно перетворюється й випаровує сам себе.",
)
def hydrogen(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.6, 3), layout="constrained")
    t = np.linspace(8, 300, 300)
    left.plot(t, C.ortho_fraction(t), color=BLUE, lw=2.6)
    left.axvline(20.3, color=RUST, lw=1.4)
    left.set(
        xlabel="температура, К",
        ylabel="частка ортоводню",
        ylim=(0, 0.8),
        xlim=(0, 300),
        yticks=[0, 0.25, 0.5, 0.75],
    )
    d = np.linspace(0, 30, 300)
    x, rest = C.boil_off(24 * d)
    right.fill_between(d, rest, color=BLUE, alpha=0.25, lw=0)
    right.plot(d, rest, color=BLUE, lw=2.6)
    right.plot(d, x, color=RUST, lw=2)
    right.set(xlabel="доба", xlim=(0, 30), ylim=(0, 1.02), yticks=[0, 0.5, 1])
    right.text(29, rest[-1] + 0.05, "рідина", color=BLUE, ha="right")
    right.text(29, x[-1] + 0.07, "частка орто", color=RUST, ha="right")
    return fig


@figure(
    f"{NODE}-shuffle",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Колода з 52 карт; щокроку міняємо місцями дві навмання взяті. Угорі — колір карти показує, де вона лежала спершу. Унизу — межа для відстані до ідеально перемішаної колоди (обрізана одиницею). Довго нічого не змінюється, а тоді за кілька десятків кроків відстань падає.",
)
def shuffle(rng):
    fig, (top, low) = plt.subplots(
        2, 1, figsize=(7.2, 3.9), layout="constrained", height_ratios=(1, 2.4)
    )
    spectrum = C.shuffle_spectrum(52)
    k = np.arange(1, 181)
    bound = np.minimum(C.shuffle_distance(spectrum, k) / 2, 1)
    deck, history = np.arange(52), [np.arange(52)]
    for _ in range(180):
        i, j = rng.integers(0, 52, 2)
        deck = deck.copy()
        deck[[i, j]] = deck[[j, i]]
        history.append(deck)
    image = top.imshow(history[0][None], aspect="auto", cmap="viridis", vmin=0, vmax=51)
    top.set_axis_off()
    low.plot(k, bound, color=GREY, lw=1.5)
    (curve,) = low.plot([], [], color=RUST, lw=3)
    low.axvline(26 * np.log(52), color=INK, lw=1, ls=":")
    low.set(xlim=(0, 180), ylim=(0, 1.05), xlabel="кроків", ylabel="межа відстані", yticks=[0, 1])

    def draw(n):
        m = min(int(1.4 * n), 180)
        image.set_data(history[m][None])
        curve.set_data(k[:m], bound[:m])
        return []

    return FuncAnimation(fig, draw, frames=140)
