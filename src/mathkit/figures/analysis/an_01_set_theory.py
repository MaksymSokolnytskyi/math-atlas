"""Гл. I Теорія множин."""

from __future__ import annotations

import itertools
from fractions import Fraction
from math import comb, factorial

import matplotlib.pyplot as plt
import numpy as np

from mathkit.core.finite_maps import Map, complement, powerset
from mathkit.figures import figure
from mathkit.viz.diagrams import map_diagram
from mathkit.viz.style import FAINT, INK, PALETTE

PAPER_CELL = "#efece4"  # «нульова» клітинка маски: світліша за чорнило, темніша за тло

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


def _venn_grid(n: int = 360) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """E = прямокутник [0,4]×[0,3], A і B — два круги. Повертає сітку й маски A, B."""
    gx, gy = np.meshgrid(np.linspace(0, 4, n), np.linspace(0, 3, n * 3 // 4))
    a = (gx - 1.55) ** 2 + (gy - 1.5) ** 2 < 1.0
    b = (gx - 2.45) ** 2 + (gy - 1.5) ** 2 < 1.0
    return gx, gy, a, b


def _venn_frame(ax: plt.Axes, gx, gy, a, b, title: str) -> None:
    ax.contour(gx, gy, a.astype(float), levels=[0.5], colors=INK, linewidths=1)
    ax.contour(gx, gy, b.astype(float), levels=[0.5], colors=INK, linewidths=1)
    ax.add_patch(plt.Rectangle((0, 0), 4, 3, fill=False, ec=INK, lw=1))
    ax.text(1.05, 1.5, "$A$", ha="center", va="center", fontsize=13)
    ax.text(2.95, 1.5, "$B$", ha="center", va="center", fontsize=13)
    ax.text(3.85, 2.75, "$E$", ha="right", va="top", fontsize=12)
    ax.set(xlim=(-0.05, 4.05), ylim=(-0.05, 3.05), aspect="equal")
    ax.axis("off")
    ax.set_title(title, fontsize=11)


def _fill(ax: plt.Axes, gx, gy, mask, color: str, alpha: float) -> None:
    ax.contourf(gx, gy, mask.astype(float), levels=[0.5, 1.5], colors=[color], alpha=alpha)


@figure(
    "an.01.01-de-morgan-venn",
    node="an.01.01",
    caption="Закони де Моргана на діаграмах Венна: «покрито хоча б одним кольором» = ∁(A∩B), «покрито обома» = ∁(A∪B).",
)
def de_morgan_venn(rng: np.random.Generator) -> plt.Figure:
    gx, gy, a, b = _venn_grid()
    ca, cb = ~a, ~b
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.6))
    blue, sepia = PALETTE[0], PALETTE[1]

    _fill(axes[0], gx, gy, ca, blue, 0.28)
    _fill(axes[0], gx, gy, cb, sepia, 0.28)
    _venn_frame(
        axes[0], gx, gy, a, b, r"інгредієнти: $\complement A$ (синє), $\complement B$ (сепія)"
    )

    _fill(axes[1], gx, gy, ca | cb, PALETTE[3], 0.35)
    _venn_frame(axes[1], gx, gy, a, b, r"$\complement(A\cap B)=\complement A\cup\complement B$")
    axes[1].text(
        2, -0.25, "хоча б один колір = все, крім лінзи", ha="center", va="top", fontsize=9.5
    )

    _fill(axes[2], gx, gy, ca & cb, PALETTE[2], 0.4)
    _venn_frame(axes[2], gx, gy, a, b, r"$\complement(A\cup B)=\complement A\cap\complement B$")
    axes[2].text(
        2, -0.25, "обидва кольори = поза обома кругами", ha="center", va="top", fontsize=9.5
    )
    fig.tight_layout()
    return fig


