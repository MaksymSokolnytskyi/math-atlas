"""Гл. 8 §3 Вінберга (с. 353–360) — симетрична алгебра: симетричний тензор третього порядку як куб із
рівними клітинками, одночлени базису S^p(V), конус квадратів x ∨ x у S²(ℝ²) і дія S²𝒜 на ньому (52),
поляризація (48)–(49) як алгоритм де Кастельжо; задача — перманент і паросполучення."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import symmetric as S
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.08.03"
GREY = "#bbbbbb"


@figure(
    f"{NODE}-cube",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Симетричний тензор порядку 3 над тривимірним простором — куб 3×3×3, у якому клітинки з однаковим набором індексів рівні. Кожен колір — один одночлен: руді вершини діагоналі xᵢ³ (по 1 клітинці), сині xᵢ²xⱼ (по 3 клітинки), золоті x₁x₂x₃ (6 клітинок). З 27 чисел незалежні лише 10.",
)
def cube(rng):
    fig = plt.figure(figsize=(5.6, 5.2))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    col = {1: RUST, 2: BLUE, 3: GOLD}
    for i in range(3):
        for j in range(3):
            for k in range(3):
                kinds = len({i, j, k})
                size = {1: 460, 2: 340, 3: 400}[kinds]
                ax.scatter(
                    i,
                    j,
                    k,
                    s=size,
                    color=col[kinds],
                    alpha=0.95,
                    depthshade=False,
                    edgecolor="none",
                    zorder=3,
                )
                ax.text(
                    i,
                    j,
                    k,
                    "".join(str(v + 1) for v in sorted((i, j, k))),
                    color="white",
                    fontsize=8.5,
                    ha="center",
                    va="center",
                    zorder=10,
                )
    for a in range(3):
        for b in range(3):
            for line in (
                ([0, 2], [a, a], [b, b]),
                ([a, a], [0, 2], [b, b]),
                ([a, a], [b, b], [0, 2]),
            ):
                ax.plot(*line, color=GREY, lw=0.7, alpha=0.7)
    ax.plot([0, 2], [0, 2], [0, 2], color=RUST, lw=1.4, ls="--")
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=1.15)
    ax.view_init(elev=20, azim=30)
    fig.subplots_adjust(0, 0, 1, 1)
    return spin(fig, frames=72, sweep=360)


@figure(
    f"{NODE}-monomials",
    node=NODE,
    caption="Базис S⁴(V) при dim V = 3 — одночлени степеня 4 від трьох змінних, вузли трикутника показників; їх C(6, 2) = 15. Число у вузлі — скільки тензорних індексів дають цей одночлен, 4!/(a!b!c!); усі разом — 3⁴ = 81. Саме на це число поляризація ділить коефіцієнт многочлена.",
)
def monomials(rng):
    fig, ax = plt.subplots(figsize=(6.2, 5.2), layout="constrained")
    p = 4
    pts = [(a, b, p - a - b) for a in range(p + 1) for b in range(p + 1 - a)]
    pos = {q: (q[1] + q[2] / 2, q[2] * math.sqrt(3) / 2) for q in pts}
    for q in pts:
        for r in pts:
            if sum(abs(u - v) for u, v in zip(q, r, strict=True)) == 2:
                ax.plot(*zip(pos[q], pos[r], strict=True), color=GREY, lw=0.9, zorder=1)
    for q in pts:
        m = math.factorial(p) // math.prod(map(math.factorial, q))
        x, y = pos[q]
        c = {1: RUST, 2: BLUE, 3: GOLD}[sum(v > 0 for v in q)]
        ax.scatter(x, y, s=330 + 45 * m, color=c, zorder=2)
        ax.text(x, y, str(m), color="white", ha="center", va="center", fontsize=11, zorder=3)
        name = "".join(f"x_{i + 1}" + (f"^{v}" if v > 1 else "") for i, v in enumerate(q) if v)
        ax.text(x, y - 0.33, f"${name}$", ha="center", va="top", fontsize=9.5, color=INK)
    ax.set(aspect="equal", xlim=(-0.6, 4.6), ylim=(-0.75, 3.95))
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-cone",
    node=NODE,
    kind="webp",
    fps=16,
    caption="Простір S²(ℝ²) тривимірний: симетричні матриці (a, b; b, c). Квадрати x ∨ x заповнюють половину конуса ac = b², і x та −x дають ту саму точку. Коли x пробігає коло один раз (руда стрілка ліворуч), x ∨ x обходить конус двічі. Поворот 𝒜 на кут φ діє на S² поворотом на 2φ навколо осі конуса; звідси власні числа 1, e^{±2iφ}.",
)
def cone(rng):
    fig = plt.figure(figsize=(9.2, 4.6))
    a = fig.add_axes((0.02, 0.12, 0.34, 0.76))
    b = fig.add_axes((0.36, 0.0, 0.64, 1.0), projection="3d")
    t = np.linspace(0, 2 * math.pi, 200)
    a.plot(np.cos(t), np.sin(t), color=GREY, lw=1.2)
    a.set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.25), aspect="equal")
    a.axis("off")

    def sq(x, y):  # осі: a − c, 2b, a + c
        return x * x - y * y, 2 * x * y, x * x + y * y

    r, th = np.meshgrid(np.linspace(0, 1.25, 14), np.linspace(0, math.pi, 60))
    b.plot_surface(*sq(r * np.cos(th), r * np.sin(th)), color=BLUE, alpha=0.22, lw=0, shade=False)
    b.plot(*sq(np.cos(t), np.sin(t)), color=BLUE, lw=1.8)
    b.plot([0, 0], [0, 0], [0, 1.7], color=GREY, lw=1.2, ls="--")
    b.set_axis_off()
    b.set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), zlim=(0, 1.7))
    b.view_init(elev=24, azim=-55)
    b.set_box_aspect((1, 1, 0.75), zoom=1.12)
    (v,) = a.plot([], [], "-o", color=RUST, lw=2.4, ms=8, markevery=[1])
    (w,) = a.plot([], [], "-o", color=RUST, lw=1.2, ms=5, alpha=0.4, markevery=[1])
    (z,) = b.plot([], [], [], "-o", color=RUST, lw=2.4, ms=8, markevery=[1])
    a.text(0, -1.22, "$x$", ha="center", color=INK)
    b.text2D(
        0.5, 0.06, r"$x\vee x\in S^2(\mathbb{R}^2)$", transform=b.transAxes, ha="center", color=INK
    )

    def update(k):
        s = 2 * math.pi * k / 90
        x, y = math.cos(s), math.sin(s)
        v.set_data([0, x], [0, y])
        w.set_data([0, -x], [0, -y])
        p = sq(x, y)
        z.set_data_3d([0, p[0]], [0, p[1]], [0, p[2]])
        return v, w, z

    return FuncAnimation(fig, update, frames=90)


@figure(
    f"{NODE}-blossom",
    node=NODE,
    kind="webp",
    fps=16,
    caption="Поляризація в графіці. Кубічна крива f(t) — це діагональ α(t, t, t) симетричної афінної за кожним аргументом функції α. Контрольні точки Безьє — її значення α(0,0,0), α(0,0,1), α(0,1,1), α(1,1,1), а алгоритм де Кастельжо поступово замінює 0 і 1 на t: спершу три сині точки α(·,·,t), потім дві зелені α(·,t,t), нарешті руда α(t,t,t) на кривій.",
)
def blossom(rng):
    pts = np.array([[0, 0], [0.8, 2.6], [3.4, 2.9], [4.2, 0.3]])
    fig, ax = plt.subplots(figsize=(6.6, 4.8), layout="constrained")
    ts = np.linspace(0, 1, 200)[:, None]
    curve = (
        (1 - ts) ** 3 * pts[0]
        + 3 * ts * (1 - ts) ** 2 * pts[1]
        + 3 * ts**2 * (1 - ts) * pts[2]
        + ts**3 * pts[3]
    )
    ax.plot(*curve.T, color=GREY, lw=1.4)
    ax.plot(*pts.T, "-o", color=INK, lw=1, ms=6, alpha=0.7)
    for q, name, d in zip(
        pts,
        ("000", "001", "011", "111"),
        ((-0.1, -0.28), (-0.15, 0.16), (0.1, 0.16), (0.1, -0.28)),
        strict=True,
    ):
        ax.text(*(q + d), rf"$\alpha({','.join(name)})$", ha="center", color=INK, fontsize=10)
    (l1,) = ax.plot([], [], "-o", color=BLUE, lw=1.5, ms=5)
    (l2,) = ax.plot([], [], "-o", color=GREEN, lw=1.5, ms=5)
    (l3,) = ax.plot([], [], "o", color=RUST, ms=10, zorder=5)
    (trace,) = ax.plot([], [], color=RUST, lw=2.4)
    lab = ax.text(0, 0, "", color=RUST, fontsize=11)
    ax.set(xlim=(-0.6, 4.9), ylim=(-0.5, 3.4), aspect="equal")
    ax.axis("off")

    def update(k):
        t = 0.5 - 0.5 * math.cos(2 * math.pi * k / 100)
        a = (1 - t) * pts[:-1] + t * pts[1:]
        b = (1 - t) * a[:-1] + t * a[1:]
        c = (1 - t) * b[0] + t * b[1]
        l1.set_data(*a.T)
        l2.set_data(*b.T)
        l3.set_data([c[0]], [c[1]])
        trace.set_data(*curve[: max(1, int(t * 199) + 1)].T)
        lab.set_position((c[0] - 0.35, c[1] - 0.38))
        lab.set_text(r"$\alpha(t,t,t)$")
        return l1, l2, l3, trace, lab

    return FuncAnimation(fig, update, frames=100)


@figure(
    f"{NODE}-task-matchings",
    node=NODE,
    caption="Задача 2. Чотири людини, чотири подарунки, свій брати не можна: матриця дозволів J − E. Кожен ненульовий доданок перманента — одне досконале паросполучення графа. Їх 9 — усі безлади (derangements) з чотирьох елементів.",
)
def task_matchings(rng):
    from itertools import permutations

    good = [s for s in permutations(range(4)) if all(s[i] != i for i in range(4))]
    fig, axes = plt.subplots(1, 9, figsize=(11.6, 2.3), layout="constrained")
    for ax, s in zip(axes, good, strict=True):
        for i in range(4):
            for j in range(4):
                if i != j:
                    ax.plot([0, 1], [3 - i, 3 - j], color=GREY, lw=0.6, alpha=0.6)
            ax.plot([0, 1], [3 - i, 3 - s[i]], color=RUST, lw=2)
        ax.plot([0] * 4, range(4), "o", color=BLUE, ms=6)
        ax.plot([1] * 4, range(4), "o", color=GREEN, ms=6)
        ax.set(xlim=(-0.2, 1.2), ylim=(-0.4, 3.4))
        ax.axis("off")
    assert len(good) == round(S.permanent(np.ones((4, 4)) - np.eye(4)))
    return fig
