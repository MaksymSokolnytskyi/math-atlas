"""Гл. 3 §5 Вінберга — евклідові кільця: ділення в ℤ[i] (рис. 8), алгоритм Евкліда як розрізання
прямокутника, ідеал (a, b) = (d), гауссові прості, контрприклади (немає НСД у K[x², x³]; ℤ[√−5]),
задачі: 2, 3, 5 у ℤ[i]; незвідні над 𝔽₂; безквадратна частина."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle

from mathkit.core import euclidean as E
from mathkit.core import polynomials as P
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.03.05"


def _gstr(z) -> str:
    a, b = z
    if b == 0:
        return f"{a}"
    im = ("" if abs(b) == 1 else str(abs(b))) + "i"
    if a == 0:
        return ("−" if b < 0 else "") + im
    return f"{a} {'−' if b < 0 else '+'} {im}"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


@figure(
    f"{NODE}-gaussian-division",
    node=NODE,
    caption="Рис. 8 Вінберга: ділення з остачею в ℤ[i]. Кожна точка площини лежить у квадраті решітки ℤ[i] і віддалена від найближчого вузла не більше ніж на половину діагоналі, 1/√2 (круги радіуса 1/√2 покривають площину). Для c = 11 + 3i, d = 1 + 8i беремо q — вузол, найближчий до c/d. Тоді r = c − qd, і N(r) = |c/d − q|²·N(d) ≤ N(d)/2.",
)
def gaussian_division(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6, 5.6))
    for a in range(-2, 3):
        for b in range(-2, 3):
            ax.add_patch(Circle((a, b), 1 / np.sqrt(2), fc=BLUE, alpha=0.06, ec=BLUE, lw=0.4))
            ax.plot(a, b, "o", color=INK, ms=3)
    c, d = (11, 3), (1, 8)
    z = complex(*c) / complex(*d)
    q, r = E.g_divmod(c, d)
    ax.plot(z.real, z.imag, "*", color=RUST, ms=14)
    ax.plot(*q, "o", color=GREEN, ms=9)
    ax.plot([z.real, q[0]], [z.imag, q[1]], color=RUST, lw=1.5)
    ax.text(z.real - 0.35, z.imag - 0.25, "c/d", color=RUST, fontsize=12)
    ax.text(q[0] + 0.08, q[1] - 0.25, f"q = {_gstr(q)}", color=GREEN, fontsize=11)
    for u, lab in (((0, 0), "0"), ((1, 0), "1"), ((-1, 0), "−1"), ((0, 1), "i"), ((0, -1), "−i")):
        ax.text(u[0] + 0.07, u[1] + 0.07, lab, fontsize=9)
    ax.set(
        xlim=(-1.8, 1.8),
        ylim=(-1.8, 1.8),
        aspect="equal",
        title=f"r = {_gstr(r)},  N(r) = {E.g_norm(r)} ≤ N(d)/2 = {E.g_norm(d) / 2}",
    )
    _spines(ax)
    return fig


@figure(
    f"{NODE}-euclid-rectangle",
    node=NODE,
    caption="Алгоритм Евкліда (теорема 1) для 1071 і 462. Від прямокутника 1071 × 462 відрізаємо найбільші квадрати: 2 квадрати 462 × 462, лишається 147 × 462; від нього 3 квадрати 147 × 147, лишається 147 × 21; і 7 квадратів 21 × 21. Квадрат останнього кроку, 21 × 21, замощує все: НСД = 21. Частки 2, 3, 7 — це q₁, q₂, q₃, а сторони — остачі. Над K[x] роль розміру грає степінь.",
)
def euclid_rectangle(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(9, 4.4))
    a, b = 1071, 462
    x0, y0 = 0, 0
    w, h = a, b
    k = 0
    while w and h:
        if w >= h:
            n, s = divmod(w, h)
            for j in range(n):
                ax.add_patch(
                    Rectangle((x0 + j * h, y0), h, h, fc=PALETTE[k % 5], alpha=0.35, ec=INK, lw=0.8)
                )
            if h > 60:
                ax.text(x0 + h / 2, y0 + h / 2, f"{h}", ha="center", va="center", fontsize=11)
            x0 += n * h
            w = s
        else:
            n, s = divmod(h, w)
            for j in range(n):
                ax.add_patch(
                    Rectangle((x0, y0 + j * w), w, w, fc=PALETTE[k % 5], alpha=0.35, ec=INK, lw=0.8)
                )
            if w > 60:
                ax.text(x0 + w / 2, y0 + w / 2, f"{w}", ha="center", va="center", fontsize=11)
            y0 += n * w
            h = s
        k += 1
    ax.set(
        xlim=(-10, a + 10),
        ylim=(-10, b + 10),
        aspect="equal",
        title="1071 = 2·462 + 147,  462 = 3·147 + 21,  147 = 7·21",
    )
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-bezout-ideal",
    node=NODE,
    caption="Теорема 1 інакше: множина всіх au + bv (u, v ∈ ℤ) — це рівно кратні d = (a, b). Тут a = 12, b = 42, d = 6. Кожна точка (u, v) решітки забарвлена значенням 12u + 42v. Значення сталі вздовж прямих (ізолінії), і на решітці трапляються лише кратні 6. Найменше додатне значення 6 дає точка (u, v) = (−3, 1) з розширеного алгоритму Евкліда.",
)
def bezout_ideal(rng: np.random.Generator) -> plt.Figure:
    a, b = 12, 42
    d, u0, v0 = E.ext_gcd(E.INT, a, b)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6))
    ax = axes[0]
    us, vs = np.meshgrid(np.arange(-6, 7), np.arange(-3, 4))
    val = a * us + b * vs
    sc = ax.scatter(us, vs, c=val, cmap="coolwarm", s=40, vmin=-120, vmax=120)
    fig.colorbar(sc, ax=ax, shrink=0.8, label="12u + 42v")
    ax.plot(u0, v0, "s", mfc="none", mec=INK, ms=14, mew=2)
    ax.text(u0 + 0.3, v0 + 0.3, f"({u0}, {v0}): {d}")
    ax.set(xlabel="u", ylabel="v", aspect="equal")
    _spines(ax)
    ax = axes[1]
    vals = sorted(set(val.ravel()))
    ax.plot(vals, np.zeros(len(vals)), "|", color=BLUE, ms=18, mew=2)
    ax.set(
        xlim=(-60, 60), yticks=[], xticks=range(-60, 61, 6), title="значення au + bv: лише кратні 6"
    )
    ax.tick_params(axis="x", labelsize=8)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-gaussian-primes",
    node=NODE,
    caption="Прості елементи ℤ[i] з |a|, |b| ≤ 25. Їх три сорти, як у задачі 4. Над 2 лежить 1 + i (2 = −i(1 + i)², «розгалуження»). Над p ≡ 3 (mod 4) — саме p на осях (лишається простим). Над p ≡ 1 (mod 4) — дві неасоційовані точки a ± bi з a² + b² = p (розщеплення). Картина симетрична відносно множення на оборотні ±1, ±i (поворот на 90°) і спряження.",
)
def gaussian_primes(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.2, 6))
    pts = {"split": [], "inert": [], "ram": []}
    m = 25
    for a in range(-m, m + 1):
        for b in range(-m, m + 1):
            z = (a, b)
            if not E.is_gauss_prime(z):
                continue
            n = E.g_norm(z)
            kind = "ram" if n == 2 else ("inert" if a * b == 0 else "split")
            pts[kind].append(z)
    for kind, col, lab in (
        ("split", BLUE, r"$p\equiv 1$ (mod 4): $a^2+b^2=p$"),
        ("inert", RUST, r"$p\equiv 3$ (mod 4)"),
        ("ram", GOLD, "1 + i"),
    ):
        arr = np.array(pts[kind])
        ax.scatter(arr[:, 0], arr[:, 1], s=9 if kind == "split" else 25, color=col, label=lab)
    ax.set(aspect="equal", xlim=(-m - 1, m + 1), ylim=(-m - 1, m + 1))
    ax.legend(loc="upper right", fontsize=8, framealpha=0.9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-no-gcd",
    node=NODE,
    caption="Контрприклад Вінберга: у кільці K[x², x³] (многочлени без лінійного члена) x⁵ і x⁶ не мають НСД. Ділення мономів тут — це «різниця показників лежить у {0, 2, 3, 4, …}». Спільні дільники x⁵ і x⁶ — це 1, x², x³ (стрілки: «ділить»). Але ні x², ні x³ не ділиться на інший: x³ / x² = x не належить кільцю. Найбільшого серед спільних дільників немає.",
)
def no_gcd(rng: np.random.Generator) -> plt.Figure:
    s = {0} | set(range(2, 20))
    fig, ax = plt.subplots(figsize=(6, 4.6))
    pos = {0: (0, 0), 2: (-1, 1), 3: (1, 1), 4: (-1.6, 2), 5: (0, 2.2), 6: (1.6, 2.4)}
    nodes = [0, 2, 3, 5, 6]
    for d in nodes:
        for a in nodes:
            if (
                a != d
                and E.monoid_divides(s, d, a)
                and not any(
                    c not in (a, d) and E.monoid_divides(s, d, c) and E.monoid_divides(s, c, a)
                    for c in nodes
                )
            ):
                ax.annotate(
                    "",
                    xy=pos[a],
                    xytext=pos[d],
                    arrowprops={
                        "arrowstyle": "-|>",
                        "color": "#999999",
                        "lw": 1.2,
                        "shrinkA": 14,
                        "shrinkB": 14,
                    },
                )
    for d in nodes:
        col = RUST if d in (5, 6) else (GREEN if d in (0, 2, 3) else INK)
        ax.add_patch(Circle(pos[d], 0.28, fc="white", ec=col, lw=2))
        ax.text(*pos[d], "1" if d == 0 else f"$x^{d}$", ha="center", va="center", fontsize=12)
    ax.text(-0.2, 1.55, "?", fontsize=22, color=RUST)
    ax.set(xlim=(-2.2, 2.2), ylim=(-0.5, 2.9), aspect="equal")
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-sqrt-minus5",
    node=NODE,
    caption="Чому потрібна евклідовість: у ℤ[√−5] розклад неоднозначний. 6 = 2·3 = (1 + √−5)(1 − √−5). Норма N(a + b√−5) = a² + 5b² (квадрат відстані до 0, кола N = 4, 6, 9). Елементів норми 2 і 3 немає: на колах N = 2, 3 (пунктир) вузлів решітки немає. Тому всі чотири множники незвідні, а розклади різні. Ділення з остачею тут неможливе: найдальша від решітки точка віддалена на √6/2 > 1.",
)
def sqrt_minus5(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(5.6, 6.2))
    s5 = np.sqrt(5)
    for a in range(-4, 5):
        for b in range(-2, 3):
            ax.plot(a, b * s5, "o", color=INK, ms=3)
    t = np.linspace(0, 2 * np.pi, 300)
    for n, col, ls in (
        (2, "#bbbbbb", ":"),
        (3, "#bbbbbb", ":"),
        (4, BLUE, "-"),
        (6, GREEN, "-"),
        (9, RUST, "-"),
    ):
        r = np.sqrt(n)
        ax.plot(r * np.cos(t), r * np.sin(t), color=col, ls=ls, lw=1.2)
    for (a, b), lab, col in (
        ((2, 0), "2", BLUE),
        ((3, 0), "3", RUST),
        ((1, 1), r"$1+\sqrt{-5}$", GREEN),
        ((1, -1), r"$1-\sqrt{-5}$", GREEN),
    ):
        ax.plot(a, b * s5, "o", color=col, ms=9)
        ax.text(a + 0.15, b * s5 + 0.15, lab, color=col, fontsize=11)
    ax.set(
        aspect="equal", xlim=(-4.3, 4.3), ylim=(-4.8, 4.8), title=r"решітка $\mathbb{Z}[\sqrt{-5}]$"
    )
    _spines(ax)
    return fig


@figure(
    f"{NODE}-irreducible-count",
    node=NODE,
    caption="Задача 5: нормовані незвідні многочлени над 𝔽₂. Степені 1–5 мають 2, 1, 2, 3, 6 незвідних — перебір збігається з формулою Гаусса (1/n)Σ μ(d)2^{n/d}. Частка незвідних серед 2ⁿ нормованих степеня n близька до 1/n. Це аналог теореми про розподіл простих: ймовірність, що випадкове число розміру N просте, близька до 1/ln N.",
)
def irreducible_count(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ns = np.arange(1, 21)
    counts = [E.count_irreducible(int(n), 2) for n in ns]
    ax = axes[0]
    ax.semilogy(ns, counts, "o-", color=BLUE, label="незвідних степеня n")
    ax.semilogy(ns, 2.0**ns / ns, "--", color=RUST, label="$2^n / n$")
    brute = [len(E.irreducibles(n, 2)) for n in range(1, 9)]
    ax.semilogy(range(1, 9), brute, "x", color=GREEN, ms=9, mew=2, label="перебір")
    ax.set(xlabel="n")
    ax.legend(frameon=False)
    _spines(ax)
    ax = axes[1]
    ax.plot(ns, np.array(counts) * ns / 2.0**ns, "o-", color=BLUE)
    ax.axhline(1, color="#bbbbbb", ls="--")
    ax.set(xlabel="n", ylabel="n · (частка незвідних)", ylim=(0, 2.2))
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-squarefree",
    node=NODE,
    caption="Безквадратна частина f/(f, f′) для f = (x + 1)(x − 1)²(x − 2)³. Корені ті самі, −1, 1, 2, але прості. Кратні корені f дотикаються до осі й чисельно нестійкі (§03.04, зауваження 1). У f/(f, f′) = (x + 1)(x − 1)(x − 2) графік перетинає вісь під ненульовим кутом. НСД обчислено точно, алгоритмом Евкліда в ℚ[x], без жодного кореня.",
)
def squarefree(rng: np.random.Generator) -> plt.Figure:
    f = P.from_roots([-1, 1, 1, 2, 2, 2])
    g = E.squarefree_part(f)
    fig, ax = plt.subplots(figsize=(7.5, 4))
    x = np.linspace(-1.3, 2.4, 400)
    ax.plot(x, np.polyval([float(c) for c in f[::-1]], x), color=BLUE, lw=2, label="f")
    ax.plot(
        x,
        np.polyval([float(c) for c in g[::-1]], x),
        color=RUST,
        lw=2,
        ls="--",
        label="f / (f, f′)",
    )
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    for r in (-1, 1, 2):
        ax.plot(r, 0, "o", color=INK)
    ax.set(ylim=(-3, 3), xlabel="x")
    ax.legend(frameon=False)
    _spines(ax)
    return fig