@figure(
    "an.01.01-shapley",
    node="an.01.01",
    caption="Значення Шеплі для ознаки 1 з n = 4: усереднення приростів по 2³ = 8 ребрах S → S∪{1} діаграми Гассе 𝔓({1,2,3,4}); кожен ярус важить 1/n.",
)
def shapley(rng: np.random.Generator) -> plt.Figure:
    n, i = 4, 1
    e = tuple(range(1, n + 1))
    layers = [
        sorted((frozenset(c) for c in itertools.combinations(e, k)), key=sorted)
        for k in range(n + 1)
    ]
    pos = {s: np.array([j - (len(layer) - 1) / 2, k]) * (1.05, 1.0)
           for k, layer in enumerate(layers) for j, s in enumerate(layer)}  # fmt: skip

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(12, 4.8), gridspec_kw={"width_ratios": [1.6, 1]})
    for s in pos:
        for x in e:
            if x not in s:
                t = s | {x}
                hot = x == i
                ax.plot(*zip(pos[s], pos[t], strict=True), color=PALETTE[1] if hot else FAINT,
                        lw=1.8 if hot else 0.6, alpha=1 if hot else 0.6, zorder=2 if hot else 1)  # fmt: skip
    for s, (x, y) in pos.items():
        has = i in s
        ax.plot(x, y, "o", ms=6, color=PALETTE[1] if has else PALETTE[0], zorder=3)
        label = r"$\emptyset$" if not s else "".join(map(str, sorted(s)))
        ax.annotate(
            label, (x, y), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=9
        )
    ax.set_title(
        r"ребра $S\to S\cup\{1\}$: внесок ознаки 1 у кожну коаліцію $S$, $1\notin S$", fontsize=11
    )
    ax.axis("off")

    ks = np.arange(n)
    counts = np.array([comb(n - 1, k) for k in ks])
    weights = np.array([factorial(k) * factorial(n - k - 1) / factorial(n) for k in ks])
    bx.bar(ks, counts, color=PALETTE[0], alpha=0.75, width=0.6)
    for k in ks:
        w = Fraction(weights[k]).limit_denominator(100)
        bx.text(k, counts[k] + 0.08, f"{counts[k]} × {w} = 1/{n}", ha="center", fontsize=9.5)
    bx.set(xticks=ks, xlabel=r"розмір коаліції $|S|$", ylabel=r"кількість $\binom{n-1}{|S|}$",
           ylim=(0, 3.8), title="кожен ярус дає однакову сумарну вагу")  # fmt: skip
    fig.tight_layout()
    return fig


@figure(
    "an.01.01-indicator-masks",
    node="an.01.01",
    caption="Частини як маски {0,1}: перетин — добуток масок (transformer attention), а IoU у сегментації — |A∩B|/|A∪B|.",
)
def indicator_masks(rng: np.random.Generator) -> plt.Figure:
    n, valid = 7, 5
    pad = np.zeros((n, n), int)
    pad[:, :valid] = 1  # ключі після 5-го токена — заповнення (padding)
    causal = np.tril(np.ones((n, n), int))  # токен бачить лише себе й попередні
    cmap = plt.matplotlib.colors.ListedColormap([PAPER_CELL, PALETTE[0]])

    fig, axes = plt.subplots(2, 3, figsize=(11, 7.4))
    for ax, m, title in zip(axes[0], (pad, causal, pad * causal),
                            (r"$\mathbf{1}_P$: padding", r"$\mathbf{1}_C$: causal",
                             r"$\mathbf{1}_{P\cap C}=\mathbf{1}_P\cdot\mathbf{1}_C$"), strict=True):  # fmt: skip
        ax.imshow(m, cmap=cmap, vmin=0, vmax=1)
        ax.set_xticks(range(n), [f"k{j}" for j in range(n)], fontsize=8)
        ax.set_yticks(range(n), [f"q{j}" for j in range(n)], fontsize=8)
        ax.set_xticks(np.arange(-0.5, n), minor=True)
        ax.set_yticks(np.arange(-0.5, n), minor=True)
        ax.grid(which="minor", color=FAINT, lw=0.5)
        ax.tick_params(which="both", length=0)
        ax.set_title(title, fontsize=11)

    gx, gy = np.meshgrid(np.linspace(-1, 1, 300), np.linspace(-1, 1, 300))
    truth = (gx / 0.75) ** 2 + (gy / 0.55) ** 2 < 1
    pred = ((gx - 0.18) / 0.65) ** 2 + ((gy + 0.08) / 0.62) ** 2 < 1
    inter, uni = truth & pred, truth | pred
    iou = inter.sum() / uni.sum()
    for ax, title in zip(
        axes[1], ("ground truth $A$ і прогноз $B$", r"$A\cap B$", r"$A\cup B$"), strict=True
    ):
        ax.contour(gx, gy, truth.astype(float), levels=[0.5], colors=PALETTE[2], linewidths=1.4)
        ax.contour(gx, gy, pred.astype(float), levels=[0.5], colors=PALETTE[1], linewidths=1.4,
                   linestyles="--")  # fmt: skip
        ax.set(aspect="equal")
        ax.axis("off")
        ax.set_title(title, fontsize=11)
    _fill(axes[1][1], gx, gy, inter, PALETTE[3], 0.35)
    _fill(axes[1][2], gx, gy, uni, PALETTE[4], 0.3)
    axes[1][2].text(
        0, -0.92, f"IoU $=|A\\cap B|/|A\\cup B|\\approx{iou:.2f}$", ha="center", fontsize=10
    )
    fig.tight_layout()
    return fig


