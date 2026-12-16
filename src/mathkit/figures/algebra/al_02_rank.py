"""Гл. 2 §3 Вінберга — ранг матриці: простори рядків і стовпців (теорема 4), ядро й образ
(теорема 3), Кронекер — Капеллі геометрично, обернення Гаусса — Жордана (анімація прикладу 1 і 3×3),
ранг з параметром (задача 2), низькорангові наближення й чисельний ранг."""

from __future__ import annotations

from fractions import Fraction

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle

from mathkit.core import gauss as G
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.02.03"

A3 = np.array(
    [[1.0, 2.0, 1.0], [0.0, 1.0, 1.0], [1.0, 3.0, 2.0]]
)  # рядок 3 = рядок 1 + рядок 2, ранг 2


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _plane_through(ax, u, v, col, lim=1.6, alpha=0.22):
    s, t = np.meshgrid(np.linspace(-lim, lim, 2), np.linspace(-lim, lim, 2))
    pts = s[..., None] * u + t[..., None] * v
    ax.plot_surface(
        pts[..., 0], pts[..., 1], pts[..., 2], color=col, alpha=alpha, linewidth=0, shade=False
    )


def _vecs(ax, vs, col, labels):
    for v, lab in zip(vs, labels, strict=True):
        ax.quiver(0, 0, 0, *v, color=col, lw=2, arrow_length_ratio=0.1)
        ax.text(*(np.asarray(v) * 1.12), lab, color=col, fontsize=10)


@figure(
    f"{NODE}-row-column",
    node=NODE,
    caption="Теорема 4. Для A = [[1, 2, 1], [0, 1, 1], [1, 3, 2]] третій рядок — сума перших двох, тож рядки лежать у площині (синя), ранг рядків 2. Стовпці лежать в іншій площині (зелена), і їхній ранг теж 2. Площини різні, але їхні розмірності збігаються. Ядро (червона пряма) ортогональне до простору рядків: Ax = 0 означає, що x ортогональний до кожного рядка.",
)
def row_column(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(11, 4.8))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    rows = A3
    _plane_through(ax, rows[0] / np.linalg.norm(rows[0]), rows[1] / np.linalg.norm(rows[1]), BLUE)
    _vecs(ax, rows, BLUE, ["$r_1$", "$r_2$", "$r_3$"])
    k = np.array([float(x) for x in G.null_space(A3.astype(int).tolist())[0]])
    k = k / np.linalg.norm(k) * 2
    ax.plot(*np.c_[-k, k], color=RUST, lw=2.2)
    ax.text(*(k * 1.05), "ker A", color=RUST)
    ax.set(xlim=(-2, 2), ylim=(-2, 2), zlim=(-2, 2), xticks=[], yticks=[], zticks=[])
    ax.set_title("рядки: площина, ядро $\\perp$ рядкам")
    ax = fig.add_subplot(1, 2, 2, projection="3d")
    cols = A3.T
    _plane_through(ax, cols[0] / np.linalg.norm(cols[0]), cols[1] / np.linalg.norm(cols[1]), GREEN)
    _vecs(ax, cols, GREEN, ["$c_1$", "$c_2$", "$c_3$"])
    ax.set(xlim=(-2, 3), ylim=(-2, 3), zlim=(-2, 3), xticks=[], yticks=[], zticks=[])
    ax.set_title("стовпці: інша площина, та сама розмірність")
    return fig


@figure(
    f"{NODE}-kronecker-capelli",
    node=NODE,
    caption="Теорема 1 (Кронекер — Капеллі) геометрично. Ax = b сумісна ⇔ b лежить у лінійній оболонці стовпців A ⇔ додавання стовпця b не збільшує ранг: rk Ã = rk A. Для b₁ у площині стовпців (синій) розв'язки є — пряма x₀ + ker A, бо rk A = 2 < 3 = n. Для b₂ поза площиною (червоний) rk Ã = 3 > 2, і розв'язків немає. Найближча точка площини — ортогональна проєкція, тобто розв'язок найменших квадратів (пунктир).",
)
def kronecker_capelli(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(7, 5.6))
    ax = fig.add_subplot(projection="3d")
    cols = A3.T
    _plane_through(
        ax, cols[0] / np.linalg.norm(cols[0]), cols[1] / np.linalg.norm(cols[1]), "#999999", lim=3
    )
    b1 = 1.0 * cols[0] + 0.5 * cols[1]
    b2 = np.array([1.0, -1.0, 2.0])
    q, _ = np.linalg.qr(cols[:, :2])
    proj = q @ (q.T @ b2)
    for b, col, lab in ((b1, BLUE, "$b_1$: rk Ã = 2"), (b2, RUST, "$b_2$: rk Ã = 3")):
        ax.quiver(0, 0, 0, *b, color=col, lw=2.2, arrow_length_ratio=0.08)
        ax.text(*(b * 1.08), lab, color=col, fontsize=10)
    ax.plot(*np.c_[b2, proj], color=RUST, ls="--", lw=1.2)
    ax.scatter(*proj, color=RUST, s=20)
    ax.set(xlim=(-2, 3), ylim=(-2, 3), zlim=(-2, 3), xticks=[], yticks=[], zticks=[])
    ax.view_init(18, -50)
    ax.set_title("стовпці A породжують площину")
    return fig


