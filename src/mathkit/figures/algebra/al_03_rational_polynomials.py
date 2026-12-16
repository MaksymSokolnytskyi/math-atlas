"""Гл. 3 §6 Вінберга — многочлени над ℚ: кандидати в раціональні корені (приклад 1), ділення
кола й редукція за модулем p (приклад 2), метод Кронекера, критерій Ейзенштейна (многокутник
Ньютона), x⁴ + 1 за різними модулями."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np

from mathkit.core import euclidean as E
from mathkit.core import polynomials as P
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.03.06"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _val(f, x):
    return np.polynomial.polynomial.polyval(x, np.asarray([float(c) for c in f]))


@figure(
    f"{NODE}-rational-roots",
    node=NODE,
    caption="Приклад 1: f = 2x⁴ − 7x³ + 4x² − 2x − 3. За теоремою 1 раціональний корінь u/v має u | 3 і v | 2. Кандидатів вісім: ±1/2, ±1, ±3/2, ±3. Перевірка залишає два корені, −1/2 і 3 (зелені); решта кандидатів — сірі точки на графіку. Інші два корені f ірраціональні (комплексні).",
)
def rational_roots(rng: np.random.Generator) -> plt.Figure:
    f = [-3, -2, 4, -7, 2]
    fig, ax = plt.subplots(figsize=(8, 4.2))
    x = np.linspace(-3.3, 3.4, 500)
    ax.plot(x, _val(f, x), color=BLUE, lw=2)
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    roots = set(P.rational_roots(f))
    for c in P.rational_root_candidates(f):
        ok = c in roots
        ax.plot(
            float(c),
            float(P.evaluate(f, c)) if not ok else 0,
            "o",
            color=GREEN if ok else "#aaaaaa",
            ms=9 if ok else 6,
        )
        ax.axvline(float(c), color=GREEN if ok else "#dddddd", lw=0.8, ls=":")
        lab = f"{c.numerator}/{c.denominator}" if c.denominator != 1 else f"{c.numerator}"
        ax.text(float(c), -38, lab, ha="center", fontsize=9, color=GREEN if ok else "#888888")
    ax.set(ylim=(-40, 60), xlabel="x")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-cyclotomic",
    node=NODE,
    caption="Приклад 2 при p = 7. Ліворуч — корені многочлена ділення кола f = x⁶ + … + x + 1: нетривіальні корені 7-го степеня з 1, що разом з 1 ділять коло на 7 рівних частин. Праворуч — трикутник Паскаля за модулем 7 (кольором — ненульові залишки). Рядок 7 нульовий усередині: C(7, k) ≡ 0 при 0 < k < 7. Тому x⁷ − 1 ≡ (x − 1)⁷ і [f]₇ = (x − 1)⁶. З цього Вінберг виводить незвідність f над ℚ.",
)
def cyclotomic(rng: np.random.Generator) -> plt.Figure:
    p = 7
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8))
    ax = axes[0]
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(t), np.sin(t), color="#dddddd")
    z = np.exp(2j * np.pi * np.arange(p) / p)
    ax.fill(z.real, z.imag, color=BLUE, alpha=0.08)
    ax.plot(z[1:].real, z[1:].imag, "o", color=BLUE, ms=8, label="корені f")
    ax.plot(1, 0, "o", color=RUST, ms=8, label="1")
    ax.set(aspect="equal", xlim=(-1.3, 1.3), ylim=(-1.3, 1.3))
    ax.legend(frameon=False, loc="lower left")
    _spines(ax)
    ax = axes[1]
    rows = 15
    tri = E_pascal = np.zeros((rows, rows), int)
    for n in range(rows):
        for k in range(n + 1):
            tri[n, k] = 1 if k in (0, n) else (E_pascal[n - 1, k - 1] + E_pascal[n - 1, k]) % p
    for n in range(rows):
        for k in range(n + 1):
            v = tri[n, k]
            ax.add_patch(
                plt.Circle(
                    (k - n / 2, -n),
                    0.42,
                    color=PALETTE[v % 5] if v else "#f2f2f2",
                    alpha=0.8 if v else 1,
                )
            )
            ax.text(k - n / 2, -n, str(v), ha="center", va="center", fontsize=7)
    ax.annotate("рядок 7", xy=(3.6, -7), xytext=(5.5, -4.5), arrowprops={"arrowstyle": "->"})
    ax.set(xlim=(-8, 8), ylim=(-rows, 1), aspect="equal", title="C(n, k) mod 7")
    ax.axis("off")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-kronecker",
    node=NODE,
    caption="Метод Кронекера для f = x⁴ + x² + 1. Якщо f = gh, то deg g ≤ 2, і g(xᵢ) ділить f(xᵢ) у трьох точках x = 0, 1, −1, де f = 1, 3, 3. Тобто g(0) ∈ {±1}, g(±1) ∈ {±1, ±3}: усього 2·4·4 = 32 набори. Кожен набір задає параболу (сірі). Цілі коефіцієнти й ділення f без остачі залишають x² − x + 1 і x² + x + 1, з точністю до знака. Справді, x⁴ + x² + 1 = (x² − x + 1)(x² + x + 1).",
)
def kronecker(rng: np.random.Generator) -> plt.Figure:
    f = [1, 0, 1, 0, 1]
    xs = [0, 1, -1]
    vals = [P.evaluate(f, x) for x in xs]
    fig, ax = plt.subplots(figsize=(7.5, 4.6))
    x = np.linspace(-2, 2, 300)
    good = []
    for choice in itertools.product(
        *[[s * d for d in P._divisors(v) for s in (1, -1)] for v in vals]
    ):
        g = P.lagrange(xs, list(choice))
        ax.plot(x, _val(g, x), color="#cccccc", lw=0.7)
        if len(g) == 3 and all(c.denominator == 1 for c in g) and not P.divmod_poly(f, g)[1]:
            good.append(g)
    for g, col in zip(good, itertools.cycle((GREEN, RUST)), strict=False):
        ax.plot(x, _val(g, x), color=col, lw=2)
    for xi, v in zip(xs, vals, strict=True):
        for d in P._divisors(v):
            ax.plot([xi, xi], [d, -d], "o", color=INK, ms=4)
    ax.plot(x, _val(f, x), color=BLUE, lw=2.2, ls="--", label="f")
    ax.set(ylim=(-6, 8), xlabel="x", title=f"кандидатів: 32, дільників f: {len(good)}")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


def _vp(n: int, p: int) -> float:
    if n == 0:
        return np.inf
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


@figure(
    f"{NODE}-eisenstein",
    node=NODE,
    caption="Задача 1, критерій Ейзенштейна, мовою многокутника Ньютона. Над кожним степенем xᵏ — точка (k, v_p(a_k)), де v_p — показник p у коефіцієнті. Для многочлена Ейзенштейна старший коефіцієнт має v_p = 0, усі інші ≥ 1, вільний рівно 1. Нижня опукла оболонка — один відрізок з нахилом −1/n, без цілих точок усередині. Тоді f незвідний. Ліворуч (x + 1)⁴ + 1 при p = 2, праворуч Φ₅(x + 1) при p = 5.",
)
def eisenstein(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    for ax, f, p, title in (
        (axes[0], P.shift([1, 0, 0, 0, 1], 1), 2, "$(x+1)^4+1$, p = 2"),
        (axes[1], P.shift([1] * 5, 1), 5, r"$\Phi_5(x+1)$, p = 5"),
    ):
        n = len(f) - 1
        v = [_vp(int(c), p) for c in f]
        ax.bar(
            range(n + 1),
            [min(x, 4) for x in v],
            color=[GREEN if x == 0 else BLUE for x in v],
            alpha=0.6,
        )
        ax.plot([0, n], [v[0], 0], color=RUST, lw=2, label="многокутник Ньютона")
        for k, c in enumerate(f):
            ax.text(k, min(v[k], 4) + 0.1, str(int(c)), ha="center")
        ax.set(
            xlabel="k (степінь)",
            ylabel="$v_p(a_k)$",
            title=title,
            ylim=(0, 4.5),
            xticks=range(n + 1),
        )
        ax.legend(frameon=False)
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-x4-plus-1",
    node=NODE,
    caption="Задача 2: x⁴ + 1 незвідний над ℚ, але звідний за кожним простим модулем. Для перших простих p показано степені незвідних множників [x⁴ + 1]ₚ: 1+1+1+1 при p ≡ 1 (mod 8), 2+2 інакше; при p = 2 маємо (x + 1)⁴. Тому зворотне до «незвідний за модулем p ⇒ незвідний над ℚ» хибне, і редукцією незвідність не завжди довести.",
)
def x4_plus_1(rng: np.random.Generator) -> plt.Figure:
    primes = [p for p in range(2, 90) if len(E.factor_int(p)) == 1]
    fig, ax = plt.subplots(figsize=(11, 3))
    for i, p in enumerate(primes):
        degs = sorted(len(g) - 1 for g in E.factor_poly_fp([1, 0, 0, 0, 1], p))
        y = 0
        for d in degs:
            ax.add_patch(
                plt.Rectangle((i - 0.4, y), 0.8, d, fc=BLUE if d == 1 else GOLD, ec="white", lw=1.5)
            )
            y += d
        ax.text(i, -0.5, str(p), ha="center", fontsize=8)
        ax.text(i, 4.15, f"{p % 8}", ha="center", fontsize=7, color="#888888")
    ax.text(-1.6, 4.15, "p mod 8", fontsize=7, color="#888888", ha="right")
    ax.set(xlim=(-2.5, len(primes)), ylim=(-1, 4.6), yticks=range(5), ylabel="степені множників")
    ax.spines[["top", "right", "bottom"]].set_visible(False)
    ax.set_xticks([])
    return fig
