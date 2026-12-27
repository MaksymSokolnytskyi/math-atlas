"""Т. 2, гл. VI §3 Шварца (с. 110–128) — диференціальні форми: стоси ліній, прообраз у полярних і сферичних
координатах, форма кута, поле рухомого заряду, перетворення Бокса — Мюллера, теплота й ентропія."""

from __future__ import annotations

import math
from itertools import pairwise

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import differential_forms as W
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.06.03"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["left", "bottom"]].set_color(GREY)
    ax.tick_params(colors=INK, length=3)


def _patches(ax, form, step, half):
    """У вузлах сітки — кілька паралельних рисок ker ω; що більша |ω|, то щільніше."""
    for x in step * np.arange(-3, 4):
        for y in step * np.arange(-3, 4):
            w = form(np.array([x, y]))
            m = np.hypot(*w)
            if m < 1e-6:
                continue
            nrm, tan = w / m, np.array([-w[1], w[0]]) / m
            gap = 0.2 / m
            for k in range(-9, 10):
                s = k * gap
                if abs(s) > half:
                    continue
                c = np.array([x, y]) + s * nrm
                q = math.sqrt(half**2 - s * s)
                ax.plot(*np.array([c - q * tan, c + q * tan]).T, color=BLUE, lw=1.1)


@figure(
    f"{NODE}-one-forms",
    node=NODE,
    caption="1-форма як поле дрібних стосів: у кожній точці — риски, які вектор «перетинає», і що густіші вони, то більше значення форми. Ліворуч df для f = x²/2 + y²: клаптики складаються в суцільні лінії рівня (сірі). Праворуч x dy − y dx: риски радіальні, але густота росте з відстанню, і в жодні лінії рівня з рівним кроком вони не складаються. Такої функції немає.",
)
def one_forms(rng):
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.8), layout="constrained")
    x, y = np.meshgrid(np.linspace(-2.4, 2.4, 200), np.linspace(-2.4, 2.4, 200))
    axs[0].contour(
        x, y, x**2 / 2 + y**2, levels=np.arange(0.2, 9, 0.4), colors=GREY, linewidths=0.7
    )
    _patches(axs[0], lambda p: np.array([p[0], 2 * p[1]]), 0.66, 0.26)
    _patches(axs[1], lambda p: np.array([-p[1], p[0]]), 0.66, 0.26)
    axs[0].set_title(r"$d\left(\frac{1}{2}x^2+y^2\right)$")
    axs[1].set_title(r"$x\,dy-y\,dx$")
    for ax in axs:
        ax.plot([0], [0], "o", color=INK, ms=4)
        ax.set(xlim=(-2.35, 2.35), ylim=(-2.35, 2.35), aspect="equal")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-polar-pullback",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Прообраз 2-форми dx ∧ dy при переході до полярних координат. Ліворуч у площині (r, φ) їде квадратик сталого розміру. Праворуч — його образ: що далі від центра, то більша площа. Форма H*(dx ∧ dy) = r dr ∧ dφ міряє квадратик ліворуч числом, яке дорівнює площі праворуч.",
)
def polar_pullback(rng):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.2, 4.6), layout="constrained")
    for r in np.arange(0, 2.01, 0.25):
        ax.plot([r, r], [0, 2 * np.pi], color=GREY, lw=0.6)
        c = np.linspace(0, 2 * np.pi, 121)
        bx.plot(r * np.cos(c), r * np.sin(c), color=GREY, lw=0.6)
    for p in np.arange(0, 2 * np.pi + 0.01, np.pi / 8):
        ax.plot([0, 2], [p, p], color=GREY, lw=0.6)
        bx.plot([0, 2 * np.cos(p)], [0, 2 * np.sin(p)], color=GREY, lw=0.6)
    (cell,) = ax.fill([0, 0, 0, 0], [0, 0, 0, 0], color=BLUE, alpha=0.75, lw=0)
    (img,) = bx.fill([0, 0, 0, 0], [0, 0, 0, 0], color=RUST, alpha=0.75, lw=0)
    ax.set(
        xlim=(0, 2),
        ylim=(0, 2 * np.pi),
        xticks=[0, 1, 2],
        yticks=[0, np.pi, 2 * np.pi],
        yticklabels=["0", r"$\pi$", r"$2\pi$"],
        xlabel="$r$",
        ylabel=r"$\varphi$",
    )
    _spines(ax)
    bx.set(xlim=(-2.05, 2.05), ylim=(-2.05, 2.05), aspect="equal")
    bx.set_axis_off()
    n = 100
    dr, dp = 0.25, np.pi / 8
    s = np.linspace(0, 1, 12)

    def update(k):
        a = 2 * np.pi * k / n
        r = 0.875 - 0.86 * math.cos(a)
        p = (2 * np.pi - dp) * k / n
        edge = np.array(
            [
                *[(r + dr * t, p) for t in s],
                *[(r + dr, p + dp * t) for t in s],
                *[(r + dr * (1 - t), p + dp) for t in s],
                *[(r, p + dp * (1 - t)) for t in s],
            ]
        )
        cell.set_xy(edge)
        img.set_xy(np.array([W.polar(e) for e in edge]))
        return cell, img

    return FuncAnimation(fig, update, frames=n, interval=66)