def _fmt(x) -> str:
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


@figure(
    f"{NODE}-gauss-jordan",
    node=NODE,
    kind="webp",
    fps=1,
    caption="Теорема 7 як алгоритм. Обернена матриця — розв'язок AX = E, тобто n систем з однією матрицею, що розв'язуються разом: зводимо [A | E] перетвореннями рядків до [E | A⁻¹]. Матриця 3 × 3 з визначником 1, тож обернена ціла. Ліва половина перетворюється на одиничну, права «накопичує» добуток елементарних матриць U = A⁻¹.",
)
def gauss_jordan(rng: np.random.Generator) -> FuncAnimation:
    a = [[1, 2, 0], [2, 5, 1], [0, 1, 2]]  # det = 1
    n = 3
    ext = [[*row, *(int(i == j) for j in range(n))] for i, row in enumerate(a)]
    e = G.rref(ext)
    m = G.as_field(ext)
    frames = [(m, None)]
    for op in e.ops:
        m = G.apply_op(m, op)
        frames.append((m, op))
    frames += [frames[-1]] * 2
    fig, ax = plt.subplots(figsize=(7, 3.6))

    def update(k):
        ax.clear()
        mat, op = frames[k]
        for i in range(n):
            for j in range(2 * n):
                fc = "#eef3fa" if j < n else "#fdf3e7"
                if op is not None and i == op[1]:
                    fc = "#fdd0a2"
                ax.add_patch(Rectangle((j, -i), 1, -1, fc=fc, ec="#999999", lw=0.6))
                ax.text(j + 0.5, -i - 0.5, _fmt(mat[i][j]), ha="center", va="center", fontsize=13)
        ax.plot([n, n], [0, -n], color=INK, lw=1.6)
        ax.set(xlim=(-0.1, 2 * n + 0.1), ylim=(-n - 0.1, 0.1), aspect="equal")
        ax.axis("off")
        if op is None:
            txt = "[A | E]"
        elif op[0] == "add":
            txt = f"рядок {op[1] + 1} += ({_fmt(op[3])}) × рядок {op[2] + 1}"
        elif op[0] == "swap":
            txt = f"рядки {op[1] + 1} ↔ {op[2] + 1}"
        else:
            txt = f"рядок {op[1] + 1} × {_fmt(op[2])}"
        ax.set_title(txt + ("   →   [E | A⁻¹]" if k >= len(frames) - 3 else ""), fontsize=11)

    return FuncAnimation(fig, update, frames=len(frames), blit=False)


@figure(
    f"{NODE}-parameter",
    node=NODE,
    caption="Задача 2: ранг матриці [[1, 1, λ], [1, λ, 1], [λ, 1, 1]] як функція параметра. Точний ранг (сходинки) дорівнює 3 скрізь, крім λ = −2 (ранг 2) і λ = 1 (ранг 1). Неперервні величини — сингулярні числа σ₁ ≥ σ₂ ≥ σ₃ — показують, як ранг «падає»: σ₃ = 0 у двох точках, σ₂ = 0 лише при λ = 1. Ранг — напівнеперервна знизу функція: у межі він може лише зменшитися.",
)
def parameter(rng: np.random.Generator) -> plt.Figure:
    lams = np.linspace(-3.5, 3, 600)
    sv = np.array(
        [
            np.linalg.svd(np.array([[1, 1, la], [1, la, 1], [la, 1, 1]]), compute_uv=False)
            for la in lams
        ]
    )
    fig, axs = plt.subplots(1, 2, figsize=(11, 4), gridspec_kw={"width_ratios": [1.6, 1]})
    ax = axs[0]
    for k, col in enumerate((BLUE, GREEN, RUST)):
        ax.plot(lams, sv[:, k], color=col, lw=2, label=f"$\\sigma_{k + 1}$")
    for la in (-2, 1):
        ax.axvline(la, color="#bbbbbb", ls=":")
    ax.set(xlabel="λ", title="сингулярні числа", ylim=(0, 6))
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    grid = np.linspace(-3.5, 3, 27)
    pts = sorted({*grid.round(2), -2.0, 1.0})
    ranks = [
        G.rank(
            [
                [1, 1, Fraction(la).limit_denominator(100)],
                [1, Fraction(la).limit_denominator(100), 1],
                [Fraction(la).limit_denominator(100), 1, 1],
            ]
        )
        for la in pts
    ]
    ax.scatter(pts, ranks, color=[RUST if r < 3 else BLUE for r in ranks], s=24, zorder=5)
    ax.set(xlabel="λ", ylabel="rk A", yticks=[1, 2, 3], ylim=(0.5, 3.5), title="точний ранг")
    _spines(ax)
    fig.tight_layout()
    return fig


