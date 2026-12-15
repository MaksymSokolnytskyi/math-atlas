"""Гл. 1 §2 Вінберга — абелеві групи й підгрупи; рисунки до розв'язків задач."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Polygon
from matplotlib.text import Text

from mathkit.core import groups as G
from mathkit.core import structures as S
from mathkit.figures import figure
from mathkit.figures.algebra.al_01_structures import _arrow, _bare, _cayley
from mathkit.viz.style import FAINT, INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.01.02"
OK, NO = r"$\checkmark$", r"$\times$"
HILITE = "#c0392b"


# Georgia не має ℤ, ∈, ⟨⟩, →, ⇒ …: після побудови переписуємо такі символи в mathtext (поза $…$).
_GLYPHS = [("ℤ₊", r"$\mathbb{Z}_+$"), ("ℤ", r"$\mathbb{Z}$"), ("ℚ", r"$\mathbb{Q}$"),
           ("ℝ⁶", r"$\mathbb{R}^6$"), ("ℝ", r"$\mathbb{R}$"), ("∉", r"$\notin$"), ("∈", r"$\in$"),
           ("⇒", r"$\Rightarrow$"), ("∩", r"$\cap$"), ("∪", r"$\cup$"), ("⟨", r"$\langle$"),
           ("⟩", r"$\rangle$"), ("→", r"$\to$"), ("√2", r"$\sqrt{2}$"), ("α", r"$\alpha$"),
           ("≡", r"$\equiv$"), ("⊂", r"$\subset$"), ("∘", r"$\circ$")]  # fmt: skip


def _tex(s: str) -> str:
    parts = s.split("$")
    for i in range(0, len(parts), 2):  # лише поза формулами
        for a, b in _GLYPHS:
            parts[i] = parts[i].replace(a, b)
    return "$".join(parts)


def _glyphs(fig: plt.Figure) -> plt.Figure:
    for t in fig.findobj(Text):
        t.set_text(_tex(t.get_text()))
    return fig


def _box(ax, i, j, color=HILITE, lw=2.2):
    ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, ec=color, lw=lw, zorder=5))


def _axioms_text(m: S.Magma) -> str:
    w = S.vinberg_axioms(m)
    names = [("comm", "1) комутативність"), ("assoc", "2) асоціативність"),
             ("zero", "3) нуль: a + 0 = a"), ("neg", "4) протилежний")]  # fmt: skip
    return "\n".join(f"{OK if w[k] is None else NO} {lab}" for k, lab in names)


# ── Аксіоми: контрприклад на кожну ─────────────────────────────────────────

NON_ASSOC = S.Magma.of("eab", lambda x, y: y if x == "e" else x if y == "e" else "e")


def _s3():
    els = G.symmetric_group(3)
    m = S.Magma.of(els, G.mul)
    r, s = (1, 2, 0), (1, 0, 2)
    e = G.identity(3)
    names = {
        e: "e",
        r: "r",
        G.mul(r, r): "r²",
        s: "s",
        G.mul(s, r): "sr",
        G.mul(s, G.mul(r, r)): "sr²",
    }
    order = [e, r, G.mul(r, r), s, G.mul(s, r), G.mul(s, G.mul(r, r))]
    return m, names, order


@figure(
    "al.01.02-axiom-counterexamples",
    node=NODE,
    caption="Чотири структури, у кожній ламається рівно одна аксіома абелевої групи; червоні рамки — свідок порушення. S₃ — група, але r·s ≠ s·r. Магма {e, a, b} комутативна, з нулем e і протилежними, але (a+a)+b = b ≠ e = a+(a+b). Насичене додавання на {0,…,3} (як у пікселях uint8): асоціативне й з нулем, але 1 + x = 0 не має розв'язку. Обрізане додавання на {1,…,4}: нуля немає зовсім.",
)
def axiom_counterexamples(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(15, 6.0), gridspec_kw={"width_ratios": [6, 3.6, 4, 4]})
    fig.subplots_adjust(0.02, 0.3, 0.99, 0.88, wspace=0.35)

    m, names, order = _s3()
    _cayley(axs[0], m, names, order=order, title="Без 1): $S_3$", fs=10)
    i, j = order.index((1, 2, 0)), order.index((1, 0, 2))
    _box(axs[0], i, j)
    _box(axs[0], j, i)

    _cayley(axs[1], NON_ASSOC, {x: x for x in "eab"}, title="Без 2): {e, a, b}", fs=12)
    _box(axs[1], 1, 1)
    _box(axs[1], 1, 2)
    axs[1].text(1.0, 3.2, "a+a = a+b = e:\nдва протилежні до a", ha="center", va="top", fontsize=9,
                color=HILITE)  # fmt: skip

    sat = S.Magma.of(range(4), lambda a, b: min(a + b, 3))
    _cayley(axs[2], sat, {k: str(k) for k in range(4)}, title="Без 4): min(a+b, 3)", fs=11)
    for jj in range(4):
        _box(axs[2], 1, jj, color=HILITE, lw=1.4)
    axs[2].text(1.5, 4.0, "у рядку 1 немає 0", ha="center", va="top", fontsize=9, color=HILITE)

    trunc = S.Magma.of(range(1, 5), lambda a, b: min(a + b, 4))
    _cayley(axs[3], trunc, {k: str(k) for k in range(1, 5)}, title="Без 3): min(a+b, 4) на 1…4",
            fs=11)  # fmt: skip
    for ii in range(4):
        _box(axs[3], ii, 0, color=HILITE, lw=1.4)
    axs[3].text(1.5, 4.0, "жоден стовпчик не\nповторює заголовок", ha="center", va="top",
                fontsize=9, color=HILITE)  # fmt: skip

    for ax, mm in zip(axs, [m, NON_ASSOC, sat, trunc], strict=True):
        box = ax.get_position()
        fig.text((box.x0 + box.x1) / 2, 0.02, _axioms_text(mm), ha="center", va="bottom",
                 fontsize=10, linespacing=1.5)  # fmt: skip
    return _glyphs(fig)


@figure(
    "al.01.02-subtraction",
    node=NODE,
    caption="Наслідок 3 на таблиці Келі. У групі ℤ/6 стовпчик a — перестановка елементів, тому x + a = b має рівно один розв'язок для кожного b (латинський квадрат). У неасоціативній магмі {e, a, b} стовпчик a містить e двічі й не містить b: рівняння x + a = e має два розв'язки, а x + a = b — жодного.",
)
def subtraction(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 5.0), gridspec_kw={"width_ratios": [6, 3.4]})
    fig.subplots_adjust(0.03, 0.12, 0.99, 0.86, wspace=0.3)
    z6 = S.zmod_add(6)
    _cayley(axs[0], z6, {k: str(k) for k in range(6)}, title="ℤ/6: x + 2 = b", fs=11)
    for i in range(6):
        _box(axs[0], i, 2, color=BLUE, lw=1.6)
    _box(axs[0], 3, 2)
    axs[0].text(2.5, 6.0, "стовпчик 2 — перестановка 0…5; x + 2 = 5  ⇒  x = 5 + (−2) = 3",
                ha="center", va="top", fontsize=10)  # fmt: skip
    _cayley(axs[1], NON_ASSOC, {x: x for x in "eab"}, title="{e, a, b}: x + a = ?", fs=12)
    for i in range(3):
        _box(axs[1], i, 1, color=BLUE, lw=1.6)
    _box(axs[1], 1, 1)
    _box(axs[1], 2, 1)
    axs[1].text(1.0, 3.0, "x + a = e: x ∈ {a, b}\nx + a = b: розв'язку немає", ha="center",
                va="top", fontsize=10, color=HILITE)  # fmt: skip
    return _glyphs(fig)


@figure(
    "al.01.02-one-sided",
    node=NODE,
    caption="Чому Вінбергові вистачає однобічних аксіом — і чому лише завдяки комутативності. Операція a∘b = a асоціативна, кожен елемент — правий нуль (a∘e = a), і в кожного є лівий «обернений» (e∘a = e). Але це не група: стовпчики не перестановки, рівняння x∘a = b має розв'язок x = b для всіх a, а a∘x = b при a ≠ b — жодного.",
)
def one_sided(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(5.4, 4.6))
    fig.subplots_adjust(0.05, 0.16, 0.95, 0.84)
    m = S.left_zero("abc")
    _cayley(ax, m, {x: x for x in "abc"}, title="a∘b = a  (ліва нульова напівгрупа)", fs=13)
    for i in range(3):
        _box(ax, i, 0, color=BLUE, lw=1.6)
    ax.text(1.0, 2.9, "кожен стовпчик повторює заголовки рядків:\nкожен елемент — правий нуль",
            ha="center", va="top", fontsize=10, color=BLUE)  # fmt: skip
    return _glyphs(fig)


# ── Узагальнена асоціативність ─────────────────────────────────────────────


def _tree_xy(tree, x0=0.0, depth=0, out=None):
    """Координати вузлів бінарного дерева: листки — рівномірно, корінь — угорі."""
    if out is None:
        out = {"nodes": [], "edges": [], "x": [x0]}
    if isinstance(tree, int):
        x = out["x"][0]
        out["x"][0] += 1
        out["nodes"].append((x, -depth, "abcde"[tree]))
        return x, -depth
    lx, ly = _tree_xy(tree[0], x0, depth + 1, out)
    rx, ry = _tree_xy(tree[1], x0, depth + 1, out)
    x = (lx + rx) / 2
    out["edges"] += [((x, -depth), (lx, ly)), ((x, -depth), (rx, ry))]
    out["nodes"].append((x, -depth, None))
    return x, -depth


def _draw_tree(ax, tree, cx, cy, scale=0.32, color=INK, label=True):
    out = {"nodes": [], "edges": [], "x": [0.0]}
    _tree_xy(tree, out=out)
    n = out["x"][0]
    ys = [y for _, y, _ in out["nodes"]]
    dy = (min(ys) + max(ys)) / 2

    def tr(x, y):
        return cx + (x - (n - 1) / 2) * scale, cy + (y - dy) * scale

    for a, b in out["edges"]:
        (x1, y1), (x2, y2) = tr(*a), tr(*b)
        ax.plot([x1, x2], [y1, y2], color=color, lw=1.3)
    for x, y, lab in out["nodes"]:
        X, Y = tr(x, y)
        if lab is None:
            ax.plot(X, Y, "o", ms=4, color=color)
        else:
            ax.text(X, Y - 0.06, f"${lab}$", ha="center", va="top", fontsize=11)
    if label:
        ax.text(cx, cy - 0.75, S.show(tree), ha="center", va="top", fontsize=11, color=color)


@figure(
    "al.01.02-bracketings-pentagon",
    node=NODE,
    caption="П'ять розстановок дужок у сумі a+b+c+d — бінарні дерева з чотирма листками. Ребро — одне застосування асоціативності (x+y)+z = x+(y+z) в одному вузлі дерева. Граф зв'язний — тому всі п'ять сум рівні; ліва гребінка ((ab)c)d переходить у праву a(b(cd)) за два кроки через (ab)(cd) і за три — через (a(bc))d.",
)
def bracketings_pentagon(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8.6, 7.2))
    fig.subplots_adjust(0, 0, 1, 1)
    trees = S.bracketings(4)
    lc, rc = S.left_comb(4), trees[0]
    # порядок обходу п'ятикутника: ліва гребінка → (ab)(cd) → права гребінка → a((bc)d) → (a(bc))d
    by = {S.show(t): t for t in trees}
    ring = [by[k] for k in ["((ab)c)d", "(ab)(cd)", "a(b(cd))", "a((bc)d)", "(a(bc))d"]]
    R = 2.6
    pos = {}
    for k, t in enumerate(ring):
        ang = math.pi / 2 + 2 * math.pi * k / 5 + math.pi / 5
        pos[t] = (R * math.cos(ang) * 1.15, R * math.sin(ang))
    for t in ring:
        for u in S.rotations(t):
            if S.show(u) > S.show(t):
                _arrow(ax, pos[t], pos[by[S.show(u)]], color=FAINT, style="-", shrink=48, lw=1.4)
    for t in ring:
        col = BLUE if t == lc else RUST if t == rc else INK
        _draw_tree(ax, t, *pos[t], color=col)
    ax.set(xlim=(-4.3, 4.3), ylim=(-3.8, 3.6), aspect="equal")
    _bare(ax)
    ax.text(0, 0, "кожне ребро —\n$(x+y)+z=x+(y+z)$", ha="center", va="center", fontsize=11,
            color=FAINT)  # fmt: skip
    return _glyphs(fig)


# ── Приклади 1–4 ───────────────────────────────────────────────────────────


@figure(
    "al.01.02-examples",
    node=NODE,
    caption="Приклади 1–4 Вінберга — одна аксіоматика, чотири дуже різні моделі. Числа: ℤ ⊂ ℚ ⊂ ℝ на прямій. Вектори: сума за правилом паралелограма, протилежний — той самий вектор навпаки. Рядки ℝⁿ: покоординатна сума (тут n = 6, стовпчики). Функції: (f+g)(x) = f(x)+g(x) — додаємо графіки по вертикалі.",
)
def examples(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(15, 3.8))
    fig.subplots_adjust(0.02, 0.08, 0.99, 0.86, wspace=0.25)
    ax = axs[0]
    for y, (lab, pts, col) in enumerate([
        ("ℝ", None, INK),
        ("ℚ", [k / 4 for k in range(-12, 13)] + [k / 3 for k in range(-9, 10)], GREEN),
        ("ℤ", list(range(-3, 4)), BLUE),
    ]):  # fmt: skip
        ax.plot([-3.3, 3.3], [y, y], color=FAINT if pts else col, lw=1 if pts else 2.5)
        if pts:
            ax.plot(
                pts,
                [y] * len(pts),
                "|" if lab == "ℚ" else "o",
                color=col,
                ms=8 if lab == "ℚ" else 5,
            )
        ax.text(-3.6, y, lab, ha="right", va="center", fontsize=13, color=col)
    ax.set(xlim=(-4.2, 3.5), ylim=(-0.6, 2.6), title="1) ℤ ⊂ ℚ ⊂ ℝ")
    _bare(ax)

    ax = axs[1]
    a, b = np.array([2.2, 0.6]), np.array([0.7, 1.7])
    for v, c, lab in [(a, BLUE, "a"), (b, GREEN, "b"), (a + b, RUST, "a+b"), (-a, PURPLE, "−a")]:
        ax.annotate("", v, (0, 0), arrowprops=dict(arrowstyle="-|>", color=c, lw=1.8))
        ax.text(*(v * 1.08 + np.array([0.05, 0.05])), lab, color=c, fontsize=12)
    ax.plot(*zip(a, a + b, strict=False), ls=":", color=FAINT)
    ax.plot(*zip(b, a + b, strict=False), ls=":", color=FAINT)
    ax.set(xlim=(-2.6, 3.4), ylim=(-1.0, 2.7), aspect="equal", title="2) вектори")
    _bare(ax)

    ax = axs[2]
    x = rng.integers(-3, 4, 6)
    y = rng.integers(-3, 4, 6)
    idx = np.arange(6)
    ax.bar(idx - 0.27, x, 0.25, color=BLUE, label="a")
    ax.bar(idx, y, 0.25, color=GREEN, label="b")
    ax.bar(idx + 0.27, x + y, 0.25, color=RUST, label="a+b")
    ax.axhline(0, color=FAINT, lw=0.8)
    ax.set_xticks(idx, [f"$a_{k + 1}$" for k in idx])
    ax.legend(frameon=False, fontsize=9, ncol=3, loc="upper center")
    ax.set(title="3) рядки ℝ⁶", ylim=(-6.5, 8))

    ax = axs[3]
    t = np.linspace(0, 2 * math.pi, 300)
    f, g = np.sin(t), 0.5 * np.cos(3 * t) + 0.3
    ax.plot(t, f, color=BLUE, label="f")
    ax.plot(t, g, color=GREEN, label="g")
    ax.plot(t, f + g, color=RUST, lw=2, label="f+g")
    for t0 in (1.0, 4.2):
        i = np.argmin(abs(t - t0))
        ax.plot([t0, t0], [0, f[i]], color=BLUE, lw=3, alpha=0.5)
        ax.plot([t0, t0], [f[i], f[i] + g[i]], color=GREEN, lw=3, alpha=0.5)
    ax.axhline(0, color=FAINT, lw=0.8)
    ax.legend(frameon=False, fontsize=9, ncol=3, loc="upper right")
    ax.set(title="4) функції на [0, 2π]", ylim=(-1.8, 2.2))
    return _glyphs(fig)


# ── Підгрупи ───────────────────────────────────────────────────────────────


@figure(
    "al.01.02-subgroups-z",
    node=NODE,
    caption="Підгрупи ℤ — це nℤ (теорема, задача 1 Вінберга). Перетин підгруп — підгрупа: 4ℤ ∩ 6ℤ = 12ℤ (НСК). Сума — теж: 4ℤ + 6ℤ = 2ℤ (НСД, Безу). Об'єднання 4ℤ ∪ 6ℤ — ні: 4 + 6 = 10 ∉. Нижній рядок — ℤ₊: замкнена щодо додавання, містить 0, але не підгрупа — немає −1.",
)
def subgroups_z(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(11, 4.4))
    fig.subplots_adjust(0.16, 0.04, 0.99, 0.98)
    xs = np.arange(-24, 25)
    rows = [
        ("4ℤ", xs[xs % 4 == 0], BLUE),
        ("6ℤ", xs[xs % 6 == 0], GREEN),
        ("4ℤ ∩ 6ℤ = 12ℤ", xs[xs % 12 == 0], RUST),
        ("4ℤ + 6ℤ = 2ℤ", xs[xs % 2 == 0], PURPLE),
        ("4ℤ ∪ 6ℤ", xs[(xs % 4 == 0) | (xs % 6 == 0)], FAINT),
        ("ℤ₊", xs[xs >= 0], GOLD),
    ]
    for k, (lab, pts, col) in enumerate(rows):
        y = -k
        ax.plot([-25, 25], [y, y], color="#e6e2da", lw=1, zorder=0)
        ax.plot(xs, [y] * len(xs), "o", ms=2.5, color="#d8d3ca", zorder=1)
        ax.plot(pts, [y] * len(pts), "o", ms=6, color=col, zorder=2)
        ax.text(
            -26, y, lab, ha="right", va="center", fontsize=11, color=col if col != FAINT else INK
        )
    ax.plot([10], [-4], "x", ms=10, mew=2.2, color=HILITE)
    ax.text(10, -3.55, "4 + 6 = 10 ∉", ha="center", fontsize=9, color=HILITE)
    ax.plot([-1], [-5], "x", ms=10, mew=2.2, color=HILITE)
    ax.text(-1, -5.45, "−1 ∉", ha="center", va="top", fontsize=9, color=HILITE)
    for x in range(-24, 25, 6):
        ax.text(x, 0.45, str(x), ha="center", fontsize=8, color=FAINT)
    ax.set(xlim=(-25, 25.5), ylim=(-6, 0.8))
    _bare(ax)
    return _glyphs(fig)


@figure(
    "al.01.02-subgroups-r",
    node=NODE,
    kind="webp",
    fps=10,
    caption="Підгрупа ℤ + αℤ ⊂ ℝ, намотана на коло ℝ/ℤ (точки kα mod 1, k = 0, 1, 2, …). Для α = 2/5 точок лише п'ять — підгрупа циклічна, (1/5)ℤ. Для α = √2 точки ніколи не повторюються й заповнюють коло: найбільша дірка → 0, підгрупа щільна. Третього не дано.",
)
def subgroups_r_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, axs = plt.subplots(1, 2, figsize=(9, 4.8))
    fig.subplots_adjust(0.02, 0.02, 0.98, 0.86, wspace=0.05)
    alphas = [(2 / 5, "α = 2/5: циклічна", BLUE), (math.sqrt(2), "α = √2: щільна", RUST)]
    ns = [int(v) for v in np.unique(np.round(np.geomspace(1, 400, 60)))]
    dots, gaps = [], []
    for ax, (_al, lab, col) in zip(axs, alphas, strict=True):
        ax.add_patch(Circle((0, 0), 1, fill=False, ec=FAINT, lw=1))
        ax.set(xlim=(-1.35, 1.35), ylim=(-1.35, 1.35), aspect="equal")
        _bare(ax)
        ax.set_title(lab, fontsize=12, color=col)
        ax.plot([1, 1.12], [0, 0], color=INK, lw=1)
        ax.text(1.16, 0, "0", va="center", fontsize=9)
        (d,) = ax.plot([], [], "o", ms=4, color=col)
        dots.append(d)
        gaps.append(ax.text(0, 0, "", ha="center", va="center", fontsize=10))

    def draw(i):
        n = ns[min(i, len(ns) - 1)]  # останній кадр тримаємо
        for d, g, (al, _, _) in zip(dots, gaps, alphas, strict=True):
            th = 2 * math.pi * G.fractional_orbit(al, n)
            d.set_data(np.cos(th), np.sin(th))
            g.set_text(f"k < {n}\nнайбільша дірка\n{G.max_gap(G.fractional_orbit(al, n)):.3f}")
        return dots + gaps

    _glyphs(fig)
    return FuncAnimation(fig, draw, frames=len(ns) + 15, blit=False)


@figure(
    "al.01.02-plane-subgroup",
    node=NODE,
    caption="Приклад 7. Вектори, паралельні площині Π (площина через 0) — підгрупа: сума й протилежний лишаються в Π. Зсунута площина Π + c — не підгрупа: u + v вистрибує з неї (на висоту 2c), і нуля в ній немає. Підгрупи ℝ³ серед «плоских» множин — це рівно площини й прямі через початок.",
)
def plane_subgroup(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(8.5, 6.2))
    ax = fig.add_subplot(projection="3d")
    fig.subplots_adjust(0, 0, 1, 1)
    s = np.linspace(-1.6, 1.6, 2)
    X, Y = np.meshgrid(s, s)
    for h, col, lab in [(0.0, BLUE, "Π"), (1.0, RUST, "Π + c")]:
        ax.plot_surface(X, Y, 0 * X + h, color=col, alpha=0.13, edgecolor="none")
        ax.text(1.7, -1.7, h + 0.05, lab, color=col, fontsize=13)
    u, v = np.array([1.0, 0.3, 0.0]), np.array([0.2, 1.1, 0.0])
    c = np.array([0, 0, 1.0])
    for base, col in [(np.zeros(3), BLUE), (c, RUST)]:
        for w, lab in [(u, "u"), (v, "v")]:
            p = base + w
            ax.quiver(0, 0, 0, *p, color=col, lw=1.6, arrow_length_ratio=0.08)
            ax.text(*(p * 1.06), lab, color=col, fontsize=11)
    ax.quiver(0, 0, 0, *(u + v), color=BLUE, lw=2.4, arrow_length_ratio=0.08)
    ax.text(*(u + v + np.array([0.05, 0.05, 0.05])), "u+v ∈ Π", color=BLUE, fontsize=11)
    q = 2 * c + u + v
    ax.quiver(0, 0, 0, *q, color=RUST, lw=2.4, arrow_length_ratio=0.06)
    ax.text(*(q + np.array([0.05, 0.05, 0.05])), "(c+u)+(c+v) ∉ Π + c", color=RUST, fontsize=11)
    ax.scatter([0], [0], [0], color=INK, s=18)
    ax.set(xlim=(-1.6, 1.6), ylim=(-1.6, 1.6), zlim=(-0.2, 2.3))
    ax.set_axis_off()
    ax.view_init(elev=16, azim=-58)
    return _glyphs(fig)


# ── Задачі ─────────────────────────────────────────────────────────────────


@figure(
    "al.01.02-problem-1",
    node=NODE,
    caption="Задача 1. Ліворуч — решітка підгруп ℤ/36: вузол ⟨d⟩ = dℤ/36 порядку 36/d, ребро — включення без проміжних; форма — решітка дільників 36 = 2²·3², квадрат 3×3. Праворуч — елементи ℤ/36 на колі; колір — підгрупа ⟨a⟩ = ⟨НСД(a, 36)⟩, яку елемент породжує. Твірні (12 штук, колір ⟨1⟩) — числа, взаємно прості з 36.",
)
def problem_1(rng: np.random.Generator) -> plt.Figure:
    n = 36
    fig, axs = plt.subplots(1, 2, figsize=(12, 5.8), gridspec_kw={"width_ratios": [1, 1.05]})
    fig.subplots_adjust(0.01, 0.02, 0.99, 0.95, wspace=0.05)
    divs = sorted(G.zmod_subgroups(n))
    cols = dict(zip(divs, [RUST, BLUE, GREEN, PURPLE, GOLD, "#4a8a8a", "#8a6a4a", "#b05a7a", INK],
                    strict=True))  # fmt: skip

    def exps(d):
        return (
            sum(1 for k in range(5) if d % 2 ** (k + 1) == 0),
            sum(1 for k in range(5) if d % 3 ** (k + 1) == 0),
        )

    ax = axs[0]
    pos = {}
    for d in divs:
        i, j = exps(d)  # d = 2^i 3^j; підгрупа ⟨d⟩ менша, коли d більше
        pos[d] = ((j - i) * 1.1, -(i + j) * 1.0)
    for d in divs:
        for p in (2, 3):
            if n % (d * p) == 0:
                ax.plot(*zip(pos[d], pos[d * p], strict=False), color=FAINT, lw=1.2, zorder=0)
    for d in divs:
        x, y = pos[d]
        ax.add_patch(Circle((x, y), 0.36, fc="white", ec=cols[d], lw=2))
        ax.text(x, y + 0.08, f"⟨{d}⟩", ha="center", va="center", fontsize=11, color=cols[d])
        ax.text(x, y - 0.17, f"|{n // d}|", ha="center", va="center", fontsize=8, color=FAINT)
    ax.set(xlim=(-2.9, 2.9), ylim=(-4.6, 0.6), aspect="equal")
    ax.set_title("9 підгруп — по одній на дільник 36", fontsize=12)
    _bare(ax)

    ax = axs[1]
    for a in range(n):
        th = math.pi / 2 - 2 * math.pi * a / n
        d = math.gcd(a, n)
        ax.add_patch(Circle((math.cos(th), math.sin(th)), 0.075, fc=cols[d], ec="none"))
        ax.text(1.17 * math.cos(th), 1.17 * math.sin(th), str(a), ha="center", va="center",
                fontsize=8)  # fmt: skip
    for a in (6, 30):
        th = math.pi / 2 - 2 * math.pi * a / n
        ax.add_patch(Circle((math.cos(th), math.sin(th)), 0.12, fill=False, ec=HILITE, lw=1.6))
    ax.text(0, 0.1, "колір a = ⟨НСД(a, 36)⟩", ha="center", fontsize=11)
    ax.text(0, -0.15, "обведено: порядок 6 — лише 6 і 30", ha="center", fontsize=10, color=HILITE)
    ax.set(xlim=(-1.35, 1.35), ylim=(-1.3, 1.3), aspect="equal")
    _bare(ax)
    return _glyphs(fig)


@figure(
    "al.01.02-problem-2",
    node=NODE,
    caption="Задача 2. Підгрупа B ⊂ ℤ², породжена (3,1), (1,3), (5,7): великі точки — B = {(x, y): y ≡ 3x (mod 8)}. Колір кожної точки ℤ² — її клас (y − 3x) mod 8; класів 8 = індекс. Сірий паралелограм на базисі Ерміта (1,3), (0,8) має площу 8 і містить рівно по одному представнику кожного класу; паралелограм на (3,1), (1,3) — теж площа 8, теж фундаментальна область.",
)
def problem_2(rng: np.random.Generator) -> plt.Figure:
    hnf = G.lattice_hnf([(3, 1), (1, 3), (5, 7)])
    fig, ax = plt.subplots(figsize=(10.4, 8.2))
    fig.subplots_adjust(0.05, 0.05, 0.8, 0.97)
    R = 11
    pal = [BLUE, RUST, GREEN, PURPLE, GOLD, "#4a8a8a", "#b05a7a", "#8a6a4a"]
    for x in range(-R, R + 1):
        for y in range(-R, R + 1):
            r = G.lattice_coset((x, y), hnf)[1]
            if r == 0:
                ax.plot(x, y, "o", ms=8.5, color=INK, zorder=3)
            else:
                ax.plot(x, y, "o", ms=4.2, color=pal[r], alpha=0.75, zorder=2)
    ax.add_patch(Polygon([(0, 0), (1, 3), (1, 11), (0, 8)], closed=True, fc="#00000014", ec=INK,
                         lw=1.2, zorder=1))  # fmt: skip
    ax.add_patch(Polygon([(0, 0), (3, 1), (4, 4), (1, 3)], closed=True, fc="none", ec=RUST, lw=1.6,
                         ls="--", zorder=1))  # fmt: skip
    for v, col in [((3, 1), RUST), ((1, 3), RUST), ((5, 7), RUST), ((0, 8), INK)]:
        ax.annotate("", v, (0, 0), arrowprops=dict(arrowstyle="-|>", color=col, lw=1.8), zorder=4)
        ax.text(v[0] + 0.25, v[1] + 0.2, str(v), fontsize=10, color=col, zorder=5)
    for r in range(8):
        ax.plot(
            [],
            [],
            "o",
            color=pal[r] if r else INK,
            label=f"клас {r}" + (": B" if not r else ""),
        )
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1), fontsize=10, frameon=False,
              title="(y − 3x) mod 8")  # fmt: skip
    ax.set_xticks(range(-9, 10, 3))
    ax.set_yticks(range(-9, 10, 3))
    ax.set(xlim=(-R - 0.5, R + 0.5), ylim=(-R - 0.5, R + 0.5), aspect="equal")
    ax.axhline(0, color=FAINT, lw=0.6, zorder=0)
    ax.axvline(0, color=FAINT, lw=0.6, zorder=0)
    return _glyphs(fig)


@figure(
    "al.01.02-problem-3",
    node=NODE,
    caption="Задача 3. Група ℤ/5 × ℤ/5 як дискретний тор 5×5. Нетривіальні власні підгрупи — «прямі через 0»: шість кольорових ліній ⟨(1,k)⟩, k = 0…4, і ⟨(0,1)⟩, по 5 точок кожна; кожна ненульова точка лежить рівно на одній. Разом з {0} і всією групою: p + 3 = 8 підгруп.",
)
def problem_3(rng: np.random.Generator) -> plt.Figure:
    p = 5
    gens = [(1, k) for k in range(p)] + [(0, 1)]
    pal = [BLUE, RUST, GREEN, PURPLE, GOLD, "#4a8a8a"]
    fig, axs = plt.subplots(2, 3, figsize=(11, 7.6))
    fig.subplots_adjust(0.02, 0.02, 0.98, 0.94, wspace=0.12, hspace=0.2)
    for ax, g, col in zip(axs.flat, gens, pal, strict=True):
        line = {(k * g[0] % p, k * g[1] % p) for k in range(p)}
        for x in range(p):
            for y in range(p):
                on = (x, y) in line
                ax.plot(x, y, "o", ms=13 if on else 6, color=col if on else "#d8d3ca")
        ax.text(0, 0, "0", ha="center", va="center", fontsize=8, color="white")
        ax.set_title(f"⟨({g[0]}, {g[1]})⟩", color=col, fontsize=12)
        ax.set(xlim=(-0.6, p - 0.4), ylim=(-0.6, p - 0.4), aspect="equal")
        _bare(ax)
        for t in range(p):
            ax.axhline(t, color="#eeeae2", lw=0.6, zorder=0)
            ax.axvline(t, color="#eeeae2", lw=0.6, zorder=0)
    return _glyphs(fig)


@figure(
    "al.01.02-problem-4",
    node=NODE,
    caption="Задача 4. Зверху: f(x) = sin x + sin √2x (синя) і її зсув на T = 58π = 2π·29 (руда пунктирна) — майже збігаються, бо 29√2 ≈ 41.012 майже ціле. Знизу: відхилення sup|f(x + 2πk) − f(x)| = 2|sin(√2πk)| для k = 1…200 — ніколи не 0 (ірраціональність √2), але як завгодно мале. Періодичних функцій сума — неперіодична, тож вони не утворюють підгрупи.",
)
def problem_4(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(2, 1, figsize=(11, 6.6), gridspec_kw={"height_ratios": [1.2, 1]})
    fig.subplots_adjust(0.07, 0.08, 0.98, 0.93, hspace=0.4)
    r2 = math.sqrt(2)

    def f(s):
        return np.sin(s) + np.sin(r2 * s)

    x = np.linspace(0, 60, 3000)
    T = 2 * math.pi * 29
    ax = axs[0]
    ax.plot(x, f(x), color=BLUE, lw=1.6, label="f(x)")
    ax.plot(x, f(x + T), color=RUST, lw=1.4, ls="--", label="f(x + 58π)")
    ax.plot(x, np.sin(x), color=FAINT, lw=0.8, label="sin x (період 2π)")
    ax.legend(frameon=False, fontsize=9, ncol=3, loc="upper right")
    ax.set(ylim=(-2.4, 2.9), xlabel="x")
    ax.set_title(r"$f(x)=\sin x+\sin\sqrt{2}x$ і майже-період $T=58\pi$", fontsize=12)

    ax = axs[1]
    k = np.arange(1, 201)
    dev = 2 * np.abs(np.sin(r2 * math.pi * k))
    ax.vlines(k, 0, dev, color=BLUE, lw=1)
    best = [i for i in range(len(k)) if dev[i] < min(dev[:i], default=9)]
    ax.plot(k[best], dev[best], "o", color=RUST, ms=5)
    for j, i in enumerate(best[-3:]):
        ax.annotate(f"k={k[i]}: {dev[i]:.3f}", (k[i], dev[i]), (k[i] + 3, 0.75 + 0.35 * j),
                    fontsize=9, color=RUST, bbox=dict(fc="white", ec="none", pad=1), arrowprops=dict(arrowstyle="-", color=RUST, lw=0.6))  # fmt: skip
    ax.set(xlabel="k", ylim=(0, 2.1))
    ax.set_title(r"$\sup_x|f(x+2\pi k)-f(x)| = 2|\sin(\sqrt{2}\pi k)|$", fontsize=12)
    return _glyphs(fig)


@figure(
    "al.01.02-problem-5",
    node=NODE,
    caption="Задача 5. Граф 14 розстановок дужок у a+b+c+d+e (асоціаедр K₅): ребро — один крок асоціативності, 21 ребро. Ярус — відстань від лівої гребінки ((((ab)c)d)e) (синя); права гребінка a(b(c(de))) — на відстані лише 3. Рудим — одна з чотирьох пар на максимальній відстані 4 = діаметр графа.",
)
def problem_5(rng: np.random.Generator) -> plt.Figure:
    trees = S.bracketings(5)
    lc = S.left_comb(5)
    dist = S.rotation_distances(5, lc)
    far = ("(ab)(c(de))", "(a((bc)d))e")
    fig, ax = plt.subplots(figsize=(12, 7.2))
    fig.subplots_adjust(0.01, 0.01, 0.99, 0.99)
    levels: dict[int, list] = {}
    for t in trees:
        levels.setdefault(dist[t], []).append(t)
    pos = {}
    for lv, ts in levels.items():
        ts.sort(key=lambda t: S.show(t))
        for i, t in enumerate(ts):
            pos[t] = ((i - (len(ts) - 1) / 2) * 3.0, -lv * 1.6)
    for t in trees:
        for u in S.rotations(t):
            if S.show(u) < S.show(t):
                ax.plot(*zip(pos[t], pos[u], strict=False), color="#d0cbc2", lw=1.1, zorder=0)
    # шлях довжини 4 між далекою парою
    by = {S.show(t): t for t in trees}
    a, b = by[far[0]], by[far[1]]
    db = S.rotation_distances(5, b)
    path, cur = [a], a
    while cur != b:
        cur = next(u for u in S.rotations(cur) if db[u] == db[cur] - 1)
        path.append(cur)
    for t, u in itertools.pairwise(path):
        ax.plot(*zip(pos[t], pos[u], strict=False), color=RUST, lw=2.4, zorder=1)
    for t in trees:
        col = BLUE if t == lc else RUST if S.show(t) in far else INK
        x, y = pos[t]
        ax.text(x, y, S.show(t), ha="center", va="center", fontsize=11, color=col, zorder=3,
                bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=col, lw=1.2))  # fmt: skip
    for lv in levels:
        ax.text(-8.6, -lv * 1.6, f"відстань {lv}", va="center", fontsize=10, color=FAINT)
    ax.set(xlim=(-9.2, 7.6), ylim=(-3 * 1.6 - 0.8, 0.8))
    _bare(ax)
    return _glyphs(fig)


@figure(
    "al.01.02-problem-6",
    node=NODE,
    caption="Задача 6. Зверху: для n = 1…30 стовпчик — порядок групи φ(n), зафарбований, якщо (ℤ/n)* циклічна (є первісний корінь), і сірий, якщо ні: 21 «так», 9 «ні» — рівно n ∈ {1, 2, 4, pᵏ, 2pᵏ}. Знизу: степені елементів. У (ℤ/9)* степені 2 обходять усі 6 елементів — цикл. У (ℤ/8)* кожен квадрат = 1: три «петлі» довжини 2, елемента порядку 4 немає, тому (ℤ/8)* ≇ ℤ/4.",
)
def problem_6(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(12, 8.4))
    top = fig.add_axes((0.06, 0.62, 0.92, 0.34))
    ns = np.arange(1, 31)
    phi = [G.euler_phi(n) for n in ns]
    cyc = [G.units_cyclic(int(n)) for n in ns]
    top.bar(ns, phi, color=[BLUE if c else "#cfc9be" for c in cyc])
    for n, ph, c in zip(ns, phi, cyc, strict=True):
        top.text(n, ph + 0.2, OK if c else NO, ha="center", fontsize=8, color=BLUE if c else RUST)
    top.set(xticks=ns, xlim=(0.4, 30.6), ylabel="φ(n) = |(ℤ/n)*|", xlabel="n")
    top.set_title("(ℤ/n)* циклічна?", fontsize=12)

    def cycle_panel(rect, n, title):
        ax = fig.add_axes(rect)
        us = G.units(n)
        if G.units_cyclic(n):  # розставляємо по колу в порядку степенів твірної
            g0 = G.primitive_roots(n)[0]
            us = [pow(g0, k, n) for k in range(len(us))]
        th = {u: math.pi / 2 - 2 * math.pi * i / len(us) for i, u in enumerate(us)}
        P = {u: (math.cos(th[u]), math.sin(th[u])) for u in us}
        gen = G.primitive_roots(n)[0] if G.units_cyclic(n) else None
        if gen:
            x = 1
            for _ in range(len(us)):
                y = x * gen % n
                _arrow(ax, P[x], P[y], color=BLUE, rad=0.15, lw=1.4, shrink=12)
                x = y
        else:
            for u in us:
                if u != 1:
                    _arrow(ax, P[u], P[1], color=RUST, rad=0.25, lw=1.2, shrink=12)
        for u in us:
            ax.add_patch(Circle(P[u], 0.13, fc="white", ec=INK, lw=1.2, zorder=3))
            ax.text(*P[u], str(u), ha="center", va="center", fontsize=11, zorder=4)
        ax.set(xlim=(-1.4, 1.4), ylim=(-1.4, 1.4), aspect="equal")
        ax.set_title(title, fontsize=11)
        _bare(ax)

    cycle_panel((0.1, 0.01, 0.34, 0.46), 9, "(ℤ/9)*: 1 → 2 → 4 → 8 → 7 → 5 → 1 (множимо на 2)")
    cycle_panel((0.56, 0.01, 0.34, 0.46), 8, "(ℤ/8)*: x·x = 1 для всіх x")
    return _glyphs(fig)