@figure(
    f"{NODE}-spherical-cell",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Комірка dr × dθ × dφ у сферичних координатах. Її об'єм — r² sin θ dr dθ dφ: росте з віддаленням і зникає біля полюса, де меридіани сходяться. Ця формула — прообраз форми dx ∧ dy ∧ dz.",
)
def spherical_cell(rng):
    fig = plt.figure(figsize=(6.0, 5.4))
    ax = fig.add_axes((-0.25, -0.27, 1.5, 1.5), projection="3d", computed_zorder=False)
    u = np.linspace(0, 2 * np.pi, 73)
    for t in np.linspace(0, np.pi, 9)[1:-1]:
        ax.plot(
            *np.array([W.spherical((2, t, p)) for p in u]).T,
            color=GREY,
            lw=0.6,
            alpha=0.7,
            zorder=0,
        )
    for p in np.linspace(0, np.pi, 9)[:-1]:
        ax.plot(
            *np.array([W.spherical((2, t, p)) for t in u]).T,
            color=GREY,
            lw=0.6,
            alpha=0.7,
            zorder=0,
        )
    ax.set(xlim=(-2, 2), ylim=(-2, 2), zlim=(-2, 2))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=0.85)
    ax.view_init(elev=22, azim=20)
    txt = fig.text(0.5, 0.94, "", ha="center", fontsize=14, color=INK)
    keep = []
    d = np.array([0.45, np.pi / 7, np.pi / 6])
    s = np.linspace(0, 1, 7)
    n = 100

    def update(k, _t):
        while keep:
            keep.pop().remove()
        a = 2 * math.pi * k / n
        o = np.array([1.05 + 0.5 * math.sin(2 * a), 1.27 - 1.2 * math.cos(a) - 0.05, 0.15])
        faces = []
        for i in range(3):
            j, m = [q for q in range(3) if q != i]
            for side in (0, 1):
                for p0, p1 in pairwise(s):
                    for q0, q1 in pairwise(s):
                        quad = []
                        for p, q in ((p0, q0), (p1, q0), (p1, q1), (p0, q1)):
                            w = np.zeros(3)
                            w[i], w[j], w[m] = side, p, q
                            quad.append(W.spherical(o + w * d))
                        faces.append(quad)
        pc = Poly3DCollection(faces, facecolor=BLUE, alpha=0.28, edgecolor="none", zorder=3)
        ax.add_collection3d(pc)
        keep.append(pc)
        for i in range(3):
            j, m = [q for q in range(3) if q != i]
            for p in (0, 1):
                for q in (0, 1):
                    w = np.zeros((7, 3))
                    w[:, i], w[:, j], w[:, m] = s, p, q
                    keep.extend(
                        ax.plot(
                            *np.array([W.spherical(o + e * d) for e in w]).T,
                            color=BLUE,
                            lw=1.6,
                            zorder=4,
                        )
                    )
        far = o + d
        keep.extend(
            ax.plot(
                *np.array([(0, 0, 0), W.spherical(o + d * (0, 0.5, 0.5))]).T,
                color=INK,
                lw=0.9,
                ls=(0, (4, 3)),
                zorder=2,
            )
        )
        vol = (far[0] ** 3 - o[0] ** 3) / 3 * (math.cos(o[1]) - math.cos(far[1])) * d[2]
        txt.set_text(f"об'єм {vol:.2f}".replace(".", ","))

    return spin(fig, frames=n, sweep=36, rock=True, update=update)