def _image(n=96):
    x, y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    img = np.exp(-((x - 0.2) ** 2 + (y + 0.1) ** 2) * 6) + 0.6 * (np.abs(x + 0.45) < 0.15) * (
        np.abs(y) < 0.7
    )
    img += 0.5 * (((x - 0.35) ** 2 + (y - 0.45) ** 2) < 0.04) + 0.25 * np.sin(6 * x) * np.cos(4 * y)
    return img


@figure(
    f"{NODE}-low-rank",
    node=NODE,
    caption="Ранг у прикладній математиці. Зображення 96 × 96 — матриця, і його наближення рангу k (обрізаний SVD, теорема Еккарта — Янга) зберігає k(96 + 96 + 1) чисел замість 96². Уже k = 8 передає форму. Праворуч — сингулярні числа: «чисельний ранг» — кількість σ над порогом шуму. Точний ранг тут повний (96), але це нестійка величина: найменше збурення робить ранг повним.",
)
def low_rank(rng: np.random.Generator) -> plt.Figure:
    img = _image() + 0.01 * rng.normal(size=(96, 96))
    fig, axs = plt.subplots(
        1, 5, figsize=(13, 3.0), gridspec_kw={"width_ratios": [1, 1, 1, 1, 1.4]}
    )
    for ax, k in zip(axs[:4], (1, 3, 8, 96), strict=True):
        ax.imshow(G.best_rank_k(img, k), cmap="viridis", rasterized=True)
        ax.set_title(f"k = {k}" if k < 96 else "оригінал")
        ax.axis("off")
    ax = axs[4]
    s = np.linalg.svd(img, compute_uv=False)
    ax.semilogy(np.arange(1, 97), s, color=BLUE, lw=2)
    ax.axhline(0.01 * np.sqrt(96) * 2, color=RUST, ls="--", lw=1)
    ax.text(40, 0.01 * np.sqrt(96) * 2.6, "рівень шуму", color=RUST, fontsize=9)
    ax.set(xlabel="k", title="$\\sigma_k$")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-rank-nullity",
    node=NODE,
    caption="Теорема 3 (і її наслідок «dim ker + rk = n») для відображення x ↦ Ax простору ℝ³ у себе з A рангу 2. Ліворуч — простір аргументів: ядро (червона пряма) відображається в нуль. Будь-який зсув уздовж ядра не змінює образ, тож відрізок, паралельний ядру, переходить у точку. Праворуч — образ: площина розмірності rk A = 2. Разом 1 + 2 = 3.",
)
def rank_nullity(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(11, 4.8))
    k = np.array([float(x) for x in G.null_space(A3.astype(int).tolist())[0]])
    k = k / np.linalg.norm(k)
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    ax.plot(*np.c_[-2 * k, 2 * k], color=RUST, lw=2.4)
    pts = rng.normal(size=(30, 3))
    ax.scatter(*pts.T, color=BLUE, s=8, alpha=0.6)
    p0 = np.array([0.8, -0.5, 0.6])
    ax.plot(*np.c_[p0 - 0.9 * k, p0 + 0.9 * k], color=GREEN, lw=2.4)
    ax.set(xlim=(-2, 2), ylim=(-2, 2), zlim=(-2, 2), xticks=[], yticks=[], zticks=[])
    ax.set_title("аргументи: ker A (dim 1)")
    ax = fig.add_subplot(1, 2, 2, projection="3d")
    cols = A3.T
    _plane_through(
        ax, cols[0] / np.linalg.norm(cols[0]), cols[1] / np.linalg.norm(cols[1]), "#999999", lim=4
    )
    img = pts @ A3.T
    ax.scatter(*img.T, color=BLUE, s=8, alpha=0.6)
    ax.scatter(*(A3 @ p0), color=GREEN, s=50)
    ax.scatter(0, 0, 0, color=RUST, s=40)
    ax.set(xlim=(-4, 4), ylim=(-4, 4), zlim=(-4, 4), xticks=[], yticks=[], zticks=[])
    ax.set_title("образ: площина, rk A = 2")
    return fig
