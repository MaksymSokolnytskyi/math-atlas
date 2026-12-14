"""Гл. I §3 — відношення еквівалентності й фактормножини: теорія, доведення, застосування."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap
from matplotlib.patches import Ellipse, FancyArrowPatch, Polygon

from mathkit.core import groups
from mathkit.core.relations import Relation, UnionFind, partitions
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.01.03"
CELL = ListedColormap(["#efece4", INK])
OK, NO = r"$\checkmark$", r"$\times$"


def _arrow(ax, a, b, color=FAINT, rad=0.0, lw=1.0, style="-|>", scale=9, shrink=5):
    ax.add_patch(
        FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=scale, shrinkA=shrink,
                        shrinkB=shrink, color=color, lw=lw, connectionstyle=f"arc3,rad={rad}")
    )  # fmt: skip


# ── Розбір: відношення як частина E × E ─────────────────────────────────────


@figure(
    f"{NODE}-relation-matrices",
    node=NODE,
    caption="Відношення на E = {0,…,11} як частина E × E (чорна клітинка (x, y) — пара в R). Рефлексивність — уся діагональ, симетричність — дзеркальність відносно неї. Еквівалентність після перестановки елементів за класами стає блочно-діагональною.",
)
def relation_matrices(rng: np.random.Generator) -> plt.Figure:
    n = 12
    u = range(n)
    mod3 = Relation.of(lambda x, y: (x - y) % 3 == 0, u)
    order = sorted(u, key=lambda x: (x % 3, x))
    cases = [
        ("$x = y$", Relation.of(lambda x, y: x == y, u), list(u)),
        (r"$x \equiv y \ (\mathrm{mod}\ 3)$", mod3, list(u)),
        ("те саме, елементи\nвпорядковано за класами", mod3, order),
        (r"$x \leq y$", Relation.of(lambda x, y: x <= y, u), list(u)),
        (r"$|x - y| \leq 2$", Relation.of(lambda x, y: abs(x - y) <= 2, u), list(u)),
    ]
    fig, axes = plt.subplots(1, 5, figsize=(15, 3.9))
    for ax, (title, r, ordr) in zip(axes, cases, strict=True):
        m = np.array([[r(x, y) for y in ordr] for x in ordr], dtype=int)
        ax.imshow(m, cmap=CELL, vmin=0, vmax=1)
        ax.set_xticks(range(n), ordr, fontsize=7)
        ax.set_yticks(range(n), ordr, fontsize=7)
        ax.tick_params(length=0)
        for s in ax.spines.values():
            s.set_visible(False)
        marks = [OK if ok else NO for ok in (r.reflexive(), r.symmetric(), r.transitive())]
        ax.set_title(title, fontsize=11)
        ax.set_xlabel(f"рефл. {marks[0]}  сим. {marks[1]}  тр. {marks[2]}", fontsize=10)
        if ordr != list(u):
            for k in (4, 8):
                ax.axhline(k - 0.5, color=PALETTE[1], lw=1.2)
                ax.axvline(k - 0.5, color=PALETTE[1], lw=1.2)
    fig.tight_layout(w_pad=1.5)
    return fig


# ── Доведення теореми с. 18 крок за кроком ────────────────────────────────────


@figure(
    f"{NODE}-classes-proof",
    node=NODE,
    caption="Доведення теореми «два класи або збігаються, або не перетинаються» у трьох кадрах: спільна точка x; будь-яке y ∈ A через a і x потрапляє в ẋ (транзитивність); отже A = ẋ = B.",
)
def classes_proof(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.2))
    a, b, x, y = (-0.9, 0.25), (0.9, 0.25), (0.0, -0.05), (-1.35, -0.45)
    for ax in axes:
        ax.set(xlim=(-2.2, 2.2), ylim=(-1.4, 1.4), aspect="equal")
        ax.axis("off")

    def blobs(ax, merged=False):
        if merged:
            ax.add_patch(
                Ellipse((0, 0), 3.9, 2.1, fc=PALETTE[2], alpha=0.15, ec=PALETTE[2], lw=1.4)
            )
            return
        ax.add_patch(
            Ellipse((-0.65, 0), 2.3, 1.9, fc=PALETTE[0], alpha=0.12, ec=PALETTE[0], lw=1.4)
        )
        ax.add_patch(Ellipse((0.65, 0), 2.3, 1.9, fc=PALETTE[1], alpha=0.12, ec=PALETTE[1], lw=1.4))
        ax.text(-1.75, 0.95, "$A = \\dot a$", color=PALETTE[0], fontsize=13)
        ax.text(1.2, 0.95, "$B = \\dot b$", color=PALETTE[1], fontsize=13)

    def pts(ax, names):
        for (px, py), nm in zip((a, b, x, y), "abxy", strict=True):
            if nm in names:
                ax.plot(px, py, "o", color=INK, ms=6, zorder=3)
                ax.text(px + 0.08, py + 0.1, f"${nm}$", fontsize=13)

    ax = axes[0]
    blobs(ax)
    pts(ax, "abx")
    ax.set_title("1. Нехай класи мають спільну точку $x$", fontsize=11)

    ax = axes[1]
    blobs(ax)
    pts(ax, "abxy")
    _arrow(ax, y, a, PALETTE[0], rad=-0.3, lw=1.6, style="<|-|>")
    _arrow(ax, a, x, PALETTE[0], rad=-0.3, lw=1.6, style="<|-|>")
    _arrow(ax, x, b, PALETTE[1], rad=-0.3, lw=1.6, style="<|-|>")
    ax.text(0, -1.25, r"$y \sim a,\ a \sim x \ \Rightarrow\ y \sim x$" "\n(c) транзитивність",
            ha="center", fontsize=11)  # fmt: skip
    ax.set_title("2. Будь-яке $y \\in A$ лежить в $\\dot x$", fontsize=11)

    ax = axes[2]
    blobs(ax, merged=True)
    pts(ax, "abxy")
    ax.text(0, 1.18, r"$A = \dot x = B$", ha="center", fontsize=14, color=PALETTE[2])
    ax.set_title("3. Так само $B = \\dot x$, отже $A = B$", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-partitions",
    node=NODE,
    caption="Усі 15 розбиттів чотириелементної множини — і, отже, усі 15 відношень еквівалентності на ній (B₄ = 15, число Белла). Кожна рамка — один клас.",
)
def all_partitions(rng: np.random.Generator) -> plt.Figure:
    pos = {0: (0, 1), 1: (1, 1), 2: (0, 0), 3: (1, 0)}
    parts = sorted(partitions(range(4)), key=lambda p: (len(p), sorted(map(sorted, p))))
    fig, axes = plt.subplots(3, 5, figsize=(11, 6.6))
    for ax, p in zip(axes.flat, parts, strict=True):
        ax.set(xlim=(-0.6, 1.6), ylim=(-0.6, 1.6), aspect="equal")
        ax.axis("off")
        for k, block in enumerate(sorted(p, key=sorted)):
            color = PALETTE[k % len(PALETTE)]
            xy = np.array([pos[i] for i in block], dtype=float)
            if len(xy) == 1:
                ax.plot(*xy[0], "o", ms=24, color=color, alpha=0.3, mec=color)
                continue
            c = xy.mean(axis=0)
            xy = xy[np.argsort(np.arctan2(xy[:, 1] - c[1], xy[:, 0] - c[0]))]
            ax.add_patch(
                Polygon(xy, closed=True, fc=color, ec=color, alpha=0.28, lw=20, joinstyle="round")
            )
        for i, (px, py) in pos.items():
            ax.plot(px, py, "o", color=INK, ms=5)
            ax.text(px, py + 0.14, str(i), ha="center", fontsize=8, color=FAINT)
        ax.set_title(f"{len(p)} кл.", fontsize=9, color=FAINT)
    fig.suptitle(
        r"Розбиття $\{0,1,2,3\}$ $\longleftrightarrow$ еквівалентності на ній", fontsize=12
    )
    fig.tight_layout()
    return fig


# ── Канонічний розклад відображення ─────────────────────────────────────────


@figure(
    f"{NODE}-factorization",
    node=NODE,
    caption="Будь-яке f: E → F розкладається як f = i ∘ b ∘ π: π склеює кожен шар f⁻¹({z}) в одну точку фактормножини, b — бієкція E/R_f → f(E), i — вкладення f(E) ⊂ F. Уся неін'єктивність f — у π, уся несюр'єктивність — в i.",
)
def factorization(rng: np.random.Generator) -> plt.Figure:
    fibres = {"p": [0, 1, 2], "q": [3, 4], "r": [5]}
    values = list(fibres)
    extra = ["s", "t"]
    fig, ax = plt.subplots(figsize=(12, 5.4))
    xs = {"E": 0.0, "Q": 3.6, "fE": 7.0, "F": 10.0}
    ye = {x: 2.5 - x for x in range(6)}
    yq = {v: 1.6 - 1.6 * k for k, v in enumerate(values)}
    yf = {v: 2.0 - 1.0 * k for k, v in enumerate(values + extra)}
    color = {v: PALETTE[k] for k, v in enumerate(values)}
    for v, xs_ in fibres.items():
        for x in xs_:
            ax.plot(xs["E"], ye[x], "o", color=color[v], ms=7)
            ax.text(xs["E"] - 0.2, ye[x], f"${x}$", ha="right", va="center", color=color[v])
            _arrow(ax, (xs["E"], ye[x]), (xs["Q"], yq[v]), color[v], lw=1)
        ax.plot(xs["Q"], yq[v], "s", color=color[v], ms=9)
        ax.text(xs["Q"] + 0.25, yq[v] + 0.35, f"$f^{{-1}}(\\{{{v}\\}})$", ha="left", fontsize=11,
                color=color[v])  # fmt: skip
        ax.plot(xs["fE"], yq[v], "o", color=color[v], ms=7)
        ax.text(xs["fE"], yq[v] + 0.25, f"${v}$", ha="center", color=color[v])
        _arrow(ax, (xs["Q"], yq[v]), (xs["fE"], yq[v]), color[v], lw=1.4)
        _arrow(ax, (xs["fE"], yq[v]), (xs["F"], yf[v]), FAINT)
    for v in values + extra:
        c = color.get(v, FAINT)
        ax.plot(xs["F"], yf[v], "o", color=c, ms=7)
        ax.text(xs["F"] + 0.2, yf[v], f"${v}$", va="center", color=c)
    for key, (label, w, h) in {
        "E": ("$E$", 1.2, 6.9), "Q": ("$E/R_f$", 2.4, 5.0),
        "fE": ("$f(E)$", 1.2, 5.0), "F": ("$F$", 1.2, 6.0),
    }.items():  # fmt: skip
        ax.add_patch(Ellipse((xs[key], 0.0), w, h, fill=False, ec=FAINT))
        ax.text(xs[key], h / 2 + 0.15, label, ha="center", fontsize=13)
    for (k0, k1), (lbl, note) in {
        ("E", "Q"): (r"$\pi$", "сюр'єкція"),
        ("Q", "fE"): (r"$b$", "бієкція"),
        ("fE", "F"): (r"$i$", "ін'єкція"),
    }.items():
        mid = (xs[k0] + xs[k1]) / 2
        ax.text(mid, 2.75, f"{lbl}: {note}", ha="center", va="bottom", fontsize=11)
    _arrow(ax, (xs["E"], -3.75), (xs["F"], -3.75), INK, lw=1.2, shrink=0)
    ax.text((xs["E"] + xs["F"]) / 2, -3.95, r"$f = i \circ b \circ \pi$", ha="center",
            va="top", fontsize=13)  # fmt: skip
    ax.set(xlim=(-1, 11), ylim=(-4.6, 4.0), aspect="equal")
    ax.axis("off")
    return fig


# ── Фактогрупа: таблиця Келі за класами ──────────────────────────────────────


@figure(
    f"{NODE}-cayley-cosets",
    node=NODE,
    caption="Таблиця множення S₃, рядки й стовпці впорядковано за класами y ≡ x ⟺ yx⁻¹ ∈ H; колір клітинки — клас добутку. Для інваріантної H = A₃ кожен блок одноколірний: клас добутку залежить лише від класів множників. Для H = {e, (0 1)} — ні: «добуток класів» визначено некоректно.",
)
def cayley_cosets(rng: np.random.Generator) -> plt.Figure:
    s3 = groups.symmetric_group(3)
    a3 = [p for p in s3 if groups.sign(p) == 1]
    h2 = [groups.identity(3), (1, 0, 2)]
    fig, axes = plt.subplots(1, 2, figsize=(11, 5.2))
    for ax, (h, title) in zip(
        axes,
        [(a3, r"$H = A_3$ — інваріантна"), (h2, r"$H = \{e, (0\,1)\}$ — не інваріантна")],
        strict=True,
    ):
        cosets = sorted({groups.right_coset(h, x) for x in s3}, key=lambda c: sorted(c))
        order = [p for c in cosets for p in sorted(c)]
        idx = {p: k for k, c in enumerate(cosets) for p in c}
        m = np.array([[idx[groups.mul(x, y)] for y in order] for x in order])
        cmap = ListedColormap([PALETTE[k] for k in range(len(cosets))])
        ax.imshow(m, cmap=cmap, alpha=0.55)
        names = ["".join(map(str, p)) for p in order]
        ax.set_xticks(range(6), names, fontsize=9)
        ax.set_yticks(range(6), names, fontsize=9)
        ax.tick_params(length=0)
        for s in ax.spines.values():
            s.set_visible(False)
        step = len(h)
        for k in range(step, 6, step):
            ax.axhline(k - 0.5, color=INK, lw=1.6)
            ax.axvline(k - 0.5, color=INK, lw=1.6)
        for i, j in itertools.product(range(6), repeat=2):
            ax.text(j, i, "".join(map(str, groups.mul(order[i], order[j]))), ha="center",
                    va="center", fontsize=7, color=INK)  # fmt: skip
        ok = all(len({m[i, j] for i in range(bi, bi + step) for j in range(bj, bj + step)}) == 1
                 for bi in range(0, 6, step) for bj in range(0, 6, step))  # fmt: skip
        ax.set_title(f"{title}\nблоки одноколірні: {OK if ok else NO}", fontsize=11)
        ax.set_xlabel("$y$ (перестановка як рядок образів)", fontsize=9)
        ax.set_ylabel("$x$", fontsize=10)
    fig.tight_layout(w_pad=3)
    return fig


# ── Фактопростір ℝ²/F і доповнення G ─────────────────────────────────────────

_V = np.array([1.0, 0.45]) / np.hypot(1.0, 0.45)  # напрям F
_N = np.array([-_V[1], _V[0]])  # нормаль: ⟨x, n⟩ — «координата класу»


def _quotient_axes(ax, lim=3.0):
    ax.set(xlim=(-lim, lim), ylim=(-lim, lim), aspect="equal")
    ax.axhline(0, color=FAINT, lw=0.5)
    ax.axvline(0, color=FAINT, lw=0.5)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)


def _class_line(ax, c, **kw):
    t = np.array([-8, 8])
    p = c * _N
    return ax.plot(p[0] + t * _V[0], p[1] + t * _V[1], **kw)[0]


def _split(x, w):
    """x = x' + x'', x' ∈ F, x'' ∈ G = ℝw."""
    x2 = (x @ _N) / (w @ _N) * w
    return x - x2, x2


@figure(
    f"{NODE}-quotient-space",
    node=NODE,
    caption="ℝ²/F, де F — пряма. Класи — прямі x + F, паралельні F; кожен клас визначається одним числом ⟨x, n⟩. Будь-яке доповнення G перетинає кожен клас рівно в одній точці — тому G ≅ E/F. Різні G дають різні «моделі» того самого E/F.",
)
def quotient_space(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 5.4))
    x = np.array([1.2, 1.9])
    for ax, w, name in zip(
        axes,
        [np.array([0.0, 1.0]), np.array([np.cos(2.2), np.sin(2.2)])],
        ["$G_1$", "$G_2$"],
        strict=True,
    ):
        _quotient_axes(ax)
        cs = np.arange(-2.5, 2.6, 0.5)
        cmap = plt.get_cmap("twilight")
        for c in cs:
            _class_line(ax, c, color=cmap(0.15 + 0.7 * (c + 2.5) / 5), lw=1.1, alpha=0.75)
        _class_line(ax, 0.0, color=INK, lw=2.2)
        ax.text(2.25, 2.25 * _V[1] / _V[0] - 0.35, "$F$", fontsize=14)
        t = np.array([-8, 8])
        ax.plot(t * w[0], t * w[1], color=PALETTE[1], lw=2.2)
        ax.text(*(2.6 * w + np.array([0.15, 0])), name, color=PALETTE[1], fontsize=14)
        x2 = _split(x, w)[1]
        _class_line(ax, x @ _N, color=PALETTE[3], lw=2.2)
        ax.plot(*x, "o", color=PALETTE[3], ms=8, zorder=4)
        ax.text(x[0] + 0.12, x[1] + 0.1, "$x$", color=PALETTE[3], fontsize=14)
        ax.plot(*x2, "o", color=PALETTE[1], ms=8, zorder=4)
        ax.text(x2[0] - 0.55, x2[1] + 0.1, "$x''$", color=PALETTE[1], fontsize=14)
        _arrow(ax, tuple(x2), tuple(x), PALETTE[2], lw=1.6, shrink=4)
        ax.text(*((x + x2) / 2 + np.array([0.0, -0.35])), "$x' \\in F$", color=PALETTE[2],
                fontsize=12)  # fmt: skip
        ax.set_title(f"клас $\\dot x = x + F$ перетинає {name} в одній точці $x''$", fontsize=11)
    fig.tight_layout(w_pad=2)
    return fig


@figure(
    f"{NODE}-quotient-space-anim",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Точка x рухається по колу. Її клас x + F (пряма) і представник x'' ∈ G рухаються разом із нею, а праворуч видно все, що «пам'ятає» фактормножина: одне число ⟨x, n⟩. Рух x уздовж F фактормножина не помічає.",
)
def quotient_space_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(8.4, 4.2), gridspec_kw={"width_ratios": [1, 0.55]})
    _quotient_axes(ax)
    w = np.array([np.cos(2.0), np.sin(2.0)])
    _class_line(ax, 0.0, color=INK, lw=2)
    t = np.array([-8, 8])
    ax.plot(t * w[0], t * w[1], color=PALETTE[1], lw=2)
    ax.text(2.3, 2.3 * _V[1] / _V[0] - 0.4, "$F$", fontsize=13)
    ax.text(*(2.5 * w + np.array([0.15, 0])), "$G$", color=PALETTE[1], fontsize=13)
    line = _class_line(ax, 0.0, color=PALETTE[3], lw=2)
    (dot,) = ax.plot([], [], "o", color=PALETTE[3], ms=8, zorder=4)
    (rep,) = ax.plot([], [], "o", color=PALETTE[1], ms=8, zorder=4)
    (trail,) = ax.plot([], [], color=PALETTE[3], lw=0.8, alpha=0.4)
    ax.set_title("$E = \\mathbb{R}^2$", fontsize=11)

    bx.set(xlim=(-1, 1), ylim=(-2.8, 2.8))
    bx.axis("off")
    bx.plot([0, 0], [-2.5, 2.5], color=INK, lw=1.4)
    for k in range(-2, 3):
        bx.plot([-0.06, 0.06], [k, k], color=INK, lw=1)
        bx.text(0.12, k, str(k), va="center", fontsize=9, color=FAINT)
    (q,) = bx.plot([], [], "o", color=PALETTE[3], ms=9)
    bx.set_title("$E/F \\cong \\mathbb{R}$\n$\\dot x \\mapsto \\langle x, n\\rangle$", fontsize=11)
    fig.tight_layout()

    # спершу x ходить уздовж F (клас не змінюється), потім по колу
    along = [
        np.array([0.8, 0.9]) + s * _V
        for s in np.r_[np.linspace(0, 1.6, 14), np.linspace(1.6, 0, 14)]
    ]
    ang = np.linspace(0, 2 * np.pi, 56, endpoint=False)
    circle = [np.array([0.8, 0.9]) + 1.3 * np.array([np.cos(a) - 1, np.sin(a)]) for a in ang]
    path = along + circle
    hist: list[np.ndarray] = []

    def frame(i: int):
        x = path[i]
        c = x @ _N
        p = c * _N
        line.set_data(p[0] + t * _V[0], p[1] + t * _V[1])
        dot.set_data([x[0]], [x[1]])
        r = _split(x, w)[1]
        rep.set_data([r[0]], [r[1]])
        hist.append(x)
        h = np.array(hist[-40:])
        trail.set_data(h[:, 0], h[:, 1])
        q.set_data([0], [c])
        return line, dot, rep, trail, q

    return FuncAnimation(fig, frame, frames=len(path), blit=False)


# ── Склеювання: ℝ → ℝ/ℤ і квадрат → тор ───────────────────────────────────────


@figure(
    f"{NODE}-gluing",
    node=NODE,
    caption="Фактормножини як склеювання. Ліворуч: ℝ/ℤ — пряма, намотана на коло; точки x, x+1, x+2, … (один клас) лежать одна над одною. Праворуч: [0,1]²/~ зі склеєними протилежними сторонами (стрілки показують, як саме) — це тор; так само ℤ/12 — циферблат.",
)
def gluing(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(11.5, 4.8))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    s = np.linspace(-0.3, 3.3, 600)
    ax.plot(np.cos(2 * np.pi * s), np.sin(2 * np.pi * s), s, color=PALETTE[0], lw=1.4)
    th = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(th), np.sin(th), -0.9, color=INK, lw=1.8)
    x0 = 0.15
    for k in range(4):
        z = x0 + k
        px, py = np.cos(2 * np.pi * z), np.sin(2 * np.pi * z)
        ax.scatter([px], [py], [z], color=PALETTE[1], s=30, depthshade=False)
        ax.text(px + 0.1, py, z, f"$x{'+' + str(k) if k else ''}$", fontsize=9, color=PALETTE[1])
        ax.plot([px, px], [py, py], [z, -0.9], color=PALETTE[1], lw=0.7, ls=":")
    px, py = np.cos(2 * np.pi * x0), np.sin(2 * np.pi * x0)
    ax.scatter([px], [py], [-0.9], color=PALETTE[1], s=50, depthshade=False)
    ax.text(px + 0.12, py, -1.25, r"$\dot x$", fontsize=12, color=PALETTE[1])
    ax.text2D(0.08, 0.22, r"$\mathbb{R}/\mathbb{Z}$", transform=ax.transAxes, fontsize=14)
    ax.text2D(0.08, 0.78, r"$\mathbb{R}$", transform=ax.transAxes, fontsize=14, color=PALETTE[0])
    ax.set_axis_off()
    ax.view_init(elev=14, azim=-60)
    ax.set_title("$x \\equiv y \\Leftrightarrow x - y \\in \\mathbb{Z}$", fontsize=11)

    bx = fig.add_subplot(1, 2, 2)
    bx.add_patch(plt.Rectangle((0, 0), 1, 1, fc=PALETTE[0], alpha=0.07, ec="none"))
    kw = {"arrowstyle": "-|>", "mutation_scale": 16, "lw": 2.2, "shrinkA": 0, "shrinkB": 0}
    for (a, b), c, mark in [
        (((0, 0), (0.55, 0)), PALETTE[1], ">"), (((0, 1), (0.55, 1)), PALETTE[1], ">"),
        (((0, 0), (0, 0.55)), PALETTE[2], ">>"), (((1, 0), (1, 0.55)), PALETTE[2], ">>"),
    ]:  # fmt: skip
        bx.plot([a[0], a[0] + 2 * (b[0] - a[0]) / 1.1], [a[1], a[1] + 2 * (b[1] - a[1]) / 1.1],
                color=c, lw=2.2)  # fmt: skip
        bx.add_patch(FancyArrowPatch(a, b, color=c, **kw))
        if mark == ">>":
            bx.add_patch(FancyArrowPatch(a, (b[0], b[1] - 0.07), color=c, **kw))
    pts = [((0.0, 0.3), (1.0, 0.3)), ((0.7, 0.0), (0.7, 1.0))]
    for (p, q), c in zip(pts, (PALETTE[2], PALETTE[1]), strict=True):
        bx.plot(*p, "o", color=c, ms=7)
        bx.plot(*q, "o", color=c, ms=7)
        bx.annotate("", q, p, arrowprops={"arrowstyle": "<->", "color": c, "lw": 0.8,
                                          "ls": ":", "connectionstyle": "arc3,rad=0.25"})  # fmt: skip
    bx.text(0.5, -0.17, r"$(x, 0) \sim (x, 1)$", ha="center", color=PALETTE[1], fontsize=11)
    bx.text(-0.1, 0.5, r"$(0, y) \sim (1, y)$", ha="right", va="center", color=PALETTE[2],
            fontsize=11, rotation=90)  # fmt: skip
    bx.text(0.5, 0.5, r"$[0,1]^2/\!\sim\ \cong\ \mathbb{T}^2$", ha="center", fontsize=14)
    bx.set(xlim=(-0.35, 1.25), ylim=(-0.3, 1.2), aspect="equal")
    bx.axis("off")
    bx.set_title("склеюємо протилежні сторони — отримуємо тор", fontsize=11)
    fig.tight_layout()
    return fig


def _torus_embed(u, v, a, b, length=3.0):
    """Неперервна деформація: квадрат [0,1]×[0,L] → циліндр (a: 0→1) → тор (b: 0→1)."""
    r = 1 / (2 * np.pi)
    if a < 1e-6:
        x, z = u - 0.5, np.zeros_like(u)
    else:
        ra = r / a
        x, z = ra * np.sin((u - 0.5) / ra), ra * (1 - np.cos((u - 0.5) / ra))
    y = v - length / 2
    if b < 1e-6:
        return x, y, z
    rb = length / (2 * np.pi * b)
    ow = z - r  # зсув від осі циліндра (у фазі 2 вона на висоті r)
    alpha = y / rb
    cy = rb * np.sin(alpha)
    cz = rb * (1 - np.cos(alpha))
    return x, cy - ow * np.sin(alpha), cz + ow * np.cos(alpha) + r


@figure(
    f"{NODE}-torus-anim",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Склеювання як анімація: смужку згортаємо в циліндр (склеюємо ліву й праву сторони), потім циліндр — у тор (склеюємо верх і низ). Фактормножина [0,1]²/~ — це те, що виходить після склеювання.",
)
def torus_anim(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(5.0, 5.0))
    ax = fig.add_subplot(projection="3d")
    fig.subplots_adjust(0, 0, 1, 0.93)
    us = np.linspace(0, 1, 17)
    vs = np.linspace(0, 3.0, 31)
    ramp = np.r_[np.zeros(6), (1 - np.cos(np.linspace(0, np.pi, 26))) / 2, np.ones(4)]
    schedule = [(a, 0.0) for a in ramp] + [(1.0, b) for b in ramp[6:]] + [(1.0, 1.0)] * 8

    def frame(i: int):
        a, b = schedule[i]
        ax.cla()
        ax.set_axis_off()
        s, zc = 1.55 * (1 - b) + 0.72 * b, 0.16 * a * (1 - b) + 0.64 * b  # камера наближається
        ax.set(xlim=(-s, s), ylim=(-s, s), zlim=(zc - s, zc + s))
        ax.set_box_aspect((1, 1, 1))
        ax.view_init(elev=30 - 18 * b, azim=-55 + 35 * b)
        for k, u in enumerate(us):
            x, y, z = _torus_embed(np.full_like(vs, u), vs, a, b)
            edge = k in (0, len(us) - 1)
            ax.plot(x, y, z, color=PALETTE[2] if edge else PALETTE[0], lw=2.2 if edge else 0.6)
        for k, v in enumerate(vs):
            x, y, z = _torus_embed(us, np.full_like(us, v), a, b)
            edge = k in (0, len(vs) - 1)
            ax.plot(x, y, z, color=PALETTE[1] if edge else PALETTE[0], lw=2.2 if edge else 0.6)
        ax.set_title(f"ліва ~ права: {a:.0%}    верх ~ низ: {b:.0%}", fontsize=11)
        return ()

    return FuncAnimation(fig, frame, frames=len(schedule), blit=False)


# ── Контрприклад: відношення толерантності не транзитивне ───────────────────


@figure(
    f"{NODE}-tolerance-chain",
    node=NODE,
    caption="«Близькість» |x − y| < ε рефлексивна й симетрична, але не транзитивна: кожні сусіди близькі, а крайні точки — ні. Найменша еквівалентність, що її містить (замикання), склеює весь ланцюжок в один клас (*chaining*).",
)
def tolerance_chain(rng: np.random.Generator) -> plt.Figure:
    eps = 1.0
    xs = np.r_[np.arange(0, 6) * 0.8, 6.5, 6.5 + 0.7, 6.5 + 1.4]
    fig, (ax, bx) = plt.subplots(2, 1, figsize=(11, 4.2), sharex=True)
    for a in (ax, bx):
        a.axhline(0, color=FAINT, lw=0.6)
        a.set(ylim=(-0.5, 1.4), yticks=[])
        for s in ("left", "top", "right"):
            a.spines[s].set_visible(False)
    for i, j in itertools.combinations(range(len(xs)), 2):
        if abs(xs[i] - xs[j]) < eps:
            ax.annotate("", (xs[j], 0), (xs[i], 0), arrowprops={
                "arrowstyle": "-", "color": PALETTE[0], "lw": 1.2,
                "connectionstyle": "arc3,rad=-0.6"})  # fmt: skip
    ax.plot(xs, np.zeros_like(xs), "o", color=INK, ms=6, zorder=3)
    ax.annotate("", (xs[2], 0.62), (xs[0], 0.62), arrowprops={
        "arrowstyle": "-", "color": PALETTE[1], "lw": 1, "ls": "--",
        "connectionstyle": "arc3,rad=-0.25"})  # fmt: skip
    ax.text(xs[1], 1.1, r"$x_0 \approx x_1 \approx x_2$, але $|x_0 - x_2| = 1.6 \geq \varepsilon$",
            ha="center", fontsize=10, color=PALETTE[1])  # fmt: skip
    ax.set_title(r"$x \approx y \Leftrightarrow |x - y| < \varepsilon = 1$ (дуги — пари, що «близькі»)",
                 fontsize=11)  # fmt: skip
    uf = UnionFind(range(len(xs)))
    for i, j in itertools.combinations(range(len(xs)), 2):
        if abs(xs[i] - xs[j]) < eps:
            uf.union(i, j)
    for k, block in enumerate(sorted(uf.blocks(), key=min)):
        b = sorted(block)
        bx.plot(xs[b], np.zeros(len(b)), "o", color=PALETTE[k], ms=8)
        bx.add_patch(Ellipse(((xs[b[0]] + xs[b[-1]]) / 2, 0), xs[b[-1]] - xs[b[0]] + 0.6, 0.7,
                             fc=PALETTE[k], alpha=0.15, ec=PALETTE[k]))  # fmt: skip
    bx.set_title("замикання до еквівалентності: два класи, хоча кінці ланцюжка далекі", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-union-find-anim",
    node=NODE,
    kind="webp",
    fps=10,
    caption="Кластеризація як еквівалентність: додаємо пари «близьких» точок у порядку зростання відстані (single linkage, union-find). Кожне ребро або всередині класу, або зливає два класи — рівно як у теоремі с. 18. Число класів падає, доки не лишиться дві «луни».",
)
def union_find_anim(rng: np.random.Generator) -> FuncAnimation:
    n = 80
    half = n // 2
    t = np.r_[np.linspace(0, np.pi, half), np.linspace(0, np.pi, n - half)]
    t += rng.normal(scale=0.03, size=n)
    pts = np.c_[np.cos(t), np.sin(t)]
    pts[half:] = np.c_[1 - np.cos(t[half:]), 0.45 - np.sin(t[half:])]
    pts += rng.normal(scale=0.06, size=pts.shape)
    d = np.linalg.norm(pts[:, None] - pts[None], axis=-1)
    edges = sorted(((d[i, j], i, j) for i, j in itertools.combinations(range(n), 2)))
    edges = [e for e in edges if e[0] < 0.3]
    uf = UnionFind(range(n))
    snaps: list[tuple[list[tuple[int, int]], dict[int, int], int]] = []
    used: list[tuple[int, int]] = []
    batch = max(1, len(edges) // 60)
    for k, (_, i, j) in enumerate(edges):
        if uf.union(i, j):
            used.append((i, j))
        if k % batch == 0 or k == len(edges) - 1:
            roots = {x: uf.find(x) for x in range(n)}
            snaps.append((list(used), roots, len(set(roots.values()))))
    snaps += [snaps[-1]] * 12

    fig, ax = plt.subplots(figsize=(6.2, 4.4))
    ax.set(xlim=(-1.3, 2.3), ylim=(-0.85, 1.25), aspect="equal")
    ax.axis("off")
    sc = ax.scatter(pts[:, 0], pts[:, 1], s=28, color=FAINT, zorder=3)
    lines = ax.plot([], [], color=INK, lw=0.6)[0]
    title = ax.set_title(" ", fontsize=11)
    fig.tight_layout()
    cmap = plt.get_cmap("tab20")

    def frame(i: int):
        used, roots, k = snaps[i]
        sizes: dict[int, int] = {}
        for r in roots.values():
            sizes[r] = sizes.get(r, 0) + 1
        big = sorted((r for r in sizes if sizes[r] > 1), key=lambda r: -sizes[r])
        col = {r: cmap(m % 20) for m, r in enumerate(big)}
        sc.set_color([col.get(roots[x], FAINT) for x in range(n)])
        seg_x: list[float] = []
        seg_y: list[float] = []
        for a, b in used:
            seg_x += [pts[a, 0], pts[b, 0], np.nan]
            seg_y += [pts[a, 1], pts[b, 1], np.nan]
        lines.set_data(seg_x, seg_y)
        title.set_text(f"класів: {k}")
        return sc, lines, title

    return FuncAnimation(fig, frame, frames=len(snaps), blit=False)


# ── Застосування: інваріантність = функція на фактормножині ─────────────────


@figure(
    f"{NODE}-invariance",
    node=NODE,
    caption="Інваріантна функція — це функція на фактормножині. Ліворуч: f(x) = g(|x|) стала на колах (класи обертань), тож уся інформація — в g на [0, ∞) = ℝ²/SO(2). Праворуч: симетрична f(x₁, x₂) = f(x₂, x₁) — функція на множинах {x₁, x₂}; досить знати її на півплощині x₁ ≤ x₂ (Deep Sets).",
)
def invariance(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.3), gridspec_kw={"width_ratios": [1, 0.9, 1]})
    g = np.linspace(-2, 2, 301)
    xx, yy = np.meshgrid(g, g)
    rr = np.hypot(xx, yy)

    def prof(r):
        return np.sin(3 * r) * np.exp(-0.6 * r)

    ax = axes[0]
    ax.contourf(xx, yy, prof(rr), levels=24, cmap="RdBu_r", alpha=0.85).set_rasterized(True)
    for r in (0.5, 1.0, 1.5):
        ax.add_patch(plt.Circle((0, 0), r, fill=False, ec=INK, lw=0.8, ls="--"))
    ax.plot([0, 2], [0, 0], color=PALETTE[4], lw=2.4)
    ax.set(aspect="equal", xticks=[], yticks=[])
    ax.set_title(r"$f(x) = g(|x|)$ на $\mathbb{R}^2$; класи — кола", fontsize=11)
    ax.text(1.0, -0.45, "переріз $[0,\\infty)$", color=PALETTE[4], fontsize=9, ha="center",
            bbox={"fc": "white", "ec": "none", "alpha": 0.8, "pad": 1.5})  # fmt: skip

    bx = axes[1]
    r = np.linspace(0, 2, 300)
    bx.plot(r, prof(r), color=PALETTE[4], lw=2)
    bx.axhline(0, color=FAINT, lw=0.6)
    bx.set(xlabel="$r = |x|$", title=r"$g$ на $\mathbb{R}^2/SO(2) \cong [0, \infty)$")

    cx = axes[2]

    def sym(a, b):
        return np.cos(1.5 * (a + b)) + 0.6 * np.sin(2 * a * b)

    cx.contourf(xx, yy, sym(xx, yy), levels=24, cmap="PuOr", alpha=0.85).set_rasterized(True)
    cx.plot(g, g, color=INK, lw=1.4)
    cx.fill_between(g, -2, g, color="white", alpha=0.45, lw=0, rasterized=True)
    p, q = (0.9, -0.6), (-0.6, 0.9)
    cx.plot(*p, "o", color=INK)
    cx.plot(*q, "o", color=INK)
    cx.annotate("", q, p, arrowprops={"arrowstyle": "<->", "color": INK, "lw": 1,
                                      "connectionstyle": "arc3,rad=0.3"})  # fmt: skip
    cx.set(aspect="equal", xticks=[], yticks=[], xlabel="$x_1$", ylabel="$x_2$")
    cx.set_title(r"$f(x_1, x_2) = f(x_2, x_1)$; досить $x_1 \leq x_2$", fontsize=11)
    fig.tight_layout(w_pad=2)
    return fig


@figure(
    f"{NODE}-weight-symmetry",
    node=NODE,
    caption="Симетрія ваг нейромережі: f(x) = ReLU(x − b₁) + ReLU(x − b₂) не змінюється при b₁ ↔ b₂ (переставили приховані нейрони). Ландшафт втрат дзеркальний щодо діагоналі, і два мінімуми — одна й та сама функція. Простір моделей — фактор простору параметрів за перестановками прихованих нейронів.",
)
def weight_symmetry(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-1, 3, 160)

    def net(b1, b2):
        b1, b2 = np.asarray(b1, float), np.asarray(b2, float)
        return np.maximum(x - b1[..., None], 0) + np.maximum(x - b2[..., None], 0)

    target = net(0.4, 1.8)
    g = np.linspace(-0.8, 2.8, 241)
    b1, b2 = np.meshgrid(g, g)
    loss = np.mean((net(b1, b2) - target) ** 2, axis=-1)
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1, 1.1]})
    ax.contourf(b1, b2, np.log10(loss + 1e-4), levels=26, cmap="Greys_r").set_rasterized(True)
    ax.plot(g, g, color=PALETTE[1], lw=1, ls="--")
    for (a, b), c in (((0.4, 1.8), PALETTE[0]), ((1.8, 0.4), PALETTE[2])):
        ax.plot(a, b, "*", color=c, ms=16, mec="white", mew=0.8)
    ax.annotate("", (1.8, 0.4), (0.4, 1.8), arrowprops={"arrowstyle": "<->", "color": "white",
                "lw": 1.2, "connectionstyle": "arc3,rad=0.35"})  # fmt: skip
    ax.text(-0.65, 2.45, r"$b_1 \leftrightarrow b_2$: та сама мережа", fontsize=11, color=INK)
    ax.set(xlabel="$b_1$", ylabel="$b_2$", aspect="equal",
           title=r"$\log_{10}$ втрат; діагональ — вісь симетрії")  # fmt: skip
    bx.plot(x, target, color=INK, lw=5, alpha=0.25, label="ціль")
    bx.plot(x, net(0.4, 1.8), color=PALETTE[0], lw=2, label=r"$(b_1, b_2) = (0.4,\ 1.8)$")
    bx.plot(x, net(1.8, 0.4), color=PALETTE[2], lw=2, ls="--",
            label=r"$(b_1, b_2) = (1.8,\ 0.4)$")  # fmt: skip
    for b in (0.4, 1.8):
        bx.axvline(b, color=FAINT, lw=0.6, ls=":")
    bx.set(xlabel="$x$", ylabel="$f(x)$", title="дві точки простору параметрів — одна функція")
    bx.legend(fontsize=9)
    fig.tight_layout(w_pad=3)
    return fig