@figure(
    f"{NODE}-angle-form",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Форма кута ω = (x dy − y dx)/(x² + y²). Точка обходить петлю, а ми накопичуємо значення форми на її швидкості. Синя петля охоплює початок координат: після обходу набігає 2π. Руда не охоплює: набігає нуль. Форма локально є диференціалом кута, але функції «кут» на всій площині без точки немає.",
)
def angle_form(rng):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.4, 4.4), layout="constrained")
    n = 110
    t = 2 * np.pi * np.arange(n + 1) / n
    loops = [
        (np.array([1.5 * np.cos(t) + 0.25 * np.cos(3 * t), 1.15 * np.sin(t)]), BLUE),
        (np.array([1.75 + 0.62 * np.cos(t), 1.25 + 0.55 * np.sin(t)]), RUST),
    ]
    ax.plot([0], [0], "o", color=INK, ms=8)
    arts, sums = [], []
    for c, col in loops:
        ax.plot(*c, color=col, lw=1.6, alpha=0.5)
        th = np.unwrap(np.arctan2(c[1], c[0]))
        sums.append(th - th[0])
        arts.append(
            (
                ax.plot([], [], color=col, lw=1.4)[0],
                ax.plot([], [], "o", color=col, ms=10)[0],
                bx.plot([], [], color=col, lw=2.6)[0],
            )
        )
    ax.set(xlim=(-2, 2.6), ylim=(-1.5, 2.1), aspect="equal")
    ax.set_axis_off()
    bx.axhline(0, color=GREY, lw=0.8)
    bx.axhline(2 * np.pi, color=GREY, lw=0.8, ls=(0, (4, 3)))
    bx.set(
        xlim=(0, 2 * np.pi),
        ylim=(-0.9, 7),
        xticks=[],
        yticks=[0, np.pi, 2 * np.pi],
        yticklabels=["0", r"$\pi$", r"$2\pi$"],
        xlabel="час",
        title="накопичене значення",
    )
    _spines(bx)

    def update(k):
        k = min(n, int(k * 1.12))
        for (c, _), (ray, dot, ln), s in zip(loops, arts, sums, strict=True):
            ray.set_data([0, c[0, k]], [0, c[1, k]])
            dot.set_data([c[0, k]], [c[1, k]])
            ln.set_data(t[: k + 1], s[: k + 1])
        return [a for trio in arts for a in trio]

    return FuncAnimation(fig, update, frames=n, interval=66)


@figure(
    f"{NODE}-moving-charge",
    node=NODE,
    kind="webp",
    fps=15,
    caption="До задачі 3: електричне поле заряду, що рухається вправо зі швидкістю v. Його не треба шукати з рівнянь Максвелла: це прообраз кулонівського поля при перетворенні Лоренца. Силові лінії лишаються прямими, але збираються до площини, перпендикулярної до руху: збоку поле в γ разів сильніше, спереду — в γ² слабше за спокійне.",
)
def moving_charge(rng):
    fig, ax = plt.subplots(figsize=(5.6, 5.4), layout="constrained")
    ang = 2 * np.pi * (np.arange(24) + 0.5) / 24
    lines = [ax.plot([], [], color=BLUE, lw=1.7)[0] for _ in ang]
    c = np.linspace(0, 2 * np.pi, 181)
    (iso,) = ax.plot([], [], color=RUST, lw=2)
    ax.plot([0], [0], "o", color=INK, ms=11, zorder=5)
    arr = ax.quiver(
        0, 0, 0, 0, color=GREEN, angles="xy", scale_units="xy", scale=1, width=0.014, zorder=6
    )
    txt = ax.text(-1.9, 1.98, "", fontsize=15, color=INK)
    ax.set(xlim=(-2, 2), ylim=(-2, 2.2), aspect="equal")
    ax.set_axis_off()
    n = 90

    def update(k):
        v = 0.95 * math.sin(math.pi * k / n) ** 2
        g = 1 / math.sqrt(1 - v * v)
        for ln, a in zip(lines, ang, strict=True):
            d = np.array([math.cos(a) / g, math.sin(a)])
            d = 1.85 * d / np.hypot(*d)
            ln.set_data([0, d[0]], [0, d[1]])
        r = np.sqrt(g / (g * g * np.cos(c) ** 2 + np.sin(c) ** 2) ** 1.5)
        iso.set_data(r * np.cos(c), r * np.sin(c))
        arr.set_UVC(1.3 * v, 0)
        txt.set_text(f"$v={v:.2f}$".replace(".", "{,}"))
        return (*lines, iso, arr, txt)

    return FuncAnimation(fig, update, frames=n, interval=66)


