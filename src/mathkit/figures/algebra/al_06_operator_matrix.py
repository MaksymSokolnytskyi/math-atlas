"""Вінберг, гл. 6 §1 — матриця лінійного оператора: поворот на π/2 у двох базисах (рис. 1 Вінберга
і формула A′ = C⁻¹AC), поворот навколо осі в E³ з інваріантними площиною й віссю (обертова webp),
блочні матриці (6)–(8), диференціювання в базисах {xᵏ} і {xᵏ/k!}, зсув на ⟨cos, sin⟩ як поворот,
ліве множення в ℂ; задачі — ліве множення в L₂(K) і зсув многочленів як exp(−aN)."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import linear_operators as L
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.06.01"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _arrow(ax, v, c, lab=None, start=(0, 0), lw=2.2, at=1.1, ls="-"):
    ax.annotate(
        "",
        xy=(start[0] + v[0], start[1] + v[1]),
        xytext=start,
        arrowprops={
            "arrowstyle": "-|>",
            "color": c,
            "lw": lw,
            "mutation_scale": 14,
            "linestyle": ls,
        },
    )
    if lab:
        ax.text(start[0] + at * v[0], start[1] + at * v[1], lab, color=c, fontsize=13)


def _grid(ax, b1, b2, c, n=4, lw=0.6, alpha=0.5):
    for k in range(-n, n + 1):
        p = np.array([k * b1 - n * b2, k * b1 + n * b2])
        q = np.array([k * b2 - n * b1, k * b2 + n * b1])
        ax.plot(p[:, 0], p[:, 1], color=c, lw=lw, alpha=alpha)
        ax.plot(q[:, 0], q[:, 1], color=c, lw=lw, alpha=alpha)


def _matrix_text(ax, m, x, y, title, fs=12):
    rows = [" ".join(f"{v:>3}" for v in row) for row in m]
    ax.text(x, y, title + "\n" + "\n".join(rows), family="monospace", fontsize=fs, va="top")


@figure(
    f"{NODE}-basis-change",
    node=NODE,
    caption="Приклад 1 (рис. 1 Вінберга): поворот 𝒜 на π/2. Ліворуч — ортонормований базис e₁, e₂, матриця [[0, −1], [1, 0]]. Праворуч — косий базис e′₁ = 2e₂, e′₂ = e₁ − e₂ (сітка) і образи 𝒜e′₁ = −e′₁ − 2e′₂, 𝒜e′₂ = e′₁ + e′₂ (пунктир — розклад по сітці). Стовпці A′ = [[−1, 1], [−2, 1]] — ці координати; те саме дає A′ = C⁻¹AC з C = [[0, 1], [2, −1]]. Оператор один — матриці різні.",
)
def basis_change(rng: np.random.Generator) -> plt.Figure:
    rot = np.array([[0.0, -1.0], [1.0, 0.0]])
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 6.2))
    e1, e2 = np.array([1.0, 0.0]), np.array([0.0, 1.0])
    _grid(ax0, e1, e2, GREY)
    _arrow(ax0, e1, BLUE, r"$e_1$")
    _arrow(ax0, rot @ e1, RUST, r"$\mathcal{A}e_1=e_2$", at=1.15)
    _arrow(ax0, e2, BLUE, lw=1.0)
    _arrow(ax0, rot @ e2, RUST, r"$\mathcal{A}e_2$", at=1.3)
    ax0.set_title("orthonormal basis: A = [[0, −1], [1, 0]]", fontsize=12)
    f1, f2 = 2 * e2, e1 - e2
    _grid(ax1, f1, f2, GREEN, n=3)
    _arrow(ax1, f1, BLUE, r"$e_1'$")
    _arrow(ax1, f2, BLUE, r"$e_2'$", at=1.15)
    a1, a2 = rot @ f1, rot @ f2
    _arrow(ax1, a1, RUST, r"$\mathcal{A}e_1'$", at=1.08)
    _arrow(ax1, a2, RUST, r"$\mathcal{A}e_2'$", at=1.15)
    # розклад по сітці: 𝒜e′₁ = −e′₁ − 2e′₂, 𝒜e′₂ = e′₁ + e′₂
    _arrow(ax1, -f1, GOLD, lw=1.4, ls="--")
    _arrow(ax1, -2 * f2, GOLD, start=tuple(-f1), lw=1.4, ls="--")
    _arrow(ax1, f1, GOLD, start=(0, 0), lw=1.0, ls="--")
    _arrow(ax1, f2, GOLD, start=tuple(f1), lw=1.4, ls="--")
    ax1.set_title("oblique basis e′₁ = 2e₂, e′₂ = e₁ − e₂: A′ = [[−1, 1], [−2, 1]]", fontsize=12)
    am = L.change_basis(rot.astype(int).tolist(), [[0, 1], [2, -1]])
    ax1.text(
        -3.1,
        -2.6,
        r"$C^{-1}AC$ = " + str([[int(x) for x in row] for row in am]),
        fontsize=11,
        color=INK,
    )
    for ax in (ax0, ax1):
        ax.set_xlim(-3.2, 3.2)
        ax.set_ylim(-3.2, 3.2)
        ax.set_aspect("equal")
        ax.axis("off")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-axis-rotation",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Приклад 2: поворот навколо осі в E³. Площина ⟨e₁, e₂⟩ ⊥ осі і сама вісь ⟨e₃⟩ — інваріантні підпростори: точки площини (синій квадрат) обертаються в ній, вектор осі (червоний) нерухомий, а довільний вектор (зелений) описує конус. Тому в базисі {e₁, e₂, e₃} матриця блочно-діагональна diag(Π(α), 1) — (7) для E³ = ⟨e₁, e₂⟩ ⊕ ⟨e₃⟩. Сцена повільно обертається для об'ємності.",
)
def axis_rotation(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(6.6, 6.4))
    ax = fig.add_subplot(projection="3d")
    fig.subplots_adjust(0, 0, 1, 1)
    k = np.array([0.0, 0.0, 1.0])
    square = np.array(
        [[0.8, 0.8, 0], [-0.8, 0.8, 0], [-0.8, -0.8, 0], [0.8, -0.8, 0], [0.8, 0.8, 0]]
    )
    v0 = np.array([0.9, 0.0, 0.7])
    s, t = np.meshgrid(np.linspace(-1.2, 1.2, 2), np.linspace(-1.2, 1.2, 2))

    def update(fr):
        ax.clear()
        alpha = 2 * np.pi * fr / 60
        r = L.rotation_axis(k, alpha)
        ax.plot_surface(s, t, 0 * s, color=BLUE, alpha=0.08)
        ax.plot([0, 0], [0, 0], [-1.3, 1.3], color=RUST, lw=1, ls="--")
        ax.plot([0, 0], [0, 0], [0, 1], color=RUST, lw=3)
        sq = square @ r.T
        ax.plot(*sq.T, color=BLUE, lw=2)
        ax.plot(*square.T, color=BLUE, lw=0.8, alpha=0.4)
        path = np.array([L.rotation_axis(k, a) @ v0 for a in np.linspace(0, alpha, 60)])
        ax.plot(*path.T, color=GREEN, lw=1.2)
        v = r @ v0
        ax.plot([0, v[0]], [0, v[1]], [0, v[2]], color=GREEN, lw=2.6)
        ax.plot([v[0], v[0]], [v[1], v[1]], [0, v[2]], color=GREEN, lw=0.8, ls=":")
        ax.text(0, 0, 1.4, r"$\langle e_3\rangle$", color=RUST, fontsize=12)
        ax.text(1.2, -1.2, 0, r"$\langle e_1,e_2\rangle$", color=BLUE, fontsize=12)
        ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), zlim=(-1.2, 1.2))
        ax.set_box_aspect((1, 1, 1))
        ax.set_axis_off()
        ax.view_init(elev=22, azim=-60 + 1.5 * fr)
        ax.set_title(
            rf"$\alpha$ = {math.degrees(alpha):.0f}°: matrix diag$(\Pi(\alpha), 1)$", fontsize=12
        )

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-blocks",
    node=NODE,
    caption="(6)–(8): форма матриці оператора відображає інваріантні підпростори. Ліворуч — інваріантний U = ⟨e₁, e₂⟩: лівий нижній блок нульовий (блочно-трикутна матриця). У центрі — V = U ⊕ W, обидва інваріантні: блочно-діагональна. Праворуч — та сама блочно-діагональна матриця в «невдалому» базисі C: C⁻¹AC заповнена повністю — структуру видно лише в правильному базисі.",
)
def blocks(rng: np.random.Generator) -> plt.Figure:
    n = 6
    tri = rng.normal(size=(n, n))
    tri[2:, :2] = 0
    diag = L.block_diag(rng.normal(size=(2, 2)), rng.normal(size=(2, 2)), rng.normal(size=(2, 2)))
    c = rng.normal(size=(n, n)) + 2 * np.eye(n)
    full = L.change_basis_np(diag, c)
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.6))
    titles = [
        r"(6): $U=\langle e_1,e_2\rangle$ invariant",
        r"(8): $V=V_1\oplus V_2\oplus V_3$",
        r"same operator, generic basis",
    ]
    for ax, m, ttl in zip(axes, (tri, diag, full), titles, strict=True):
        v = np.max(np.abs(m))
        ax.imshow(m, cmap="RdBu_r", vmin=-v, vmax=v)
        ax.imshow(
            np.ma.masked_where(np.abs(m) > 1e-12, np.ones_like(m)), cmap="Greys", vmin=0, vmax=4
        )
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_title(ttl, fontsize=12)
    for x in (1.5,):
        axes[0].axhline(x, color=INK, lw=1)
        axes[0].axvline(x, color=INK, lw=1)
    for x in (1.5, 3.5):
        axes[1].axhline(x, color=INK, lw=1)
        axes[1].axvline(x, color=INK, lw=1)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-derivative",
    node=NODE,
    caption="Приклад 4: диференціювання на многочленах степеня ≤ 6. Ліворуч — матриця в базисі {1, x, …, x⁶} (над діагоналлю 1, 2, …, 6); у центрі — у базисі {xᵏ/k!}: самі одиниці (12) — жорданова клітка. Праворуч — задача 2: зсув f(x) ↦ f(x − 1) у тому ж базисі — exp(−N), елементи (−1)^{j−i}/(j − i)! — формула Тейлора в матричному записі.",
)
def derivative(rng: np.random.Generator) -> plt.Figure:
    n = 6
    mats = [
        np.array(L.derivative_monomial(n), dtype=float),
        np.array(L.derivative_factorial(n), dtype=float),
        np.array(L.shift_poly_matrix(n, 1), dtype=float),
    ]
    titles = [
        r"$d/dx$ in $\{x^k\}$",
        r"$d/dx$ in $\{x^k/k!\}$: (12)",
        r"$f(x-1)$ in $\{x^k/k!\}$ = $e^{-N}$",
    ]
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.9))
    for ax, m, ttl in zip(axes, mats, titles, strict=True):
        v = 1.8 * max(np.max(np.abs(m)), 1)
        ax.imshow(m, cmap="RdBu_r", vmin=-v, vmax=v)
        for i in range(n + 1):
            for j in range(n + 1):
                if abs(m[i, j]) > 1e-12:
                    txt = (
                        f"{m[i, j]:.0f}"
                        if abs(m[i, j] - round(m[i, j])) < 1e-9
                        else f"{m[i, j]:.3f}"
                    )
                    ax.text(j, i, txt, ha="center", va="center", fontsize=8.5)
        ax.set_xticks(range(n + 1))
        ax.set_yticks(range(n + 1))
        ax.set_title(ttl, fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-shift",
    node=NODE,
    caption="Приклад 5: зсув (φ_*f)(x) = f(x − a) — оператор у просторі функцій. Ліворуч — f = 1,2 cos x + 0,5 sin x і зсунуті графіки для кількох a. Праворуч — координати (c, s) функції c·cos x + s·sin x: підпростір ⟨cos x, sin x⟩ інваріантний, і зсув на a діє на координати поворотом Π(a) — точки лежать на колі. Зсув періоду 2π — тотожний оператор.",
)
def shift(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-2 * np.pi, 2 * np.pi, 800)
    c0 = np.array([1.2, 0.5])
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1.7, 1]})
    _spines(ax0)
    cols = [BLUE, GREEN, GOLD, RUST]
    for a, c in zip((0, 0.8, 1.6, 2.4), cols, strict=True):
        cc = L.rotation(a) @ c0
        ax0.plot(x, cc[0] * np.cos(x) + cc[1] * np.sin(x), color=c, lw=2, label=rf"$a={a}$")
        ax1.plot(*cc, "o", color=c, ms=8)
        _arrow(ax1, cc, c, lw=1.6)
    th = np.linspace(0, 2 * np.pi, 200)
    rr = np.hypot(*c0)
    ax1.plot(rr * np.cos(th), rr * np.sin(th), color=GREY, lw=1)
    ax0.legend(frameon=False, ncol=4, loc="upper right")
    ax0.set_title(r"$(\varphi_*f)(x)=f(x-a)$", fontsize=12)
    ax0.set_ylim(-1.7, 2.1)
    ax1.set_aspect("equal")
    ax1.axhline(0, color=GREY, lw=0.6)
    ax1.axvline(0, color=GREY, lw=0.6)
    ax1.set_xlabel(r"coefficient of $\cos x$")
    ax1.set_ylabel(r"coefficient of $\sin x$")
    ax1.set_title(r"on $\langle\cos x,\sin x\rangle$: $\Pi(a)$", fontsize=12)
    _spines(ax1)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-left-mult",
    node=NODE,
    caption="Приклад 6: ліве множення L_z: w ↦ zw у ℂ як операторі в ℝ² — у базисі {1, i} матриця [[a, −b], [b, a]], тобто поворот на arg z і розтяг у |z| разів (det = |z|²). Сітка (сіра) переходить у сітку (синя), одиничний квадрат 1, i — у квадрат z, iz. Праворуч — задача 1: L_A на L₂(K) у базисі E₁₁, E₂₁, E₁₂, E₂₂ має вигляд diag(A, A) (матриця X множиться на A стовпець за стовпцем), а в базисі E₁₁, E₁₂, E₂₁, E₂₂ — A ⊗ E.",
)
def left_mult(rng: np.random.Generator) -> plt.Figure:
    z = complex(1.1, 0.7)
    m = L.left_mult_complex(z.real, z.imag)
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.9), gridspec_kw={"width_ratios": [1.3, 1, 1]})
    ax = axes[0]
    e1, e2 = np.array([1.0, 0]), np.array([0, 1.0])
    _grid(ax, e1, e2, GREY, n=2)
    _grid(ax, m @ e1, m @ e2, BLUE, n=2, alpha=0.35)
    ax.fill([0, 1, 1, 0], [0, 0, 1, 1], color=GREY, alpha=0.3)
    sq = np.array([[0, 0], m @ e1, m @ (e1 + e2), m @ e2])
    ax.fill(sq[:, 0], sq[:, 1], color=BLUE, alpha=0.25)
    _arrow(ax, m @ e1, BLUE, r"$z$")
    _arrow(ax, m @ e2, BLUE, r"$iz$")
    ax.set_xlim(-2.4, 2.6)
    ax.set_ylim(-2.2, 2.8)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(rf"$L_z$, $z={z.real}+{z.imag}i$: det $=|z|^2$ = {abs(z) ** 2:.2f}", fontsize=12)
    a = np.array([[1.0, 2.0], [3.0, 4.0]])
    labels = [
        ("columns", r"$E_{11},E_{21},E_{12},E_{22}$: diag$(A,A)$"),
        ("rows", r"$E_{11},E_{12},E_{21},E_{22}$: $A\otimes E$"),
    ]
    for axm, (order, ttl) in zip(axes[1:], labels, strict=True):
        mm = L.left_mult_matrix(a, order)
        axm.imshow(mm, cmap="Blues", vmin=-1, vmax=5)
        for i in range(4):
            for j in range(4):
                axm.text(j, i, f"{mm[i, j]:.0f}", ha="center", va="center", fontsize=11)
        axm.set_xticks([])
        axm.set_yticks([])
        axm.set_title(ttl, fontsize=11.5)
    fig.tight_layout()
    return fig
