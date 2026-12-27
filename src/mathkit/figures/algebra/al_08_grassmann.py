"""Гл. 8 §4 Вінберга (с. 360–371) — алгебра Грассмана: бівектор як орієнтована площадка, мінори як
площі тіней, базис Λ(ℝ⁴) і знаки, пряма та її плюккерові координати, пфаффіан як сума за паросполученнями;
застосування — ферміони, детермінантний відбір; задача — покриття доміно."""

from __future__ import annotations

import math
from itertools import combinations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Polygon
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import grassmann as G
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.08.04"
GREY = "#bbbbbb"


def _quad(ax, corners, color, alpha, lw=1.2):
    poly = Poly3DCollection([corners], facecolor=color, edgecolor=color, alpha=alpha, lw=lw)
    ax.add_collection3d(poly)
    return poly


@figure(
    f"{NODE}-bivector",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Бівектор x ∧ y — це не пара векторів, а площина разом з орієнтованою площею. Вектори x (синій) і y (рудий) змінюються: (x, y) → (x + ty, y), (x, y + sx), поворот у площині. Площина й площа паралелограма ті самі, тож x ∧ y не змінюється — нерухома стрілка перпендикуляра, довжина якої дорівнює площі.",
)
def bivector(rng):
    fig = plt.figure(figsize=(5.8, 5.2))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    u = np.array([1.0, 0.0, 0.25])
    u /= np.linalg.norm(u)
    v = np.array([-0.1, 1.0, 0.35])
    v -= (v @ u) * u
    v /= np.linalg.norm(v)
    n = np.cross(u, v)
    big = np.array([s * 1.6 * u + t * 1.6 * v for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    _quad(ax, big, GREY, 0.18, 0.5)
    ax.plot(*zip(np.zeros(3), 1.4 * n, strict=True), color=INK, lw=2.4, zorder=6)
    ax.scatter(*(1.4 * n), color=INK, s=34, zorder=6, depthshade=False)
    ax.text(*(1.62 * n), "$x\\wedge y$", color=INK, fontsize=13, ha="center", zorder=7)
    par = _quad(ax, big, GOLD, 0.55)
    par.set_zorder(3)
    lines = [
        ax.plot([], [], [], "-o", color=c, lw=2.8, ms=7, markevery=[1], zorder=5)[0]
        for c in (BLUE, RUST)
    ]
    area = 1.1

    def update(k, t):
        a = 2 * math.pi * t
        shear = 0.75 * math.sin(a)
        scale = math.exp(0.33 * math.sin(2 * a))
        rot = 0.5 * math.sin(a)
        m = np.array([[1, shear], [0, 1]]) @ np.diag([scale, 1 / scale])
        c, s = math.cos(rot), math.sin(rot)
        m = m @ np.array([[c, s], [-s, c]]) * math.sqrt(area)
        x, y = (m @ np.array([u, v]))[:2]
        par.set_verts([np.array([np.zeros(3), x, x + y, y])])
        for ln, w in zip(lines, (x, y), strict=True):
            ln.set_data_3d([0, w[0]], [0, w[1]], [0, w[2]])

    ax.set(xlim=(-1.5, 1.7), ylim=(-1.5, 1.7), zlim=(-0.9, 1.6))
    ax.set_axis_off()
    ax.set_box_aspect((3.2, 3.2, 2.5), zoom=1.12)
    ax.view_init(elev=24, azim=-60)
    fig.subplots_adjust(0, 0, 1, 1)
    return spin(fig, frames=96, sweep=70, rock=True, update=update)


@figure(
    f"{NODE}-shadows",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Плюккерові координати площини в ℝ³ — орієнтовані площі трьох тіней паралелограма x ∧ y на координатні площини: M₁₂, M₁₃, M₂₃ — мінори 2×2 матриці з рядками x, y. Сума їхніх квадратів — квадрат площі самого паралелограма (теорема Піфагора для площ, вона ж формула Коші — Біне).",
)
def shadows(rng):
    fig = plt.figure(figsize=(6.4, 5.4))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    x, y = np.array([1.5, 0.5, 0.6]), np.array([0.3, 1.4, 1.0])
    o = np.array([0.7, 0.6, 0.5])
    q = np.array([o, o + x, o + x + y, o + y])
    mu = G.plucker([x, y])
    lim = 3.2
    for (i, j), col in zip(combinations(range(3), 2), (GREEN, PURPLE, BLUE), strict=True):
        k = 3 - i - j
        s = q.copy()
        s[:, k] = 0
        wall = np.zeros((4, 3))
        wall[1, i] = wall[2, i] = wall[2, j] = wall[3, j] = lim
        _quad(ax, wall, GREY, 0.10, 0.5).set_zorder(0)
        _quad(ax, s, col, 0.55).set_zorder(1)
        for a, b in zip(q, s, strict=True):
            ax.plot(*zip(a, b, strict=True), color=col, lw=0.7, ls=":", zorder=2)
        ax.text(
            *s.mean(axis=0),
            f"$M_{{{i + 1}{j + 1}}}={mu[i, j]:.2f}$",
            color=INK,
            fontsize=10.5,
            ha="center",
            zorder=8,
        )
    _quad(ax, q, GOLD, 0.8, 1.6).set_zorder(5)
    for w, col in ((x, BLUE), (y, RUST)):
        ax.plot(*zip(o, o + w, strict=True), color=col, lw=2.6, zorder=6)
    area = math.sqrt(sum(v * v for v in mu.values()))
    fig.text(
        0.5,
        0.045,
        "$" + "+".join(f"{abs(v):.2f}^2" for v in mu.values()) + f"={area:.2f}^2$",
        ha="center",
        color=INK,
        fontsize=13,
    )
    for k, name in enumerate(("$e_1$", "$e_2$", "$e_3$")):
        e = np.zeros(3)
        e[k] = lim * 1.08
        ax.text(*e, name, color=INK, ha="center")
    ax.set(xlim=(0, lim), ylim=(0, lim), zlim=(0, lim))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=1.15)
    ax.view_init(elev=24, azim=42)
    fig.subplots_adjust(0, 0.04, 1, 1)
    return spin(fig, frames=80, sweep=64, rock=True)


@figure(
    f"{NODE}-layers",
    node=NODE,
    caption="Базис алгебри Λ(ℝ⁴): 16 підмножин множини {1, 2, 3, 4}, шари — степені p = 0, …, 4 з розмірностями 1, 4, 6, 4, 1. Ребро веде від e_S до eᵢ ∧ e_S; синє — знак «+», руде — «−» (щоб поставити індекс i на місце, треба непарне число транспозицій). У кожному квадраті цього чотиривимірного куба непарна кількість рудих ребер — це і є eᵢ ∧ eⱼ = −eⱼ ∧ eᵢ.",
)
def layers(rng):
    fig, ax = plt.subplots(figsize=(9.2, 6.2), layout="constrained")
    n = 4
    pos = {}
    for p in range(n + 1):
        b = G.basis(n, p)
        for k, s in enumerate(b):
            pos[s] = ((k - (len(b) - 1) / 2) * 1.55, p * 1.25)
    for s, (x0, y0) in pos.items():
        for i in range(n):
            if i not in s:
                t = tuple(sorted((*s, i)))
                sg = G.sign((i, *s))
                ax.plot(
                    [x0, pos[t][0]],
                    [y0, pos[t][1]],
                    color=BLUE if sg > 0 else RUST,
                    lw=1.5,
                    alpha=0.75,
                    zorder=1,
                )
    for s, (x0, y0) in pos.items():
        name = r"\wedge ".join(f"e_{i + 1}" for i in s) or "1"
        ax.text(
            x0,
            y0,
            f"${name}$",
            ha="center",
            va="center",
            fontsize=11,
            color=INK,
            zorder=3,
            bbox={"boxstyle": "round,pad=0.3", "fc": "#fbfaf5", "ec": GREY, "lw": 0.8},
        )
    for p in range(n + 1):
        ax.text(
            -5.1,
            p * 1.25,
            f"$\\Lambda^{p}$:  {math.comb(n, p)}",
            va="center",
            fontsize=12,
            color=INK,
        )
    ax.set(xlim=(-5.5, 5.0), ylim=(-0.4, 5.4))
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-lines",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Пряма в просторі — двовимірний підпростір у ℝ⁴, її шість плюккерових координат — мінори 2×4 з однорідних координат двох точок. Пряма рухається, координати змінюються, але три добутки μ₁₂μ₃₄, μ₂₃μ₁₄, μ₃₁μ₂₄ (стовпчики праворуч) завжди в сумі дають нуль — співвідношення (69). Тому прямих лише чотирипараметрична сім'я: 6 − 1 (масштаб) − 1 (співвідношення).",
)
def lines(rng):
    fig = plt.figure(figsize=(9.4, 4.8))
    ax = fig.add_axes((0.0, 0.0, 0.56, 1.0), projection="3d")
    b = fig.add_axes((0.64, 0.16, 0.33, 0.7))
    edges = [
        (np.array(p), np.array(q))
        for p in np.ndindex(2, 2, 2)
        for q in np.ndindex(2, 2, 2)
        if sum(q) - sum(p) == 1 and all(v >= u for u, v in zip(p, q, strict=True))
    ]
    for p, q in edges:
        ax.plot(*zip(2 * p - 1, 2 * q - 1, strict=True), color=GREY, lw=0.8)
    (ln,) = ax.plot([], [], [], color=BLUE, lw=3)
    trail = [ax.plot([], [], [], color=BLUE, lw=1, alpha=0.12 + 0.05 * k)[0] for k in range(6)]
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=0.98)
    ax.view_init(elev=20, azim=-55)

    def ends(t):
        a = 2 * math.pi * t
        p = np.array([0.75 * math.cos(a), 0.75 * math.sin(a), -1])
        q = np.array([0.8 * math.sin(a + 0.6), 0.55 * math.cos(2 * a), 1])
        return p, q

    names = [r"$\mu_{12}\mu_{34}$", r"$\mu_{23}\mu_{14}$", r"$\mu_{31}\mu_{24}$", "$\\Sigma$"]
    bars = b.bar(range(4), [0] * 4, color=[GREEN, PURPLE, GOLD, INK], width=0.62)
    b.axhline(0, color=INK, lw=1)
    b.set_xticks(range(4), names, fontsize=12)
    b.set(ylim=(-3.2, 3.2), yticks=[-2, 0, 2])
    b.spines["bottom"].set_visible(False)
    b.tick_params(axis="x", length=0)

    def update(k, t):
        p, q = ends(t)
        ln.set_data_3d(*zip(p, q, strict=True))
        for j, tr in enumerate(trail):
            tr.set_data_3d(*zip(*ends(t - 0.02 * (6 - j)), strict=True))
        m = G.plucker([[1, *p], [1, *q]])
        v = [m[0, 1] * m[2, 3], m[1, 2] * m[0, 3], -m[0, 2] * m[1, 3]]
        for r, h in zip(bars, [*v, sum(v)], strict=True):
            r.set_height(h)

    return spin(fig, frames=96, sweep=40, rock=True, update=update)


