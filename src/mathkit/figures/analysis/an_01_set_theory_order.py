"""Гл. I §4 — відношення порядку: діаграми Гассе, межі й sup, R̄, монотонність, застосування."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

from mathkit.core import order
from mathkit.core.relations import Relation
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.01.04"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _arrow(ax, a, b, color=FAINT, rad=0.0, lw=1.0, style="-|>", scale=9, shrink=5):
    ax.add_patch(
        FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=scale, shrinkA=shrink,
                        shrinkB=shrink, color=color, lw=lw, connectionstyle=f"arc3,rad={rad}")
    )  # fmt: skip


def _ranks(r: Relation) -> dict:
    """Висота елемента = довжина найдовшого ланцюга під ним (для розкладки діаграми Гассе)."""
    cov = order.covers(r)
    rank: dict = {}
    for x in order.linear_extension(r):
        rank[x] = max((rank[a] + 1 for a, b in cov if b == x), default=0)
    return rank


def _stable(x) -> str:
    """Ключ сортування, що не залежить від PYTHONHASHSEED (repr множини — залежить)."""
    return str(sorted(map(_stable, x))) if isinstance(x, frozenset | set) else repr(x)


def _hasse(ax, r: Relation, pos: dict, label=str, hi=(), bad=None, color=INK, size=11):
    for a, b in sorted(order.covers(r), key=lambda e: (_stable(e[0]), _stable(e[1]))):
        ax.plot(*zip(pos[a], pos[b], strict=True), color=FAINT, lw=1.1, zorder=1)
    for x, (px, py) in pos.items():
        c = RUST if x in hi else color
        ax.text(px, py, label(x), ha="center", va="center", fontsize=size, color=c, zorder=3,
                bbox={"boxstyle": "round,pad=0.25", "fc": "white", "ec": c, "lw": 0.9})  # fmt: skip
    if bad is not None:
        (x0, y0), (x1, y1) = pos[bad[0]], pos[bad[1]]
        ax.plot([x0, x1], [y0, y1], ls=(0, (3, 3)), color=RUST, lw=1.0, zorder=0)
    ax.axis("off")
    ax.margins(0.15)


def _layout(r: Relation, key=repr, width=1.0) -> dict:
    rank = _ranks(r)
    levels: dict[int, list] = {}
    for x in sorted(r.universe, key=key):
        levels.setdefault(rank[x], []).append(x)
    pos = {}
    for h, xs in levels.items():
        for i, x in enumerate(xs):
            pos[x] = ((i - (len(xs) - 1) / 2) * width, h)
    return pos


# ── Розбір: чотири порядки з прикладів 1°–6° ────────────────────────────────


@figure(
    f"{NODE}-hasse",
    node=NODE,
    caption="Діаграми Гассе: ребро йде вгору від x до y, якщо x < y і між ними нічого немає; решту пар відновлює транзитивність. Ланцюг — повний порядок; подільність, включення й хаотичний порядок — ні: пунктир з'єднує пару непорівнянних елементів.",
)
def hasse(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(
        1, 4, figsize=(10.5, 3.6), gridspec_kw={"width_ratios": [0.6, 1.2, 1.4, 1.1]}
    )
    chain = Relation.of(lambda x, y: x <= y, range(1, 6))
    _hasse(axs[0], chain, {k: (0, k) for k in range(1, 6)})
    axs[0].set_title("1°  {1,…,5}, $\\leq$\nповний порядок", fontsize=10)

    div = order.divisibility(12)
    div = Relation.of(lambda a, b: b % a == 0, [d for d in range(1, 13) if 12 % d == 0])
    pos = {1: (0, 0), 2: (-0.7, 1), 3: (0.7, 1), 4: (-1.0, 2), 6: (0.4, 2), 12: (-0.3, 3)}
    _hasse(axs[1], div, pos, hi=(4, 6), bad=(4, 6))
    axs[1].set_title("5°  дільники 12, «a ділить b»\n4 і 6 непорівнянні", fontsize=10)

    inc = order.inclusion("abc")

    def name(s):
        return "{" + ",".join(sorted(s)) + "}" if s else "$\\varnothing$"

    pos = _layout(inc, key=lambda s: sorted(s), width=1.2)
    a, b = frozenset("a"), frozenset("bc")
    _hasse(axs[2], inc, pos, label=name, hi=(a, b), bad=(a, b), size=9)
    axs[2].set_title("3°  частини {a,b,c}, $\\subset$\n{a} і {b,c} непорівнянні", fontsize=10)

    ch = order.chaotic(range(4))
    _hasse(axs[3], ch, {k: (k, 0) for k in range(4)}, hi=(0, 3), bad=(0, 3))
    axs[3].set_ylim(-1.5, 1.5)
    axs[3].set_title(
        "6°  хаотичний: $x\\leq y \\Leftrightarrow x=y$\nбудь-які два різні непорівнянні",
        fontsize=10,
    )
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-pointwise",
    node=NODE,
    caption="Приклад 4°: поточковий порядок на функціях. f ≤ g — графік f ніде не вище за g. Строге f < g означає лише «f ≤ g і f ≠ g»: графіки можуть торкатися. Функції, що перетинаються, непорівнянні.",
)
def pointwise(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(0, 1, 300)
    fig, axs = plt.subplots(1, 3, figsize=(10, 3.0), sharey=True)
    cases = [
        (
            0.3 + 0.2 * np.sin(6 * x),
            0.8 + 0.15 * np.cos(5 * x),
            "$f\\leq g$ (і навіть $f<g$ скрізь)",
        ),
        (0.4 + 0.3 * (x - 0.5) ** 2 * 4 - 0.3, 0.4 + 0.0 * x, "$f<g$, але $f(1/2)=g(1/2)$"),
        (0.2 + 0.8 * x, 0.9 - 0.7 * x, "перетинаються: непорівнянні"),
    ]
    for ax, (f, g, title) in zip(axs, cases, strict=True):
        if title.startswith("$f<g$"):
            f, g = -((x - 0.5) ** 2) * 2.4 + 0.6, 0.6 + 0.0 * x
        ax.fill_between(x, f, g, where=g >= f, color=BLUE, alpha=0.12, lw=0)
        ax.plot(x, f, color=BLUE, lw=1.8, label="$f$")
        ax.plot(x, g, color=RUST, lw=1.8, label="$g$")
        ax.set_title(title, fontsize=10)
        ax.set_xlabel("$x\\in F$")
    axs[1].plot([0.5], [0.6], "o", color=INK, ms=4)
    axs[2].fill_between(
        x,
        0.2 + 0.8 * x,
        0.9 - 0.7 * x,
        where=(0.9 - 0.7 * x) < (0.2 + 0.8 * x),
        color=RUST,
        alpha=0.12,
        lw=0,
    )
    axs[0].legend(frameon=False, loc="lower center", ncol=2)
    axs[0].set_ylim(-0.12, 1.05)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-lex-vs-product",
    node=NODE,
    caption="Два порядки на N²: поточковий (добуток) і лексикографічний. Сині точки — ті, що ≤ p, руді — ≥ p. У добутку лишається два «кути» непорівнянних точок; лексикографічний порядок повний — він спершу порівнює першу координату, і лише при рівності — другу.",
)
def lex_vs_product(rng: np.random.Generator) -> plt.Figure:
    n, p = 7, (3, 3)
    pts = [(i, j) for i in range(n) for j in range(n)]
    fig, axs = plt.subplots(1, 2, figsize=(8.6, 4.0))
    rules = [
        (
            lambda a, b: a[0] <= b[0] and a[1] <= b[1],
            "добуток: $(a,b)\\leq(c,d)\\Leftrightarrow a\\leq c,\\ b\\leq d$",
        ),
        (lambda a, b: order.lex_le(a, b), "лексикографічний: спершу перша координата"),
    ]
    for ax, (le, title) in zip(axs, rules, strict=True):
        for q in pts:
            if q == p:
                c, s = INK, 70
            elif le(q, p):
                c, s = BLUE, 34
            elif le(p, q):
                c, s = RUST, 34
            else:
                c, s = "#d8d4ca", 24
            ax.scatter(*q, color=c, s=s, zorder=3)
        ax.annotate("$p$", p, xytext=(6, 6), textcoords="offset points", fontsize=12)
        ax.set(
            xlim=(-0.6, n - 0.4),
            ylim=(-0.6, n - 0.4),
            aspect="equal",
            xticks=range(n),
            yticks=range(n),
        )
        ax.set_title(title, fontsize=10)
    axs[0].text(5.2, 0.6, "непорівнянні", color=FAINT, fontsize=9, ha="center")
    fig.tight_layout()
    return fig


# ── мажоранти, максимум, sup ────────────────────────────────────────────────


def _line(ax, y, lo=-0.4, hi=2.4):
    ax.plot([lo, hi], [y, y], color=INK, lw=0.8)


@figure(
    f"{NODE}-bounds",
    node=NODE,
    caption="Мажоранти на прямій. Відкритий інтервал ]0, 1[ мажорований, множина мажорант — [1, +∞[, її мінімум 1 — точна верхня грань, але не максимум (1 ∉ A). Замкнений [0, 1] має максимум 1 = sup. Немажорована частина не має мажорант зовсім.",
)
def bounds(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8.4, 3.3))
    rows = [
        (2.0, "$A=\\,]0,1[$", False, True),
        (1.0, "$A=[0,1]$", True, True),
        (0.0, "$A=[0,+\\infty[$", True, False),
    ]
    for y, name, closed, bounded in rows:
        _line(ax, y)
        hi = 1.0 if bounded else 2.4
        ax.plot([0, hi], [y, y], color=BLUE, lw=4, solid_capstyle="butt", alpha=0.85)
        ax.plot([0], [y], "o", ms=7, mfc=BLUE if closed else "white", mec=BLUE, zorder=4)
        if bounded:
            ax.plot([1], [y], "o", ms=7, mfc=BLUE if closed else "white", mec=BLUE, zorder=4)
            ax.add_patch(Rectangle((1, y + 0.13), 1.4, 0.12, color=RUST, alpha=0.35, lw=0))
            ax.text(1.75, y + 0.33, "мажоранти $[1,+\\infty[$", color=RUST, fontsize=9, ha="center")
            note = "sup $=1=\\max A$" if closed else "sup $=1\\notin A$: максимуму немає"
            ax.annotate(note, (1, y), xytext=(1.0, y - 0.42), fontsize=9, ha="center",
                        arrowprops={"arrowstyle": "-", "color": FAINT, "lw": 0.7})  # fmt: skip
        else:
            ax.text(
                1.75,
                y + 0.3,
                "мажорант немає, sup не існує в $\\mathbb{R}$",
                color=RUST,
                fontsize=9,
                ha="center",
            )
        ax.text(-0.55, y, name, ha="right", va="center", fontsize=11)
    ax.set(xlim=(-1.5, 2.5), ylim=(-0.6, 2.6))
    ax.axis("off")
    for t in (0, 1, 2):
        ax.text(t, -0.55, str(t), ha="center", fontsize=9, color=FAINT)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-no-sup",
    node=NODE,
    caption="Мажоранти є — точної верхньої грані немає. Ліворуч: у порядку a, b < c, d мажоранти {a, b} — це c і d, але вони непорівнянні, найменшої немає. Праворуч: у Q множина {x : x² < 2} мажорована (2, 3/2, 17/12, …), проте кожну раціональну мажоранту можна зменшити (крок Ньютона), а √2 ∉ Q. Теорема 2 — саме те, що відрізняє R від Q.",
)
def no_sup(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.4), gridspec_kw={"width_ratios": [0.8, 1.6]})
    r = Relation.of(lambda x, y: x == y or (x in "ab" and y in "cd"), "abcd")
    _hasse(
        axs[0],
        r,
        {"a": (-0.6, 0), "b": (0.6, 0), "c": (-0.6, 1), "d": (0.6, 1)},
        hi=("c", "d"),
        size=12,
    )
    axs[0].plot([-0.6, 0.6], [1, 1], ls=(0, (3, 3)), color=RUST, lw=1)
    axs[0].set_title("мажоранти {a,b}: c, d —\nнайменшої немає", fontsize=10)

    ax = axs[1]
    from fractions import Fraction

    u, majs = Fraction(2), []
    for _ in range(4):
        majs.append(u)
        u = (u + 2 / u) / 2
    xs = np.linspace(0, 1.414, 400)
    ax.plot([0, 2.1], [0, 0], color=INK, lw=0.8)
    ax.plot([0, math.sqrt(2)], [0, 0], color=BLUE, lw=5, alpha=0.6, solid_capstyle="butt")
    ax.text(
        0.7, 0.13, "$A=\\{x\\in\\mathbb{Q}_{+}: x^2<2\\}$", color=BLUE, fontsize=10, ha="center"
    )
    for k, m in enumerate(majs):
        ax.plot([float(m)], [0], "|", color=RUST, ms=16, mew=2)
        lab = f"${m.numerator}/{m.denominator}$" if m.denominator > 1 else f"${m.numerator}$"
        if k < 3:
            ax.annotate(lab, (float(m), -0.03), xytext=(float(m) + 0.12 * k, -0.2 - 0.12 * k), color=RUST,
                        fontsize=9, ha="left", va="top",
                        arrowprops={"arrowstyle": "-", "color": RUST, "lw": 0.5})  # fmt: skip
    ax.plot([math.sqrt(2)], [0], "o", ms=8, mfc="white", mec=INK, zorder=4)
    ax.annotate("$\\sqrt{2}\\notin\\mathbb{Q}$", (math.sqrt(2), 0), xytext=(1.2, 0.42), fontsize=10,
                arrowprops={"arrowstyle": "-", "color": FAINT, "lw": 0.7})  # fmt: skip
    ax.text(
        1.75,
        0.42,
        "мажоранти $u\\mapsto\\frac{1}{2}(u+\\frac{2}{u})$",
        color=RUST,
        fontsize=9,
        ha="center",
    )
    del xs
    ax.set(xlim=(-0.1, 2.2), ylim=(-0.45, 0.6))
    ax.axis("off")
    ax.set_title("у $\\mathbb{Q}$: мажорована, але без sup", fontsize=10)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-sup-anim",
    node=NODE,
    kind="webp",
    fps=6,
    caption="Теорема 2, умова b): яке б b₁ < b ми не взяли, у вікні [b₁, b] знайдеться точка A. Тут A = {1 − 1/n}: sup A = 1 не досягається, але вікно, хоч як його звужуй, ніколи не порожнє — у ньому все більше точок з усе більшими n.",
)
def sup_anim(rng: np.random.Generator) -> FuncAnimation:
    ns = np.unique(np.round(np.geomspace(1, 1e5, 5000)))
    a = 1 - 1 / ns
    widths = np.geomspace(0.6, 0.004, 36)
    widths = np.r_[widths, [widths[-1]] * 8]
    fig, axs = plt.subplots(2, 1, figsize=(7.2, 3.6), gridspec_kw={"height_ratios": [1, 1]})
    for ax in axs:
        ax.axis("off")
    title = fig.suptitle(" ", fontsize=11)

    def draw(ax, lo, hi, w, label):
        ax.clear()
        ax.axis("off")
        ax.set(xlim=(lo, hi), ylim=(-0.6, 0.8))
        ax.plot([lo, hi], [0, 0], color=INK, lw=0.8)
        b1 = 1 - w
        ax.add_patch(Rectangle((b1, -0.25), w, 0.5, color=GOLD, alpha=0.25, lw=0))
        inside = (a >= b1) & (a <= 1)
        vis = (a >= lo) & (a <= hi)
        ax.scatter(a[vis & ~inside], np.zeros((vis & ~inside).sum()), s=10, color=FAINT, zorder=3)
        ax.scatter(a[vis & inside], np.zeros((vis & inside).sum()), s=14, color=BLUE, zorder=3)
        ax.plot([1], [0], "o", ms=7, mfc="white", mec=RUST, zorder=4)
        ax.text(1, 0.4, "$b=\\sup A=1$", color=RUST, ha="center", fontsize=9)
        ax.text(b1, -0.5, "$b_1$", color=INK, ha="center", fontsize=10)
        ax.text(lo, 0.55, label, fontsize=8, color=FAINT, va="center")

    def frame(i: int):
        w = widths[i]
        draw(axs[0], -0.05, 1.08, w, "уся картина")
        draw(axs[1], 1 - 3 * w, 1 + 0.5 * w, w, "лупа: вікно $[b_1, b]$")
        n0 = math.ceil(1 / w)
        title.set_text(
            f"$b - b_1 = {w:.3f}$:  у вікні всі $1-1/n$ з $n\\geq {n0}$ — нескінченно багато"
        )
        return ()

    fig.subplots_adjust(top=0.86, bottom=0.02, hspace=0.25)
    return FuncAnimation(fig, frame, frames=len(widths), blit=False)


# ── обвідна (I, 4; 2) ───────────────────────────────────────────────────────


@figure(
    f"{NODE}-envelope",
    node=NODE,
    caption="(I, 4; 2): sup сім'ї функцій у R^F — це верхня обвідна f₀(x) = sup f(x), знову функція. Ліворуч: sup дотичних до x² — опукла кусково-лінійна функція (так влаштовані max-affine моделі й ReLU = sup(0, x)). Праворуч — два «зовсім різні» поняття Шварца: обвідна f₀ (функція) і число sup усіх значень (пунктир) — максимум обвідної.",
)
def envelope(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-2, 2, 400)
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.6))
    ax = axs[0]
    ts = np.linspace(-1.8, 1.8, 7)
    fs = np.stack([2 * t * x - t**2 for t in ts])
    for f in fs:
        ax.plot(x, f, color=FAINT, lw=0.8)
    ax.plot(x, order.upper_envelope(fs), color=BLUE, lw=2.4, label="$f_0=\\sup_{t}\\,(2tx-t^2)$")
    ax.plot(x, x**2, color=RUST, lw=1.2, ls="--", label="$x^2$")
    ax.set(ylim=(-1.5, 4.2), xlabel="$x$")
    ax.legend(frameon=False, fontsize=9, loc="upper center")
    ax.set_title("sup дотичних — опукла обвідна", fontsize=10)

    ax = axs[1]
    shifts = np.linspace(0, 2.4, 5)
    fam = np.stack(
        [0.9 * np.exp(-((x - s + 1.2) ** 2) / 0.18) * (0.5 + 0.2 * k) for k, s in enumerate(shifts)]
    )
    for f in fam:
        ax.plot(x, f, color=FAINT, lw=0.9)
    f0 = order.upper_envelope(fam)
    ax.plot(x, f0, color=BLUE, lw=2.2, label="$f_0(x)=\\sup_{f\\in A} f(x)$ — функція")
    ax.axhline(f0.max(), color=RUST, ls="--", lw=1.2, label="$\\sup_{x,f} f(x)$ — число")
    ax.set(ylim=(-0.05, 1.75), xlabel="$x$")
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    ax.set_title("два різні sup", fontsize=10)
    fig.tight_layout()
    return fig


# ── монотонні відображення ──────────────────────────────────────────────────


@figure(
    f"{NODE}-monotone",
    node=NODE,
    caption="Зростаючі відображення. Ліворуч — на R: зростаюча (може мати плато), строго зростаюча, спадна. Праворуч — між порядками: «кількість простих множників» Ω переводить подільність у ≤ (a | b ⇒ Ω(a) ≤ Ω(b)) і навіть строго зростає, але 2 і 3 склеює — без повноти порядку строге зростання не дає ін'єктивності.",
)
def monotone(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.7), gridspec_kw={"width_ratios": [1, 1.25]})
    ax = axs[0]
    x = np.linspace(0, 3, 300)
    ax.plot(
        x,
        np.clip(x - 1, 0, 1) + 0.3 * np.floor(x),
        color=BLUE,
        lw=2,
        label="зростаюча (плато, стрибки)",
    )
    ax.plot(x, 0.25 * x**1.6 + 0.1, color=GREEN, lw=2, label="строго зростаюча")
    ax.plot(x, 2.2 - 0.6 * x, color=RUST, lw=2, label="спадна")
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")
    ax.set(xlabel="$x$", ylim=(-0.1, 2.6))
    ax.set_title("$x\\leq y\\Rightarrow f(x)\\leq f(y)$  (I, 4; 3)", fontsize=10)

    ax = axs[1]
    divs = [1, 2, 3, 4, 6, 12]
    omega = {1: 0, 2: 1, 3: 1, 4: 2, 6: 2, 12: 3}
    pos = {1: (0, 0), 2: (-0.7, 1), 3: (0.7, 1), 4: (-1.0, 2), 6: (0.4, 2), 12: (-0.3, 3)}
    div = Relation.of(lambda a, b: b % a == 0, divs)
    _hasse(ax, div, pos)
    for k in range(4):
        ax.text(3.0, k, str(k), ha="center", va="center", fontsize=11,
                bbox={"boxstyle": "round,pad=0.25", "fc": "white", "ec": GREEN})  # fmt: skip
        if k:
            ax.plot([3.0, 3.0], [k - 1 + 0.2, k - 0.2], color=FAINT, lw=1.1)
    for d in divs:
        _arrow(
            ax,
            (pos[d][0] + 0.15, pos[d][1]),
            (2.85, omega[d]),
            color=GREEN if d not in (2, 3) else RUST,
            rad=-0.08,
            lw=0.8,
            shrink=8,
        )
    ax.text(-0.3, 3.55, "дільники 12, |", ha="center", fontsize=10)
    ax.text(3.0, 3.55, "$(\\mathbb{N},\\leq)$", ha="center", fontsize=10)
    ax.text(
        1.55, -0.65, "$\\Omega$: 2 і 3 обидва $\\mapsto$ 1", color=RUST, ha="center", fontsize=9
    )
    ax.set(xlim=(-1.5, 3.5), ylim=(-0.9, 3.9))
    fig.tight_layout()
    return fig


# ── пополнена пряма ─────────────────────────────────────────────────────────


@figure(
    f"{NODE}-extended-line",
    node=NODE,
    caption="Пополнена пряма R̄ = R ∪ {−∞, +∞}, стиснута відображенням x ↦ (2/π)·arctan x у відрізок. У R̄ кожна частина обмежена і має sup та inf: немажорована A ⊂ R має sup A = +∞, а порожня — sup ∅ = −∞ < inf ∅ = +∞ (виноска с. 26). Півпряма [a, →) з R у R̄ — інтервал [a, +∞[.",
)
def extended_line(rng: np.random.Generator) -> plt.Figure:
    def t(v):
        return 2 / np.pi * np.arctan(v) if np.isfinite(v) else np.sign(v)

    fig, ax = plt.subplots(figsize=(9.6, 3.4))
    ax.plot([-1, 1], [0, 0], color=INK, lw=1)
    for v in (-np.inf, -3, -1, 0, 1, 3, np.inf):
        ax.plot([t(v)], [0], "|", color=INK, ms=10)
        lab = f"${int(v)}$" if np.isfinite(v) else ("$+\\infty$" if v > 0 else "$-\\infty$")
        ax.text(t(v), -0.17, lab, ha="center", va="top", fontsize=10)
    for v in (-np.inf, np.inf):
        ax.plot([t(v)], [0], "o", ms=7, color=RUST, zorder=4)
    rows = [
        (
            0.45,
            1,
            np.inf,
            True,
            False,
            "$[1,+\\infty[\\ =\\ [1,\\to)$ — півпряма в $\\mathbb{R}$",
            BLUE,
        ),
        (0.85, -1, 3, False, True, "$]-1,3]$ — напіввідкритий інтервал", GREEN),
    ]
    for y, lo, hi, cl, cr, lab, c in rows:
        ax.plot([t(lo), t(hi)], [y, y], color=c, lw=3.5, solid_capstyle="butt", alpha=0.8)
        ax.plot([t(lo)], [y], "o", ms=7, mfc=c if cl else "white", mec=c)
        ax.plot([t(hi)], [y], "o", ms=7, mfc=c if cr else "white", mec=c)
        ax.text(-1.08, y, lab, ha="right", va="center", fontsize=9.5, color=c)
    nat = [t(k) for k in range(0, 60)]
    ax.scatter(nat, [1.25] * len(nat), s=9, color=PURPLE, zorder=3)
    ax.plot([1], [1.25], "*", ms=12, color=PURPLE, zorder=4)
    ax.text(-1.08, 1.25, "$A=\\mathbb{N}$: немажорована в $\\mathbb{R}$, а в $\\overline{\\mathbb{R}}$ $\\sup A=+\\infty\\notin A$",
            ha="right", va="center", fontsize=9.5, color=PURPLE)  # fmt: skip
    ax.text(0.0, -0.55, "порожня частина: $\\sup\\varnothing=-\\infty$, $\\inf\\varnothing=+\\infty$ — тому «$\\sup A\\geq\\inf A$» лише для $A\\neq\\varnothing$",
            ha="center", fontsize=9.5, color=RUST)  # fmt: skip
    ax.set(xlim=(-2.9, 1.15), ylim=(-0.75, 1.5))
    ax.axis("off")
    fig.tight_layout()
    return fig


# ── передпорядок → порядок на фактормножині (зв'язок з §3) ─────────────────


@figure(
    f"{NODE}-preorder-quotient",
    node=NODE,
    caption="Рейтинг із нічиїми: «x ≼ y ⟺ score(x) ≤ score(y)» — передпорядок (рефлексивний і транзитивний, але не антисиметричний: різні моделі з однаковим рахунком). Ототожнивши x ~ y ⟺ x ≼ y ≼ x (еквівалентність з §3), отримуємо справжній порядок на класах — тут ланцюг рівнів.",
)
def preorder_quotient(rng: np.random.Generator) -> plt.Figure:
    names = list("ABCDEFGH")
    scores = [3, 1, 3, 2, 1, 4, 2, 3]
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.7), gridspec_kw={"width_ratios": [1.4, 1]})
    ax = axs[0]
    cols = {s: PALETTE[s - 1] for s in set(scores)}
    ax.bar(names, scores, color=[cols[s] for s in scores], alpha=0.85)
    ax.set(ylabel="score", yticks=range(5))
    ax.set_title("8 моделей: передпорядок за рахунком", fontsize=10)
    ax = axs[1]
    for s in sorted(set(scores)):
        members = [n for n, v in zip(names, scores, strict=True) if v == s]
        ax.text(0, s, "{" + ", ".join(members) + "}", ha="center", va="center", fontsize=11,
                bbox={"boxstyle": "round,pad=0.35", "fc": "white", "ec": cols[s], "lw": 1.4})  # fmt: skip
        if s > 1:
            ax.plot([0, 0], [s - 0.75, s - 0.25], color=FAINT, lw=1.2)
    ax.set(xlim=(-1.4, 1.4), ylim=(0.3, 4.6))
    ax.axis("off")
    ax.set_title("класи $E/{\\sim}$: повний порядок", fontsize=10)
    fig.tight_layout()
    return fig


# ── застосування ────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-pareto",
    node=NODE,
    caption="Багатокритеріальний вибір моделі: хочемо більшу точність і меншу затримку — порядок (acc, −latency) у R² поточковий. Фронт Парето — максимальні елементи: ніхто їх не домінує. Максимуму немає — точки фронту попарно непорівнянні. Затінений кут — ті, що домінують обрану модель (її мажоранти); він порожній рівно для точок фронту.",
)
def pareto(rng: np.random.Generator) -> plt.Figure:
    n = 45
    lat = rng.uniform(5, 100, n)
    acc = 0.95 - 0.35 * np.exp(-lat / 25) - rng.uniform(0, 0.12, n)
    pts = np.c_[acc, -lat]
    front = order.pareto_front(pts)
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    ax.scatter(lat, acc, s=20, color=FAINT, zorder=2, label="моделі")
    fr = front[np.argsort(lat[front])]
    ax.step(lat[fr], acc[fr], where="post", color=BLUE, lw=1.4, zorder=2)
    ax.scatter(lat[fr], acc[fr], s=36, color=BLUE, zorder=3, label="фронт Парето (максимальні)")
    j = int(np.argsort(-acc)[len(acc) // 2])
    ax.add_patch(Rectangle((0, acc[j]), lat[j], 1.2 - acc[j], color=RUST, alpha=0.12, lw=0))
    ax.scatter(
        [lat[j]], [acc[j]], s=60, color=RUST, zorder=4, label="домінована модель і її мажоранти"
    )
    ax.set(
        xlabel="затримка, мс (менше — краще)",
        ylabel="точність (більше — краще)",
        xlim=(0, 105),
        ylim=(acc.min() - 0.03, 1.0),
    )
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-quantile",
    node=NODE,
    caption="Квантильна функція як inf: F⁻¹(p) = inf{x : F(x) ≥ p}. Стрибок F стає плато F⁻¹, а плато F — стрибком F⁻¹. Означення працює для будь-якої неспадної F саме завдяки точній нижній грані; для p, якого F не досягає, множина порожня й F⁻¹(p) = inf ∅ = +∞ — потрібна R̄. Головна властивість: F⁻¹(p) ≤ x ⟺ p ≤ F(x).",
)
def quantile(rng: np.random.Generator) -> plt.Figure:
    xs = np.array([0.0, 1.0, 1.0, 2.5, 3.0, 3.0, 3.0, 4.2])
    jumps, counts = np.unique(xs, return_counts=True)
    cdf = np.cumsum(counts) / len(xs)
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.6))
    ax = axs[0]
    grid = np.r_[-0.6, jumps, 4.9]
    vals = np.r_[0, cdf]
    for k in range(len(grid) - 1):
        ax.plot([grid[k], grid[k + 1]], [vals[k], vals[k]], color=BLUE, lw=2)
        if k:
            ax.plot([grid[k]], [vals[k]], "o", ms=5, color=BLUE)
            ax.plot([grid[k]], [vals[k - 1]], "o", ms=5, mfc="white", mec=BLUE)
    p = 0.55
    q = order.quantile(jumps, cdf, p)
    ax.axhline(p, color=RUST, lw=0.9, ls="--")
    ax.add_patch(Rectangle((q, -0.05), 4.9 - q, 0.05, color=RUST, alpha=0.5, lw=0))
    ax.text(q + 0.95, 0.04, "$\\{x: F(x)\\geq p\\}$", color=RUST, fontsize=9)
    ax.annotate(f"$F^{{-1}}({p})=\\inf=$ {q:g}", (q, p), xytext=(q - 2.6, p + 0.22), fontsize=9.5,
                arrowprops={"arrowstyle": "-", "color": FAINT})  # fmt: skip
    ax.set(xlabel="$x$", ylabel="$F(x)$", ylim=(-0.08, 1.08), xlim=(-0.6, 4.9))
    ax.set_title("емпірична функція розподілу", fontsize=10)

    ax = axs[1]
    ps = np.linspace(0.001, 1.0, 600)
    qs = np.array([order.quantile(jumps, cdf, pp) for pp in ps])
    ax.plot(ps, qs, color=GREEN, lw=2, drawstyle="steps-pre")
    ax.plot([p], [q], "o", color=RUST, ms=6)
    ax.set(xlabel="$p$", ylabel="$F^{-1}(p)$", xlim=(0, 1.02))
    ax.set_title("квантильна функція: стрибки й плато міняються місцями", fontsize=10)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-light-cone",
    node=NODE,
    caption="Причинний порядок у спеціальній теорії відносності: x ≤ y, якщо сигнал зі швидкістю не більше c може дійти з x в y. Майбутній конус x — множина його мажорант, минулий — мінорант. Точки поза конусами (просторовоподібні) непорівнянні з x — порядок частковий, і саме це ховає «одночасність» від абсолютного сенсу.",
)
def light_cone(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.0, 4.4))
    ax.add_patch(Polygon([(0, 0), (2.2, 2.2), (-2.2, 2.2)], color=BLUE, alpha=0.18, lw=0))
    ax.add_patch(Polygon([(0, 0), (2.2, -2.2), (-2.2, -2.2)], color=GREEN, alpha=0.18, lw=0))
    ax.plot([-2.2, 2.2], [-2.2, 2.2], color=FAINT, lw=0.8)
    ax.plot([-2.2, 2.2], [2.2, -2.2], color=FAINT, lw=0.8)
    pts = {"$x$": (0, 0), "$y$": (0.4, 1.4), "$w$": (-0.3, -1.2), "$z$": (1.6, 0.4)}
    cols = {"$x$": INK, "$y$": BLUE, "$w$": GREEN, "$z$": RUST}
    for k, (px, py) in pts.items():
        ax.plot(px, py, "o", color=cols[k], ms=7, zorder=3)
        ax.text(px + 0.12, py + 0.08, k, fontsize=12, color=cols[k])
    ax.text(0, 1.95, "майбутнє $x$: мажоранти", ha="center", color=BLUE, fontsize=9.5)
    ax.text(0, -2.05, "минуле $x$: міноранти", ha="center", color=GREEN, fontsize=9.5)
    ax.text(1.55, 0.05, "непорівнянна з $x$", ha="center", color=RUST, fontsize=9)
    ax.set(xlim=(-2.2, 2.2), ylim=(-2.2, 2.2), aspect="equal", xlabel="простір", ylabel="час $ct$")
    ax.set_xticks([])
    ax.set_yticks([])
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-topo-anim",
    node=NODE,
    kind="webp",
    fps=2,
    caption="Лінійне продовження: будь-який частковий порядок можна вкласти в повний, що його продовжує (топологічне сортування, алгоритм Кана). Так рахують обчислювальний граф мережі: вузол іде в чергу, щойно пораховано всіх його попередників — його міноранти. Порядок обчислень не єдиний, але завжди узгоджений із залежностями.",
)
def topo_anim(rng: np.random.Generator) -> FuncAnimation:
    nodes = ["x", "W1", "b1", "h", "relu", "W2", "y", "t", "loss"]
    edges = [("x", "h"), ("W1", "h"), ("b1", "h"), ("h", "relu"), ("relu", "y"), ("W2", "y"),
             ("y", "loss"), ("t", "loss")]  # fmt: skip
    pairs = set(edges) | {(n, n) for n in nodes}
    changed = True
    while changed:
        new = {(a, d) for a, b in pairs for c, d in pairs if b == c} - pairs
        changed = bool(new)
        pairs |= new
    r = Relation(frozenset(nodes), frozenset(pairs))
    ext = order.linear_extension(r, key=nodes.index)
    pos = {"x": (0, 2), "W1": (0, 1), "b1": (0, 0), "h": (1, 1), "relu": (2, 1), "W2": (2, 0),
           "y": (3, 0.6), "t": (3, 1.8), "loss": (4, 1.2)}  # fmt: skip
    fig, ax = plt.subplots(figsize=(6.4, 4.0))

    def frame(i: int):
        ax.clear()
        ax.axis("off")
        ax.set(xlim=(-0.6, 4.7), ylim=(-1.6, 2.6))
        done = ext[:i]
        for a, b in edges:
            _arrow(ax, pos[a], pos[b], color=INK if a in done else FAINT, shrink=14, lw=1.0)
        for n in nodes:
            c = BLUE if n in done else ("#efece4" if n not in ext[: i + 1] else GOLD)
            ax.text(*pos[n], n, ha="center", va="center", fontsize=10,
                    bbox={"boxstyle": "round,pad=0.3", "fc": c, "ec": INK, "lw": 0.8},
                    color="white" if n in done else INK)  # fmt: skip
        for k, n in enumerate(done):
            ax.text(0.0 + k * 0.56, -1.2, n, ha="center", va="center", fontsize=8.5, color="white",
                    bbox={"boxstyle": "round,pad=0.25", "fc": BLUE, "ec": BLUE})  # fmt: skip
        ax.text(-0.5, -0.75, "порядок обчислень:", fontsize=9, color=FAINT)
        ax.set_title(f"крок {i}: готово {len(done)} з {len(nodes)}", fontsize=10)
        return ()

    frames = len(nodes) + 1
    return FuncAnimation(fig, lambda i: frame(min(i, len(nodes))), frames=frames + 3, blit=False)
