"""Гл. I §5 — потужності: діагоналі Кантора, Бернштейн, ℚ, канторова множина, ℝ ≅ ℝ², задачі."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import FancyArrowPatch, Rectangle

from mathkit.core import cardinality as card
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.01.05"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _arrow(ax, a, b, color=FAINT, rad=0.0, lw=1.0, scale=9, shrink=4):
    ax.add_patch(
        FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=scale, shrinkA=shrink,
                        shrinkB=shrink, color=color, lw=lw, connectionstyle=f"arc3,rad={rad}")
    )  # fmt: skip


def _frac(q: Fraction) -> str:
    return f"{q.numerator}/{q.denominator}" if q.denominator != 1 else str(q.numerator)


# ── ℕ × ℕ ≅ ℕ (с. 32) ───────────────────────────────────────────────────────


@figure(
    f"{NODE}-pairing",
    node=NODE,
    caption="Обхід ℕ × ℕ діагоналями m + n = s (с. 32): у кожній діагоналі скінченно багато точок, тож кожна пара отримує скінченний номер. Число в клітинці — номер пари, π(m, n) = s(s+1)/2 + n. Праворуч — той самий трюк для зліченного об'єднання: рядок i — елементи Aᵢ.",
)
def pairing(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.6))
    ax = axs[0]
    size = 6
    path = [card.cantor_unpair(k) for k in range(21)]
    for k in range(len(path) - 1):
        (m0, n0), (m1, n1) = path[k], path[k + 1]
        same = m0 + n0 == m1 + n1
        _arrow(ax, (n0, -m0), (n1, -m1), color=BLUE if same else FAINT, lw=1.3 if same else 0.8,
               rad=0 if same else -0.25)  # fmt: skip
    for m in range(size):
        for n in range(size):
            k = card.cantor_pair(m, n)
            on = k < 21
            ax.text(n, -m, str(k), ha="center", va="center", fontsize=10,
                    color=INK if on else FAINT,
                    bbox={"boxstyle": "circle,pad=0.25", "fc": "white",
                          "ec": BLUE if on else "#dddddd", "lw": 0.9})  # fmt: skip
    for n in range(size):
        ax.text(n, 0.8, f"n={n}", ha="center", fontsize=8, color=FAINT)
    for m in range(size):
        ax.text(-0.9, -m, f"m={m}", ha="center", va="center", fontsize=8, color=FAINT)
    ax.set(xlim=(-1.4, size - 0.4), ylim=(-size + 0.4, 1.2), aspect="equal")
    ax.axis("off")
    ax.set_title(
        "$\\pi(m,n)=\\binom{m+n+1}{2}+n$:  бієкція $\\mathbb{N}\\times\\mathbb{N}\\to\\mathbb{N}$",
        fontsize=10,
    )

    ax = axs[1]
    sets = ["$A_0$: парні", "$A_1$: прості", "$A_2$: квадрати", "$A_3$: степені 2", "$A_4$: …"]
    elems = [
        [0, 2, 4, 6, 8],
        [2, 3, 5, 7, 11],
        [0, 1, 4, 9, 16],
        [1, 2, 4, 8, 16],
        ["·", "·", "·", "·", "·"],
    ]
    for i, row in enumerate(elems):
        ax.text(-0.6, -i, sets[i], ha="right", va="center", fontsize=9, color=PURPLE)
        for j, v in enumerate(row):
            k = card.cantor_pair(i, j)
            ax.text(j, -i, str(v), ha="center", va="center", fontsize=10, color=INK,
                    bbox={"boxstyle": "round,pad=0.3", "fc": "white", "ec": FAINT, "lw": 0.7})  # fmt: skip
            if i < 4:
                ax.text(j + 0.32, -i + 0.3, str(k), fontsize=7, color=BLUE)
    ax.set(xlim=(-3.4, 5), ylim=(-4.6, 0.9), aspect="equal")
    ax.axis("off")
    ax.set_title("наслідок 1°: $\\bigcup_i A_i$ — номер $\\pi(i, j)$ біля j-го елемента $A_i$\n"
                 "(повтори просто пропускаємо — лишається сюр'єкція $\\mathbb{N}\\to\\bigcup A_i$)",
                 fontsize=9)  # fmt: skip
    fig.tight_layout()
    return fig


# ── Бернштейн (теорема 3, 2°) ────────────────────────────────────────────────


@figure(
    f"{NODE}-bernstein-chains",
    node=NODE,
    caption="Доведення теореми Бернштейна ланцюгами: A = B = ℕ, f(n) = 2n, g(n) = 2n + 1. Від кожного елемента йдемо назад по f⁻¹, g⁻¹. Ланцюги, що обриваються в A (сині), відображаємо через f; ті, що обриваються в B (руді), — через g⁻¹; нескінченні — через f. Жирні стрілки — підсумкова бієкція h.",
)
def bernstein_chains(rng: np.random.Generator) -> plt.Figure:
    def f_inv(b):
        return b // 2 if b % 2 == 0 else None

    def g_inv(a):
        return (a - 1) // 2 if a % 2 == 1 else None

    n = 12
    fig, ax = plt.subplots(figsize=(10, 3.6))
    ya, yb = 1.0, 0.0
    colors = {"A": BLUE, "B": RUST, "∞": GREEN}
    for k in range(n):
        t = card.chain_type(k, f_inv, g_inv)
        ax.text(k, ya, str(k), ha="center", va="center", fontsize=10, color=colors[t],
                bbox={"boxstyle": "circle,pad=0.25", "fc": "white", "ec": colors[t], "lw": 1.1})  # fmt: skip
        ax.text(k, yb, str(k), ha="center", va="center", fontsize=10, color=INK,
                bbox={"boxstyle": "circle,pad=0.25", "fc": "white", "ec": FAINT, "lw": 0.9})  # fmt: skip
        if t in ("A", "∞"):
            target = 2 * k
            if target < n:
                _arrow(ax, (k, ya), (target, yb), color=colors[t], lw=1.6, scale=10)
        else:
            target = (k - 1) // 2
            _arrow(ax, (k, ya), (target, yb), color=colors[t], lw=1.6, scale=10)
    for k in range(n):  # g: B $\\to$ A тонкими сірими вгору
        if 2 * k + 1 < n:
            _arrow(ax, (k, yb), (2 * k + 1, ya), color="#d0d0d0", lw=0.7, rad=0.1)
    ax.text(-1.2, ya, "A", fontsize=13, ha="center", va="center")
    ax.text(-1.2, yb, "B", fontsize=13, ha="center", va="center")
    for lab, col, x in (("ланцюг обривається в A: h = f", BLUE, 2.0),
                        ("ланцюг обривається в B: h = $g^{-1}$", RUST, 7.5)):  # fmt: skip
        ax.text(x, 1.55, lab, color=col, fontsize=9.5, ha="center")
    ax.text(5.5, -0.42, "тут назад числа спадають, тож нескінченних ланцюгів немає; "
            "сірі — стрілки g", fontsize=8, color=FAINT, ha="center")  # fmt: skip
    ax.set(xlim=(-1.8, n - 0.3), ylim=(-0.5, 1.8))
    ax.axis("off")
    return fig


# ── діагональні аргументи ───────────────────────────────────────────────────


@figure(
    f"{NODE}-cantor-matrix",
    node=NODE,
    caption="Теорема 6 як таблиця: рядок x — характеристична функція множини f(x) (1 — y ∈ f(x)). Діагональна множина D = {x : x ∉ f(x)} — це перевернута діагональ; вона відрізняється від рядка x у стовпці x, тож не є жодним рядком. Той самий трюк з цифрами — теорема 9.",
)
def cantor_matrix(rng: np.random.Generator) -> plt.Figure:
    n = 8
    m = rng.integers(0, 2, size=(n, n))
    fig, ax = plt.subplots(figsize=(6.6, 5.4))
    for i in range(n):
        for j in range(n):
            diag = i == j
            ax.add_patch(Rectangle((j, -i), 1, 1, fc=GOLD if diag else "white", alpha=0.35 if diag else 1,
                                   ec="#cccccc", lw=0.6))  # fmt: skip
            ax.text(j + 0.5, -i + 0.5, str(m[i, j]), ha="center", va="center", fontsize=11,
                    color=RUST if diag else INK)  # fmt: skip
        ax.text(-0.3, -i + 0.5, f"$f(x_{i})$", ha="right", va="center", fontsize=10)
    for j in range(n):
        ax.text(j + 0.5, 1.25, f"$x_{j}$", ha="center", fontsize=10, color=FAINT)
    d = 1 - np.diag(m)
    y = -n - 0.4
    for j in range(n):
        ax.add_patch(Rectangle((j, y), 1, 1, fc=BLUE, alpha=0.15, ec=BLUE, lw=0.8))
        ax.text(j + 0.5, y + 0.5, str(d[j]), ha="center", va="center", fontsize=11, color=BLUE)
    ax.text(-0.3, y + 0.5, "$D$", ha="right", va="center", fontsize=12, color=BLUE)
    ax.text(n / 2, y - 0.6, "$x \\in D \\Leftrightarrow x \\notin f(x)$: D не збігається з жодним рядком",
            ha="center", fontsize=10, color=BLUE)  # fmt: skip
    ax.set(xlim=(-1.6, n + 0.2), ylim=(y - 1.1, 1.8), aspect="equal")
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-diagonal-anim",
    node=NODE,
    kind="webp",
    fps=3,
    caption="Теорема 9: хоч який перелік x₁, x₂, … чисел з [0, 1[ нам дадуть, будуємо ξ цифра за цифрою — n-та цифра ξ ≠ n-та цифра xₙ (беремо 1, а якщо там 1 — то 2; ніколи 0 чи 9, щоб не впертися в 0,0999… = 0,1). ξ відрізняється від кожного xₙ, тож перелік неповний.",
)
def diagonal_anim(rng: np.random.Generator) -> FuncAnimation:
    n = 9
    rows = ["".join(str(d) for d in rng.integers(0, 10, n + 3)) for _ in range(n)]
    rows[2] = "1" * 3 + rows[2][3:]
    xi = card.escape_digits([r[:n] for r in rows])
    fig, ax = plt.subplots(figsize=(7.0, 5.0))

    def frame(k: int):
        ax.clear()
        ax.axis("off")
        ax.set(xlim=(-2.2, n + 4.5), ylim=(-n - 2.4, 1.2))
        for i, r in enumerate(rows):
            ax.text(-0.3, -i, f"$x_{{{i + 1}}} = 0,$", ha="right", va="center", fontsize=11)
            for j, ch in enumerate(r):
                hit = i == j and j < k
                ax.text(j * 0.75 + 0.3, -i, ch, ha="center", va="center", fontsize=12, family="monospace",
                        color=RUST if hit else (INK if j < n else FAINT),
                        bbox={"boxstyle": "round,pad=0.15", "fc": GOLD, "alpha": 0.35, "lw": 0} if hit else None)  # fmt: skip
            ax.text((n + 3) * 0.75 + 0.3, -i, "…", va="center", color=FAINT)
        y = -n - 0.8
        ax.text(-0.3, y, "$\\xi = 0,$", ha="right", va="center", fontsize=12, color=BLUE)
        for j in range(k):
            ax.text(j * 0.75 + 0.3, y, xi[j], ha="center", va="center", fontsize=13,
                    family="monospace", color=BLUE, weight="bold")  # fmt: skip
        if 0 < k <= n:
            j = k - 1
            ax.text(
                (n + 3) * 0.75 + 1.1,
                -j,
                f"$\\leftarrow$ {xi[j]} $\\neq$ {rows[j][j]}",
                va="center",
                fontsize=10,
                color=RUST,
            )
        msg = (
            "$\\xi$ $\\neq$ $x_n$ для кожного n  $\\Rightarrow$  перелік не містить $\\xi$"
            if k >= n
            else f"крок {k}: n-та цифра $\\xi$ $\\neq$ n-та цифра $x_n$"
        )
        ax.text(n * 0.4, -n - 1.9, msg, ha="center", fontsize=10.5, color=INK)
        return ()

    frames = list(range(n + 1)) + [n] * 4
    return FuncAnimation(fig, frame, frames=frames, blit=False)


@figure(
    f"{NODE}-char-cube",
    node=NODE,
    caption="Зауваження 2: частина A ⊂ E ↔ її характеристична функція φ_A ∈ {0,1}^E. Для E = {a, b, c} — вершини куба {0,1}³; ребро з'єднує множини, що відрізняються одним елементом. Тому card 𝔓(E) = 2^card E, і теорему 6 можна записати як 2^α > α.",
)
def char_cube(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.2, 5.2))
    proj = {"a": np.array([1.0, 0.0]), "b": np.array([0.45, 0.55]), "c": np.array([0.0, 1.0])}
    names = "abc"
    pts = {}
    for bits in itertools.product((0, 1), repeat=3):
        p = sum(b * proj[nm] for b, nm in zip(bits, names, strict=True)) * 2.4
        pts[bits] = p
    for u, v in itertools.combinations(pts, 2):
        if sum(x != y for x, y in zip(u, v, strict=True)) == 1:
            ax.plot(*zip(pts[u], pts[v], strict=True), color=FAINT, lw=1, zorder=1)
    for bits, p in pts.items():
        s = "{" + ",".join(nm for b, nm in zip(bits, names, strict=True) if b) + "}"
        s = "$\\varnothing$" if s == "{}" else s
        ax.text(*p, f"{s}\n{''.join(map(str, bits))}", ha="center", va="center", fontsize=9.5, zorder=3,
                bbox={"boxstyle": "round,pad=0.3", "fc": "white", "ec": BLUE, "lw": 0.9})  # fmt: skip
    ax.text(1.7, -0.75, "верхній рядок — частина A $\\subset$ {a,b,c}\nнижній — $\\varphi_A(a)\\,\\varphi_A(b)\\,\\varphi_A(c)$",
            ha="center", fontsize=9, color=FAINT)  # fmt: skip
    ax.set(aspect="equal", xlim=(-0.7, 4.3), ylim=(-1.2, 4.3))
    ax.axis("off")
    return fig


# ── сходи потужностей ───────────────────────────────────────────────────────


@figure(
    f"{NODE}-ladder",
    node=NODE,
    caption="Сходи потужностей §5. Скінченні числа, потім ν = ℵ₀ — найменше трансфінітне (теорема 7); на цьому щаблі ℕ, ℤ, ℚ, алгебраїчні числа, ℚⁿ. Далі γ = 2^ν (континуум): ℝ, ℂ, ℝⁿ, ℝ^ℕ, неперервні функції. Далі 2^γ: усі функції ℝ → ℝ. Кожен щабель 2^α строго вищий (теорема 6); чи є щось між ν і γ — континуум-гіпотеза, незалежна від ZFC.",
)
def ladder(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10, 4.4))
    steps = [
        ("0, 1, 2, …", "скінченні множини", INK),
        (
            "$\\nu=\\aleph_0$",
            "$\\mathbb{N}$, $\\mathbb{Z}$, $\\mathbb{Q}$, алгебраїчні числа,\n$\\mathbb{Q}^n$, скінченні слова, програми",
            BLUE,
        ),
        (
            "$\\gamma=2^{\\nu}$",
            "$\\mathbb{R}$, $\\mathbb{C}$, $\\mathbb{R}^n$, $\\mathbb{R}^\\mathbb{N}$, [0,1], канторова\nмножина, C($\\mathbb{R}$), ірраціональні",
            GREEN,
        ),
        (
            "$2^{\\gamma}$",
            "усі функції $\\mathbb{R}$ $\\to$ $\\mathbb{R}$,\n$\\mathfrak{P}$($\\mathbb{R}$), усі функції $\\mathbb{R}$ $\\to$ {0,1}",
            PURPLE,
        ),
        ("$2^{2^{\\gamma}}$, …", "кінця немає (теорема 6)", FAINT),
    ]
    for k, (head, ex, col) in enumerate(steps):
        x, y = k * 2.3, k * 0.95
        ax.add_patch(Rectangle((x, y), 2.0, 0.6, fc=col, alpha=0.12, ec=col, lw=1.1))
        ax.text(x + 1.0, y + 0.3, head, ha="center", va="center", fontsize=13, color=col)
        ax.text(x + 1.0, y - 0.1, ex, ha="center", va="top", fontsize=8.3, color=INK)
        if k:
            ax.text(x - 0.15, y + 0.3, "<", fontsize=16, color=RUST, ha="center", va="center")
    ax.annotate("континуум-гіпотеза:\nміж $\\nu$ і $\\gamma$ нічого немає?\n(незалежна — Коен, 1963)",
                (4.45, 2.05), (6.8, 0.6), fontsize=8.5, color=RUST, ha="center",
                arrowprops={"arrowstyle": "->", "color": RUST, "lw": 0.8, "connectionstyle": "arc3,rad=-0.2"})  # fmt: skip
    ax.set(xlim=(-0.2, 11.4), ylim=(-0.8, 4.5))
    ax.axis("off")
    return fig


# ── ℚ: дерево Калкіна–Вілфа ─────────────────────────────────────────────────


def _cw_tree(ax, depth: int, hi: str = "") -> None:
    """Дерево Калкіна–Вілфа: a/b → a/(a+b) ліворуч, (a+b)/b праворуч; hi — шлях для підсвітки."""
    on_path = {""} | {hi[:k] for k in range(1, len(hi) + 1)}
    for level in range(depth):
        for idx in range(2**level):
            path = format(idx, f"0{level}b").replace("0", "L").replace("1", "R") if level else ""
            q = card.calkin_wilf_nth(int("1" + path.replace("L", "0").replace("R", "1"), 2))
            x = (idx + 0.5) / 2**level
            y = -level
            if level + 1 < depth:
                for side, dx in (("L", 0), ("R", 1)):
                    cx = (2 * idx + dx + 0.5) / 2 ** (level + 1)
                    lit = path in on_path and (path + side) in on_path
                    ax.plot(
                        [x, cx],
                        [y, y - 1],
                        color=RUST if lit else "#cccccc",
                        lw=1.8 if lit else 0.8,
                        zorder=1,
                    )
            lit = path in on_path
            ax.text(x, y, _frac(q), ha="center", va="center", fontsize=9 if level < 4 else 7.5, zorder=3,
                    color=RUST if lit else INK,
                    bbox={"boxstyle": "round,pad=0.2", "fc": "white", "ec": RUST if lit else FAINT, "lw": 0.8})  # fmt: skip
    ax.set(xlim=(0, 1), ylim=(-depth + 0.5, 0.5))
    ax.axis("off")


@figure(
    f"{NODE}-calkin-wilf",
    node=NODE,
    caption="Наслідок 2° без повторів: дерево Калкіна–Вілфа. Від кореня 1/1 кожен a/b має двох синів a/(a+b) і (a+b)/b. Кожен додатний нескоротний дріб з'являється рівно один раз (спуск алгоритмом Евкліда єдиний), тож обхід за рівнями — бієкція ℕ → ℚ₊: 1, 1/2, 2, 1/3, 3/2, 2/3, 3, …",
)
def calkin_wilf(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10.5, 3.8))
    _cw_tree(ax, 5, hi="LRL")
    ax.text(0.02, -0.1, "шлях до 3/5:  1 $\\to$ 1/2 $\\to$ 3/2 $\\to$ 3/5\n(Евклід навпаки: 3/5 $\\leftarrow$ 3/2 $\\leftarrow$ 1/2 $\\leftarrow$ 1)",
            fontsize=8.5, color=RUST, va="top")  # fmt: skip
    return fig


# ── алгебраїчні числа ───────────────────────────────────────────────────────


@figure(
    f"{NODE}-algebraic",
    node=NODE,
    caption="Наслідок 3°: алгебраїчні числа впорядковуються за висотою h = n + Σ|aᵢ| (степінь плюс сума модулів коефіцієнтів). Для кожного h многочленів скінченно, у кожного ≤ n коренів — отже, на кожному «поверсі» скінченно багато чисел. Тут усі корені для h ≤ 9; колір — висота, на якій число з'явилося вперше. Видно мережива — і жодного «суцільного» шматка: решта ℂ — трансцендентні.",
)
def algebraic(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8, 6.2))
    seen: list[complex] = []
    cmap = plt.get_cmap("viridis")
    hmax = 9
    for h in range(2, hmax + 1):
        z = card.algebraic_numbers(h)
        new = (
            [w for w in z if not any(abs(w - s) < 1e-7 for s in seen[-4000:])] if seen else list(z)
        )
        seen.extend(new)
        new = np.array(new)
        ax.scatter(new.real, new.imag, s=max(2.0, 26 - 3 * h), color=cmap((h - 2) / (hmax - 2)),
                   lw=0, label=f"h={h}: {len(new)}", zorder=10 - h)  # fmt: skip
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(t), np.sin(t), color=FAINT, lw=0.6, ls=":")
    ax.set(xlim=(-2.3, 2.3), ylim=(-1.75, 1.75), aspect="equal")
    ax.set_xlabel("Re")
    ax.set_ylabel("Im")
    ax.legend(fontsize=7.5, loc="upper right", ncol=2, title="нових чисел", title_fontsize=8)
    return fig


# ── континуум: канторова множина ────────────────────────────────────────────


@figure(
    f"{NODE}-cantor-set",
    node=NODE,
    caption="Канторова множина C: з [0,1] викидаємо середні третини, нескінченно. Сумарна довжина рівня n — (2/3)ⁿ → 0, проте C має потужність континууму: точки C — трійкові дроби з цифрами 0 і 2, а заміна 2 → 1 дає всі двійкові дроби, тобто весь [0,1]. Унизу — канторова драбина, що й здійснює цю сюр'єкцію C → [0,1] (і стала на кожній викинутій третині).",
)
def cantor_set(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(2, 1, figsize=(9, 6.2), gridspec_kw={"height_ratios": [1, 1.5]})
    ax = axs[0]
    for n in range(7):
        for a, b in card.cantor_intervals(n):
            ax.add_patch(Rectangle((float(a), -n), float(b - a), 0.55, color=BLUE, lw=0))
        ax.text(1.03, -n + 0.27, f"n={n}:  $2^{{{n}}}$ відрізків, довжина $(2/3)^{{{n}}}\\approx{(2 / 3) ** n:.3f}$",
                fontsize=8, va="center")  # fmt: skip
    for x, lab in ((0.25, "1/4 = 0,0202…$_3$"), (0.75, "3/4 = 0,2020…$_3$")):
        ax.plot([x, x], [-6.3, 0.9], color=RUST, lw=0.8, ls=":")
        ax.text(x, 1.0, lab, ha="center", fontsize=8, color=RUST)
    ax.set(xlim=(-0.02, 1.55), ylim=(-6.5, 1.4))
    ax.axis("off")

    ax = axs[1]
    xs = np.linspace(0, 1, 3000)
    ax.plot(xs, [card.cantor_function(x) for x in xs], color=GREEN, lw=1.4)
    for a, b in card.cantor_intervals(5):
        ax.plot([float(a), float(b)], [-0.04, -0.04], color=BLUE, lw=3, solid_capstyle="butt")
    ax.set(xlim=(0, 1), ylim=(-0.08, 1.04), xlabel="x", ylabel="F(x)")
    ax.set_title(
        "канторова драбина: 0,$a_1a_2\\ldots$₃ ($a_k\\in\\{0,2\\}$) $\\mapsto$ 0,$(a_1/2)(a_2/2)\\ldots$₂",
        fontsize=9.5,
    )
    fig.tight_layout()
    return fig


# ── ℝ² ≅ ℝ: криві Мортона й Гільберта ────────────────────────────────────────


@figure(
    f"{NODE}-space-filling",
    node=NODE,
    caption="Наслідок 2° «на рівні цифр»: (x, y) ↦ число з перемежованих цифр x і y — бієкція клітинок 2ᵏ × 2ᵏ ↔ 4ᵏ номерів (крива Мортона, Z-порядок). Вона рве сусідство (довгі стрибки). Крива Гільберта нумерує ті самі клітинки так, що сусідні номери — сусідні клітинки; у границі вона неперервно відображає [0,1] на квадрат, але не ін'єктивно: неперервної бієкції ℝ → ℝ² немає.",
)
def space_filling(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10, 5))
    k = 3
    side = 2**k
    order_ = sorted((card.morton(x, y, k), (x, y)) for x in range(side) for y in range(side))
    pts = np.array([p for _, p in order_]) + 0.5
    ax = axs[0]
    seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    for i in range(len(pts) - 1):
        jump = seg[i] > 1.5  # діагональ «Z» усередині блоку 2×2 — ще не стрибок
        ax.plot(pts[i : i + 2, 0], pts[i : i + 2, 1], color=RUST if jump else BLUE,
                lw=0.8 if jump else 1.6, ls=":" if jump else "-")  # fmt: skip
    for (x, y), z in zip(pts, range(len(pts)), strict=True):
        if z % 4 == 0:
            ax.text(x, y, str(z), fontsize=6.5, color=INK, ha="center", va="bottom")
    ax.set_title(
        "Мортон (Z-порядок): біти x і y перемежовано\nпунктир — стрибки між сусідніми номерами",
        fontsize=9.5,
    )
    ax = axs[1]
    k2 = 4
    pts = np.array([card.hilbert_d2xy(k2, d) for d in range(4**k2)]) / 2 ** (k2 - k) + 0.5 / 2 ** (
        k2 - k
    )
    ax.plot(pts[:, 0], pts[:, 1], color=GREEN, lw=1.5)
    ax.set_title(
        "Гільберт: сусідні номери — сусідні клітинки\n(порядок 4, 256 клітинок)", fontsize=9.5
    )
    for a in axs:
        a.set(xlim=(0, side), ylim=(0, side), aspect="equal", xticks=[], yticks=[])
        for sp in a.spines.values():
            sp.set_color("#dddddd")
            sp.set_visible(True)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-hilbert-anim",
    node=NODE,
    kind="webp",
    fps=1,
    caption="Крива Гільберта порядків 1…7: кожен крок ділить клітинку на 4 і повторює візерунок. Границя — неперервна сюр'єкція [0,1] → [0,1]² (Пеано, Гільберт). Вона не бієкція: деякі точки квадрата мають кілька прообразів — так топологія розрізняє розмірності, яких потужність не бачить.",
)
def hilbert_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(5.2, 5.4))
    orders = [1, 2, 3, 4, 5, 6, 7, 7, 7]

    def frame(i: int):
        ax.clear()
        k = orders[i]
        n = 2**k
        pts = (np.array([card.hilbert_d2xy(k, d) for d in range(n * n)]) + 0.5) / n
        cols = plt.get_cmap("viridis")(np.linspace(0, 1, len(pts) - 1))
        for j in range(len(pts) - 1):
            ax.plot(pts[j : j + 2, 0], pts[j : j + 2, 1], color=cols[j], lw=max(0.6, 3.2 - 0.4 * k))
        ax.set(xlim=(0, 1), ylim=(0, 1), aspect="equal", xticks=[], yticks=[])
        for sp in ax.spines.values():
            sp.set_color("#dddddd")
            sp.set_visible(True)
        ax.set_title(
            f"порядок {k}: {n * n} клітинок; колір — параметр t $\\in$ [0, 1]", fontsize=10
        )
        return ()

    return FuncAnimation(fig, frame, frames=len(orders), blit=False)


# ── застосування: неперервна функція визначена значеннями на ℚ ──────────────


@figure(
    f"{NODE}-continuous-on-q",
    node=NODE,
    caption="Наслідок 4°: неперервну функцію визначають її значення в раціональних точках — зліченний набір чисел. Тому неперервних функцій лише γ^ν = γ, а всіх функцій — 2^γ. Праворуч — функція Діріхле (1 на ℚ, 0 поза): значення на ℚ ті самі, що в сталої 1, а функція інша — без неперервності раціональні точки нічого не визначають.",
)
def continuous_on_q(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.8))
    qs = sorted({float(Fraction(p, q)) for q in range(1, 13) for p in range(0, 2 * q + 1)})
    qs = np.array(qs)
    xs = np.linspace(0, 2, 600)

    def f(x):
        return np.sin(3 * x) * np.exp(-0.4 * x) + 0.3 * x

    ax = axs[0]
    ax.plot(xs, f(xs), color=FAINT, lw=1, ls="--", label="єдине неперервне продовження")
    ax.scatter(qs, f(qs), s=7, color=BLUE, zorder=3, label="значення в $p/q$, $q\\leq 12$")
    ax.legend(fontsize=8, loc="upper right")
    ax.set_title("неперервна: значення на $\\mathbb{Q}$ $\\Rightarrow$ вся функція", fontsize=10)
    ax = axs[1]
    ax.scatter(qs, np.ones_like(qs), s=7, color=BLUE, zorder=3, label="на $\\mathbb{Q}$: 1")
    irr = rng.uniform(0, 2, 160)
    ax.scatter(irr, np.zeros_like(irr), s=7, color=RUST, zorder=3, label="поза $\\mathbb{Q}$: 0")
    ax.plot(xs, np.ones_like(xs), color=FAINT, lw=1, ls="--")
    ax.set(ylim=(-0.3, 1.4))
    ax.legend(fontsize=8, loc="center right")
    ax.set_title("Діріхле: ті самі значення на $\\mathbb{Q}$, що в $f\\equiv 1$", fontsize=10)
    fig.tight_layout()
    return fig


# ── застосування: CS — нерозв'язні задачі ───────────────────────────────────


@figure(
    f"{NODE}-programs",
    node=NODE,
    caption="Чому існують неможливі для комп'ютера задачі. Програми — скінченні рядки над скінченним алфавітом, їх зліченно багато (ν). Мов (множин слів, функцій ℕ → {0,1}) — 2^ν = γ. Отже, «майже всі» задачі розв'язання не мають жодної програми. Діагональ Тюрінга робить це явним: «зупиняється P на власному коді?» — рядок D, якого немає в таблиці.",
)
def programs(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(9, 4))
    n = 7
    m = rng.integers(0, 2, size=(n, n))
    for i in range(n):
        for j in range(n):
            diag = i == j
            ax.add_patch(
                Rectangle(
                    (j, -i),
                    1,
                    1,
                    fc=GOLD if diag else "white",
                    alpha=0.35 if diag else 1,
                    ec="#cccccc",
                    lw=0.6,
                )
            )
            ax.text(
                j + 0.5,
                -i + 0.5,
                str(m[i, j]),
                ha="center",
                va="center",
                fontsize=10,
                color=RUST if diag else INK,
            )
        ax.text(-0.2, -i + 0.5, f"програма $P_{i}$", ha="right", va="center", fontsize=9)
    for j in range(n):
        ax.text(j + 0.5, 1.2, f"вхід {j}", ha="center", fontsize=8, color=FAINT)
    d = 1 - np.diag(m)
    y = -n - 0.4
    for j in range(n):
        ax.add_patch(Rectangle((j, y), 1, 1, fc=BLUE, alpha=0.15, ec=BLUE, lw=0.8))
        ax.text(j + 0.5, y + 0.5, str(d[j]), ha="center", va="center", fontsize=10, color=BLUE)
    ax.text(-0.2, y + 0.5, "задача D", ha="right", va="center", fontsize=9, color=BLUE)
    ax.text(
        n + 0.4, y + 0.5, "≠ кожного рядка\nна діагоналі", fontsize=8.5, color=BLUE, va="center"
    )
    ax.text(n + 0.8, 0.6, "$\\nu$ рядків:\nпрограм зліченно", fontsize=9, color=BLUE, va="top")
    ax.text(
        n + 0.8,
        -2.6,
        "$\\gamma = 2^{\\nu}$ можливих\nрядків-задач:\nтаблиця покриває\n«нуль відсотків»",
        fontsize=9,
        color=RUST,
        va="top",
    )
    ax.set(xlim=(-3.2, n + 4.2), ylim=(y - 0.3, 1.8), aspect="equal")
    ax.axis("off")
    return fig


# ── задачі ───────────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-problem-bernstein",
    node=NODE,
    caption="Задача 1: бієкція h: [0,1] → [0,1[ з доведення Бернштейна. На точках 1, 1/2, 1/4, … та 0 — зсув x ↦ x/2 («готель Гільберта»), решта стоїть на місці.",
)
def problem_bernstein(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    ax.plot([0, 1], [0, 1], color=BLUE, lw=1.2, label="h(x) = x (ланцюг обривається в B)")
    pts = [Fraction(1, 2**k) for k in range(7)]
    for p in pts:
        ax.plot([float(p)], [float(p)], "o", mfc="white", mec=BLUE, ms=6, zorder=3)
        ax.plot([float(p)], [float(p) / 2], "o", color=RUST, ms=5, zorder=4)
    for a in pts[:4]:
        _arrow(ax, (float(a), float(a)), (float(a), float(a) / 2), color=RUST, lw=0.9, shrink=5)
    ax.plot([0], [0], "o", color=GREEN, ms=6, zorder=4)
    ax.plot([], [], "o", color=RUST, label="h(1/2$^k$) = 1/2$^{k+1}$ (обрив в A)")
    ax.plot([], [], "o", color=GREEN, label="h(0) = 0 (нескінченний ланцюг)")
    ax.set(
        xlim=(-0.03, 1.05),
        ylim=(-0.03, 1.05),
        xlabel="x $\\in$ [0, 1]",
        ylabel="h(x) $\\in$ [0, 1[",
        aspect="equal",
    )
    ax.legend(fontsize=8, loc="upper left")
    return fig


@figure(
    f"{NODE}-problem-calkin-wilf",
    node=NODE,
    caption="Задача 2: шлях 355/113 у дереві Калкіна–Вілфа: 15 кроків праворуч (до 16/1), 7 ліворуч (до 16/113), 3 праворуч. Двійковий запис номера — 1 і далі L = 0, R = 1.",
)
def problem_calkin_wilf(rng: np.random.Generator) -> plt.Figure:
    path = card.calkin_wilf_path(Fraction(355, 113))
    a, b = 1, 1
    qs = [(a, b)]
    for s in path:
        if s == "L":
            b = a + b
        else:
            a = a + b
        qs.append((a, b))
    fig, ax = plt.subplots(figsize=(9, 3.4))
    xs = np.arange(len(qs))
    ys = [math.log(p / q) for p, q in qs]
    ax.plot(xs, ys, color=FAINT, lw=1)
    for x, (p, q), y, s in zip(xs, qs, ys, " " + path, strict=True):
        col = RUST if s == "R" else (BLUE if s == "L" else INK)
        ax.plot([x], [y], "o", color=col, ms=4)
        if x in (0, 15, 22, 23, 24, 25) or x % 5 == 0:
            ax.annotate(f"{p}/{q}", (x, y), (0, 7 if s != "L" else -13), textcoords="offset points",
                        ha="center", fontsize=7.5, color=col)  # fmt: skip
    ax.set(xlabel="глибина в дереві", ylabel="ln(дріб)")
    ax.set_title(
        f"R = праворуч (червоні), L = ліворуч (сині);  номер = 0b1{path.replace('L', '0').replace('R', '1')} = {card.calkin_wilf_index(Fraction(355, 113)):,}".replace(
            ",", " "
        ),
        fontsize=9,
    )
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-problem-cantor-sum",
    node=NODE,
    caption="Задача 3: C + C = [0, 2]. Точка x розкладається поцифрово: трійкові цифри y = x/2 — це 0, 1, 2, а 2·цифра ∈ {0, 2, 4} = {0+0, 2+0, 2+2}. Угорі — x = 1,37 = a + b; унизу — суми відрізків рівня n (Cₙ + Cₙ) без пропусків покривають [0, 2] на кожному рівні, а C = ⋂ Cₙ.",
)
def problem_cantor_sum(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(2, 1, figsize=(9, 4.4), gridspec_kw={"height_ratios": [1.1, 1]})
    x = Fraction(137, 100)
    a, b = card.cantor_sum_split(x, 30)
    ax = axs[0]
    for y0, col in ((0.6, BLUE), (0.0, GREEN)):
        for s, t in card.cantor_intervals(5):
            ax.add_patch(Rectangle((float(s), y0), float(t - s), 0.25, color=col, alpha=0.5, lw=0))
    ax.plot([float(a)], [0.72], "v", color=RUST, ms=8)
    ax.plot([float(b)], [0.12], "v", color=RUST, ms=8)
    da = "".join(map(str, card.ternary_digits(a, 8)))
    db = "".join(map(str, card.ternary_digits(b, 8)))
    dy = "".join(map(str, card.ternary_digits(x / 2, 8)))
    ax.text(1.05, 0.72, f"a = 0,{da}…$_3$ ≈ {float(a):.4f}", va="center", fontsize=9, color=BLUE)
    ax.text(1.05, 0.12, f"b = 0,{db}…$_3$ ≈ {float(b):.4f}", va="center", fontsize=9, color=GREEN)
    ax.text(
        1.05, 1.15, f"x/2 = 0,{dy}…$_3$,  x = a + b = 1,37", va="center", fontsize=9, color=RUST
    )
    ax.set(xlim=(-0.02, 1.7), ylim=(-0.1, 1.35))
    ax.axis("off")
    ax = axs[1]
    for n in (1, 2, 3):
        segs = card.cantor_intervals(n)
        pairs = [(s1 + s2, t1 + t2) for (s1, t1) in segs for (s2, t2) in segs]
        cmap = plt.get_cmap("viridis")
        for i, (lo, hi) in enumerate(sorted(pairs)):
            ax.add_patch(Rectangle((float(lo), -n + 0.1 * (i % 3)), float(hi - lo), 0.28,
                                   color=cmap(i / len(pairs)), alpha=0.75, lw=0))  # fmt: skip
        ax.text(
            2.04,
            -n + 0.2,
            f"$C_{n} + C_{n}$: {len(pairs)} сум відрізків",
            fontsize=8.5,
            va="center",
        )
    ax.set(xlim=(0, 2.6), ylim=(-3.3, 0.2), yticks=[], xticks=[0, 0.5, 1, 1.5, 2])
    ax.set_xlabel("суми відрізків рівня n уже покривають весь [0, 2] — і так на кожному рівні")
    ax.spines["left"].set_visible(False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-problem-algebraic",
    node=NODE,
    caption="Задача 4: усі многочлени висоти h ≤ 4 і їхні корені. Дійсні корені — лише 0, ±1/2, ±1, ±2; ще ±i з x² + 1. Кількість многочленів висоти h: 1, 4, 11, 28, 69, 168, … — скінченна на кожному поверсі.",
)
def problem_algebraic(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.8), gridspec_kw={"width_ratios": [1.3, 1]})
    ax = axs[0]
    y = 0
    for h in range(2, 5):
        for p in card.integer_polynomials(h):
            n = len(p) - 1
            terms = []
            for i, cf in enumerate(p):
                d = n - i
                if cf == 0:
                    continue
                mono = "" if d == 0 else ("x" if d == 1 else f"x^{d}")
                coef = str(abs(cf)) if (abs(cf) != 1 or d == 0) else ""
                terms.append(("−" if cf < 0 else "+") + coef + mono)
            s = "".join(terms).lstrip("+")
            roots = np.roots(p)
            rs = ", ".join(
                (f"{r.real:g}" if abs(r.imag) < 1e-9 else ("i" if r.imag > 0 else "−i"))
                for r in roots
            )
            ax.text(0, -y, f"h={h}:  ${s}$".replace("−", "-"), fontsize=8.5, va="center")
            ax.text(0.55, -y, f"корені: {rs}", fontsize=8.5, va="center", color=BLUE)
            y += 1
    ax.set(xlim=(0, 1), ylim=(-y + 0.4, 0.8))
    ax.axis("off")
    ax = axs[1]
    hs = np.arange(2, 12)
    counts = [card.polynomial_count(h) for h in hs]
    ax.semilogy(hs, counts, "o-", color=PURPLE)
    for h, cnt in zip(hs, counts, strict=True):
        ax.annotate(
            str(cnt), (h, cnt), (0, 6), textcoords="offset points", ha="center", fontsize=7.5
        )
    ax.set(xlabel="висота h", ylabel="многочленів висоти h")
    ax.set_title("скінченно на кожній висоті $\\Rightarrow$ зліченно разом", fontsize=9.5)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-problem-jumps",
    node=NODE,
    caption="Задача 5: F(x) = Σ 2⁻ᵏ по тих k, для яких k-те раціональне qₖ ∈ ]0,1[ (порядок Калкіна–Вілфа) не перевищує x. F строго зростає і розривна в кожній раціональній точці, але неперервна в кожній ірраціональній. Стрибків висоти > ε — не більше 1/ε: звідси зліченність розривів будь-якої монотонної функції.",
)
def problem_jumps(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10, 4))
    xs = np.linspace(0, 1, 1500)
    ys = [card.rational_jump_cdf(float(x), 400) for x in xs]
    ax = axs[0]
    ax.plot(xs, ys, color=BLUE, lw=0.9, drawstyle="steps-post")
    offsets = {1: (-62, -4), 2: (-62, 0), 3: (6, -14), 4: (-56, -6), 5: (6, -10), 6: (-50, 4)}
    for k, q in enumerate(card.rationals_in_unit(6), 1):
        lo = card.rational_jump_cdf(q - Fraction(1, 10**9), 400)
        ax.plot([float(q)] * 2, [lo, lo + 2.0**-k], color=RUST, lw=2)
        ax.annotate(f"$q_{k}={_frac(q)}$: $2^{{-{k}}}$", (float(q), lo + 2.0**-k / 2), offsets[k],
                    textcoords="offset points", fontsize=7.5, color=RUST)  # fmt: skip
    ax.set(xlabel="x", ylabel="F(x)", xlim=(0, 1), ylim=(0, 1.05))
    ax.set_title("монотонна, розриви — рівно $\\mathbb{Q}$ $\\cap$ ]0,1[", fontsize=9.5)
    ax = axs[1]
    eps = np.geomspace(0.5, 1e-3, 30)
    jumps = 2.0 ** -np.arange(1, 400)
    ax.loglog(
        eps,
        [(jumps > e).sum() for e in eps],
        "o-",
        color=BLUE,
        ms=3,
        label="стрибків > $\\varepsilon$",
    )
    ax.loglog(eps, 1 / eps, color=RUST, ls="--", label="межа 1/$\\varepsilon$")
    ax.set(xlabel="$\\varepsilon$", ylabel="кількість")
    ax.legend(fontsize=8)
    ax.set_title(
        "$\\{x : $ стрибок$ > 1/n\\}$ скінченна $\\Rightarrow$ розривів $\\leq\\nu$", fontsize=9.5
    )
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-problem-liouville",
    node=NODE,
    caption="Задача 6: число Ліувілля L = Σ 10^(−k!) = 0,110001000000000000000001… Його часткові суми pₙ/qₙ (qₙ = 10^(n!)) наближають L з похибкою ≈ qₙ^(−(n+1)) — швидше за будь-який степінь 1/qᵐ. Алгебраїчне число степеня m так наближатись не може (нерівність Ліувілля: |α − p/q| ≥ c/qᵐ).",
)
def problem_liouville(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.5, 4.4))
    big = card.liouville_partial(6)
    ns = [1, 2, 3, 4, 5]
    logq = [math.factorial(n) for n in ns]  # log10 qₙ
    errs = [big - card.liouville_partial(n) for n in ns]
    logerr = [math.log10(e.numerator) - math.log10(e.denominator) for e in errs]  # без underflow
    ax.plot(logq, logerr, "o-", color=RUST, label="$\\log_{10}|L - p_n/q_n|$")
    for m, col in ((2, BLUE), (3, GREEN), (5, PURPLE)):
        xs = np.array([0, 130])
        ax.plot(
            xs,
            -m * xs,
            color=col,
            ls="--",
            lw=1,
            label=f"$-{m}\\,\\log_{{10}} q$ (межа для степеня {m})",
        )
    for n, x, y in zip(ns[2:], logq[2:], logerr[2:], strict=True):
        ax.annotate(f"n={n}", (x, y), (5, 3), textcoords="offset points", fontsize=8)
    ax.set(
        xlabel="$\\log_{10} q_n = n!$", ylabel="$\\log_{10}$ похибки", xlim=(0, 130), ylim=(-800, 5)
    )
    ax.legend(fontsize=8, loc="lower left")
    fig.tight_layout()
    return fig