@figure(
    "an.01.01-grid-vs-random",
    node="an.01.01",
    caption="Сітка гіперпараметрів — добуток E×F; її проєкція на важливу вісь дає лише |E| різних значень. Випадковий пошук тих самих 9 точок дає 9 (Bergstra & Bengio, 2012). Праворуч — reshape як канонічна бієкція.",
)
def grid_vs_random(rng: np.random.Generator) -> plt.Figure:
    def score(x, y):  # «важлива» вісь x, «неважлива» y
        return np.exp(-((x - 0.72) ** 2) / 0.02) + 0.08 * np.sin(6 * y)

    xs = np.linspace(0, 1, 200)
    gx, gy = np.meshgrid(xs, xs)
    grid = np.array([(x, y) for x in (1 / 6, 1 / 2, 5 / 6) for y in (1 / 6, 1 / 2, 5 / 6)])
    rand = rng.uniform(0.03, 0.97, size=(9, 2))

    fig, axes = plt.subplots(1, 3, figsize=(13, 4.4))
    for ax, pts, title in zip(axes[:2], (grid, rand), ("grid search: $3\\times3$", "random search: 9 точок"),
                              strict=True):  # fmt: skip
        ax.contourf(gx, gy, score(gx, gy), levels=12, cmap="Greys", alpha=0.35)
        ax.plot(pts[:, 0], pts[:, 1], "o", color=PALETTE[0], ms=6)
        ax.plot(pts[:, 0], np.full(len(pts), 0.0), "|", color=PALETTE[1], ms=14, mew=2)
        ax.set(
            xlim=(0, 1), ylim=(0, 1), aspect="equal", xlabel="важливий $x$", ylabel="неважливий $y$"
        )
        ax.set_title(f"{title}\nпроєкція на $x$: {len(set(np.round(pts[:, 0], 6)))} різних значень",
                     fontsize=11)  # fmt: skip

    ax = axes[2]
    rows, cols = 3, 4
    for r in range(rows):
        for c in range(cols):
            k = r * cols + c
            ax.add_patch(plt.Rectangle((c, rows - 1 - r), 1, 1, fill=False, ec=FAINT))
            ax.text(c + 0.5, rows - 0.5 - r, f"$({r},{c})$\n$\\mapsto {k}$", ha="center", va="center",
                    fontsize=9)  # fmt: skip
    centers = [(c + 0.5, rows - 0.5 - r) for r in range(rows) for c in range(cols)]
    ax.plot(*zip(*centers, strict=True), color=PALETTE[1], lw=1, alpha=0.6)
    ax.set(xlim=(-0.1, cols + 0.1), ylim=(-0.1, rows + 0.1), aspect="equal")
    ax.axis("off")
    ax.set_title(r"reshape: $\{0..2\}\times\{0..3\}\to\{0..11\}$, $(r,c)\mapsto 4r+c$", fontsize=11)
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


@figure(
    "an.01.02-map-types",
    node="an.01.02",
    caption="Ін'єкції, сюр'єкції, бієкції: зверху — стрілки між скінченними множинами, знизу — функції ℝ → ℝ і «тест горизонтальною прямою»: скільки разів пряма y = c перетинає графік — стільки прообразів має c.",
)
def map_types(rng: np.random.Generator) -> plt.Figure:
    diagrams = [
        ("ні те, ні те", Map.of({1: "a", 2: "a", 3: "b"}, [1, 2, 3], ["a", "b", "c"])),
        ("ін'єкція", Map.of({1: "a", 2: "c"}, [1, 2], ["a", "b", "c"])),
        ("сюр'єкція", Map.of({1: "a", 2: "b", 3: "b"}, [1, 2, 3], ["a", "b"])),
        ("бієкція", Map.of({1: "b", 2: "c", 3: "a"}, [1, 2, 3], ["a", "b", "c"])),
    ]
    graphs = [
        (r"$\sin x$", np.sin, (-7, 7), [(0.5, PALETTE[1]), (1.5, PALETTE[3])]),
        (r"$e^x$", np.exp, (-2.5, 1.6), [(-0.6, PALETTE[3]), (2.0, PALETTE[1])]),
        (r"$x^3-3x$", lambda x: x**3 - 3 * x, (-2.3, 2.3), [(1.0, PALETTE[1]), (4.0, PALETTE[1])]),
        (r"$x^3$", lambda x: x**3, (-1.8, 1.8), [(2.0, PALETTE[1]), (-3.0, PALETTE[1])]),
    ]
    fig, axes = plt.subplots(2, 4, figsize=(13, 6.6), gridspec_kw={"height_ratios": [1.1, 1]})
    for ax, (title, f) in zip(axes[0], diagrams, strict=True):
        flags = f"inj={'так' if f.injective else 'ні'}, sur={'так' if f.surjective else 'ні'}"
        map_diagram(ax, f, title=f"{title}\n{flags}")
    for ax, (label, fn, (lo, hi), lines) in zip(axes[1], graphs, strict=True):
        x = np.linspace(lo, hi, 600)
        y = fn(x)
        ax.plot(x, y, color=INK, lw=1.4)
        for c, color in lines:
            ax.axhline(c, color=color, lw=1, ls="--")
            roots = x[:-1][np.diff(np.sign(y - c)) != 0]
            ax.plot(roots, np.full(len(roots), c), "o", color=color, ms=5)
            ax.text(hi, c, f"  {len(roots)}", va="center", color=color, fontsize=10)
        ax.axhline(0, color=FAINT, lw=0.6)
        ax.set_title(label + r": $\mathbb{R}\to\mathbb{R}$", fontsize=11)
        ax.set_ylim(-4.5, 4.5)
    fig.tight_layout()
    return fig