@figure(
    f"{NODE}-task-box-muller",
    node=NODE,
    caption="До задачі 4. Перетворення Бокса — Мюллера: рівні клітинки квадрата переходять у клітинки площини з однаковою гауссовою масою. Біля центра клітинки малі, на краях великі. Прообраз гауссової форми — просто du₁ ∧ du₂ (зі знаком мінус: орієнтація перевернулась).",
)
def task_box_muller(rng):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.2, 4.6), layout="constrained")
    m = 8
    s = np.linspace(0, 1, 14)
    for i in range(m):
        for j in range(m):
            a, b = np.array([i, i + 1]) / m, np.array([j, j + 1]) / m
            edge = np.array(
                [
                    *[(a[0] + (a[1] - a[0]) * t, b[0]) for t in s],
                    *[(a[1], b[0] + (b[1] - b[0]) * t) for t in s],
                    *[(a[1] - (a[1] - a[0]) * t, b[1]) for t in s],
                    *[(a[0], b[1] - (b[1] - b[0]) * t) for t in s],
                ]
            )
            col = (BLUE, RUST, GREEN, GOLD)[(i + 2 * (j % 2)) % 4]
            ax.fill(*edge.T, color=col, alpha=0.25 + 0.5 * i / m, lw=0)
            q = np.clip(edge, [2e-4, 0], [1 - 1e-12, 1])
            bx.fill(
                *np.array([W.box_muller(e) for e in q]).T, color=col, alpha=0.25 + 0.5 * i / m, lw=0
            )
    ax.set(
        xlim=(0, 1),
        ylim=(0, 1),
        aspect="equal",
        xticks=[0, 1],
        yticks=[0, 1],
        xlabel="$u_1$",
        ylabel="$u_2$",
    )
    bx.set(xlim=(-3.1, 3.1), ylim=(-3.1, 3.1), aspect="equal")
    bx.set_axis_off()
    return fig


@figure(
    f"{NODE}-task-heat",
    node=NODE,
    caption="До задачі 5. Ідеальний газ переходить із (T, V) = (1, 1) у (2, 3) двома шляхами. Одержана теплота (посередині) в кінці різна: форма δQ — не диференціал. Ділення на T виправляє це: накопичене δQ/T (праворуч) в кінці однакове. Функція, що стоїть за цією формою, — ентропія.",
)
def task_heat(rng):
    fig, axs = plt.subplots(1, 3, figsize=(10.8, 3.7), layout="constrained")

    def heat(x):
        return np.array([1.5, x[0] / x[1]])

    legs = {
        BLUE: (lambda s: (1 + min(1, 2 * s), 1 + 2 * max(0.0, 2 * s - 1))),
        RUST: (lambda s: (1 + max(0.0, 2 * s - 1), 1 + 2 * min(1, 2 * s))),
    }
    t = np.linspace(0, 1, 401)
    for col, g in legs.items():
        p = np.array([g(s) for s in t])
        mid, dp = (p[1:] + p[:-1]) / 2, np.diff(p, axis=0)
        q = np.array([heat(x) @ d for x, d in zip(mid, dp, strict=True)])
        axs[0].plot(p[:, 1], p[:, 0], color=col, lw=2.8)
        axs[1].plot(t[1:], np.cumsum(q), color=col, lw=2.6)
        axs[2].plot(t[1:], np.cumsum(q / mid[:, 0]), color=col, lw=2.6)
    axs[0].plot([1, 3], [1, 2], "o", color=INK, ms=8)
    axs[0].set(
        xlabel="$V$",
        ylabel="$T$",
        xlim=(0.8, 3.2),
        ylim=(0.85, 2.15),
        xticks=[1, 2, 3],
        yticks=[1, 2],
        title="два шляхи",
    )
    axs[1].set(xticks=[], xlabel="уздовж шляху", title=r"$\int\delta Q$", ylim=(0, 4))
    axs[2].set(xticks=[], xlabel="уздовж шляху", title=r"$\int\delta Q/T$", ylim=(0, 2.4))
    for ax in axs:
        _spines(ax)
    return fig
