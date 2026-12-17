"""Гл. 5 §1 Вінберга — підпростори: узгоджений базис (2D і обертова 3D-анімація до теореми 1),
три прямі (задачі 1–2), проєкція залежить від доповнення, Sym ⊕ Skew, парна ⊕ непарна,
градуювання матриць; задачі: пари площин у 𝔽₂⁴, зсувна течія = деформація + обертання."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import subspaces as S
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.05.01"
GREY = "#bbbbbb"


def _plain(ax, lim=1.6):
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.axis("off")


def _arrow(ax, v, c, lab=None, off=(0.06, 0.06), lw=2.0):
    ax.annotate("", tuple(v), (0, 0), arrowprops={"arrowstyle": "-|>", "color": c, "lw": lw})
    if lab:
        ax.text(v[0] + off[0], v[1] + off[1], lab, color=c, fontsize=13)


@figure(
    f"{NODE}-compatible-2d",
    node=NODE,
    caption="Означення 1. Ліворуч базис {e₁, e₂} узгоджений з прямою U: U = ⟨e₁⟩ — «координатна» пряма. Праворуч U не натягнута на жоден із базисних векторів — не узгоджений. Узгоджений базис з одним підпростором існує завжди: доповнюємо базис U до базису V.",
)
def compatible_2d(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.6))
    d = np.array([1.0, 0.55]) / np.linalg.norm([1.0, 0.55])
    for ax, (e1, e2), title in zip(
        axes,
        [(0.9 * d, np.array([0.0, 1.1])), (np.array([1.1, 0.0]), np.array([0.0, 1.1]))],
        ["узгоджений: $U=\\langle e_1\\rangle$", "не узгоджений"],
        strict=True,
    ):
        _plain(ax)
        ax.plot(*np.outer([-1.6, 1.6], d).T, color=BLUE, lw=1.6)
        ax.text(*(1.45 * d + [0, 0.1]), "$U$", color=BLUE, fontsize=14)
        _arrow(ax, e1, INK, "$e_1$")
        _arrow(ax, e2, INK, "$e_2$")
        ax.set_title(title, fontsize=12)
    return fig


@figure(
    f"{NODE}-theorem1-3d",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Теорема 1 у ℝ³ (рисунок 2 Вінберга, p = 1, k = l = 2). Площини U і W перетинаються по прямій U ∩ W = ⟨e₁⟩. Доповнюємо e₁ вектором e₂ до базису U і вектором e₃ до базису W. Базис {e₁, e₂, e₃} узгоджений з обома площинами: U = ⟨e₁, e₂⟩, W = ⟨e₁, e₃⟩. Звідси dim(U + W) = 2 + 2 − 1 = 3.",
)
def theorem1_3d(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(6.4, 6))
    ax = fig.add_subplot(projection="3d")
    fig.subplots_adjust(0, 0, 1, 1)
    e1, e2, e3 = np.eye(3)
    s = np.linspace(-1.2, 1.2, 2)
    X, Y = np.meshgrid(s, s)

    def update(k):
        ax.clear()
        ax.plot_surface(X, Y, 0 * X, color=BLUE, alpha=0.16, edgecolor="none")
        ax.plot_surface(X, 0 * X, Y, color=GREEN, alpha=0.16, edgecolor="none")
        ax.plot([-1.3, 1.3], [0, 0], [0, 0], color=RUST, lw=1.4, ls="--")
        for v, c, lab in [(e1, RUST, "$e_1$"), (e2, BLUE, "$e_2$"), (e3, GREEN, "$e_3$")]:
            ax.quiver(0, 0, 0, *v, color=c, lw=2.4, arrow_length_ratio=0.12)
            ax.text(*(1.12 * v), lab, color=c, fontsize=14)
        ax.text(-1.0, 1.1, 0, "$U$", color=BLUE, fontsize=15)
        ax.text(0.2, 0, 1.25, "$W$", color=GREEN, fontsize=15)
        ax.text(-1.3, 0, 0.12, r"$U\cap W$", color=RUST, fontsize=12)
        ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), zlim=(-1.2, 1.2))
        ax.set_box_aspect((1, 1, 1))
        ax.set_axis_off()
        ax.view_init(elev=20, azim=-60 + 6 * k)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-three-lines",
    node=NODE,
    caption="Задачі 1 і 2. Три прямі на площині попарно перетинаються лише в нулі, але лінійно залежні: u₁ + u₂ + u₃ = 0 з ненульовими uᵢ ∈ Uᵢ (трикутник праворуч). Жоден базис K² (два вектори) не узгоджений з трьома прямими одразу. Для двох підпросторів «U ∩ W = 0» ⇔ незалежність, для трьох — ні.",
)
def three_lines(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(10.5, 4.6))
    dirs = [np.array([1.0, 0.0]), np.array([0.0, 1.0]), np.array([1.0, 1.0]) / np.sqrt(2)]
    cols = [BLUE, GREEN, RUST]
    for ax in (ax0, ax1):
        _plain(ax)
    for i, (d, c) in enumerate(zip(dirs, cols, strict=True)):
        ax0.plot(*np.outer([-1.6, 1.6], d).T, color=c, lw=1.6)
        ax0.text(*(1.35 * d + [0.05, 0.08]), f"$U_{i + 1}$", color=c, fontsize=14)
        ax1.plot(*np.outer([-1.6, 1.6], d).T, color=c, lw=0.8, alpha=0.4)
    u1, u2 = np.array([1.0, 0.0]), np.array([0.0, 1.0])
    _arrow(ax1, u1, BLUE, "$u_1$", off=(0.02, -0.2))
    ax1.annotate(
        "", tuple(u1 + u2), tuple(u1), arrowprops={"arrowstyle": "-|>", "color": GREEN, "lw": 2}
    )
    ax1.text(*(u1 + 0.5 * u2 + [0.06, 0]), "$u_2$", color=GREEN, fontsize=13)
    ax1.annotate(
        "", (0, 0), tuple(u1 + u2), arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2}
    )
    ax1.text(*(0.5 * (u1 + u2) + [-0.32, 0.08]), "$u_3$", color=RUST, fontsize=13)
    ax0.set_title(r"$U_i\cap U_j=0$ для $i\neq j$", fontsize=12)
    ax1.set_title(r"але $u_1+u_2+u_3=0$", fontsize=12)
    return fig


@figure(
    f"{NODE}-oblique-projection",
    node=NODE,
    caption="Проєкція на U залежить не лише від U, а й від другого доданка. Той самий вектор v = (3, 2) і та сама пряма U = ⟨(1, 0)⟩. При K² = U ⊕ ⟨(0, 1)⟩ проєкція (3, 0), при K² = U ⊕ ⟨(1, 1)⟩ — (1, 0). Рух іде вздовж W до перетину з U.",
)
def oblique_projection(rng: np.random.Generator) -> plt.Figure:
    v = np.array([3.0, 2.0])
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    for ax, w, c in zip(axes, ([[0, 1]], [[1, 1]]), (GREEN, PURPLE), strict=True):
        pu, _pw = (np.array([float(x) for x in t]) for t in S.decompose([[[1, 0]], w], list(v)))
        ax.set_xlim(-0.6, 4)
        ax.set_ylim(-0.6, 2.8)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.plot([-0.6, 4], [0, 0], color=BLUE, lw=1.6)
        ax.text(3.75, 0.08, "$U$", color=BLUE, fontsize=14)
        wd = np.array(w[0], dtype=float)
        ax.plot(*np.outer([-0.4, 2.6], wd).T, color=c, lw=1.2)
        ax.text(*(2.35 * wd / np.max(np.abs(wd)) + [0.08, 0]), "$W$", color=c, fontsize=14)
        _arrow(ax, v, INK, "$v$")
        _arrow(ax, pu, BLUE, None, lw=2.6)
        ax.plot([pu[0], v[0]], [pu[1], v[1]], color=c, ls="--", lw=1.2)
        ax.text(pu[0] - 0.2, -0.4, f"$({pu[0]:.0f},\\,{pu[1]:.0f})$", color=BLUE, fontsize=12)
        ax.set_title(rf"$W=\langle({w[0][0]},{w[0][1]})\rangle$", fontsize=12)
    return fig


@figure(
    f"{NODE}-sym-skew",
    node=NODE,
    caption="Приклад 1: Lₙ(K) = Lₙ⁺ ⊕ Lₙ⁻ при char K ≠ 2. Матриця A — сума симетричної ½(A + Aᵀ) і кососиметричної ½(A − Aᵀ). Розмірності n(n+1)/2 + n(n−1)/2 = n². У характеристиці 2 «½» немає, і кососиметричні матриці з нульовою діагоналлю лежать серед симетричних.",
)
def sym_skew(rng: np.random.Generator) -> plt.Figure:
    a = rng.integers(-4, 5, size=(5, 5))
    s, k = (np.array(m, dtype=float) for m in S.sym_skew(a.tolist()))
    fig, axes = plt.subplots(1, 3, figsize=(13, 4), gridspec_kw={"wspace": 0.35})
    lim = 2 * np.abs(a).max()
    for ax, m, t in zip(
        axes,
        (a, s, k),
        ("$A$", r"$\frac{1}{2}(A+A^\top)$", r"$\frac{1}{2}(A-A^\top)$"),
        strict=True,
    ):
        ax.imshow(m, cmap="RdBu_r", vmin=-lim, vmax=lim)
        for (i, j), x in np.ndenumerate(m):
            ax.text(j, i, f"{x:g}", ha="center", va="center", fontsize=9, color=INK)
        ax.set_title(t, fontsize=13)
        ax.set_xticks([])
        ax.set_yticks([])
    fig.text(0.365, 0.5, "=", fontsize=22, ha="center", va="center")
    fig.text(0.638, 0.5, "+", fontsize=22, ha="center", va="center")
    return fig


@figure(
    f"{NODE}-even-odd",
    node=NODE,
    caption="Приклад 2: кожна функція ℝ → ℝ — сума парної (f(x) + f(−x))/2 і непарної (f(x) − f(−x))/2. Для eˣ це cosh x + sinh x. Для довільної «негарної» f (праворуч) розклад так само єдиний: парна функція, що є й непарною, — нуль.",
)
def even_odd(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-2.2, 2.2, 600)
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.2))
    funcs = [
        (np.exp, "$e^x$"),
        (lambda t: np.where(t > -0.5, 1 + 0.6 * np.sin(3 * t), -0.4) + 0.2 * t**2, "$f$"),
    ]
    for ax, (f, name) in zip(axes, funcs, strict=True):
        e, o = S.even_odd(f, x)
        ax.plot(x, f(x), color=INK, lw=2, label=name)
        ax.plot(x, e, color=BLUE, lw=1.4, label="парна частина")
        ax.plot(x, o, color=RUST, lw=1.4, label="непарна частина")
        ax.axhline(0, color=GREY, lw=0.6)
        ax.axvline(0, color=GREY, lw=0.6)
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(frameon=False, fontsize=9)
    return fig


@figure(
    f"{NODE}-matrix-grading",
    node=NODE,
    caption="Задача 3: Lₙ(K) градуйована степенем d = j − i матричної одиниці E_ij. A_d — d-та діагональ (колір). Добуток E_ij E_jk = E_ik має степінь (j − i) + (k − j) = k − i, тому A_d A_e ⊂ A_(d+e). Верхньотрикутні матриці — сума A_d з d ≥ 0, нільпотентні строго верхньотрикутні — з d > 0.",
)
def matrix_grading(rng: np.random.Generator) -> plt.Figure:
    n = 6
    deg = np.array([[S.matrix_degree(i, j) for j in range(n)] for i in range(n)])
    fig, ax = plt.subplots(figsize=(6, 5.4))
    ax.imshow(deg, cmap="coolwarm", vmin=-n, vmax=n)
    for (i, j), d in np.ndenumerate(deg):
        ax.text(j, i, f"{d:+d}" if d else "0", ha="center", va="center", fontsize=10, color=INK)
    ax.set_xticks(range(n), [f"{j + 1}" for j in range(n)])
    ax.set_yticks(range(n), [f"{i + 1}" for i in range(n)])
    ax.set_xlabel("$j$")
    ax.set_ylabel("$i$")
    ax.set_title(r"$\deg E_{ij}=j-i$", fontsize=12)
    return fig


@figure(
    f"{NODE}-task-f2-planes",
    node=NODE,
    caption="Задача 4: упорядковані пари площин (dim 2) в 𝔽₂⁴ за розмірністю перетину. Перебір усіх 35 × 35 пар (стовпці) збігається з формулою [n k]_q [k d]_q [n−k l−d]_q q^((k−d)(l−d)) (точки). Найчастіше площини перетинаються по прямій, але «загального положення» (перетин 0) теж багато: 560 з 1225.",
)
def task_f2_planes(rng: np.random.Generator) -> plt.Figure:
    prof = S.intersection_profile(4, 2, 2, 2)
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    ds = list(prof)
    ax.bar(ds, [prof[d] for d in ds], color=[BLUE, GREEN, RUST], width=0.6)
    ax.plot(ds, [S.pairs_with_intersection(4, 2, 2, d, 2) for d in ds], "o", color=INK, ms=8)
    for d in ds:
        ax.text(d, prof[d] + 15, str(prof[d]), ha="center", fontsize=11)
    ax.set_xticks(ds, [rf"$\dim(U\cap W)={d}$" for d in ds])
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylabel("кількість пар")
    return fig


@figure(
    f"{NODE}-task-shear-flow",
    node=NODE,
    caption="Задача 5: простий зсув u = (γy, 0). Градієнт швидкості L — сума симетричної D (швидкість деформації: розтяг уздовж діагоналі, стиск поперек) і кососиметричної W (тверде обертання). Квадратик рідини в зсуві одночасно деформується й обертається. Це розклад L₂ = L₂⁺ ⊕ L₂⁻ з прикладу 1.",
)
def task_shear_flow(rng: np.random.Generator) -> plt.Figure:
    gamma = 1.0
    L = np.array([[0.0, gamma], [0.0, 0.0]])
    D, W = (np.array(m, dtype=float) for m in S.sym_skew(L.tolist()))
    g = np.linspace(-1, 1, 9)
    X, Y = np.meshgrid(g, g)
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.4))
    for ax, m, t, c in zip(
        axes,
        (L, D, W),
        ("$L$: зсув", "$D$: деформація", "$W$: обертання"),
        (INK, BLUE, RUST),
        strict=True,
    ):
        U = m[0, 0] * X + m[0, 1] * Y
        V = m[1, 0] * X + m[1, 1] * Y
        ax.quiver(X, Y, U, V, color=c, angles="xy", scale_units="xy", scale=4, width=0.006)
        ax.set_aspect("equal")
        ax.set_title(t, fontsize=12)
        ax.axis("off")
    fig.text(0.365, 0.5, "=", fontsize=22, ha="center", va="center")
    fig.text(0.635, 0.5, "+", fontsize=22, ha="center", va="center")
    return fig
