"""Гл. I Теорія множин."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np

from mathkit.core.finite_maps import Map, complement, powerset
from mathkit.figures import figure
from mathkit.viz.diagrams import map_diagram
from mathkit.viz.style import FAINT, INK, PALETTE

# ── §1 Множини. Елементарні операції ──────────────────────────────────────────


def _set_label(s: frozenset) -> str:
    return r"$\emptyset$" if not s else "$\\{" + ",".join(sorted(s)) + "\\}$"


@figure(
    "an.01.01-powerset-cube",
    node="an.01.01",
    caption="𝔓({a,b,c}) як куб: ребро = додати один елемент. Доповнення — центральна симетрія, що перевертає ⊂ у ⊃.",
)
def powerset_cube(rng: np.random.Generator) -> plt.Figure:
    e = ("a", "b", "c")
    # Діаграма Гассе: висота = |A|, зсув убік = сума зсувів елементів. Вершина = індикатор
    # (1_A(a), 1_A(b), 1_A(c)) ∈ {0,1}³ — та сама бієкція 𝔓(E) ≅ {0,1}^E. Доповнення A ↦ E∖A
    # тоді — рівно центральна симетрія відносно (0, 3/2): x ↦ −x, |A| ↦ 3 − |A|.
    shift = {"a": -1.2, "b": 0.0, "c": 1.2}
    pos = {s: np.array([sum(shift[x] for x in s), float(len(s))]) for s in powerset(e)}
    a, comp_a = frozenset("a"), complement("a", e)

    fig, ax = plt.subplots(figsize=(5.6, 5.6))
    for s, t in itertools.combinations(powerset(e), 2):
        if s < t and len(t) == len(s) + 1:
            (x0, y0), (x1, y1) = pos[s], pos[t]
            ax.plot([x0, x1], [y0, y1], color=FAINT, lw=1, zorder=1)
    for s, (x, y) in pos.items():
        color = PALETTE[1] if s == a else PALETTE[0] if s == comp_a else INK
        ax.plot([x], [y], "o", color=color, ms=8 if color != INK else 5, zorder=3)
        dx = -12 if x < 0 else 12 if x > 0 else 14
        ax.annotate(_set_label(s), (x, y), xytext=(dx, -4), textcoords="offset points",
                    ha="right" if x < 0 else "left", color=color)  # fmt: skip
    center = pos[frozenset(e)] / 2
    ax.annotate("", pos[comp_a], pos[a], arrowprops={"arrowstyle": "<->", "color": PALETTE[3],
                "lw": 1.1, "ls": "--", "shrinkA": 7, "shrinkB": 7})  # fmt: skip
    ax.plot(*center, "x", color=PALETTE[3], ms=7)
    ax.text(center[0] + 0.15, center[1] - 0.3, r"$\complement$", color=PALETTE[3], fontsize=13)
    ax.set_title(r"$\mathfrak{P}(\{a,b,c\})$: $2^3=8$ частин, ребра — включення $\subset$", pad=14)
    ax.set(aspect="equal", xlim=(-2.2, 2.2), ylim=(-0.4, 3.4))
    ax.axis("off")
    fig.tight_layout()
    return fig


# ── §2 Відображення. Функції ──────────────────────────────────────────────────


@figure(
    "an.01.02-image-preimage",
    node="an.01.02",
    caption="Три місця, де образ і прообраз не «обертаються» один в одного, і чому.",
)
def image_preimage(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.6))
    hi, lo, out = PALETTE[1], PALETTE[0], PALETTE[3]

    # (а) стала f: A ∩ B = ∅, але f(A) ∩ f(B) = {b}
    const = Map.of(lambda x: "b", ["1", "2"], ["b", "c"])
    map_diagram(axes[0], const, highlight_domain={"1": hi, "2": lo}, highlight_codomain={"b": out},
                title="(а) $f(A\\cap B)\\subsetneq f(A)\\cap f(B)$")  # fmt: skip
    axes[0].text(1.1, -2.1, "$A=\\{1\\},\\ B=\\{2\\}$:  $f(A\\cap B)=\\emptyset$,  $f(A)\\cap f(B)=\\{b\\}$",
                 ha="center", fontsize=9.5)  # fmt: skip

    # (б) не ін'єктивне: f⁻¹(f(A)) ⊋ A
    sq = Map.of(lambda x: x * x, [-2, -1, 0, 1, 2], [0, 1, 4])
    map_diagram(axes[1], sq, domain_order=[2, 1, 0, -1, -2], codomain_order=[4, 1, 0],
                highlight_domain={2: hi, -2: out}, highlight_codomain={4: out},
                title="(б) $f^{-1}(f(A))\\supsetneq A$, $f(x)=x^2$")  # fmt: skip
    axes[1].text(1.1, -3.3, "$A=\\{2\\}$:  $f(A)=\\{4\\}$,  $f^{-1}(f(A))=\\{-2,2\\}$",
                 ha="center", fontsize=9.5)  # fmt: skip

    # (в) не сюр'єктивне: f(f⁻¹(B)) = B ∩ f(E) ⊊ B
    inc = Map.of({"x": "p", "y": "q"}, ["x", "y"], ["p", "q", "r"])
    map_diagram(axes[2], inc, highlight_domain={"x": hi}, highlight_codomain={"p": hi, "r": out},
                title="(в) $f(f^{-1}(B))=B\\cap f(E)\\subsetneq B$")  # fmt: skip
    axes[2].text(1.1, -2.6, "$B=\\{p,r\\}$:  $f^{-1}(B)=\\{x\\}$,  $f(f^{-1}(B))=\\{p\\}$",
                 ha="center", fontsize=9.5)  # fmt: skip
    fig.tight_layout()
    return fig


@figure(
    "an.01.02-decision-regions",
    node="an.01.02",
    caption="Класифікатор f: ℝ² → {0,1,2}. Області рішень — прообрази f⁻¹({k}); вони утворюють розбиття, бо прообраз зберігає ∪, ∩, ∁.",
)
def decision_regions(rng: np.random.Generator) -> plt.Figure:
    # f(x) = argmax_k (W x + b)_k — найпростіша «нейромережа»: лінійний шар + argmax.
    w = np.array([[1.0, 0.2], [-0.6, 1.0], [-0.5, -1.1]])
    b = np.array([0.0, 0.3, 0.1])
    xs = np.linspace(-3, 3, 400)
    gx, gy = np.meshgrid(xs, xs)
    labels = np.argmax(np.einsum("kd,dij->kij", w, np.stack([gx, gy])) + b[:, None, None], axis=0)

    fig, ax = plt.subplots(figsize=(5.4, 5.0))
    cmap = plt.matplotlib.colors.ListedColormap([PALETTE[0], PALETTE[1], PALETTE[2]])
    ax.contourf(gx, gy, labels, levels=[-0.5, 0.5, 1.5, 2.5], cmap=cmap, alpha=0.22)
    ax.contour(gx, gy, labels, levels=[0.5, 1.5], colors=INK, linewidths=0.8)
    for k, (x, y) in enumerate([(2.0, -0.3), (-1.2, 2.0), (-1.0, -2.2)]):
        ax.text(x, y, f"$f^{{-1}}(\\{{{k}\\}})$", ha="center", color=PALETTE[k], fontsize=12)
    ax.set(xlim=(-3, 3), ylim=(-3, 3), aspect="equal", xlabel="$x_1$", ylabel="$x_2$",
           title=r"$f(x)=\arg\max_k\,(Wx+b)_k$")  # fmt: skip
    fig.tight_layout()
    return fig
