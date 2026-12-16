"""Гл. 2 §5 Вінберга — застосування визначників: геометрія формул Крамера, задача 2 (три площини),
окаймляючі мінори (задача 4), цілі матриці з цілою оберненою (задача 3) як ґратки."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon, Rectangle

from mathkit.core import determinants as D
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.02.05"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _arrow(ax, v, col, label, origin=(0, 0)):
    ax.annotate(
        "",
        xy=(origin[0] + v[0], origin[1] + v[1]),
        xytext=origin,
        arrowprops={"arrowstyle": "-|>", "color": col, "lw": 2},
    )
    ax.text(origin[0] + v[0] * 1.05, origin[1] + v[1] * 1.05 + 0.1, label, color=col, fontsize=12)


def _para(ax, u, v, col, alpha=0.22):
    ax.add_patch(Polygon([[0, 0], u, np.add(u, v), v], fc=col, ec=col, alpha=alpha, lw=1.2))


@figure(
    f"{NODE}-cramer",
    node=NODE,
    caption="Формули Крамера геометрично (n = 2). Нехай b = x₁a₁ + x₂a₂. Тоді det(b, a₂) = x₁·det(a₁, a₂): від b можна відняти x₂a₂ (зсув уздовж a₂, площа не змінюється), і лишається x₁a₁. Отже x₁ — відношення площ: паралелограм на (b, a₂) (червоний) до паралелограма на (a₁, a₂) (синій). Аналогічно x₂.",
)
def cramer(rng: np.random.Generator) -> plt.Figure:
    a1, a2 = np.array([2.0, 0.4]), np.array([0.6, 1.5])
    x = np.array([1.4, 0.8])
    b = x[0] * a1 + x[1] * a2
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4))
    for ax, k in zip(axes, (0, 1), strict=True):
        _para(ax, a1, a2, BLUE)
        cols = [a1, a2]
        cols[k] = b
        _para(ax, cols[0], cols[1], RUST)
        _arrow(ax, a1, BLUE, "$a_1$")
        _arrow(ax, a2, BLUE, "$a_2$")
        _arrow(ax, b, RUST, "$b$")
        other = a2 if k == 0 else a1
        own = a1 if k == 0 else a2
        ax.plot(*np.c_[own, x[k] * own], color=BLUE, ls="--", lw=1)
        ax.plot(*np.c_[b, b - x[1 - k] * other], color=INK, ls=":", lw=1.2)
        num = np.linalg.det(np.array(cols).T)
        den = np.linalg.det(np.array([a1, a2]).T)
        ax.set_title(
            rf"$x_{k + 1}$ = det$A_{k + 1}$ / det$A$ = {num:.2f} / {den:.2f} = {num / den:.2f}"
        )
        ax.set(xlim=(-0.3, 4.6), ylim=(-0.3, 3.2), aspect="equal")
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-planes",
    node=NODE,
    caption="Задача 2: коли det A = det A₁ = det A₂ = det A₃ = 0, формули Крамера нічого не кажуть. Зліва: x + y + z = 1, 2, 3 — три паралельні площини, система несумісна. Справа: x + y + z = 1 тричі — площини збігаються, розв'язків нескінченно багато. Усі чотири визначники нульові в обох випадках, бо всі стовпці пропорційні.",
)
def planes(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(10, 4.4))
    u, v = np.meshgrid(np.linspace(-1, 2, 6), np.linspace(-1, 2, 6))
    for k, (rhs, title) in enumerate(
        (((1, 2, 3), "b = (1, 2, 3): несумісна"), ((1, 1, 1), "b = (1, 1, 1): площина розв'язків"))
    ):
        ax = fig.add_subplot(1, 2, k + 1, projection="3d")
        for c, col in zip(rhs, (BLUE, RUST, GREEN), strict=True):
            ax.plot_surface(u, v, c - u - v, color=col, alpha=0.3 if k == 0 else 0.25, lw=0)
        ax.set_title(title)
        ax.view_init(18, 35)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_zticks([])
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-bordering",
    node=NODE,
    caption="Задача 4: метод окаймляючих мінорів для матриці 4 × 5 рангу 3. Починаємо з ненульового елемента й нарощуємо мінор на один рядок і один стовпець, поки є ненульовий окаймляючий мінор. Коли всі окаймляючі мінори нульові, ранг дорівнює порядку поточного мінору. Перебираються лише окаймлення, а не всі мінори.",
)
def bordering(rng: np.random.Generator) -> plt.Figure:
    a = [[0, 2, 1, 3, 1], [1, 1, 0, 2, 2], [1, 3, 1, 5, 3], [2, 0, 1, 1, 0]]
    r, chain = D.bordering_rank(a)
    fig, axes = plt.subplots(1, len(chain), figsize=(4 * len(chain), 3.6))
    m, n = len(a), len(a[0])
    cols_c = [BLUE, GREEN, RUST, PURPLE]
    for ax, (rows, cols), col in zip(axes, chain, cols_c, strict=False):
        for i, j in itertools.product(range(m), range(n)):
            fc = "white"
            if i in rows and j in cols:
                fc = col
            ax.add_patch(
                Rectangle(
                    (j, -i), 1, -1, fc=fc, alpha=0.35 if fc != "white" else 1, ec="#bbbbbb", lw=0.6
                )
            )
            ax.text(j + 0.5, -i - 0.5, str(a[i][j]), ha="center", va="center", fontsize=12)
        k = len(rows)
        val = D.det_gauss([[a[i][j] for j in cols] for i in rows])
        ax.set_title(f"мінор порядку {k}: {val}", fontsize=11)
        ax.set(xlim=(0, n), ylim=(-m, 0), aspect="equal")
        ax.axis("off")
    fig.suptitle(f"усі окаймлення останнього мінору нульові, тож rk A = {r}", fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    return fig


@figure(
    f"{NODE}-lattice",
    node=NODE,
    caption="Задача 3 як геометрія ґраток. Ціла матриця A переводить ґратку ℤ² у підґратку AZ², площа фундаментального паралелограма якої |det A|. Зліва det A = 1: AZ² = ℤ² (кожна ціла точка — образ цілої), тож A⁻¹ ціла. Справа det A = 2: образ — лише половина цілих точок (індекс 2), і A⁻¹ переводить решту в нецілі. Унімодулярні матриці — це заміни базису ґратки (кристалографія, LLL-редукція, теорія чисел).",
)
def lattice(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.8))
    pts = np.array(list(itertools.product(range(-4, 5), repeat=2)))
    for ax, a in zip(axes, (np.array([[2, 1], [1, 1]]), np.array([[2, 0], [1, 1]])), strict=True):
        img = pts @ a.T
        ax.plot(*pts.T, ".", color="#bbbbbb", ms=6)
        ax.plot(*img.T, "o", color=BLUE, ms=5, mfc="none")
        _para(ax, a[:, 0], a[:, 1], RUST, alpha=0.3)
        _arrow(ax, a[:, 0], RUST, "$Ae_1$")
        _arrow(ax, a[:, 1], RUST, "$Ae_2$")
        d = round(np.linalg.det(a))
        ax.set_title(f"det A = {d}: " + ("AZ² = Z²" if abs(d) == 1 else f"індекс {abs(d)}"))
        ax.set(xlim=(-3.5, 3.5), ylim=(-3.5, 3.5), aspect="equal")
        _spines(ax)
    fig.tight_layout()
    return fig
