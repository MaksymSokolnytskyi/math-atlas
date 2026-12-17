"""Вінберг, гл. 6 §4 — жорданова форма: кореневі підпростори в ℝ³ (обертова webp), ланцюжок ядер
і діаграма Юнга (теорема 2), жорданів базис як ланцюжки, нестійкість жорданової форми (ε^{1/n}),
фазові портрети x′ = Jx для діагональної і жорданової клітин; задачі — критичне згасання,
рекурентність з кратним коренем, exp(tJ) як зсув-поліном."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import FancyArrowPatch, Rectangle

from mathkit.core import linear_operators as L
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.06.04"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


@figure(
    f"{NODE}-root-subspaces",
    node=NODE,
    caption="Кореневі підпростори в ℝ³ (теорема 1): A = CJC⁻¹ з J = J(2)₂ ⊕ J(−1)₁. Власний підпростір V₂ — лише пряма (іржава), але кореневий V² — площина (блакитна): у ній кореневий вектор e висоти 2 (зелений) переходить у власний (𝒜 − 2ℰ)e. V⁻¹ — пряма (фіолетова). ℝ³ = V² ⊕ V⁻¹, хоча власних векторів на базис не вистачає.",
    kind="webp",
    fps=12,
)
def root_subspaces(rng: np.random.Generator) -> FuncAnimation:
    c = np.array([[1.0, 0.3, 0.2], [0.2, 1.0, -0.4], [-0.3, 0.5, 1.0]])
    j = np.array(L.jordan_matrix([(2, 2), (-1, 1)]), dtype=float)
    a = c @ j @ np.linalg.inv(c)
    v_eig, v_root2, v_m1 = c[:, 0], c[:, 1], c[:, 2]
    n1 = v_eig / np.linalg.norm(v_eig)
    s, t = np.meshgrid(np.linspace(-1, 1, 8), np.linspace(-1, 1, 8))
    plane = (s[..., None] * v_eig + t[..., None] * v_root2) * 0.9
    fig = plt.figure(figsize=(6.6, 6.4))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 1)
    e = v_root2 / np.linalg.norm(v_root2) * 1.2
    ne = (a - 2 * np.eye(3)) @ e

    def update(fr):
        ax.clear()
        ax.plot_surface(plane[..., 0], plane[..., 1], plane[..., 2], color=BLUE, alpha=0.18, lw=0)
        ax.plot(*np.array([-1.6 * n1, 1.6 * n1]).T, color=RUST, lw=2.6, label=r"$V_2$ (eigen)")
        m1 = v_m1 / np.linalg.norm(v_m1)
        ax.plot(*np.array([-1.6 * m1, 1.6 * m1]).T, color=PURPLE, lw=2.6, label=r"$V^{-1}$")
        ax.quiver(0, 0, 0, *e, color=GREEN, lw=2.2, arrow_length_ratio=0.12)
        ax.quiver(0, 0, 0, *ne, color=RUST, lw=2.2, arrow_length_ratio=0.12)
        ax.text(*(1.08 * e), r"$e$", color=GREEN, fontsize=13)
        ax.text(*(1.1 * ne), r"$(\mathcal{A}-2\mathcal{E})e$", color=RUST, fontsize=11)
        ax.plot([], [], color=BLUE, lw=6, alpha=0.3, label=r"$V^2$ (root plane)")
        ax.set(xlim=(-1.4, 1.4), ylim=(-1.4, 1.4), zlim=(-1.4, 1.4))
        ax.set_box_aspect((1, 1, 1))
        ax.set_axis_off()
        ax.view_init(elev=20, azim=-60 + 6 * fr)
        ax.legend(loc="upper left", fontsize=10)
        ax.set_title(r"$\mathbb{R}^3=V^{2}\oplus V^{-1}$, $\dim V_2=1<2$", fontsize=12)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-young-diagram",
    node=NODE,
    caption="Теорема 2 і ланцюжок ядер. Нільпотентний N з клітинами 4, 2, 2, 1 (n = 9). Ліворуч — dₖ = dim Ker Nᵏ: 4, 7, 8, 9, 9; приріст dₖ − dₖ₋₁ — кількість клітин розміру ≥ k (4, 3, 1, 1). Праворуч — діаграма Юнга: стовпці — жорданові ланцюжки e → Ne → … → 0 (стрілки — дія N), рядок k — вектори висоти k; перший рядок = Ker N, і число стовпців = dim Ker N (друга частина теореми 2). Висота N = найдовший стовпець (задача 2).",
)
def young_diagram(rng: np.random.Generator) -> plt.Figure:
    sizes = [4, 2, 2, 1]
    nm = L.jordan_matrix([(0, s) for s in sizes])
    d = L.kernel_chain(nm, 0)[:6]
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.5, 4.8), gridspec_kw={"width_ratios": [1, 1.1]}
    )
    _spines(ax1)
    ks = np.arange(len(d))
    ax1.step(ks, d, where="post", color=BLUE, lw=2)
    ax1.plot(ks, d, "o", color=BLUE)
    for k in range(1, len(d)):
        if d[k] > d[k - 1]:
            ax1.annotate(
                "",
                xy=(k, d[k]),
                xytext=(k, d[k - 1]),
                arrowprops={"arrowstyle": "<->", "color": RUST},
            )
            ax1.text(k + 0.08, (d[k] + d[k - 1]) / 2, f"+{d[k] - d[k - 1]}", color=RUST)
    ax1.set_xlabel("k")
    ax1.set_ylabel(r"$d_k=\dim\ker N^k$")
    ax1.set_title("kernel chain stabilizes at n = 9")
    ax2.set_aspect("equal")
    ax2.axis("off")
    cols = [BLUE, GREEN, PURPLE, GOLD]
    for ci, s in enumerate(sizes):
        for h in range(s):
            ax2.add_patch(Rectangle((ci * 1.3, h * 1.1), 1.0, 0.9, color=cols[ci], alpha=0.25))
            ax2.text(
                ci * 1.3 + 0.5,
                h * 1.1 + 0.45,
                (rf"$N^{{{s - 1 - h}}}e_{ci + 1}$" if s - 1 - h > 1 else rf"$Ne_{ci + 1}$")
                if s - 1 - h
                else rf"$e_{ci + 1}$",
                ha="center",
                va="center",
                fontsize=11,
            )
            if h > 0:
                ax2.add_patch(
                    FancyArrowPatch(
                        (ci * 1.3 + 0.85, h * 1.1 + 0.15),
                        (ci * 1.3 + 0.85, h * 1.1 - 0.25),
                        arrowstyle="-|>",
                        color=INK,
                        mutation_scale=10,
                    )
                )
    for h in range(max(sizes)):
        ax2.text(
            -0.4, h * 1.1 + 0.45, f"ht {h + 1}", ha="right", va="center", fontsize=10, color=INK
        )
    ax2.text(-0.4, -0.5, r"$\ker N$ = first row", ha="right", fontsize=10, color=RUST)
    ax2.set_xlim(-1.8, 5.4)
    ax2.set_ylim(-0.8, 4.8)
    ax2.set_title("Young diagram: columns = Jordan chains")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-jordan-basis",
    node=NODE,
    caption="Теорема 3 на прикладі 7 × 7: A = CJC⁻¹ з цілою випадковою C виглядає «загальною» матрицею (ліворуч). Алгоритм jordan_basis (ланцюжки зверху вниз, точна арифметика) знаходить базис C′ (у центрі; стовпці — ланцюжки Nᵐ⁻¹e, …, e), у якому C′⁻¹AC′ = J (праворуч): клітини J(2)₃, J(2)₁, J(−1)₂, J(5)₁. Сам базис неоднозначний (C′ ≠ C), але форма J однозначна з точністю до порядку клітин.",
)
def jordan_basis_fig(rng: np.random.Generator) -> plt.Figure:
    import random

    blocks = [(2, 3), (2, 1), (-1, 2), (5, 1)]
    j = L.jordan_matrix(blocks)
    r = random.Random(1)
    while True:
        c = [[r.randint(-2, 2) for _ in range(7)] for _ in range(7)]
        if L.det_frac(c) != 0:
            break
    a = L.mul(L.mul(c, j), L.inverse(c))
    cb, jj = L.jordan_basis(a, [2, -1, 5])
    fig, axs = plt.subplots(1, 3, figsize=(13.5, 4.6))
    for ax, m, title in zip(
        axs, (a, cb, jj), ("A", r"$C'$ (Jordan basis)", r"$C'^{-1}AC'=J$"), strict=True
    ):
        arr = np.array(m, dtype=float)
        lim = max(1.0, np.abs(arr).max())
        ax.imshow(arr, cmap="RdBu_r", vmin=-lim, vmax=lim)
        for i in range(7):
            for k in range(7):
                v = m[i][k]
                txt = f"{v.numerator}" if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
                dark = abs(float(v)) > 0.6 * lim
                ax.text(
                    k,
                    i,
                    txt,
                    ha="center",
                    va="center",
                    fontsize=7 if len(txt) > 4 else 9,
                    color="white" if dark else INK,
                )
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_title(title)
    s = 0
    for _, m_ in blocks:
        axs[2].add_patch(Rectangle((s - 0.5, s - 0.5), m_, m_, fill=False, color=RUST, lw=2))
        s += m_
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-instability",
    node=NODE,
    caption="Жорданова форма нестійка. Власні значення J₈(0) + ε·E₈₁ — корені t⁸ = ε — лежать на колі радіуса ε^{1/8}: при ε = 10⁻¹⁶ (машинна точність) це ≈ 0,01, при ε = 10⁻⁸ — 0,1. Збурення в 16-му знаку зсуває 8-кратне власне значення в другому знаку, а сама форма стрибає з J₈(0) на діагональну. Тому жорданову форму не обчислюють у плаваючій арифметиці — замість неї Шур (унітарна тріангуляція) і SVD; праворуч — залежність радіуса від ε для n = 2, 4, 8, 16.",
)
def instability(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.0))
    _spines(ax2)
    ax1.set_aspect("equal")
    for eps, col in ((1e-16, PURPLE), (1e-12, GREEN), (1e-8, BLUE), (1e-4, RUST)):
        ev = L.perturbed_block_eigs(8, eps)
        rr = eps ** (1 / 8)
        th = np.linspace(0, 2 * math.pi, 200)
        ax1.plot(rr * np.cos(th), rr * np.sin(th), color=col, lw=0.8, ls="--")
        ax1.plot(
            ev.real,
            ev.imag,
            "o",
            color=col,
            ms=6,
            label=rf"$\varepsilon=10^{{{round(math.log10(eps))}}}$: $r={rr:.3f}$",
        )
    ax1.plot(0, 0, "*", color=INK, ms=12)
    ax1.legend(loc="upper right", fontsize=9)
    ax1.set_xlim(-0.55, 0.55)
    ax1.set_ylim(-0.55, 0.6)
    ax1.set_title(r"eigenvalues of $J_8(0)+\varepsilon E_{81}$")
    eps = np.logspace(-16, 0, 60)
    for n, col in ((2, GOLD), (4, GREEN), (8, BLUE), (16, RUST)):
        ax2.loglog(eps, eps ** (1 / n), color=col, lw=1.8, label=f"n = {n}")
    ax2.loglog(eps, eps, color=INK, lw=1, ls=":", label="diagonalizable: $\\sim\\varepsilon$")
    ax2.set_xlabel(r"$\varepsilon$")
    ax2.set_ylabel("eigenvalue shift")
    ax2.legend(loc="lower right", fontsize=9)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-phase-portraits",
    node=NODE,
    caption="Фазові портрети x′ = Jx. Ліворуч — діагональна diag(−1, −1): усі траєкторії — промені до 0 (зірковий вузол), бо кожен вектор власний. Праворуч — жорданова клітина J(−1)₂: x(t) = e^{−t}(x₁ + tx₂, x₂) — з'являється множник t, траєкторії «загинаються» і входять у 0 дотично до єдиного власного напряму (вироджений вузол). Однаковий характеристичний многочлен (t + 1)², різна геометрія — різні жорданові форми.",
)
def phase_portraits(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.0, 5.2))
    ts = np.linspace(0, 8, 300)
    starts = [(math.cos(a), math.sin(a)) for a in np.linspace(0, 2 * math.pi, 16, endpoint=False)]
    for ax, (title, jj) in zip(
        axs,
        (
            ("diag(−1, −1)", np.diag([-1.0, -1.0])),
            (r"$J(-1)$", np.array([[-1.0, 1.0], [0.0, -1.0]])),
        ),
        strict=True,
    ):
        _spines(ax)
        ax.set_aspect("equal")
        for x0 in starts:
            pts = np.array(
                [
                    L.exp_jordan_block(-1.0, 2, t) @ np.array(x0)
                    if jj[0, 1]
                    else math.exp(-t) * np.array(x0)
                    for t in ts
                ]
            )
            ax.plot(pts[:, 0], pts[:, 1], color=BLUE, lw=1.1)
            ax.plot(*x0, "o", color=BLUE, ms=3)
        if jj[0, 1]:
            ax.axhline(0, color=RUST, lw=2, label="eigen-direction")
            ax.legend(loc="upper right", fontsize=9)
        ax.plot(0, 0, "o", color=INK)
        ax.set_xlim(-1.3, 1.3)
        ax.set_ylim(-1.3, 1.3)
        ax.set_title(title)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-damping",
    node=NODE,
    caption="Задача 5: x″ + 2ζx′ + x = 0, x(0) = 1, x′(0) = 0. При ζ = 1 матриця системи [[0, 1], [−1, −2]] має подвійний корінь −1 і один власний напрям — вона подібна J(−1)₂, і розв'язок (1 + t)e^{−t} містить множник t з exp(tJ). Критичне згасання — межа між коливаннями (ζ < 1, комплексні корені) і повільним аперіодичним рухом (ζ > 1); праворуч — корені характеристичного рівняння зливаються в ζ = 1.",
)
def task_damping(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    for ax in (ax1, ax2):
        _spines(ax)
    t = np.linspace(0, 10, 300)
    for z, col, lab in (
        (0.2, BLUE, "ζ = 0.2"),
        (1.0, RUST, "ζ = 1 (Jordan)"),
        (3.0, GREEN, "ζ = 3"),
    ):
        ax1.plot(t, L.damped_solution(z, t), color=col, lw=2 if z == 1 else 1.4, label=lab)
    ax1.plot(t, (1 + t) * np.exp(-t), "o", color=RUST, ms=3, markevery=12, label=r"$(1+t)e^{-t}$")
    ax1.axhline(0, color=GREY, lw=0.8)
    ax1.legend(loc="upper right")
    ax1.set_xlabel("t")
    ax1.set_title("x(t)")
    zs = np.linspace(0, 2.5, 400)
    for z in zs[::4]:
        r = np.roots([1, 2 * z, 1])
        ax2.plot(r.real, r.imag, ".", color=RUST if abs(z - 1) < 0.02 else BLUE, ms=3)
    ax2.plot(-1, 0, "*", color=RUST, ms=14, label="ζ = 1: double root −1")
    ax2.set_aspect("equal")
    ax2.set_xlim(-5, 0.5)
    ax2.set_ylim(-1.3, 1.3)
    ax2.legend(loc="upper left", fontsize=9)
    ax2.set_title(r"roots of $s^2+2\zeta s+1$, $\zeta\in[0,2.5]$")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-recurrence",
    node=NODE,
    caption="Задача 6: aₖ = 2r·aₖ₋₁ − r²·aₖ₋₂. Супровідна матриця [[0, 1], [−r², 2r]] має подвійний корінь r і подібна J(r)₂, тож Aᵏ = C·J(r)ᵏ·C⁻¹ з J(r)ᵏ = [[rᵏ, k·rᵏ⁻¹], [0, rᵏ]] — у розв'язку aₖ = (c₁ + c₂k)rᵏ з'являється лінійний множник k. Точки — рекурентність, лінії — замкнена формула; для r = 1 послідовність арифметична.",
)
def task_recurrence(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8.4, 4.6))
    _spines(ax)
    k = np.arange(15)
    for r, col in ((1.0, BLUE), (0.8, GREEN), (-0.85, PURPLE)):
        seq = L.recurrence_double_root(r, 3.0, -1.0, 15)
        closed = (3.0 + (-1.0 / r - 3.0) * k) * r**k
        ax.plot(k, closed, color=col, lw=1.2)
        ax.plot(k, seq, "o", color=col, ms=5, label=f"r = {r}")
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set_xlabel("k")
    ax.set_ylabel(r"$a_k$")
    ax.legend(loc="lower left")
    ax.set_title(r"$a_k=(c_1+c_2k)\,r^k$")
    return fig