def _chords(ax, m, n, col):
    a = math.pi / 2 - 2 * math.pi * (np.arange(n) + 0.5) / n + math.pi / n * (n == 4)
    pt = np.c_[np.cos(a), np.sin(a)]
    c = np.linspace(0, 2 * math.pi, 80)
    ax.plot(np.cos(c), np.sin(c), color=GREY, lw=0.8)
    for i, j in m:
        ax.plot(*zip(pt[i], pt[j], strict=True), color=col, lw=2.2)
    ax.scatter(*pt.T, color=INK, s=16, zorder=3)
    ax.set(xlim=(-1.45, 1.45), ylim=(-1.45, 1.45), aspect="equal")
    ax.axis("off")
    return pt


@figure(
    f"{NODE}-pfaffian",
    node=NODE,
    caption="Доданки пфаффіана — розбиття вершин на пари. Знак — парність числа перетинів хорд: синє «+», руде «−». Угорі порядок 4: pf A = a₁₂a₃₄ − a₁₃a₂₄ + a₁₄a₂₃. Унизу порядок 6: 15 розбиттів, 8 зі знаком «+» (5 без перетинів, 3 із двома) і 7 зі знаком «−» (6 з одним перетином, 1 із трьома).",
)
def pfaffian(rng):
    fig = plt.figure(figsize=(10.5, 5.6))
    top = fig.add_gridspec(1, 3, left=0.14, right=0.86, top=0.99, bottom=0.55, wspace=0.05)
    bot = fig.add_gridspec(
        2, 8, left=0.01, right=0.99, top=0.47, bottom=0.0, wspace=0.05, hspace=0.05
    )
    order = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    for k, m in enumerate(order):
        ax = fig.add_subplot(top[k])
        s = G.sign([i for q in m for i in q])
        pt = _chords(ax, m, 4, BLUE if s > 0 else RUST)
        for i, q in enumerate(pt):
            ax.text(*(1.24 * q), str(i + 1), ha="center", va="center", color=INK)
        ax.text(
            0,
            -1.42,
            "$" + ("+" if s > 0 else "-") + "".join(f"a_{{{i + 1}{j + 1}}}" for i, j in m) + "$",
            ha="center",
            va="top",
            fontsize=13,
            color=INK,
        )

    def crossings(m):
        return sum(a < c < b < d or c < a < d < b for (a, b), (c, d) in combinations(m, 2))

    for k, m in enumerate(sorted(G.matchings(tuple(range(6))), key=crossings)):
        ax = fig.add_subplot(bot[k // 8, k % 8])
        s = G.sign([i for q in m for i in q])
        assert s == (-1) ** crossings(m)
        _chords(ax, m, 6, BLUE if s > 0 else RUST)
    return fig


@figure(
    f"{NODE}-fermions",
    node=NODE,
    caption="Дві частинки в ящику [0, 1], стани φ₁ = √2 sin πx і φ₂ = √2 sin 2πx; кольором — густина ймовірності |ψ(x₁, x₂)|². Ліворуч частинки різні: ψ = φ₁(x₁)φ₂(x₂). Посередині бозони: ψ ~ φ₁ ∨ φ₂ — скупчуються біля діагоналі x₁ = x₂. Праворуч ферміони: ψ ~ φ₁ ∧ φ₂ — визначник Слейтера, на діагоналі точний нуль (принцип Паулі). Під рисунками — середній квадрат відстані.",
)
def fermions(rng):
    fig, axs = plt.subplots(1, 3, figsize=(10.4, 4.0), layout="constrained")
    x = np.linspace(0, 1, 201)
    f, g = (math.sqrt(2) * np.sin(k * math.pi * x) for k in (1, 2))
    p = np.outer(f, g)
    d2 = (x[:, None] - x[None]) ** 2
    data = [
        ("різні: $\\varphi_1\\otimes\\varphi_2$", p),
        ("бозони: $\\varphi_1\\vee\\varphi_2$", (p + p.T) / math.sqrt(2)),
        ("ферміони: $\\varphi_1\\wedge\\varphi_2$", (p - p.T) / math.sqrt(2)),
    ]
    for ax, (name, psi) in zip(axs, data, strict=True):
        ax.imshow(psi.T**2, origin="lower", extent=(0, 1, 0, 1), cmap="BuPu", vmin=0, vmax=7)
        ax.plot([0, 1], [0, 1], color=RUST, lw=1.2, ls="--")
        m = float(np.sum(d2 * psi**2) / np.sum(psi**2))
        ax.set_title(name)
        ax.set(xlabel=f"$\\langle(x_1-x_2)^2\\rangle={m:.3f}$", xticks=[0, 1], yticks=[0, 1])
    axs[0].set_ylabel("$x_2$")
    return fig


@figure(
    f"{NODE}-dpp",
    node=NODE,
    caption="Детермінантний відбір (determinantal point process): імовірність набору точок пропорційна мінору матриці схожості L, тобто квадрату об'єму, натягнутого на вектори ознак. Схожі точки дають майже залежні вектори й малий об'єм, тож відбір уникає повторів. Ліворуч — вибірка з гаусовим ядром, праворуч — стільки ж незалежних рівномірних точок: грудки й порожнечі.",
)
def dpp(rng):
    fig, axs = plt.subplots(1, 2, figsize=(9.0, 4.5), layout="constrained")
    m = 36
    grid = (np.stack(np.meshgrid(*[np.arange(m)] * 2), -1).reshape(-1, 2) + 0.5) / m
    d2 = ((grid[:, None] - grid[None]) ** 2).sum(-1)
    s = G.dpp_sample(2 * np.exp(-d2 / (2 * 0.11**2)), rng)
    t = rng.choice(len(grid), size=len(s), replace=False)
    for ax, idx, c, name in (
        (axs[0], s, BLUE, "детермінантний відбір"),
        (axs[1], t, RUST, "незалежні точки"),
    ):
        ax.scatter(*grid[idx].T, s=34, color=c)
        ax.set(xlim=(0, 1), ylim=(0, 1), aspect="equal", xticks=[], yticks=[])
        ax.set_title(f"{name}, {len(idx)}")
        for sp in ax.spines.values():
            sp.set(visible=True, color=GREY)
    return fig


@figure(
    f"{NODE}-task-dominoes",
    node=NODE,
    caption="До задачі 2. Ліворуч — орієнтація Кастелейна ґратки 4×4: горизонтальні ребра праворуч, вертикальні по черзі вниз і вгору; у кожній клітинці непарна кількість ребер за годинниковою стрілкою, тому всі доданки пфаффіана мають один знак. Праворуч — одне з pf = 12 988 816 покриттів дошки 8×8 (горизонтальні кістки сині, вертикальні руді).",
)
def task_dominoes(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.8), layout="constrained")
    n = 4
    k = G.kasteleyn(n, n)
    for i, j in zip(*np.nonzero(k > 0), strict=True):
        p, q = np.array([i % n, n - 1 - i // n]), np.array([j % n, n - 1 - j // n])
        a.plot(*zip(p, q, strict=True), color=GREY, lw=1.4, zorder=1)
        horizontal = p[1] == q[1]
        a.annotate(
            "",
            p + 0.62 * (q - p),
            p + 0.4 * (q - p),
            arrowprops={
                "arrowstyle": "-|>",
                "color": BLUE if horizontal else RUST,
                "lw": 1.6,
                "mutation_scale": 16,
            },
        )
    for i in range(n * n):
        a.scatter(i % n, n - 1 - i // n, s=60, color=INK, zorder=3)
    a.set(xlim=(-0.4, n - 0.6), ylim=(-0.4, n - 0.6), aspect="equal")
    a.axis("off")
    m = 8  # випадкове покриття: перевертаємо пари паралельних кісток
    mate = {(r, c): (r, c ^ 1) for r in range(m) for c in range(m)}
    for _ in range(6000):
        r, c = (int(v) for v in rng.integers(0, m - 1, size=2))
        p, q, s, t = (r, c), (r, c + 1), (r + 1, c), (r + 1, c + 1)
        if mate[p] == q and mate[s] == t:
            mate.update({p: s, s: p, q: t, t: q})
        elif mate[p] == s and mate[q] == t:
            mate.update({p: q, q: p, s: t, t: s})
    for (r, c), (r2, c2) in mate.items():
        if (r, c) < (r2, c2):
            w, h = c2 - c + 1, r2 - r + 1
            b.add_patch(
                FancyBboxPatch(
                    (c + 0.13, r + 0.13),
                    w - 0.26,
                    h - 0.26,
                    boxstyle="round,pad=0.05",
                    fc=BLUE if w == 2 else RUST,
                    ec="none",
                    alpha=0.85,
                )
            )
    b.add_patch(Polygon([(0, 0), (m, 0), (m, m), (0, m)], fill=False, ec=INK, lw=1.2))
    b.set(xlim=(-0.1, m + 0.1), ylim=(-0.1, m + 0.1), aspect="equal")
    b.axis("off")
    return fig
