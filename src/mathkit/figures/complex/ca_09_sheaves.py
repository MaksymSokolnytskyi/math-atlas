"""Шабат, ч. 2, §11 — методи теорії пучків: ростки, послідовність із колом, неможливий трикутник, розгортка фази,
дірка в мережі, підрахунок без повторів."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.collections import PolyCollection

from mathkit.core import sheaves as S
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.09.11"
GREY = "#bbbbbb"
FACES = ("#8fb0c9", "#2f5d8a", "#dbe6ec")


@figure(
    f"{NODE}-germs",
    node=NODE,
    caption="Ліворуч: дві гладкі функції збігаються при $x\\le0$ і розходяться при $x>0$. Праворуч — їхній слід у пучку ростків: до нуля один шлях, після нуля два, а над самим нулем *дві* точки, які не розділити околами. У пучку голоморфних ростків такого не буває: теорема єдиності.",
)
def germs(rng):
    x = np.linspace(-1.5, 1.5, 400)
    with np.errstate(divide="ignore", over="ignore"):
        bump = np.where(x > 0, np.exp(-0.5 / np.where(x > 0, x, 1)), 0)
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3), layout="constrained")
    left, right = axes
    left.plot(x, 0.4 * x, color=BLUE, lw=5, alpha=0.45)
    left.plot(x, 0.4 * x + bump, color=RUST, lw=2)
    left.set(xlabel="$x$", xticks=[0], yticks=[])
    for sign, color in ((1, RUST), (-1, BLUE)):
        right.plot([0.06, 1.5], [0.16 * sign] * 2, color=color, lw=3)
        right.plot([0], [0.16 * sign], "o", color=color, ms=8)
    right.plot([-1.5, -0.05], [0, 0], color=INK, lw=3)
    right.plot([0], [0], "o", ms=8, mfc="white", mec=INK, mew=1.4)
    right.plot([-1.5, 1.5], [-0.75, -0.75], color=INK, lw=1.2)
    right.plot([0], [-0.75], "o", color=INK, ms=5)
    right.annotate("", (0, -0.65), (0, -0.3), arrowprops={"arrowstyle": "->", "color": INK})
    right.text(0.08, -0.52, "$\\sigma$")
    right.set(ylim=(-0.95, 0.5))
    right.set_axis_off()
    return fig


@figure(
    f"{NODE}-spiral",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Дві функції на колі (внизу) зі значеннями на колі; висота — їхній кут. Синю можна підняти до звичайної дійсної функції: крива замикається. Іржава за обхід набирає $2\\pi$, і крива не замикається: ціле число кроків угору — це її образ у $H^1$ кола з цілими коефіцієнтами.",
)
def spiral(rng):
    t = np.linspace(0, 2 * np.pi, 241)
    turns = np.linspace(-2 * np.pi, 4 * np.pi, 721)
    fig = plt.figure(figsize=(4.4, 4.8))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d")
    ax.plot(np.cos(t), np.sin(t), -9 + 0 * t, color=INK, lw=2)
    ax.plot(np.cos(turns), np.sin(turns), turns, color=RUST, lw=1.2, alpha=0.35)
    ax.plot(np.cos(t), np.sin(t), t, color=RUST, lw=3.4)
    ax.plot(np.cos(t), np.sin(t), -4.2 + np.sin(2 * t), color=BLUE, lw=3.4)
    ax.plot([1, 1], [0, 0], [0, 2 * np.pi], color=INK, lw=1.4, ls="--")
    ax.plot([1, 1], [0, 0], [0, 2 * np.pi], "o", color=RUST, ms=6)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-9, 4 * np.pi))
    ax.set_box_aspect((1, 1, 1.9), zoom=1.02)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=16, azim=3.6 * n)
        return []

    return FuncAnimation(fig, draw, frames=100)


def visible_faces(cubes, view):
    """Грані кубиків, повернені до глядача, від далеких до близьких; останній кубик — лише дві стінки."""
    side = np.cross([0, 0, 1], view)
    side /= np.linalg.norm(side)
    up = np.cross(view, side)
    polygons, colors = [], []
    square = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], float)
    for k in np.argsort(cubes @ view, kind="stable"):
        last = k == len(cubes) - 1
        plates = []
        for axis in range(3):
            for end in (0, 1):
                if (last and (axis == 2 or end == 0)) or (
                    not last and (2 * end - 1) * view[axis] <= 1e-9
                ):
                    continue
                face = np.insert(square, axis, end, axis=1)
                plates.append((face.mean(axis=0) @ view, axis, face + cubes[k]))
        for _, axis, face in sorted(plates, key=lambda p: p[0]):
            polygons.append(np.column_stack([face @ side, face @ up]))
            colors.append(FACES[axis])
    return polygons, colors


def azimuth(n):
    """Повний оберт із паузою там, де фігура «замикається»."""
    return 45 + 360 * max(n - 24, 0) / 96


@figure(
    f"{NODE}-impossible",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Три взаємно перпендикулярні бруси. З одного-єдиного боку здається, що вони замкнені в трикутник. Обертання показує, що кінці далеко один від одного: кожен брус веде ближче до глядача, а нічого не повертає назад.",
)
def impossible(rng):
    cubes = S.bars(5)
    fig, ax = plt.subplots(figsize=(4.4, 4.4))
    fig.subplots_adjust(0, 0, 1, 1)
    faces = PolyCollection([], edgecolors="#ffffff66", linewidths=0.6)
    ax.add_collection(faces)
    middle = np.array([3.2, 2.6, 2.0])
    ax.set(xlim=(-5, 5), ylim=(-5, 5), aspect="equal")
    ax.set_axis_off()

    def draw(n):
        a, b = np.radians(azimuth(n)), np.arctan(1 / np.sqrt(2))
        view = np.array([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)])
        polygons, colors = visible_faces(cubes - middle, view)
        faces.set_verts(polygons)
        faces.set_facecolors(colors)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-phase",
    node=NODE,
    caption="Радарна карта зсуву після землетрусу. Ліворуч виміряно: фаза, тобто зсув за модулем довжини хвилі; кружечки — клітинки, де сума кроків дорівнює $\\pm2\\pi$. Посередині підсумовано вздовж стовпців: помилка тягнеться смугами. Праворуч спершу додано найменшу кількість цілих поправок.",
)
def phase(rng):
    height, lake, measured = S.quake()
    a, b = S.steps(measured)
    naive = S.integrate(b.T, a.T, measured[0, 0]).T
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.3), layout="constrained")
    axes[0].imshow(measured, cmap="twilight", origin="lower", interpolation="nearest")
    residue = S.residues(measured)
    for sign, color in ((1, RUST), (-1, BLUE)):
        i, j = np.nonzero(residue == sign)
        axes[0].plot(j + 0.5, i + 0.5, "o", mfc=color, mec="white", ms=5, mew=0.8)
    for ax, field in ((axes[1], naive), (axes[2], S.unwrap(measured))):
        shift = S.TURN * np.rint(np.median((field - height)[~lake]) / S.TURN)
        ax.imshow(
            np.ma.masked_where(lake, field - shift),
            cmap="RdBu",
            origin="lower",
            vmin=-9,
            vmax=9,
            interpolation="nearest",
        )
    for ax in axes:
        ax.set(xticks=[], yticks=[])
    return fig


@figure(
    f"{NODE}-hole",
    node=NODE,
    caption="Датчики знають лише своїх сусідів, без координат. Зафарбовано трійки, де всі чують одне одного. Ліворуч $\\dim H^1=0$. Праворуч сім датчиків замовкли: $\\dim H^1=1$. Товщина ребра — величина гармонічного коциклу; він найбільший навколо дірки, і так її знаходять.",
)
def hole(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.4), layout="constrained")
    for ax, broken in zip(axes, (False, True), strict=True):
        p, (vertices, edges, triangles) = S.network(broken)
        ax.add_collection(
            PolyCollection([p[list(t)] for t in triangles], facecolors=BLUE, alpha=0.1, lw=0)
        )
        cocycles = np.abs(S.harmonic(vertices, edges, triangles))
        size = cocycles[0] / cocycles[0].max() if len(cocycles) else np.zeros(len(edges))
        for (a, b), w in zip(edges, size, strict=True):
            ax.plot(
                *p[[a, b]].T,
                color=RUST if w > 0.12 else GREY,
                lw=0.8 + 5 * w,
                zorder=2 + w,
                solid_capstyle="round",
            )
        ax.plot(*p.T, "o", color=INK, ms=5, zorder=4)
        ax.set(aspect="equal", xlim=(-0.6, 8.6), ylim=(-0.6, 5.6))
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-count",
    node=NODE,
    caption="Приймачі в парку; число — скільки телефонів чує кожен. Кола на рисунку приймачам невідомі. Сума по вузлах рахує кожен телефон багато разів. Якщо відняти спільні для сусідніх пар і додати спільні для квадратів, вийде рівно кількість телефонів.",
)
def count(rng):
    centre, radius, members = S.crowd(np.random.default_rng(3))
    nodes = S.cell_counts(members)[0]
    fig, ax = plt.subplots(figsize=(7.4, 4.6), layout="constrained")
    for (p, q), r in zip(centre, radius, strict=True):
        ax.add_patch(plt.Circle((p, q), r, facecolor=BLUE, alpha=0.13, lw=0))
        ax.add_patch(plt.Circle((p, q), r, facecolor="none", edgecolor=BLUE, lw=0.9))
    for (i, j), h in np.ndenumerate(nodes):
        ax.text(j, i, str(h), ha="center", va="center", fontsize=11, color=INK if h else GREY)
    ax.set(aspect="equal", xlim=(-0.6, 13.6), ylim=(-0.6, 8.6))
    ax.set_axis_off()
    return fig
