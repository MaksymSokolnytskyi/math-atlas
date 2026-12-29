"""Шабат, ч. 2, §9 — оболонки голоморфності: труби, тринога, амеба ґратки, оптимальна зупинка, поза
камери, дві молекули."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import envelopes as E
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.08.09"
GREY = "#bbbbbb"
PALE = "#e3e8e6"
MARKS = np.array([[0, 0, 0], [1.2, 0, 0], [0.5, 1.0, 0]])
CAMERA = np.array([-0.4, -0.1, 2.2])


@figure(
    f"{NODE}-fan",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Теорема про трубу, дійсний переріз. Функцію задано лише над підковою (синє). Ламана всередині підкови з'єднує два її кінці; трикутник за трикутником лема про призму продовжує функцію (золоте), і врешті вона визначена на всьому відрізку між кінцями, через порожнечу.",
)
def fan(rng):
    angle = np.radians(np.linspace(-150, 150, 13)) + np.pi
    line = np.c_[np.cos(angle), np.sin(angle)]
    t = np.radians(np.linspace(-158, 158, 120)) + np.pi
    ring = np.r_[1.25 * np.c_[np.cos(t), np.sin(t)], 0.78 * np.c_[np.cos(t), np.sin(t)][::-1]]
    fig, ax = plt.subplots(figsize=(4.4, 4))
    fig.subplots_adjust(0, 0, 1, 1)

    def draw(n):
        ax.clear()
        ax.set(aspect="equal", xlim=(-1.4, 1.4), ylim=(-1.35, 1.35))
        ax.set_axis_off()
        ax.fill(*ring.T, color=BLUE, alpha=0.3, lw=0)
        k = min(n // 4, 11)
        part = min((n % 4 + 1) / 4, 1) if n // 4 < 11 else 1
        for j in range(1, k + 1):
            if j < 12:
                tip = line[j] + (line[j + 1] - line[j]) * (part if j == k else 1)
                ax.fill(*np.array([line[0], line[j], tip]).T, color=GOLD, alpha=0.4, lw=0)
        end = line[k] + (line[k + 1] - line[k]) * part if k else line[1]
        ax.plot(*line.T, "-", color=BLUE, lw=2)
        ax.plot(*np.array([line[0], end]).T, color=RUST, lw=2.6)
        ax.plot(*line[[0, -1]].T, "o", color=INK, ms=8)
        return []

    return FuncAnimation(fig, draw, frames=66)


@figure(
    f"{NODE}-tripod",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чому двох точок замало. Тіло $B$ — околи трьох відрізків зі спільним кінцем (синє). Відрізки між його точками заповнюють лише три бічні грані (золоте); точка всередині тетраедра (іржава) не лежить на жодному, хоча належить опуклій оболонці.",
)
def tripod(rng):
    fig = plt.figure(figsize=(4.4, 4.2))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    e = np.eye(3)
    faces = [[np.zeros(3), e[i], e[j]] for i, j in ((0, 1), (1, 2), (0, 2))]
    ax.scatter(*[[0.27]] * 3, color=RUST, s=110, edgecolor=INK, depthshade=False, zorder=2)
    ax.add_collection3d(
        Poly3DCollection(faces, facecolor=GOLD, alpha=0.42, edgecolor="none", zorder=1)
    )
    ax.add_collection3d(
        Poly3DCollection([list(e)], facecolor=GREY, alpha=0.12, edgecolor=GREY, zorder=3)
    )
    for v in e:
        ax.plot(
            *zip(np.zeros(3), v, strict=True), color=BLUE, lw=9, solid_capstyle="round", zorder=4
        )
    ax.set(xlim=(-0.3, 0.8), ylim=(-0.3, 0.8), zlim=(-0.1, 1))
    ax.set_box_aspect((1, 1, 1), zoom=1.15)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=22, azim=3.6 * n)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-lattice",
    node=NODE,
    caption="Ліворуч *амеба* рівняння $z+\\frac1z+w+\\frac1w=5$ у координатах $\\ln|z|$, $\\ln|w|$ (синє). Усі п'ять ділянок поза нею опуклі. Середня (золота) вирішує, як швидко гасне сигнал: у напрямі $n$ — зі швидкістю $\\max x\\cdot n$. Праворуч середня кількість копій у вузлах, лінії — через сотню разів.",
)
def lattice(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.9), layout="constrained")
    x = np.linspace(-3, 3, 601)
    low, high = E.amoeba(0.2, x)
    for s in (1, -1):
        axes[0].fill_between(x, s * low, s * high, color="#9fb2c4", lw=0.8)
    u = np.linspace(-np.arccosh(1.5), np.arccosh(1.5), 200)
    v = np.arccosh(np.maximum(2.5 - np.cosh(u), 1))
    axes[0].fill_between(u, -v, v, color="#dbc79a", lw=0)
    axes[0].set(aspect="equal", xlim=(-3, 3), ylim=(-3, 3), xlabel="$\\ln|z|$", ylabel="$\\ln|w|$")
    g = np.log10(np.roll(E.visits(0.2), (15, 15), axis=(0, 1))[:31, :31])
    t = np.arange(-15, 16)
    axes[1].imshow(g.T, origin="lower", extent=(-15.5, 15.5, -15.5, 15.5), cmap="YlGnBu")
    axes[1].contour(
        t, t, g.T, levels=[-10, -8, -6, -4, -2], colors=INK, linewidths=1, linestyles="-"
    )
    axes[1].set(xlabel="вулиць на схід", ylabel="вулиць на північ")
    return fig


@figure(
    f"{NODE}-stopping",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Виграш у кожній клітинці (сині гори) і ціна гри (золота плівка) — найменша функція, що не нижча за виграш і ніде не менша за середнє сусідів. Де плівка торкається гір — зупиняйтесь, де висить над ними — грайте далі.",
)
def stopping(rng):
    g = E.two_hills()
    v = E.majorant(g)
    t = np.linspace(-1, 1, len(g))
    x, y = np.meshgrid(t, t, indexing="ij")
    fig = plt.figure(figsize=(5, 4))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    ax.plot_surface(x, y, g, cmap="Blues", vmin=-0.25, vmax=1, linewidth=0, rstride=1, cstride=1)
    film = np.where(v - g > 0.01, v, np.nan)
    ax.plot_surface(
        x,
        y,
        film,
        color=GOLD,
        alpha=0.3,
        linewidth=0.3,
        edgecolor="#8a6d1faa",
        rstride=1,
        cstride=1,
        shade=False,
    )
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(0, 1))
    ax.set_box_aspect((2, 2, 1.25), zoom=1.3)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=24, azim=3.6 * n)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-camera",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Камера бачить три мітки (темні) під відомими кутами. Рівняння мають вісім розв'язків, чотири з них додатні, і всі чотири пози дають *однаковий* знімок трьох міток. Справжня — синя.",
)
def camera(rng):
    sides = [np.linalg.norm(MARKS[i] - MARKS[j]) for i, j in ((0, 1), (0, 2), (1, 2))]
    roots = E.common_zeros(
        E.camera_system(sides, E.view(CAMERA, MARKS)[1]), 4, np.random.default_rng(0)
    )
    poses = [
        E.locate(q.real, MARKS) for q in roots if np.abs(q.imag).max() < 1e-6 and q.real.min() > 0
    ]
    fig = plt.figure(figsize=(4.4, 4.6))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d")
    ax.add_collection3d(Poly3DCollection([MARKS], facecolor=GREY, alpha=0.5, edgecolor=INK))
    ax.scatter(*MARKS.T, color=INK, s=60, depthshade=False)
    others = iter((RUST, GREEN, PURPLE))
    for p in poses:
        true = np.linalg.norm(p - CAMERA) < 1e-6
        color = BLUE if true else next(others)
        for m in MARKS:
            ax.plot(*zip(p, m, strict=True), color=color, lw=1.8 if true else 1.1, alpha=0.9)
        ax.scatter(*p, color=color, s=130 if true else 80, edgecolor=INK, depthshade=False)
    ax.set(xlim=(-0.6, 2), ylim=(-0.7, 1.3), zlim=(0, 2.6))
    ax.set_box_aspect((2.6, 2, 2.6), zoom=1.35)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=12, azim=3.6 * n)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-molecules",
    node=NODE,
    caption="Декалін і біциклопентил, обидва $\\mathrm C_{10}\\mathrm H_{18}$ (показано вуглець). Колір — усе, що вершина може дізнатися, розпитуючи сусідів скільки завгодно разів. Кольорів по три, і їх порівну: для мережі з передаванням повідомлень це одна молекула.",
)
def molecules(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.2), layout="constrained")
    hexagon = np.exp(1j * np.pi * (np.arange(6) / 3 + 1 / 6))  # вершини від 30°
    left, right = hexagon - np.sqrt(3) / 2, hexagon + np.sqrt(3) / 2
    first = [
        left[0],
        left[1],
        left[2],
        left[3],
        left[4],
        left[5],
        right[4],
        right[5],
        right[0],
        right[1],
    ]
    ring = 0.9 * np.exp(2j * np.pi * np.arange(5) / 5)
    second = [*(ring - 1.45), *(-ring + 1.45)]
    colors = np.array([BLUE, GOLD, RUST])
    for ax, edges, place in zip(axes, (E.DECALIN, E.BICYCLOPENTYL), (first, second), strict=True):
        p = np.array(place)
        for i, j in edges:
            ax.plot(p[[i, j]].real, p[[i, j]].imag, color=INK, lw=2, zorder=1)
        ax.scatter(
            p.real, p.imag, s=190, c=colors[E.refine(E.adjacency(edges))], edgecolor=INK, zorder=2
        )
        ax.set(aspect="equal", xlim=(-2.6, 2.6), ylim=(-1.2, 1.2))
        ax.set_axis_off()
    return fig
