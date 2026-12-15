"""Гл. 1 §3 Вінберга — кільця і поля: ієрархія класів, таблиці множення, дільники нуля, булеве
кільце, векторний добуток, застосування й рисунки до розв'язків задач."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap
from matplotlib.patches import Circle, FancyBboxPatch

from mathkit.core import rings as R
from mathkit.figures import figure
from mathkit.figures.algebra.al_01_structures import _arrow, _bare
from mathkit.viz.style import FAINT, INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.01.03"
ZERO_C, UNIT_C, ZD_C, OTHER_C = "#eeeeee", "#9ecae1", "#f4a582", "#ffffff"


# ── ієрархія ────────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-hierarchy",
    node=NODE,
    caption="Класи кілець за Вінбергом: кожна рамка додає одну вимогу. Кільце — абелева група з дистрибутивним множенням; далі асоціативність, комутативність, одиниця, відсутність дільників нуля, оборотність усіх ненульових. Приклад у кожній рамці лежить саме в ній і не лежить у меншій — він і є контрприкладом на наступну вимогу.",
)
def hierarchy(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10.5, 6.4))
    levels = [
        ("кільця", "$\\mathbb{R}^3$ з $\\times$ (не асоціативне)"),
        ("асоціативні", "$2\\times2$-матриці (не комутативне)"),
        ("комутативні", "$2\\mathbb{Z}$ (без одиниці)"),
        (
            "з одиницею",
            "$\\mathbb{Z}/6$, функції на $X$, $\\mathbb{R}[\\varepsilon]$ (дільники нуля)",
        ),
        ("без дільників нуля", "$\\mathbb{Z}$, $\\mathbb{Z}[\\sqrt{2}]$ (не всі оборотні)"),
        ("поля", "$\\mathbb{Q}$, $\\mathbb{R}$, $\\mathbb{Z}/p$, $\\mathbb{F}_4$"),
    ]
    colors = ["#f7fbff", "#deebf7", "#c6dbef", "#9ecae1", "#6baed6", "#4292c6"]
    for i, ((name, ex), c) in enumerate(zip(levels, colors, strict=True)):
        x0, y0 = 0.4 * i, 0.45 * i
        w, h = 10 - 0.8 * i, 6.0 - 0.9 * i
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0.02,rounding_size=0.15",
                                    fc=c, ec=BLUE, lw=1))  # fmt: skip
        ax.text(x0 + 0.15, y0 + h - 0.3, name, fontsize=11, weight="bold", color=INK, va="top")
        ax.text(x0 + w - 0.15, y0 + h - 0.3, ex, fontsize=9.5, color=INK, va="top", ha="right")
    ax.set(xlim=(-0.2, 10.2), ylim=(-0.2, 6.2))
    _bare(ax)
    return fig


# ── таблиці множення ℤ/n ──────────────────────────────────────────────────────


def _mult_table(ax, n: int, title: str):
    units = set(R.zmod_units(n))
    zd = set(R.zmod_zero_divisors(n))
    cls = np.zeros((n, n))
    for a in range(n):
        for b in range(n):
            v = a * b % n
            cls[a, b] = 0 if v == 0 else (1 if v in units else 2)
    ax.imshow(cls, cmap=ListedColormap([ZERO_C, UNIT_C, ZD_C]), vmin=-0.5, vmax=2.5)
    for a in range(n):
        for b in range(n):
            ax.text(b, a, str(a * b % n), ha="center", va="center", fontsize=7.5 if n > 9 else 9)
    ax.set_xticks(range(n), [str(i) for i in range(n)], fontsize=8)
    ax.set_yticks(range(n), [str(i) for i in range(n)], fontsize=8)
    for t in ax.get_yticklabels():
        k = int(t.get_text())
        t.set_color(BLUE if k in units else (RUST if k in zd else INK))
    ax.xaxis.tick_top()
    ax.set_title(title, pad=22)
    for s in ax.spines.values():
        s.set_visible(False)


@figure(
    f"{NODE}-zmod-tables",
    node=NODE,
    caption="Таблиці множення ℤ/12 і ℤ/7. Сірі клітинки — добуток 0, сині — оборотний, помаранчеві — дільник нуля. У ℤ/12 нулі з'являються поза нульовими рядком і стовпцем (2·6 = 0): є дільники нуля, тож це не поле. У ℤ/7 рядок кожного ненульового a — перестановка 1…6: множення на a оборотне, ℤ/7 — поле.",
)
def zmod_tables(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 5.6), gridspec_kw={"width_ratios": [12, 7]})
    _mult_table(axs[0], 12, "$\\mathbb{Z}/12$: є дільники нуля")
    _mult_table(axs[1], 7, "$\\mathbb{Z}/7$: поле")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-multiplication-anim",
    node=NODE,
    kind="webp",
    fps=1,
    caption="Відображення x ↦ ax на ℤ/12, a = 1…11. Для оборотних a (1, 5, 7, 11) стрілки — перестановка: кожна точка має рівно один прообраз, тож рівняння ax = b розв'язне єдиним чином. Для дільників нуля різні x склеюються, частина кола лишається непокритою, а ненульові x потрапляють у 0.",
)
def multiplication_anim(rng: np.random.Generator) -> FuncAnimation:
    n = 12
    fig, ax = plt.subplots(figsize=(5.6, 5.6))
    ang = np.pi / 2 - 2 * np.pi * np.arange(n) / n
    pts = np.c_[np.cos(ang), np.sin(ang)]
    units = set(R.zmod_units(n))

    def frame(k: int):
        a = 1 + k % (n - 1)
        ax.clear()
        col = BLUE if a in units else RUST
        img = {a * x % n for x in range(n)}
        for x in range(n):
            y = a * x % n
            if y != x:
                _arrow(ax, pts[x], pts[y], color=col, rad=0.15, lw=1.0, scale=9)
            else:
                ax.add_patch(Circle(pts[x] * 1.12, 0.07, fc="none", ec=col, lw=1))
        for x in range(n):
            ax.add_patch(
                Circle(
                    pts[x], 0.075, fc=(UNIT_C if x in img else "white"), ec=INK, lw=0.8, zorder=3
                )
            )
            ax.text(*(pts[x] * 1.25), str(x), ha="center", va="center", fontsize=10)
        kind = (
            "оборотний: перестановка"
            if a in units
            else f"дільник нуля: образ з {len(img)} елементів"
        )
        ax.set_title(f"$x \\mapsto {a}x$ у $\\mathbb{{Z}}/12$ — {kind}", fontsize=11)
        ax.set(xlim=(-1.45, 1.45), ylim=(-1.45, 1.45), aspect="equal")
        _bare(ax)
        return ()

    return FuncAnimation(fig, frame, frames=n - 1, blit=False)


# ── булеве кільце ────────────────────────────────────────────────────────────


def _venn(ax, mask_fn, title):
    n = 400
    yy, xx = np.mgrid[-1.6 : 1.6 : n * 1j, -1.6 : 1.6 : n * 1j]
    cs = [(-0.45, 0.3), (0.45, 0.3), (0.0, -0.45)]
    inside = [(xx - c[0]) ** 2 + (yy - c[1]) ** 2 < 0.8**2 for c in cs]
    m = mask_fn(*inside)
    ax.imshow(np.where(m, 1.0, np.nan), cmap=ListedColormap([BLUE]), alpha=0.45,
              extent=(-1.6, 1.6, -1.6, 1.6), origin="lower")  # fmt: skip
    for c, lab in zip(cs, "ABC", strict=True):
        ax.add_patch(Circle(c, 0.8, fc="none", ec=INK, lw=1))
        ax.text(
            c[0] + (c[0] * 1.35),
            c[1] + (0.75 if c[1] > 0 else -0.95),
            f"${lab}$",
            fontsize=12,
            ha="center",
        )
    ax.set_title(title, fontsize=11)
    ax.set(xlim=(-1.6, 1.6), ylim=(-1.65, 1.6), aspect="equal")
    _bare(ax)


@figure(
    f"{NODE}-boolean-ring",
    node=NODE,
    caption="Задача 1 Вінберга: 2^X з «додаванням» A △ B і «множенням» A ∩ B. Нуль — ∅, одиниця — X, протилежний до A — сама A (A △ A = ∅). Праворуч — дистрибутивність A ∩ (B △ C) = (A ∩ B) △ (A ∩ C): обидві сторони дають ту саму область.",
)
def boolean_ring(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(13, 3.6))
    _venn(axs[0], lambda a, b, c: a ^ b, "$A + B = A \\triangle B$")
    _venn(axs[1], lambda a, b, c: a & b, "$AB = A \\cap B$")
    _venn(axs[2], lambda a, b, c: a & (b ^ c), "$A \\cap (B \\triangle C)$")
    _venn(axs[3], lambda a, b, c: (a & b) ^ (a & c), "$(A \\cap B) \\triangle (A \\cap C)$")
    return fig


# ── дільники нуля у функціях ───────────────────────────────────────────────────


@figure(
    f"{NODE}-zero-divisors-functions",
    node=NODE,
    caption="Приклад 5 Вінберга: у кільці функцій на X дільники нуля є, щойно X має дві точки. Ліворуч — індикатори f₁, f₂ двох частин X: обидві ненульові, а f₁f₂ = 0. Праворуч — те саме в кільці неперервних функцій C(ℝ): «шапочки» з неперетинними носіями. Оборотні в цьому кільці — функції без нулів.",
)
def zero_divisors_functions(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.6))
    x = np.linspace(0, 4, 800)
    f1, f2 = (x < 1.7).astype(float), (x >= 1.7).astype(float)
    ax = axs[0]
    ax.plot(x, f1 + 0.02, color=BLUE, lw=2, label="$f_1$")
    ax.plot(x, f2 - 0.02, color=RUST, lw=2, label="$f_2$")
    ax.plot(x, f1 * f2 - 0.35, color=INK, lw=2, label="$f_1 f_2 = 0$ (зсунуто)")
    ax.set(ylim=(-0.5, 1.3), title="індикатори $X_1$, $X_2$")
    ax.legend(fontsize=9, loc="center right")
    ax = axs[1]

    def bump(c, w):
        t = (x - c) / w
        return np.where(np.abs(t) < 1, np.exp(-1 / np.maximum(1e-12, 1 - t * t)) * np.e, 0.0)

    g1, g2 = bump(1.0, 0.8), bump(2.9, 0.9)
    ax.fill_between(x, g1, color=BLUE, alpha=0.3, label="$g_1$")
    ax.fill_between(x, g2, color=RUST, alpha=0.3, label="$g_2$")
    ax.plot(x, g1 * g2, color=INK, lw=2, label="$g_1 g_2 = 0$")
    ax.set(ylim=(-0.1, 1.2), title="гладкі «шапочки» в $C(\\mathbb{R})$")
    ax.legend(fontsize=9)
    for a in axs:
        a.spines[["top", "right"]].set_visible(False)
    return fig


# ── векторний добуток ─────────────────────────────────────────────────────────


@figure(
    f"{NODE}-cross-jacobi",
    node=NODE,
    caption="Приклад 4: ℝ³ з векторним добутком — кільце, не комутативне й не асоціативне. Замість цих властивостей — антикомутативність і тотожність Якобі: три подвійні добутки (a×b)×c, (b×c)×a, (c×a)×b (кольорові стрілки, відкладені одна за одною) замикаються в трикутник — сума нуль.",
)
def cross_jacobi(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(10, 4.6))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    a, b, c = np.array([1.0, 0.2, 0.1]), np.array([0.2, 1.0, 0.3]), np.array([0.3, -0.2, 1.0])
    for v, lab, col in ((a, "a", BLUE), (b, "b", RUST), (c, "c", GREEN)):
        ax.quiver(0, 0, 0, *v, color=col, lw=1.8, arrow_length_ratio=0.1)
        ax.text(*(v * 1.1), f"${lab}$", color=col, fontsize=12)
    ab = np.cross(a, b)
    ax.quiver(0, 0, 0, *ab, color=PURPLE, lw=1.8, arrow_length_ratio=0.1)
    ax.text(*(ab * 1.1), "$a \\times b$", color=PURPLE, fontsize=11)
    ax.set(xlim=(-0.5, 1.2), ylim=(-0.5, 1.2), zlim=(-0.3, 1.2))
    ax.view_init(elev=20, azim=-60)
    ax.set_title("$a \\times b \\perp a, b$; $\\ b \\times a = -a \\times b$")
    ax = fig.add_subplot(1, 2, 2)
    terms = [np.cross(np.cross(a, b), c), np.cross(np.cross(b, c), a), np.cross(np.cross(c, a), b)]
    labs = ["$(a \\times b) \\times c$", "$(b \\times c) \\times a$", "$(c \\times a) \\times b$"]
    # сума нуль ⇒ три вектори лежать в одній площині; малюємо в її ортонормованому базисі
    u = terms[0] / np.linalg.norm(terms[0])
    w = terms[1] - (terms[1] @ u) * u
    w = w / np.linalg.norm(w)
    qs = [np.array([t @ u, t @ w]) for t in terms]
    verts = np.cumsum([np.zeros(2), *qs[:2]], axis=0)
    centre = verts.mean(axis=0)
    for p, q, lab, col in zip(verts, qs, labs, (BLUE, RUST, GREEN), strict=True):
        _arrow(ax, p, p + q, color=col, lw=2, scale=14, shrink=0)
        mid = p + q / 2
        out = (mid - centre) / np.linalg.norm(mid - centre)
        ax.text(
            *(mid + 0.12 * np.linalg.norm(qs[0]) * out),
            lab,
            color=col,
            fontsize=11,
            ha="center",
            va="center",
        )
    ax.plot([0], [0], "o", color=INK, ms=4)
    ax.set_title("три доданки Якобі замикаються в трикутник")
    ax.set_aspect("equal")
    ax.margins(0.25)
    _bare(ax)
    return fig


# ── застосування ─────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-dual-numbers",
    node=NODE,
    caption="Дуальні числа ℝ[ε], ε² = 0 — комутативне кільце з одиницею й дільником нуля ε. Підставляючи a + ε у многочлен, отримуємо f(a) + f′(a)ε: усі степені εᵏ, k ≥ 2, зникають, і лишається рівно дотична. Це forward-mode автоматичне диференціювання (JAX jvp, PyTorch forward AD).",
)
def dual_numbers(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.0), gridspec_kw={"width_ratios": [1.2, 1]})
    coeffs = [-5, 2, 0, 1]
    x = np.linspace(-2.5, 2.5, 400)
    f = np.polyval(coeffs[::-1], x)
    ax = axs[0]
    ax.plot(x, f, color=INK, lw=1.6, label="$f(x) = x^3 + 2x - 5$")
    for a, col in ((-1, BLUE), (1.5, RUST)):
        val = a**3 + 2 * a - 5
        der = 3 * a * a + 2
        ax.plot(x, val + der * (x - a), color=col, lw=1.2, ls="--")
        ax.plot([a], [val], "o", color=col)
        ax.text(
            a + 0.1,
            val - 3,
            f"$f({a}+\\varepsilon) = {val:g} + {der:g}\\varepsilon$",
            color=col,
            fontsize=10,
        )
    ax.set(ylim=(-25, 15))
    ax.legend(fontsize=9, loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    ax = axs[1]
    rows = [("$1$", "$\\varepsilon$"), ("$\\varepsilon$", "$\\varepsilon^2 = 0$")]
    for i, r in enumerate(rows):
        for j, t in enumerate(r):
            ax.add_patch(FancyBboxPatch((j, 1 - i), 0.9, 0.9, boxstyle="round,pad=0.02", fc=ZERO_C if (i, j) == (1, 1) else UNIT_C if (i, j) == (0, 0) else ZD_C, ec=INK, lw=0.6))  # fmt: skip
            ax.text(j + 0.45, 1.45 - i, t, ha="center", va="center", fontsize=13)
    ax.text(
        1,
        -0.35,
        "$(a + b\\varepsilon)(c + d\\varepsilon) = ac + (ad + bc)\\varepsilon$",
        ha="center",
        fontsize=11,
    )
    ax.text(
        1,
        -0.7,
        "правило добутку $(fg)' = f'g + fg'$ — це просто множення",
        ha="center",
        fontsize=9.5,
    )
    ax.set(xlim=(-0.3, 2.3), ylim=(-0.9, 2.1))
    _bare(ax)
    return fig


@figure(
    f"{NODE}-distributivity-cost",
    node=NODE,
    caption="Дистрибутивність — це економія обчислень. Ліворуч: Σᵢⱼ fᵢgⱼ «в лоб» — n·m добутків (уся сітка), а (Σfᵢ)(Σgⱼ) — n + m операцій. Праворуч: маргіналізація ланцюга з L змінних по k значень — kᴸ доданків наївно і L·k² за алгоритмом sum-product. Той самий трюк у будь-якому напівкільці: (max, +) дає Вітербі, (min, +) — найкоротші шляхи.",
)
def distributivity_cost(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axs[0]
    n, m = 6, 8
    for i in range(n):
        for j in range(m):
            ax.add_patch(plt.Rectangle((j, i), 0.92, 0.92, fc=BLUE, alpha=0.25))
    ax.add_patch(plt.Rectangle((-1.3, 0), 0.92, n - 0.08, fc=RUST, alpha=0.5))
    ax.add_patch(plt.Rectangle((0, -1.3), m - 0.08, 0.92, fc=GREEN, alpha=0.5))
    ax.text(-0.85, n + 0.3, "$\\sum f_i$", ha="center", color=RUST)
    ax.text(m + 0.2, -0.85, "$\\sum g_j$", va="center", color=GREEN)
    ax.text(m / 2, n + 0.3, f"$n m = {n * m}$ добутків", ha="center")
    ax.set(xlim=(-1.6, m + 1.6), ylim=(-1.6, n + 1), aspect="equal")
    _bare(ax)
    ax = axs[1]
    L = np.arange(2, 21)
    for k, col in ((2, BLUE), (4, RUST), (10, GREEN)):
        ax.semilogy(L, float(k) ** L, color=col, lw=1.5, label=f"наївно, $k = {k}$")
        ax.semilogy(L, L * k**2, color=col, lw=1.5, ls="--")
    ax.set(xlabel="довжина ланцюга $L$", ylabel="операцій")
    ax.legend(fontsize=9, title="суцільна: $k^L$; штрих: $L k^2$", title_fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-float-failures",
    node=NODE,
    caption="Числа з рухомою комою не утворюють кільця: на випадкових трійках (різні порядки величин) асоціативність додавання, множення й дистрибутивність ламаються в помітній частці випадків. Тому результат суми на GPU залежить від порядку, а компілятори не мають права «спрощувати» a·b + a·c до a·(b + c) без -ffast-math.",
)
def float_failures(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8, 3.8))
    kinds = ["add_assoc", "mul_assoc", "distrib"]
    names = ["$(a+b)+c$\n$\\neq a+(b+c)$", "$(ab)c \\neq a(bc)$", "$a(b+c)$\n$\\neq ab+ac$"]
    width = 0.25
    for i, (dt, col) in enumerate(((np.float16, RUST), (np.float32, BLUE), (np.float64, GREEN))):
        r = R.float_failure_rates(40000, np.random.default_rng(i), dtype=dt)
        ax.bar(
            np.arange(3) + (i - 1) * width,
            [r[k] for k in kinds],
            width,
            color=col,
            label=np.dtype(dt).name,
        )
    ax.set_xticks(range(3), names)
    ax.set(ylabel="частка порушень")
    ax.legend(fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


# ── задачі ───────────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-problem-units",
    node=NODE,
    caption="Задача 1: у ℤ/n кожен ненульовий елемент або оборотний (НСД(a, n) = 1, їх φ(n)), або дільник нуля (решта n − 1 − φ(n)). Стовпчики для n ≤ 40: прості n (повністю сині) — рівно ті, де ℤ/n — поле.",
)
def problem_units(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10, 3.8))
    ns = np.arange(2, 41)
    u = np.array([len(R.zmod_units(n)) for n in ns])
    z = np.array([len(R.zmod_zero_divisors(n)) for n in ns])
    ax.bar(ns, u, color=UNIT_C, ec=BLUE, lw=0.5, label="оборотні, $\\varphi(n)$")
    ax.bar(ns, z, bottom=u, color=ZD_C, ec=RUST, lw=0.5, label="дільники нуля")
    ax.plot(ns, ns - 1, color=INK, lw=0.8, ls=":", label="$n - 1$")
    ax.set(xlabel="$n$", ylabel="ненульових елементів")
    ax.legend(fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-problem-boolean",
    node=NODE,
    caption="Задача 2: булеве кільце 2^{a,b,c} як куб підмножин. Кожен елемент — ідемпотент (A ∩ A = A) і сам собі протилежний. Оборотна лише одиниця X (синя); нуль ∅ (сірий); усі шість інших — дільники нуля: A ∩ (X ∖ A) = ∅ (пари з'єднано пунктиром).",
)
def problem_boolean(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.4, 5.4))
    pos = {}
    for s in itertools.product((0, 1), repeat=3):
        x = s[0] * 1.0 + s[2] * 0.55
        y = s[1] * 1.0 + s[2] * 0.4
        pos[s] = (x, y)
    names = "abc"
    for s, t in itertools.combinations(pos, 2):
        if sum(abs(i - j) for i, j in zip(s, t, strict=True)) == 1:
            ax.plot(*zip(pos[s], pos[t], strict=True), color=FAINT, lw=1)
    for s in pos:
        comp = tuple(1 - i for i in s)
        if 0 < sum(s) < 3 and s < comp:
            ax.plot(*zip(pos[s], pos[comp], strict=True), color=RUST, lw=0.8, ls=":")
    for s, p in pos.items():
        lab = "{" + ",".join(n for n, i in zip(names, s, strict=True) if i) + "}"
        lab = "$\\varnothing$" if sum(s) == 0 else ("X" if sum(s) == 3 else lab)
        c = ZERO_C if sum(s) == 0 else (UNIT_C if sum(s) == 3 else ZD_C)
        ax.add_patch(FancyBboxPatch((p[0] - 0.16, p[1] - 0.07), 0.32, 0.14, boxstyle="round,pad=0.02", fc=c, ec=INK, lw=0.7, zorder=3))  # fmt: skip
        ax.text(*p, lab, ha="center", va="center", fontsize=10, zorder=4)
    ax.set(xlim=(-0.35, 1.9), ylim=(-0.3, 1.6), aspect="equal")
    _bare(ax)
    return fig


def _small_table(ax, ring, labels, title, op="mul"):
    m = ring.mul if op == "mul" else ring.add
    els = list(ring.elements)
    z = ring.zero
    for i, a in enumerate(els):
        for j, b in enumerate(els):
            v = m(a, b)
            c = ZERO_C if v == z and op == "mul" else OTHER_C
            if op == "mul" and v == z and a != z and b != z:
                c = ZD_C
            ax.add_patch(plt.Rectangle((j, -i), 1, 1, fc=c, ec="#bbbbbb", lw=0.5))
            ax.text(j + 0.5, -i + 0.5, labels[v], ha="center", va="center", fontsize=10)
        ax.text(-0.3, -i + 0.5, labels[a], ha="right", va="center", fontsize=10, color=BLUE)
        ax.text(i + 0.5, 1.3, labels[a], ha="center", va="center", fontsize=10, color=BLUE)
    ax.set_title(title, fontsize=11, pad=14)
    ax.set(xlim=(-1, 4.1), ylim=(-3.1, 1.7), aspect="equal")
    _bare(ax)


@figure(
    f"{NODE}-problem-four",
    node=NODE,
    caption="Задача 3: таблиці множення трьох комутативних кілець з одиницею з 4 елементів. У ℤ/4 і ℤ/2 × ℤ/2 є дільники нуля (помаранчеві), тож це не поля. 𝔽₄ = 𝔽₂[t]/(t² + t + 1) — поле: ненульові елементи 1, t, t + 1 утворюють циклічну групу, t³ = 1.",
)
def problem_four(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(12, 3.8))
    z2z2 = R.FiniteRing.of(
        list(itertools.product(range(2), repeat=2)),
        lambda p, q: ((p[0] + q[0]) % 2, (p[1] + q[1]) % 2),
        lambda p, q: (p[0] * q[0], p[1] * q[1]),
    )
    _small_table(axs[0], R.zmod(4), {i: str(i) for i in range(4)}, "$\\mathbb{Z}/4$")
    _small_table(
        axs[1],
        z2z2,
        {(0, 0): "(0,0)", (1, 0): "(1,0)", (0, 1): "(0,1)", (1, 1): "(1,1)"},
        "$\\mathbb{Z}/2 \\times \\mathbb{Z}/2$",
    )
    _small_table(
        axs[2],
        R.gf4(),
        {(0, 0): "0", (1, 0): "1", (0, 1): "$t$", (1, 1): "$t{+}1$"},
        "$\\mathbb{F}_4$",
    )
    return fig


@figure(
    f"{NODE}-problem-z360",
    node=NODE,
    caption="Задача 4: 360 = 2³·3²·5. За китайською теоремою про лишки ℤ/360 ≅ ℤ/8 × ℤ/9 × ℤ/5, і ідемпотент — це вибір 0 або 1 у кожному множнику: 2³ = 8 ідемпотентів у вершинах куба (вершина — множина S простих, де e ≡ 1). Нільпотенти — кратні rad(360) = 30, їх 12.",
)
def problem_z360(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.8, 5.6))
    ide = R.crt_idempotents(360)
    ps = [2, 3, 5]
    pos = {}
    for s in itertools.product((0, 1), repeat=3):
        pos[s] = (s[0] * 1.0 + s[2] * 0.55, s[1] * 1.0 + s[2] * 0.42)
    for s, t in itertools.combinations(pos, 2):
        if sum(abs(i - j) for i, j in zip(s, t, strict=True)) == 1:
            ax.plot(*zip(pos[s], pos[t], strict=True), color=FAINT, lw=1)
    for s, p in pos.items():
        S = frozenset(q for q, i in zip(ps, s, strict=True) if i)
        e = ide[S]
        lab = "{" + ",".join(map(str, sorted(S))) + "}" if S else "$\\varnothing$"
        ax.add_patch(FancyBboxPatch((p[0] - 0.2, p[1] - 0.08), 0.4, 0.16, boxstyle="round,pad=0.02", fc=UNIT_C, ec=INK, lw=0.7, zorder=3))  # fmt: skip
        ax.text(p[0], p[1] + 0.02, f"$e = {e}$", ha="center", va="center", fontsize=10.5, zorder=4)
        ax.text(p[0], p[1] - 0.17, lab, ha="center", va="top", fontsize=8.5, color=FAINT, zorder=4)
    for d, lab in (((1, 0, 0), "mod 8"), ((0, 1, 0), "mod 9"), ((0, 0, 1), "mod 5")):
        o = np.array([-0.75, -0.4])
        v = np.array([d[0] * 1.0 + d[2] * 0.55, d[1] * 1.0 + d[2] * 0.42]) * 0.35
        _arrow(ax, o, o + v, color=INK, scale=9)
        ax.text(*(o + v * 1.25), lab, fontsize=8.5)
    ax.set(xlim=(-0.85, 1.9), ylim=(-0.5, 1.65), aspect="equal")
    _bare(ax)
    return fig


@figure(
    f"{NODE}-problem-pell",
    node=NODE,
    caption="Задача 5: a + b√2 ∈ ℤ[√2] оборотний ⇔ a² − 2b² = ±1. Такі точки (a, b) лежать на двох гіперболах; це ±(1 + √2)ⁿ, n ∈ ℤ, — оборотних нескінченно багато, хоча ℤ[√2] не поле. Сірі — точки решітки ℤ², ненульова норма яких інша.",
)
def problem_pell(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.2, 6))
    a = np.linspace(-45, 45, 2000)
    for s, col in ((1, BLUE), (-1, RUST)):
        with np.errstate(invalid="ignore"):
            b = np.sqrt((a**2 - s) / 2)
        ax.plot(a, b, color=col, lw=0.9, label=f"$a^2 - 2b^2 = {s:+d}$")
        ax.plot(a, -b, color=col, lw=0.9)
    gx, gy = np.meshgrid(np.arange(-12, 13), np.arange(-9, 10))
    ax.plot(gx, gy, ".", color="#cccccc", ms=2)
    for u in R.zsqrt2_units(4):
        for sg in (1, -1):
            p = (sg * u[0], sg * u[1])
            if abs(p[0]) <= 45:
                ax.plot(*p, "o", color=BLUE if R.zsqrt2_norm(p) == 1 else RUST, ms=5)
    ax.annotate(
        "$1 + \\sqrt{2}$",
        (1, 1),
        (4, 4),
        fontsize=10,
        arrowprops={"arrowstyle": "-", "color": FAINT},
    )
    ax.annotate(
        "$3 + 2\\sqrt{2}$",
        (3, 2),
        (8, 0.5),
        fontsize=10,
        arrowprops={"arrowstyle": "-", "color": FAINT},
    )
    ax.set(xlim=(-12, 12), ylim=(-9, 9), xlabel="$a$", ylabel="$b$", aspect="equal")
    ax.legend(fontsize=9, loc="upper center", framealpha=1)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-problem-mat2",
    node=NODE,
    caption="Задача 6: усі 16 матриць 2×2 над 𝔽₂. Сині — оборотні (6 штук, det = 1); помаранчеві — дільники нуля (9); сірий — нуль. Позначки: N — нільпотентна (M² = 0), E — ідемпотентна (M² = M). Нільпотентів 4 (разом з 0), ідемпотентів 8.",
)
def problem_mat2(rng: np.random.Generator) -> plt.Figure:
    k = R.mat2(2)
    units, nil, idem = set(k.units()), set(k.nilpotents()), set(k.idempotents())
    fig, axs = plt.subplots(2, 8, figsize=(12, 3.4))
    for ax, m in zip(
        axs.flat,
        sorted(k.elements, key=lambda m: (m not in units, m == (0, 0, 0, 0), m)),
        strict=True,
    ):
        c = UNIT_C if m in units else (ZERO_C if m == (0, 0, 0, 0) else ZD_C)
        ax.add_patch(
            FancyBboxPatch((0.05, 0.05), 0.9, 0.9, boxstyle="round,pad=0.02", fc=c, ec=INK, lw=0.6)
        )
        a, b, cc, d = m
        ax.text(
            0.5,
            0.55,
            f"{a} {b}\n{cc} {d}",
            ha="center",
            va="center",
            fontsize=13,
            family="monospace",
        )
        tags = ("N" if m in nil else "") + (" E" if m in idem else "")
        ax.text(0.5, 0.12, tags.strip(), ha="center", fontsize=9, color=PURPLE)
        ax.set(xlim=(0, 1), ylim=(0, 1))
        _bare(ax)
    return fig
