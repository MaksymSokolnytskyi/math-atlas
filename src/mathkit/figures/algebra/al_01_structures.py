"""Гл. 1 §1 Вінберга — операції, таблиці Келі, ізоморфізми; застосування."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon

from mathkit.core import groups
from mathkit.core import structures as S
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "al.01.01"
OK, NO = r"$\checkmark$", r"$\times$"
GOOD, BAD = "#dce8d2", "#f1dccf"
# пастельні кольори для елементів у таблицях Келі (колір = значення a∘b)
PASTEL = ("#cfdcea", "#f0d5c4", "#d4e3c8", "#e2d3ea", "#f1e3bd", "#d9d4cc", "#c9e3e0", "#ecd0d6")


def _arrow(ax, a, b, color=FAINT, rad=0.0, lw=1.0, style="-|>", scale=10, shrink=4, ls="-"):
    ax.add_patch(
        FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=scale, shrinkA=shrink,
                        shrinkB=shrink, color=color, lw=lw, ls=ls,
                        connectionstyle=f"arc3,rad={rad}")
    )  # fmt: skip


def _bare(ax):
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)


def _cayley(ax, m: S.Magma, labels: dict, order=None, colors=None, title="", fs=10):
    """Таблиця Келі: клітинка (a, b) зафарбована кольором значення a∘b."""
    order = list(order or m.elements)
    mat = np.array(m.matrix(order))
    pal = colors or PASTEL
    ax.imshow(mat, cmap=ListedColormap([pal[k % len(pal)] for k in range(len(order))]),
              vmin=-0.5, vmax=len(order) - 0.5)  # fmt: skip
    for i, a in enumerate(order):
        for j, b in enumerate(order):
            ax.text(j, i, labels[m(a, b)], ha="center", va="center", fontsize=fs, color=INK)
    ax.set_xticks(range(len(order)), [labels[x] for x in order], fontsize=fs)
    ax.set_yticks(range(len(order)), [labels[x] for x in order], fontsize=fs)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title(title, fontsize=11, pad=24)


def _props(m: S.Magma) -> str:
    rows = [
        ("асоціативна", m.associative()),
        ("комутативна", m.commutative()),
        ("є нейтральний", m.identity() is not None),
        ("усі оборотні", m.inverses() is not None),
    ]
    return "\n".join(f"{OK if ok else NO} {name}" for name, ok in rows)


# ── Операція та замкненість ─────────────────────────────────────────────────


@figure(
    f"{NODE}-closure-table",
    node=NODE,
    caption="Чи є додавання, віднімання, множення й ділення операціями на числових множинах. Операція мусить бути визначена для всіх пар і не виводити за межі множини; у кожній червоній клітинці — конкретний свідок порушення.",
)
def closure_table(rng: np.random.Generator) -> plt.Figure:
    sets = [r"$\mathbb{N}$", r"$\mathbb{Z}_+$", r"$\mathbb{Z}$", r"$\mathbb{Q}$", r"$\mathbb{R}$",
            r"$\mathbb{R}_+$", r"$\mathbb{R}_{<0}$", r"$\mathbb{R}\setminus\mathbb{Q}$"]  # fmt: skip
    ops = ["$+$", "$-$", r"$\times$", r"$\div$"]
    w = {  # None — замкнена; інакше свідок
        0: [None, "$1-2$", None, r"$1\div 2$"],
        1: [None, "$0-1$", None, r"$1\div 0$"],
        2: [None, None, None, r"$1\div 2$"],
        3: [None, None, None, r"$1\div 0$"],
        4: [None, None, None, r"$1\div 0$"],
        5: [None, "$0-1$", None, r"$1\div 0$"],
        6: [None, "$-1-(-2)=1$", "$(-1)(-1)=1$", r"$(-1)\div(-1)$"],
        7: [r"$\sqrt{2}+(-\sqrt{2})=0$", r"$\sqrt{2}-\sqrt{2}=0$", r"$\sqrt{2}\cdot\sqrt{2}=2$",
            r"$\sqrt{2}\div\sqrt{2}=1$"],
    }  # fmt: skip
    fig, ax = plt.subplots(figsize=(10.5, 5.2))
    for i in range(len(sets)):
        for j in range(len(ops)):
            wit = w[i][j]
            ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=GOOD if wit is None else BAD,
                                       edgecolor="white", lw=2))  # fmt: skip
            if wit is None:
                ax.text(j + 0.5, i + 0.5, OK, ha="center", va="center", fontsize=13)
            else:
                ax.text(j + 0.5, i + 0.5, wit, ha="center", va="center", fontsize=9.5)
    ax.set(xlim=(0, len(ops)), ylim=(len(sets), 0))
    ax.set_xticks(np.arange(len(ops)) + 0.5, ops, fontsize=14)
    ax.set_yticks(np.arange(len(sets)) + 0.5, sets, fontsize=13)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title("Замкненість: $a, b \\in M \\Rightarrow a \\circ b \\in M$", fontsize=12, pad=28)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-cayley-tables",
    node=NODE,
    caption="Скінченна операція — це таблиця Келі: рядок a, стовпчик b, у клітинці a∘b (колір — значення). Комутативність видно як симетрію відносно діагоналі; у групі кожен рядок і стовпчик — перестановка (латинський квадрат). «Число однакових цифр» Вінберга — операція без жодної з корисних властивостей, крім комутативності.",
)
def cayley_tables(rng: np.random.Generator) -> plt.Figure:
    z6 = S.zmod_add(6)
    u7 = S.zmod_mul(7, units_only=True)
    s3 = S.Magma.of(groups.symmetric_group(3), groups.mul)
    names = {(0, 1, 2): "$e$", (1, 2, 0): "$r$", (2, 0, 1): "$r^2$",
             (0, 2, 1): "$s_0$", (2, 1, 0): "$s_1$", (1, 0, 2): "$s_2$"}  # fmt: skip
    s3_order = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (2, 1, 0), (1, 0, 2)]
    dig = S.Magma.of(range(16), lambda a, b: S.digits_match(a, b))
    cases = [
        (z6, {k: str(k) for k in range(6)}, None, r"$(\mathbb{Z}/6,\ +)$"),
        (u7, {k: str(k) for k in range(1, 7)}, None, r"$((\mathbb{Z}/7)^\times,\ \cdot\,)$"),
        (s3, names, s3_order, r"$(S_3,\ \circ)$ — рухи трикутника"),
        (
            dig,
            {k: str(k) for k in range(16)},
            None,
            "цифри, що збігаються,\nна $\\{0,\\dots,15\\}$",
        ),
    ]
    fig, axes = plt.subplots(1, 4, figsize=(16, 5.2), gridspec_kw={"width_ratios": [6, 6, 6, 11]})
    for ax, (m, lab, order, title) in zip(axes, cases, strict=True):
        _cayley(ax, m, lab, order=order, title=title, fs=7 if len(m) > 6 else 10)
        ax.text(0.0, -0.06, _props(m), transform=ax.transAxes, va="top", fontsize=9.5)
    fig.subplots_adjust(left=0.03, right=0.99, top=0.82, bottom=0.25, wspace=0.25)
    return fig


# ── Приклад 1: композиція рухів площини некомутативна ──────────────────────

_FLAG = 0.6 * np.array([[0, 0], [0, 2], [1.2, 2], [1.2, 1.6], [0.4, 1.6], [0.4, 1.2], [0.9, 1.2],
                        [0.9, 0.8], [0.4, 0.8], [0.4, 0]]) + np.array([1.8, 0.15])  # fmt: skip


def _rot(p, deg=90):
    t = np.deg2rad(deg)
    return p @ np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]])


def _refl_x(p):
    return p * np.array([1, -1])


def _plane(ax, lim=3.3):
    ax.set(xlim=(-lim, lim), ylim=(-lim, lim), aspect="equal")
    ax.axhline(0, color=FAINT, lw=0.6)
    ax.axvline(0, color=FAINT, lw=0.6)
    _bare(ax)


@figure(
    f"{NODE}-motions",
    node=NODE,
    caption="Приклад 1: множення рухів площини — це композиція. f — поворот на 90° навколо O, g — симетрія відносно осі x. fg (спершу g, потім f) і gf (спершу f, потім g) — дві різні симетрії: відносно прямих y = x та y = −x. Операція асоціативна (як будь-яка композиція), але не комутативна.",
)
def motions(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    seqs = [
        (r"$fg$: спершу $g$, потім $f$", [("$g$", _refl_x), ("$f$", _rot)], "y=x"),
        (r"$gf$: спершу $f$, потім $g$", [("$f$", _rot), ("$g$", _refl_x)], "y=-x"),
    ]
    for ax, (title, steps, mirror) in zip(axes, seqs, strict=True):
        _plane(ax)
        t = np.array([-3, 3])
        ax.plot(t, t if mirror == "y=x" else -t, color=PALETTE[3], lw=1, ls="--")
        shape, colors = _FLAG, [INK, PALETTE[0], PALETTE[1]]
        ax.add_patch(Polygon(shape, closed=True, fc="#e9e4dc", ec=INK, lw=1.2))
        for k, (name, step) in enumerate(steps, 1):
            new = step(shape)
            ax.add_patch(Polygon(new, closed=True, fc="none", ec=colors[k], lw=1.6,
                                 alpha=1.0 if k == 2 else 0.6))  # fmt: skip
            _arrow(ax, shape.mean(0), new.mean(0), color=colors[k], rad=0.3, lw=1.2)
            mid = (shape.mean(0) + new.mean(0)) / 2
            ax.text(*(mid * 1.25), name, color=colors[k], fontsize=13, ha="center")
            shape = new
        ax.text(2.0, 2.6 if mirror == "y=x" else -2.9, f"${mirror}$", color=PALETTE[3], fontsize=10)
        ax.set_title(title, fontsize=12)
    fig.tight_layout()
    return fig


# ── Приклад 2: векторний добуток ────────────────────────────────────────────


@figure(
    f"{NODE}-cross-product",
    node=NODE,
    caption="Приклад 2: векторний добуток — операція на векторах простору, але не асоціативна: (i×i)×j = 0, а i×(i×j) = i×k = −j. Скалярний добуток — взагалі не операція в сенсі §1: його значення — число, а не вектор.",
)
def cross_product(rng: np.random.Generator) -> plt.Figure:
    i, j = np.eye(3)[0], np.eye(3)[1]
    k = np.cross(i, j)
    fig = plt.figure(figsize=(10, 4.8))
    cases = [
        (r"$(\mathbf{i}\times\mathbf{i})\times\mathbf{j} = \mathbf{0}\times\mathbf{j} = \mathbf{0}$",
         [(i, INK, r"$\mathbf{i}$"), (j, PALETTE[0], r"$\mathbf{j}$")], None),
        (r"$\mathbf{i}\times(\mathbf{i}\times\mathbf{j}) = \mathbf{i}\times\mathbf{k} = -\mathbf{j}$",
         [(i, INK, r"$\mathbf{i}$"), (j, PALETTE[0], r"$\mathbf{j}$"),
          (k, PALETTE[2], r"$\mathbf{k}=\mathbf{i}\times\mathbf{j}$")], -j),
    ]  # fmt: skip
    for n, (title, vecs, res) in enumerate(cases, 1):
        ax = fig.add_subplot(1, 2, n, projection="3d")
        for v, c, lab in vecs:
            ax.quiver(0, 0, 0, *v, color=c, lw=2, arrow_length_ratio=0.12)
            ax.text(*(v * 1.15), lab, color=c, fontsize=12)
        if res is None:
            ax.scatter([0], [0], [0], s=60, color=PALETTE[1], zorder=5)
            ax.text(0.1, 0.1, -0.35, "результат: $\\mathbf{0}$", color=PALETTE[1], fontsize=11)
        else:
            ax.quiver(0, 0, 0, *res, color=PALETTE[1], lw=2.5, arrow_length_ratio=0.12)
            ax.text(*(res * 1.25), r"$-\mathbf{j}$", color=PALETTE[1], fontsize=13)
        ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
        ax.set_box_aspect((1, 1, 1))
        ax.view_init(elev=22, azim=-55)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_zticks([])
        ax.set_title(title, fontsize=12)
    fig.subplots_adjust(0, 0.02, 1, 0.9, wspace=0.05)
    return fig


# ── Приклад 3: a ↦ c^a ──────────────────────────────────────────────────────


@figure(
    f"{NODE}-exp-isomorphism",
    node=NODE,
    caption="Приклад 3: a ↦ cᵃ переводить (ℝ, +) у (ℝ_{>0}, ·) для будь-якої основи c > 0, c ≠ 1 — ізоморфізмів багато. Праворуч: рівні кроки додавання на верхній прямій стають рівними відношеннями (кроками множення) на нижній.",
)
def exp_isomorphism(rng: np.random.Generator) -> plt.Figure:
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1, 1.25]})
    a = np.linspace(-3, 3, 300)
    for c, col, lab in [(2, PALETTE[0], "$2^a$"), (math.e, PALETTE[2], "$e^a$"),
                        (10, PALETTE[3], "$10^a$"), (0.5, PALETTE[1], "$(1/2)^a$")]:  # fmt: skip
        ax.plot(a, c**a, color=col, lw=1.8, label=lab)
    ax.axhline(0, color=FAINT, lw=0.8)
    ax.axhline(1, color=FAINT, lw=0.6, ls=":")
    ax.set(ylim=(-0.4, 8.5), xlabel="$a$")
    ax.legend(frameon=False, fontsize=10)
    ax.set_title(r"$c^{a+b} = c^a\,c^b$: значення завжди $>0$", fontsize=11)

    _bare(bx)
    bx.set(xlim=(-1.9, 8.8), ylim=(-0.3, 2.4))
    top = np.arange(-3, 4)
    x_top = (top + 3) * 8 / 6  # рівномірно на [0, 8]
    bx.plot([0, 8], [2, 2], color=INK, lw=1.2)
    bx.plot([0, 8.4], [0.4, 0.4], color=INK, lw=1.2)
    bx.text(-1.8, 2, r"$(\mathbb{R},+)$", va="center", fontsize=11, ha="left")
    bx.text(-1.8, 0.4, r"$(\mathbb{R}_{>0},\cdot)$", va="center", fontsize=11, ha="left")
    for t, xt in zip(top, x_top, strict=True):
        v = 2.0**t
        bx.plot([xt], [2], "o", color=PALETTE[0], ms=5)
        bx.text(xt, 2.13, f"${t}$", ha="center", fontsize=10)
        bx.plot([v], [0.4], "o", color=PALETTE[1], ms=5)
        if t >= -1:
            bx.text(v, 0.22, "$1/2$" if t < 0 else f"${int(v)}$", ha="center", fontsize=9, va="top")
        _arrow(bx, (xt, 1.95), (v, 0.45), color=FAINT, lw=0.8, shrink=2, scale=7)
    bx.annotate("", xy=(x_top[4], 2.32), xytext=(x_top[3], 2.32),
                arrowprops={"arrowstyle": "-|>", "color": PALETTE[0]})  # fmt: skip
    bx.text((x_top[3] + x_top[4]) / 2, 2.36, "$+1$", color=PALETTE[0], ha="center", fontsize=10)
    bx.text(0.05, -0.05, r"$\frac{1}{4}, \frac{1}{8}, \dots \to 0$", fontsize=9, color=FAINT)
    bx.text(5.2, 0.75, r"кожен крок $+1$ $\mapsto$ множення на $2$", color=PALETTE[1], fontsize=10)
    bx.set_title(r"$a \mapsto 2^a$", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-slide-rule-anim",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Логарифмічна лінійка — ізоморфізм log: (ℝ_{>0}, ·) → (ℝ, +), втілений у дерево. Шкали розмічено так, що відстань від 1 до x дорівнює log x; зсунувши верхню шкалу на log x, під числом y на ній читаємо x·y на нижній: додавання відрізків = множення чисел.",
)
def slide_rule_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(9, 3.2))
    fig.subplots_adjust(0.02, 0.05, 0.98, 0.82)
    L = 8.0  # довжина шкали від 1 до 10

    def pos(v):
        return L * np.log10(v)

    def scale(y0, shift, up):
        out = []
        for v in np.r_[np.arange(1, 2, 0.1), np.arange(2, 10.01, 0.5)]:
            major = abs(v - round(v)) < 1e-9
            h = 0.32 if major else 0.16
            x = pos(v) + shift
            ys = (y0, y0 + h) if up else (y0, y0 - h)
            out.append(ax.plot([x, x], ys, color=INK, lw=1.0 if major else 0.6)[0])
            if major:
                ty = y0 + (0.42 if up else -0.42)
                out.append(ax.text(x, ty, f"{round(v)}", ha="center", va="center", fontsize=9))
        return out

    plan = [(2.0, 3.0), (2.5, 3.0), (1.5, 5.0), (3.0, 3.0)]
    frames = []
    prev = 1.0
    for x, y in plan:
        frames += [
            ("slide", prev + (x - prev) * s, None)
            for s in (1 - np.cos(np.linspace(0, np.pi, 14))) / 2
        ]
        frames += [("read", x, y)] * 16
        prev = x
    art: list = []

    def frame(n):
        for a in art:
            a.remove()
        art.clear()
        kind, x, y = frames[n]
        shift = pos(x)
        art.extend(scale(1.0, 0.0, up=True))  # нижня D — зверху має риски вгору
        art.extend(scale(1.05, shift, up=False))  # верхня C — зсунута
        art.append(ax.add_patch(plt.Rectangle((shift - 0.05, 0.4), L + 0.1, 0.65, fc="#f1e3bd",
                                              ec=INK, lw=0.8, alpha=0.35, zorder=0)))  # fmt: skip
        art.append(ax.add_patch(plt.Rectangle((-0.05, 1.0), L + 0.1, 0.8, fc="#cfdcea", ec=INK,
                                              lw=0.8, alpha=0.35, zorder=0)))  # fmt: skip
        art.append(ax.annotate("", xy=(shift, 0.25), xytext=(0, 0.25),
                               arrowprops={"arrowstyle": "-|>", "color": PALETTE[0]}))  # fmt: skip
        art.append(ax.text(shift / 2, 0.08, f"$\\log {x:g}$", color=PALETTE[0], ha="center",
                           fontsize=10))  # fmt: skip
        if kind == "read":
            xr = shift + pos(y)
            art.append(ax.plot([xr, xr], [0.2, 1.95], color=PALETTE[1], lw=1.6)[0])
            art.append(ax.text(xr, 2.05, f"${x:g}\\cdot{y:g} = {x * y:g}$", color=PALETTE[1],
                               ha="center", fontsize=12))  # fmt: skip
        ax.set_title(r"$\log(xy) = \log x + \log y$", fontsize=12)

    ax.set(xlim=(-0.4, L + 0.6), ylim=(-0.1, 2.3))
    _bare(ax)
    ax.text(-0.25, 1.55, "D", fontsize=10, color=FAINT)
    ax.text(-0.25, 0.6, "C", fontsize=10, color=FAINT)
    return FuncAnimation(fig, frame, frames=len(frames))


# ── Приклад 4: паралельні перенесення ──────────────────────────────────────

_HOUSE = np.array([[0, 0], [0.8, 0], [0.8, 0.6], [0.4, 0.95], [0, 0.6]])


@figure(
    f"{NODE}-translations",
    node=NODE,
    caption="Приклад 4: перенесення на b, потім на a — те саме, що одне перенесення на a + b (діагональ паралелограма). Тому a ↦ t_a — ізоморфізм (V, +) ≅ (T, ∘). Обидва порядки ведуть в одну точку, бо a + b = b + a.",
)
def translations(rng: np.random.Generator) -> plt.Figure:
    a, b = np.array([3.2, 0.9]), np.array([1.0, 2.2])
    p0 = np.array([0.3, 0.3])
    fig, ax = plt.subplots(figsize=(7, 5.2))
    ax.set(xlim=(-0.3, 5.4), ylim=(-0.3, 4.4), aspect="equal")
    _bare(ax)
    for off, fc, ec in [(0, "#e9e4dc", INK), (b, "none", PALETTE[0]), (a, "none", PALETTE[2]),
                        (a + b, "#f1e3bd", PALETTE[1])]:  # fmt: skip
        ax.add_patch(Polygon(_HOUSE + p0 + off, closed=True, fc=fc, ec=ec, lw=1.5))
    c = p0 + np.array([0.4, 0.4])
    _arrow(ax, c, c + b, color=PALETTE[0], lw=1.6)
    _arrow(ax, c + b, c + a + b, color=PALETTE[2], lw=1.6)
    _arrow(ax, c, c + a, color=PALETTE[2], lw=1.2, ls="--")
    _arrow(ax, c + a, c + a + b, color=PALETTE[0], lw=1.2, ls="--")
    _arrow(ax, c, c + a + b, color=PALETTE[1], lw=2.2)
    ax.text(*(c + b / 2 + [-0.45, 0]), "$t_b$", color=PALETTE[0], fontsize=13)
    ax.text(*(c + b + a / 2 + [0, 0.15]), "$t_a$", color=PALETTE[2], fontsize=13)
    ax.text(*(c + (a + b) / 2 + [0.15, -0.3]), "$t_{a+b}$", color=PALETTE[1], fontsize=13)
    ax.text(0.0, 4.1, r"$t_a \circ t_b = t_{a+b} = t_b \circ t_a$", fontsize=13)
    return fig


@figure(
    f"{NODE}-translations-anim",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Будиночок їде спершу на b, потім на a (суцільно), а його «двійник» — одразу на a + b (контур). Вони приїжджають в одну точку: t_a ∘ t_b = t_{a+b}. Потім — у зворотному порядку, і результат той самий.",
)
def translations_anim(rng: np.random.Generator) -> FuncAnimation:
    a, b = np.array([3.2, 0.9]), np.array([1.0, 2.2])
    p0 = np.array([0.3, 0.3])
    fig, ax = plt.subplots(figsize=(6.4, 5.0))
    fig.subplots_adjust(0.01, 0.01, 0.99, 0.9)
    ax.set(xlim=(-0.3, 5.4), ylim=(-0.3, 4.4), aspect="equal")
    _bare(ax)
    ax.add_patch(Polygon(_HOUSE + p0, closed=True, fc="#e9e4dc", ec=FAINT, lw=1))
    ax.add_patch(Polygon(_HOUSE + p0 + a + b, closed=True, fc="none", ec=FAINT, lw=1, ls=":"))
    ease = (1 - np.cos(np.linspace(0, np.pi, 18))) / 2
    seq = []  # (зсув будиночка, частка шляху двійника, колір, підпис)
    for u, v, col, lab in [(b, a, PALETTE[0], r"$t_a \circ t_b$: спершу $b$, потім $a$"),
                           (a, b, PALETTE[2], r"$t_b \circ t_a$: спершу $a$, потім $b$")]:  # fmt: skip
        seq += [(s * u, s / 2, col, lab) for s in ease]
        seq += [(u + s * v, 0.5 + s / 2, col, lab) for s in ease]
        seq += [(u + v, 1.0, col, lab)] * 10
    (trail,) = ax.plot([], [], lw=1, color=FAINT)
    body = ax.add_patch(Polygon(_HOUSE + p0, closed=True, fc="#f1e3bd", ec=INK, lw=1.5))
    twin = ax.add_patch(
        Polygon(_HOUSE + p0, closed=True, fc="none", ec=PALETTE[1], lw=1.5, ls="--")
    )
    title = ax.set_title("", fontsize=12)
    half = len(seq) // 2
    path: list = []

    def frame(n):
        pos, t, col, lab = seq[n]
        if n % half == 0:
            path.clear()
        body.set_xy(_HOUSE + p0 + pos)
        body.set_edgecolor(col)
        twin.set_xy(_HOUSE + p0 + t * (a + b))
        path.append(p0 + pos + [0.4, 0.4])
        trail.set_data(*np.array(path).T)
        title.set_text(lab + "; контур — $t_{a+b}$")

    return FuncAnimation(fig, frame, frames=len(seq))


# ── Ізоморфізм = перейменування таблиці ─────────────────────────────────────


@figure(
    f"{NODE}-relabel",
    node=NODE,
    caption="Ізоморфізм — це перейменування елементів, яке переводить таблицю в таблицю. (ℤ/4, +) і ({1, i, −1, −i}, ·) мають ту саму таблицю з точністю до імен (k ↦ iᵏ). Група Клейна (ℤ/2)² теж має 4 елементи, але не ізоморфна ℤ/4: у неї x∘x = e для всіх x (діагональ), а в ℤ/4 — ні. Цю властивість сформульовано лише через операцію, тож ізоморфізм її зберіг би.",
)
def relabel(rng: np.random.Generator) -> plt.Figure:
    z4 = S.zmod_add(4)
    roots = {0: "1", 1: "i", 2: "-1", 3: "-i"}
    c4 = z4.transport(roots)
    klein = S.Magma.of([(0, 0), (0, 1), (1, 0), (1, 1)],
                       lambda x, y: ((x[0] + y[0]) % 2, (x[1] + y[1]) % 2))  # fmt: skip
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.8))
    _cayley(axes[0], z4, {k: f"${k}$" for k in range(4)}, title=r"$(\mathbb{Z}/4,\ +)$", fs=12)
    _cayley(axes[1], c4, {v: f"${v}$" for v in roots.values()}, order=list(roots.values()),
            title=r"$(\{1, i, -1, -i\},\ \cdot\,)$", fs=12)  # fmt: skip
    kl = {(0, 0): "$e$", (0, 1): "$a$", (1, 0): "$b$", (1, 1): "$c$"}
    _cayley(axes[2], klein, kl, title=r"група Клейна $(\mathbb{Z}/2)^2$", fs=12)
    for ax in axes:
        ax.add_patch(plt.Rectangle((-0.5, -0.5), 4, 4, fill=False, ec=FAINT, lw=0.5))
    for d in range(4):
        axes[2].add_patch(plt.Rectangle((d - 0.5, d - 0.5), 1, 1, fill=False, ec=PALETTE[1], lw=2))
        axes[0].add_patch(plt.Rectangle((d - 0.5, d - 0.5), 1, 1, fill=False, ec=PALETTE[1], lw=2))
    axes[0].text(0.5, -0.1, r"$k \mapsto i^k$  $\Rightarrow$", transform=axes[0].transAxes,
                 ha="center", va="top", fontsize=12)  # fmt: skip
    axes[1].text(0.5, -0.1, r"$\cong$: та сама таблиця, інші імена", transform=axes[1].transAxes,
                 ha="center", va="top", fontsize=11)  # fmt: skip
    axes[2].text(0.5, -0.1, r"$\not\cong$: діагональ $x\circ x$ уся $= e$",
                 transform=axes[2].transAxes, ha="center", va="top", fontsize=11, color=PALETTE[1])  # fmt: skip
    fig.subplots_adjust(left=0.04, right=0.99, top=0.84, bottom=0.12, wspace=0.2)
    return fig


# ── Доведення: перенесення комутативності ──────────────────────────────────


def _box(ax, xy, text, color=INK, fc="#faf8f3", w=2.5, h=0.55, fs=11):
    x, y = xy
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.05",
                                fc=fc, ec=color, lw=1.2))  # fmt: skip
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=color)


@figure(
    f"{NODE}-transfer-proof",
    node=NODE,
    caption="Доведення того, що ізоморфізм переносить комутативність, як діаграма. Беремо довільні a', b' ∈ N, повертаємося в M через f⁻¹ (бієктивність), переставляємо множники там (комутативність ∘) і йдемо назад через f (f зберігає операцію). Кожна стрілка — один крок доведення з нотатки.",
)
def transfer_proof(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.set(xlim=(0, 11), ylim=(0, 5))
    _bare(ax)
    ax.text(2.2, 4.6, "$(M, \\circ)$ — комутативна", ha="center", fontsize=12)
    ax.text(8.8, 4.6, "$(N, \\ast)$ — ?", ha="center", fontsize=12)
    ax.plot([5.5, 5.5], [0.3, 4.4], color=FAINT, lw=0.6, ls=":")
    _box(ax, (8.8, 3.8), "$a',\\ b' \\in N$ довільні")
    _box(ax, (2.2, 3.8), "$a = f^{-1}(a'),\\ b = f^{-1}(b')$")
    _box(ax, (2.2, 2.3), "$a \\circ b = b \\circ a$", color=PALETTE[2])
    _box(ax, (8.8, 2.3), "$a' \\ast b' = f(a) \\ast f(b) = f(a \\circ b)$", w=3.6)
    _box(ax, (8.8, 0.8), "$f(b \\circ a) = f(b) \\ast f(a) = b' \\ast a'$", w=3.6)
    _arrow(ax, (7.5, 3.8), (3.5, 3.8), color=PALETTE[0], lw=1.4)
    ax.text(5.5, 3.95, "(1) $f$ бієкція: є $f^{-1}$", ha="center", fontsize=10, color=PALETTE[0])
    _arrow(ax, (2.2, 3.5), (2.2, 2.6), color=PALETTE[2], lw=1.4)
    ax.text(2.35, 3.05, "(2) комутативність $\\circ$", fontsize=10, color=PALETTE[2])
    _arrow(ax, (3.5, 2.3), (6.95, 2.3), color=PALETTE[1], lw=1.4)
    ax.text(5.2, 2.45, "(3) $f$ зберігає операцію", ha="center", fontsize=10, color=PALETTE[1])
    _arrow(ax, (8.8, 2.0), (8.8, 1.1), color=PALETTE[2], lw=1.4)
    ax.text(
        8.95, 1.55, "(4) рівні аргументи ($a\\circ b=b\\circ a$)", fontsize=10, color=PALETTE[2]
    )
    ax.text(2.2, 0.8, "Висновок: $a' \\ast b' = b' \\ast a'$", ha="center", fontsize=12,
            color=PALETTE[1])  # fmt: skip
    _arrow(ax, (6.95, 0.8), (4.1, 0.8), color=PALETTE[1], lw=1.0, ls="--")
    return fig


# ── Контрприклад на умову «бієктивність»: знак перестановки ─────────────────


@figure(
    f"{NODE}-sign-collapse",
    node=NODE,
    caption="Без бієктивності властивості не переносяться. sgn: S₃ → {±1} зберігає операцію (гомоморфізм), але склеює по три елементи. Перефарбуйте таблицю S₃ за знаком — вийде таблиця {±1}, комутативна, хоча S₃ некомутативна. Блоки 3×3 — це фактогрупа S₃/A₃ з an.01.03.",
)
def sign_collapse(rng: np.random.Generator) -> plt.Figure:
    s3 = S.Magma.of(groups.symmetric_group(3), groups.mul)
    order = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (2, 1, 0), (1, 0, 2)]
    names = dict(zip(order, ["$e$", "$r$", "$r^2$", "$s_0$", "$s_1$", "$s_2$"], strict=True))
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.6), gridspec_kw={"width_ratios": [6, 6, 2.6]})
    _cayley(axes[0], s3, names, order=order, title=r"$(S_3, \circ)$: некомутативна")
    sgn = {p: groups.sign(p) for p in order}
    mat = np.array([[sgn[s3(a, b)] for b in order] for a in order])
    axes[1].imshow(mat, cmap=ListedColormap([PASTEL[1], PASTEL[0]]), vmin=-1, vmax=1)
    for i in range(6):
        for j in range(6):
            axes[1].text(
                j, i, "$+$" if mat[i, j] > 0 else "$-$", ha="center", va="center", fontsize=12
            )
    axes[1].set_xticks(range(6), [names[x] for x in order])
    axes[1].set_yticks(range(6), [names[x] for x in order])
    axes[1].xaxis.tick_top()
    axes[1].tick_params(length=0)
    for s in axes[1].spines.values():
        s.set_visible(False)
    axes[1].axhline(2.5, color=INK, lw=1.5)
    axes[1].axvline(2.5, color=INK, lw=1.5)
    axes[1].set_title(r"$\mathrm{sgn}(a \circ b)$", fontsize=11, pad=24)
    pm = S.Magma.of([1, -1], lambda x, y: x * y)
    _cayley(axes[2], pm, {1: "$+$", -1: "$-$"}, colors=(PASTEL[0], PASTEL[1]),
            title=r"$(\{\pm1\}, \cdot)$" + "\nкомутативна", fs=12)  # fmt: skip
    fig.tight_layout()
    return fig


# ── Застосування ────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-reduction",
    node=NODE,
    caption="Асоціативність = свобода розставляти дужки = паралелізм. Ліворуч: послідовна згортка (глибина n − 1) і дерево (глибина log₂ n) дають той самий результат лише для асоціативної операції. Праворуч: додавання float32 не асоціативне, тому порядок впливає на похибку суми n випадкових чисел — дерево (pairwise) точніше за послідовний цикл.",
)
def reduction(rng: np.random.Generator) -> plt.Figure:
    fig, (ax, cx, bx) = plt.subplots(
        1, 3, figsize=(14, 4.8), gridspec_kw={"width_ratios": [1, 1, 1.2]}
    )
    n = 8

    def leaves(a):
        _bare(a)
        a.set(xlim=(-0.6, n - 0.4), ylim=(-0.6, 5.0))
        for i in range(n):
            a.text(i, 0, f"$x_{{{i + 1}}}$", ha="center", va="center", fontsize=10,
                   bbox={"boxstyle": "round", "fc": "#faf8f3", "ec": INK, "lw": 0.8})  # fmt: skip

    # послідовна згортка: (((x1+x2)+x3)+…) — «гусениця» глибини n−1
    leaves(ax)
    prev, dy = (0.0, 0.0), 0.62
    for k in range(1, n):
        node = (k - 0.5 + 0.5 * (k == n - 1) * 0, dy * k)
        _arrow(ax, (prev[0], prev[1] + 0.2), node, color=PALETTE[1], lw=1, shrink=2)
        _arrow(ax, (k, 0.2), node, color=PALETTE[1], lw=1, shrink=2)
        ax.plot(*node, "o", color=PALETTE[1], ms=5)
        prev = node
    ax.set_title(r"цикл: $(((x_1+x_2)+x_3)+\dots)$" + "\nглибина 7 — лише послідовно", fontsize=11)

    # дерево: ((x1+x2)+(x3+x4))+… — глибина log2 n, рівні рахуються паралельно
    leaves(cx)
    level, y = np.arange(n, dtype=float), 0.0
    while len(level) > 1:
        nxt = (level[0::2] + level[1::2]) / 2
        for k, x in enumerate(nxt):
            for src in (level[2 * k], level[2 * k + 1]):
                _arrow(cx, (src, y + 0.2), (x, y + 1.3), color=PALETTE[0], lw=1, shrink=2)
            cx.plot([x], [y + 1.3], "o", color=PALETTE[0], ms=6)
        level, y = nxt, y + 1.3
    cx.set_title("дерево: глибина 3 — рівні паралельно\nрезультат той самий $\\Leftarrow$ асоціативність",
                 fontsize=11)  # fmt: skip

    ns = np.unique(np.logspace(2, 6, 14).astype(int))
    seq_err, pair_err = [], []
    for m in ns:
        x = rng.random(m).astype(np.float32)
        exact = math.fsum(x.astype(np.float64))
        acc = np.cumsum(x, dtype=np.float32)[-1]  # cumsum — саме послідовний цикл
        seq_err.append(abs(float(acc) - exact) / exact)
        pair_err.append(abs(float(np.sum(x, dtype=np.float32)) - exact) / exact)  # numpy: pairwise
    bx.loglog(ns, seq_err, "o-", color=PALETTE[1], label="послідовно")
    bx.loglog(ns, np.maximum(pair_err, 1e-9), "s-", color=PALETTE[0], label="дерево (pairwise)")
    bx.set(xlabel="$n$", ylabel="відносна похибка суми (float32)")
    bx.legend(frameon=False)
    bx.set_title(r"$(0.1+0.2)+0.3 \neq 0.1+(0.2+0.3)$ у float", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-discrete-log",
    node=NODE,
    caption="Та сама ідея, що в прикладі 3, — у криптографії. Ліворуч a ↦ 2ᵃ на ℝ: гладка монотонна крива, обернути її (логарифм) легко. Праворуч a ↦ 2ᵃ mod 101 — ізоморфізм (ℤ/100, +) → ((ℤ/101)ˣ, ·): обчислити легко, а обернути (дискретний логарифм) для великих модулів практично неможливо. Ізоморфні моделі, але різна обчислювальна складність — «вибір моделі не байдужий».",
)
def discrete_log(rng: np.random.Generator) -> plt.Figure:
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.4))
    a = np.linspace(0, 6.6, 300)
    ax.plot(a, 2**a, color=PALETTE[0], lw=2)
    ax.set(xlabel="$a$", ylabel="$2^a$")
    ax.set_title(r"$(\mathbb{R}, +) \to (\mathbb{R}_{>0}, \cdot)$", fontsize=11)
    p = 101
    ks = np.arange(p - 1)
    vals = np.array([pow(2, int(k), p) for k in ks])
    bx.scatter(ks, vals, s=10, color=PALETTE[1])
    bx.set(xlabel="$a \\in \\mathbb{Z}/100$", ylabel="$2^a$ mod 101")
    bx.set_title(r"$(\mathbb{Z}/100, +) \to ((\mathbb{Z}/101)^\times, \cdot)$", fontsize=11)
    fig.tight_layout()
    return fig
