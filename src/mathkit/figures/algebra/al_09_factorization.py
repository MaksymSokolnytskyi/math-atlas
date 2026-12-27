"""Гл. 9 §7 Вінберга (с. 431–440) — розклад на множники: конус, на якому він не єдиний, поверхня
обертання x³ + y³ + z³ − 3xyz = 1, ферміони в ямі, ідеали ℤ[√−5] як ґратки, спіраль Улама."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import factorization as Q
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.09.07"
GREY = "#bbbbbb"
TAU = 2 * np.pi


@figure(
    f"{NODE}-cone",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Конус xy = z². Площина x = 0 (синя) дотикається до нього вздовж осі y (зелена): функція x має там нуль порядку 2. Площина z = 0 (золота) перетинає конус по осях x та y, кожна з кратністю 1. Рівність x·y = z² читається так: двічі зелена плюс двічі іржава — це двічі (зелена плюс іржава). Окремої функції, що мала б простий нуль лише на одній прямій, на конусі немає, тому розклад на множники неоднозначний.",
)
def cone(rng):
    fig = plt.figure(figsize=(6.4, 5.6))
    ax = fig.add_axes((-0.2, -0.22, 1.4, 1.4), projection="3d", computed_zorder=False)
    r, p = np.meshgrid(np.linspace(-1.4, 1.4, 31), np.linspace(0, np.pi, 61))
    x, y, z = r * np.cos(p) ** 2, r * np.sin(p) ** 2, r * np.cos(p) * np.sin(p)
    ax.plot_surface(x, y, z, color=PURPLE, alpha=0.3, lw=0, zorder=2)
    g = np.linspace(-1, 1, 2)
    a, b = np.meshgrid(1.4 * g, 0.8 * g)
    ax.plot_surface(0 * a, a, b, color=BLUE, alpha=0.16, lw=0, zorder=1)
    a, b = np.meshgrid(1.4 * g, 1.4 * g)
    ax.plot_surface(a, b, 0 * a, color=GOLD, alpha=0.2, lw=0, zorder=1)
    ax.plot([-1.4, 1.4], [0, 0], [0, 0], color=RUST, lw=3, zorder=5)
    ax.plot([0, 0], [-1.4, 1.4], [0, 0], color=GREEN, lw=3, zorder=5)
    ax.text(1.6, 0, 0, "$x$", fontsize=14, color=RUST)
    ax.text(0, 1.6, 0, "$y$", fontsize=14, color=GREEN)
    ax.set(xlim=(-1.4, 1.4), ylim=(-1.4, 1.4), zlim=(-1, 1))
    ax.set_box_aspect((1.4, 1.4, 1), zoom=0.82)
    ax.set_axis_off()

    def update(k):
        ax.view_init(24 + 8 * np.sin(TAU * k / 90), 20 + 4 * k)
        return []

    return FuncAnimation(fig, update, frames=90, blit=False)


@figure(
    f"{NODE}-surface",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Поверхня x³ + y³ + z³ − 3xyz = 1. Розклад на множники показує те, чого з формули не видно: ліва частина — це добуток відстані до площини x + y + z = 0 і квадрата відстані до осі (1, 1, 1) (зелена), з точністю до множника. Отже, це поверхня обертання. Одна гілка (іржава) — перетин із площиною z = 0; вона повторюється після кожного повороту на третину оберту.",
)
def surface(rng):
    fig = plt.figure(figsize=(6.0, 5.8))
    ax = fig.add_axes((-0.2, -0.2, 1.4, 1.4), projection="3d", computed_zorder=False)
    axis = np.ones(3) / math.sqrt(3)
    e1 = np.array([1, -1, 0]) / math.sqrt(2)
    e2 = np.cross(axis, e1)
    # s = (x + y + z)/√3, ρ — відстань до осі: ліва частина = (3√3/2)·s·ρ²
    h, t = np.meshgrid(np.geomspace(0.16, 2.6, 40), np.linspace(0, TAU, 73))
    rho = np.sqrt(2 / (3 * math.sqrt(3) * h))
    pts = h[..., None] * axis + rho[..., None] * (
        np.cos(t)[..., None] * e1 + np.sin(t)[..., None] * e2
    )
    ax.plot_surface(
        *np.moveaxis(pts, -1, 0), color=BLUE, alpha=0.28, lw=0.15, edgecolor=GREY, zorder=2
    )
    ax.plot(*np.stack([-0.2 * axis, 3.1 * axis]).T, color=GREEN, lw=2.6, zorder=3)
    # перетин із z = 0: x³ + y³ = 1
    u = np.linspace(-1.25, 1.6, 300)
    curve = np.stack([u, np.cbrt(1 - u**3), 0 * u], axis=1)
    height = curve @ axis
    curve = curve[height > 0.16]
    for k in range(3):
        ax.plot(*np.roll(curve, k, axis=1).T, color=RUST, lw=2.0, zorder=4)
    ax.set(xlim=(-1, 2), ylim=(-1, 2), zlim=(-1, 2))
    ax.set_box_aspect((1, 1, 1), zoom=0.85)
    ax.set_axis_off()

    def update(k):
        ax.view_init(18, 4 * k)
        return []

    return FuncAnimation(fig, update, frames=90, blit=False)


@figure(
    f"{NODE}-fermions",
    node=NODE,
    caption="До задачі 2: густина |ψ|² для частинок у гармонічній ямі. Ліворуч два бозони: найімовірніше обидва в центрі. Посередині два ферміони: на прямій x₁ = x₂ густина нульова. Праворуч три ферміони, вигляд уздовж осі (1, 1, 1), тобто без руху центра мас: три прямі x₁ = x₂, x₂ = x₃, x₁ = x₃ ділять площину на шість секторів — шість порядків, у яких частинки можуть стояти на прямій.",
)
def fermions(rng):
    fig, axes = plt.subplots(1, 3, figsize=(10.6, 3.9), layout="constrained")
    g = np.linspace(-3, 3, 220)
    a, b = np.meshgrid(g, g)
    bosons = np.exp(-(a**2) - b**2)
    two = Q.trapped_fermions(np.stack([a, b])) ** 2
    e1, e2 = np.array([1, -1, 0]) / math.sqrt(2), np.array([1, 1, -2]) / math.sqrt(6)
    three = Q.trapped_fermions(e1[:, None, None] * a + e2[:, None, None] * b) ** 2
    cmap = plt.matplotlib.colors.LinearSegmentedColormap.from_list("d", ["#fbfaf5", BLUE])
    for ax, dens, name in zip(
        axes, (bosons, two, three), ("два бозони", "два ферміони", "три ферміони"), strict=True
    ):
        ax.contourf(a, b, dens / dens.max(), levels=np.linspace(0.03, 1, 13), cmap=cmap)
        ax.set(aspect="equal", title=name)
        ax.set_axis_off()
    for ax in axes[:2]:
        ax.annotate(
            "", (3, -2.8), (-2.8, -2.8), arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1}
        )
        ax.annotate(
            "", (-2.8, 3), (-2.8, -2.8), arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1}
        )
        ax.text(2.7, -2.5, "$x_1$", fontsize=13)
        ax.text(-2.6, 2.6, "$x_2$", fontsize=13)
    axes[1].plot([-2.6, 2.8], [-2.6, 2.8], color=RUST, lw=1.6, ls=(0, (4, 3)))
    for i, j in itertools.combinations(range(3), 2):
        n = np.array([e1[i] - e1[j], e2[i] - e2[j]])
        d = 2.9 * np.array([-n[1], n[0]]) / np.linalg.norm(n)
        axes[2].plot([-d[0], d[0]], [-d[1], d[1]], color=RUST, lw=1.6, ls=(0, (4, 3)))
    return fig


def _points(basis, n=9):
    (a, _), (b, c) = basis
    i, j = np.meshgrid(np.arange(-3 * n, 3 * n + 1), np.arange(-n, n + 1))
    return (a * i + b * j).ravel(), (c * j).ravel() * math.sqrt(5)


@figure(
    f"{NODE}-ideals",
    node=NODE,
    caption="До задачі 3: кільце ℤ[√−5] — прямокутна ґратка (сірі точки). Ліворуч ідеал, породжений одним числом 1 + √−5: та сама прямокутна комірка, повернута й розтягнута. Праворуч ідеал p = (2, 1 + √−5): його комірка — ромб, зовсім іншої форми. Жодним поворотом і розтягом прямокутник на неї не перетворити, тому одного числа-твірної в цього ідеалу немає.",
)
def ideals(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9.8, 4.6), layout="constrained")
    ring = _points(((1, 0), (0, 1)))
    data = [
        (Q.ideal([(1, 1)], -5), ((1, 1), (-5, 1)), BLUE, r"$(1+\sqrt{-5})$"),
        (
            Q.ideal([(2, 0), (1, 1)], -5),
            ((1, 1), (-1, 1)),
            RUST,
            r"$\mathfrak{p}=(2,\ 1+\sqrt{-5})$",
        ),
    ]
    for ax, (ideal, cell, colour, name) in zip(axes, data, strict=True):
        ax.plot(*ring, "o", color=GREY, ms=3.5)
        ax.plot(*_points(ideal.basis), "o", color=colour, ms=8)
        u, v = (np.array([p[0], p[1] * math.sqrt(5)]) for p in cell)
        box = np.array([0 * u, u, u + v, v])
        ax.fill(*box.T, color=colour, alpha=0.2, lw=0)
        ax.plot(*np.vstack([box, box[:1]]).T, color=colour, lw=2)
        ax.plot(0, 0, "o", color=INK, ms=8)
        ax.set(xlim=(-7.6, 7.6), ylim=(-5.5, 8), aspect="equal", title=name)
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-forms",
    node=NODE,
    kind="webp",
    fps=2,
    caption="До задачі 4. Є рівно дві форми ґраток: x² + 5y² (ліворуч) і 2x² + 2xy + 3y² (праворуч). Коло радіуса √p, де p — просте число, для якого −5 є квадратом за модулем p, завжди зачіпає точки рівно однієї з них. Якої саме, вирішує остача p за модулем 20: 1 чи 9 — ліва, 3 чи 7 — права.",
)
def forms(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 5.0), layout="constrained")
    kinds = [((1, 0, 5), "$x^2+5y^2$"), ((2, 2, 3), "$2x^2+2xy+3y^2$")]
    lattices, circles, hits = [], [], []
    i, j = np.meshgrid(np.arange(-14, 15), np.arange(-14, 15))
    for ax, ((a, b, c), name) in zip(axes, kinds, strict=True):
        u = np.array([math.sqrt(a), 0])
        v = np.array([b / (2 * math.sqrt(a)), math.sqrt(c - b * b / (4 * a))])
        pts = i.ravel()[:, None] * u + j.ravel()[:, None] * v
        norm = (a * i * i + b * i * j + c * j * j).ravel()
        ax.plot(*pts.T, "o", color=GREY, ms=4)
        ax.plot(0, 0, "o", color=INK, ms=7)
        circles.append(ax.plot([], [], color=BLUE, lw=1.6)[0])
        hits.append(ax.scatter([], [], s=80, color=RUST, zorder=5))
        lattices.append((pts, norm))
        ax.set(xlim=(-10.2, 10.2), ylim=(-10.2, 10.2), aspect="equal", title=name)
        ax.set_axis_off()
    s = np.linspace(0, TAU, 200)
    chosen = [p for p in Q.primes(100) if p % 20 in (1, 3, 7, 9)]
    head = fig.suptitle("")

    def update(k):
        p = chosen[k]
        r = math.sqrt(p)
        for (pts, norm), circle, hit in zip(lattices, circles, hits, strict=True):
            on = pts[norm == p]
            circle.set_data(r * np.cos(s), r * np.sin(s))
            circle.set_color(RUST if len(on) else GREY)
            hit.set_offsets(on if len(on) else np.empty((0, 2)))
        head.set_text(f"$p={p}$,  остача за модулем 20: {p % 20}")
        return []

    return FuncAnimation(fig, update, frames=len(chosen), blit=False)


@figure(
    f"{NODE}-spiral",
    node=NODE,
    caption="До задачі 5: числа 41, 42, 43, … викладено спіраллю, прості позначено. На діагоналі (іржава) стоять значення n² + n + 41 — і всі вони прості аж до n = 39. Причина — єдиність розкладу в кільці цілих поля ℚ(√−163). Інші діагоналі теж густіші за випадкові: кожна відповідає своєму квадратному многочлену.",
)
def spiral(rng):
    size = 79
    s = Q.ulam_spiral(size, 41)
    known = np.zeros(s.max() + 1, dtype=bool)
    known[Q.primes(int(s.max()))] = True
    fig, ax = plt.subplots(figsize=(6.2, 6.2), layout="constrained")
    y, x = np.nonzero(known[s])
    mid = size // 2
    on = (x == y) & (np.abs(x - mid) <= 20)
    ax.scatter(x[~on], y[~on], s=9, color=BLUE, lw=0)
    ax.scatter(x[on], y[on], s=26, color=RUST, lw=0)
    ax.plot(mid, mid, "o", mfc="none", mec=INK, ms=10)
    ax.set(aspect="equal", xlim=(-1, size), ylim=(-1, size))
    ax.set_axis_off()
    return fig
