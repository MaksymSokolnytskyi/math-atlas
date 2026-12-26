"""Гл. 8 §2 Вінберга (с. 346–353) — тензорна алгебра: тензорні діаграми згорток (приклади 2–5),
коваріантні й контраваріантні координати, спуск індексу в евклідовому просторі (приклад 10),
слова як базис T(V) (33), сигнатура шляху й площа Леві."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import FancyBboxPatch, Polygon

from mathkit.core import tensors as T
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.08.02"
GREY = "#bbbbbb"


def _box(ax, x, y, name, color):
    ax.add_patch(
        FancyBboxPatch(
            (x - 0.28, y - 0.24),
            0.56,
            0.48,
            boxstyle="round,pad=0.02,rounding_size=0.12",
            fc=color,
            ec="none",
            zorder=3,
        )
    )
    ax.text(x, y, name, color="white", ha="center", va="center", fontsize=13, zorder=4)


def _leg(ax, xs, ys, color=INK):
    ax.plot(xs, ys, color=color, lw=2, solid_capstyle="round", zorder=1)


@figure(
    f"{NODE}-diagrams",
    node=NODE,
    caption="Тензори як коробки з лініями: лінія вгору — верхній індекс (множник V), лінія вниз — нижній (множник V*). Згортка з'єднує лінію вгору з лінією вниз (руде). Приклади 2–5 Вінберга: слід tr 𝒜, образ 𝒜x, добуток 𝒜ℬ, число α(x, y). Вільні лінії, що лишилися, показують тип результату.",
)
def diagrams(rng):
    fig, axes = plt.subplots(1, 5, figsize=(11.4, 3.1), layout="constrained")
    for ax in axes:
        ax.set(xlim=(-1.1, 1.1), ylim=(-1.5, 1.7), aspect="equal")
        ax.axis("off")
    a = axes[0]
    _leg(a, [0, 0], [0.2, 1.0])
    _leg(a, [0, 0], [-0.2, -1.0])
    a.text(0.12, 0.85, "$i$")
    a.text(0.12, -0.95, "$j$")
    _box(a, 0, 0, r"$\mathcal{A}$", BLUE)
    a.set_title(r"$\mathcal{A}^i_j$: type $(1,1)$")
    a = axes[1]
    s = np.linspace(0, math.pi, 40)
    _leg(a, 0.35 - 0.35 * np.cos(s), 0.2 + 0.55 * np.sin(s), RUST)
    _leg(a, 0.35 - 0.35 * np.cos(s), -0.2 - 0.55 * np.sin(s), RUST)
    _leg(a, [0.7, 0.7], [-0.2, 0.2], RUST)
    _box(a, 0, 0, r"$\mathcal{A}$", BLUE)
    a.set_title(r"$\mathcal{A}^k_k=\mathrm{tr}\,\mathcal{A}$")
    a = axes[2]
    _leg(a, [0, 0], [0.5, 1.4])
    _leg(a, [0, 0], [-0.6, 0.5], RUST)
    _box(a, 0, 0.5, r"$\mathcal{A}$", BLUE)
    _box(a, 0, -0.6, "$x$", GREEN)
    a.set_title(r"$\mathcal{A}^i_jx^j=(\mathcal{A}x)^i$")
    a = axes[3]
    _leg(a, [0, 0], [0.5, 1.4])
    _leg(a, [0, 0], [-0.6, 0.5], RUST)
    _leg(a, [0, 0], [-0.6, -1.4])
    _box(a, 0, 0.5, r"$\mathcal{A}$", BLUE)
    _box(a, 0, -0.6, r"$\mathcal{B}$", PURPLE)
    a.set_title(r"$\mathcal{A}^i_j\mathcal{B}^j_k=(\mathcal{A}\mathcal{B})^i_k$")
    a = axes[4]
    for x in (-0.5, 0.5):
        _leg(a, [x, x * 0.3], [-0.6, 0.5], RUST)
    _box(a, 0, 0.55, r"$\alpha$", GOLD)
    _box(a, -0.5, -0.6, "$x$", GREEN)
    _box(a, 0.5, -0.6, "$y$", GREEN)
    a.set_title(r"$\alpha_{ij}x^iy^j=\alpha(x,y)$")
    return fig


@figure(
    f"{NODE}-variance",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Чому індекси бувають верхні й нижні. Ліворуч вектор x (руде) нерухомий, а базис змінюється: коли e₁ довшає, координата x¹ меншає — контраваріантно, через C⁻¹. Праворуч лінійна функція α зображена лініями рівня α = 0, 1, 2, …; її координата α₁ = α(e₁) — це кількість ліній, які перетинає e₁, і вона росте разом з e₁ — коваріантно, через C. Добутки x¹α₁ + x²α₂ = α(x) не змінюються.",
)
def variance(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 4.6), layout="constrained")
    x = np.array([2.0, 1.6])
    al = np.array([1.0, 0.5])
    n = 56

    def update(k):
        s = 0.5 - 0.5 * math.cos(2 * math.pi * k / n)
        c = np.array([[1 + 0.9 * s, 0.0 + 0.35 * s], [0.25 * s, 1.0]])
        xi, ai = np.linalg.solve(c, x), al @ c
        for ax in axes:
            ax.clear()
            ax.set(xlim=(-0.6, 3.1), ylim=(-0.6, 2.7), aspect="equal")
            ax.axis("off")
        a, b = axes
        for m in range(-4, 7):
            a.plot(*(np.outer(c[:, 0], [-6, 6]) + m * c[:, 1:2]), color=GREY, lw=0.6)
            a.plot(*(np.outer(c[:, 1], [-6, 6]) + m * c[:, 0:1]), color=GREY, lw=0.6)
            y = np.array([-1.0, 3.0])
            b.plot((m - al[1] * y) / al[0], y, color=PURPLE, lw=1.1, alpha=0.6)
        for ax in axes:
            for v, col, nm in ((c[:, 0], BLUE, "$e_1$"), (c[:, 1], GREEN, "$e_2$")):
                ax.annotate("", v, (0, 0), arrowprops={"arrowstyle": "-|>", "color": col, "lw": 2})
                ax.text(*(v * 1.08 - [0, 0.14]), nm, color=col, fontsize=12)
        p = xi[0] * c[:, 0]
        a.plot([0, p[0], x[0]], [0, p[1], x[1]], color=RUST, ls=":", lw=1.4)
        a.annotate("", x, (0, 0), arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2.4})
        a.text(*(x + 0.08), "$x$", color=RUST, fontsize=13)
        a.set_title(rf"$x^1={xi[0]:.2f}$,  $x^2={xi[1]:.2f}$")
        b.set_title(
            rf"$\alpha_1={ai[0]:.2f}$,  $\alpha_2={ai[1]:.2f}$,  $x^i\alpha_i={xi @ ai:.2f}$"
        )
        return ()

    return FuncAnimation(fig, update, frames=n)


@figure(
    f"{NODE}-lowering",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Спуск індексу (приклад 10). Еліпс — одиничне коло скалярного множення g у неортонормованих координатах. Вектору u (руде) відповідає функція α(x) = (x, u); зображено її лінії рівня 0 і 1 (фіолетові). Коли u пробігає еліпс, лінія α = 1 дотикається до нього в кінці u, а лінія α = 0 — ортогональне доповнення до u, хоча на око кут не прямий. Числа u_j = g_jk u^k відрізняються від u^k.",
)
def lowering(rng):
    fig, ax = plt.subplots(figsize=(5.8, 5.4), layout="constrained")
    g = np.array([[1.0, 0.45], [0.45, 0.6]])
    w, q = np.linalg.eigh(g)
    root = q @ np.diag(w**-0.5) @ q.T
    th = np.linspace(0, 2 * math.pi, 200)
    ell = root @ np.stack([np.cos(th), np.sin(th)])
    n = 60

    def update(k):
        ax.clear()
        t = 2 * math.pi * k / n
        u = root @ [math.cos(t), math.sin(t)]
        low = T.lower(u, 1, g)
        d = np.array([-low[1], low[0]]) / np.linalg.norm(low)
        ax.plot(*ell, color=BLUE, lw=1.8)
        for base, a in ((0 * u, 0.55), (u, 1.0)):
            ax.plot(*(base[:, None] + np.outer(d, [-4, 4])), color=PURPLE, lw=1.6, alpha=a)
        ax.annotate("", u, (0, 0), arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2.4})
        ax.axhline(0, color=GREY, lw=0.7)
        ax.axvline(0, color=GREY, lw=0.7)
        ax.set(xlim=(-2.1, 2.1), ylim=(-2.1, 2.1), aspect="equal", xticks=[], yticks=[])
        ax.spines[:].set_visible(False)
        ax.set_title(
            rf"$u^k=({u[0]:.2f},\,{u[1]:.2f})$    $u_j=({low[0]:.2f},\,{low[1]:.2f})$", fontsize=12
        )
        return ()

    return FuncAnimation(fig, update, frames=n)


@figure(
    f"{NODE}-words",
    node=NODE,
    caption="Базис тензорної алгебри T(V) при dim V = 2 — усі слова з літер e₁, e₂. На рівні p стоїть базис T^p(V), їх 2^p. Множення дописує слова одне до одного, тож степені додаються; порядок літер важить, і e₁e₂ ≠ e₂e₁. Порожнє слово — одиниця 1 ∈ K = T⁰(V).",
)
def words(rng):
    fig, ax = plt.subplots(figsize=(9.6, 3.9), layout="constrained")
    depth = 3
    pos = {(): (0.5, 0.0)}
    for p in range(1, depth + 1):
        for k in range(2**p):
            w = tuple((k >> (p - 1 - i)) & 1 for i in range(p))
            pos[w] = ((k + 0.5) / 2**p, -float(p))
            x0, y0 = pos[w[:-1]]
            col = (BLUE, RUST)[w[-1]]
            ax.plot([x0, pos[w][0]], [y0, pos[w][1]], color=col, lw=1.6, alpha=0.6, zorder=1)
    for w, (x, y) in pos.items():
        name = "$1$" if not w else "$" + "".join(f"e_{i + 1}" for i in w) + "$"
        ax.text(
            x,
            y,
            name,
            ha="center",
            va="center",
            fontsize=12 if len(w) < 3 else 10.5,
            bbox={"boxstyle": "round,pad=0.25", "fc": "#fbfaf5", "ec": GREY, "lw": 0.8},
            zorder=3,
        )
    for p in range(depth + 1):
        ax.text(1.03, -p, rf"$T^{p}(V)$, dim ${2**p}$", va="center", fontsize=11, color=INK)
    ax.set(xlim=(0, 1.2), ylim=(-3.4, 0.4))
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-signature",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Сигнатура шляху — елемент (доповненої) тензорної алгебри. Перший рівень S₁, S₂ — приріст шляху, другий рівень S_ij = ∬_{s<t} dx_i dx_j. Симетрична частина другого рівня нічого нового не дає, бо S₁₂ + S₂₁ = S₁S₂. Антисиметрична — площа Леві ½(S₁₂ − S₂₁), орієнтована площа між шляхом і хордою (зафарбовано). Вона розрізняє шляхи з однаковими кінцями.",
)
def signature(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.8, 4.2), width_ratios=(1.25, 1), layout="constrained"
    )
    t = np.linspace(0, 1, 71)
    pts = np.stack([2.6 * t + 0.35 * np.sin(7 * t), 1.1 * np.sin(4.6 * t) + 0.5 * t], 1)
    sig = [T.signature(pts[: k + 1], 2) for k in range(len(t))]
    keys = [(0,), (1,), (0, 0), (0, 1), (1, 0), (1, 1)]
    names = ["$S_1$", "$S_2$", "$S_{11}$", "$S_{12}$", "$S_{21}$", "$S_{22}$"]
    top = max(abs(s.get(w, 0)) for s in sig for w in keys) * 1.1

    def update(k):
        k = min(k + 1, len(t) - 1)
        a.clear()
        b.clear()
        a.add_patch(Polygon(pts[: k + 1], closed=True, fc=GOLD, alpha=0.3, lw=0))
        a.plot(*pts.T, color=GREY, lw=1)
        a.plot(*pts[: k + 1].T, color=BLUE, lw=2.2)
        a.plot(*pts[[0, k]].T, color=RUST, lw=1.4, ls="--")
        a.plot(*pts[k], "o", color=BLUE, ms=6)
        a.set(xlim=(-0.2, 3.1), ylim=(-1.0, 1.6), aspect="equal", xticks=[], yticks=[])
        s = sig[k]
        area = 0.5 * (s.get((0, 1), 0) - s.get((1, 0), 0))
        a.set_title(rf"Levy area $\frac{{1}}{{2}}(S_{{12}}-S_{{21}})={area:.2f}$")
        b.bar(names, [s.get(w, 0) for w in keys], color=[BLUE] * 2 + [GREY, GOLD, GOLD, GREY])
        b.axhline(0, color=INK, lw=0.8)
        b.set(ylim=(-top, top), title="levels 1 and 2")
        b.spines[["top", "right"]].set_visible(False)
        a.spines[:].set_visible(False)
        return ()

    return FuncAnimation(fig, update, frames=len(t) + 8)
