"""Гл. 3 §4 Вінберга — корені дійсних многочленів: спряжені пари й розклад над ℝ (приклад 1),
непарний степінь, локалізація коренів (приклади 3, 6, 7), правило Декарта, рис. 7 (кратні корені
не можна довести наближено), задачі: Штурм, інерція симетричної матриці."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from mathkit.core import polynomials as P
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.03.04"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _val(f, x):
    return np.polynomial.polynomial.polyval(x, np.asarray(f, float))


@figure(
    f"{NODE}-conjugate-pairs",
    node=NODE,
    caption="Теорема 1 і приклад 1. Корені x⁵ − 1 симетричні відносно дійсної осі: разом з ε₁ коренем є ε̄₁ = ε₄, разом з ε₂ — ε₃ (ліворуч). Кожна пара дає дійсний квадратний множник (x − c)(x − c̄) = x² − 2Re c·x + |c|² з від'ємним дискримінантом. Праворуч графіки множників: x − 1 перетинає вісь, параболи x² − ((√5 − 1)/2)x + 1 і x² + ((√5 + 1)/2)x + 1 лежать вище осі.",
)
def conjugate_pairs(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6))
    ax = axes[0]
    eps = np.exp(2j * np.pi * np.arange(5) / 5)
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(t), np.sin(t), color="#dddddd", lw=1)
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    for k, col in ((1, GREEN), (2, PURPLE)):
        z = eps[k]
        ax.plot([z.real, z.real], [z.imag, -z.imag], color=col, ls="--", lw=1.2)
        ax.plot([z.real, z.real], [z.imag, -z.imag], "o", color=col, ms=8)
    ax.plot(1, 0, "o", color=RUST, ms=8)
    for k, z in enumerate(eps):
        ax.text(1.18 * z.real, 1.18 * z.imag, rf"$\varepsilon_{k}$", ha="center", va="center")
    ax.set(aspect="equal", xlim=(-1.4, 1.4), ylim=(-1.3, 1.3), title="корені $x^5-1$")
    _spines(ax)
    ax = axes[1]
    x = np.linspace(-2.5, 2, 300)
    s5 = np.sqrt(5)
    ax.plot(x, x - 1, color=RUST, lw=2, label="$x-1$")
    ax.plot(
        x, x**2 - (s5 - 1) / 2 * x + 1, color=GREEN, lw=2, label=r"$x^2-\frac{\sqrt{5}-1}{2}x+1$"
    )
    ax.plot(
        x, x**2 + (s5 + 1) / 2 * x + 1, color=PURPLE, lw=2, label=r"$x^2+\frac{\sqrt{5}+1}{2}x+1$"
    )
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.set(ylim=(-2, 5), title=r"множники над $\mathbb{R}$")
    ax.legend(frameon=False, fontsize=9, loc="upper center")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-localisation",
    node=NODE,
    caption="Приклади 3, 4, 7 для f = x⁴ + x² − 4x + 1. Знаки f(0) = 1, f(1) = −1, f(2) = 13 дають корінь у кожному з інтервалів (0, 1) і (1, 2). За Декартом коренів не більше двох (L = 2), тож їх рівно два. Праворуч — десятковий пошук з прикладу 7: спершу кроки 0,1, потім 0,01. Корінь лежить в (1,24; 1,25).",
)
def localisation(rng: np.random.Generator) -> plt.Figure:
    f = [1, -4, 1, 0, 1]
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    x = np.linspace(-0.6, 2.1, 400)
    ax.plot(x, _val(f, x), color=BLUE, lw=2)
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    for x0 in (0, 1, 2):
        v = P.evaluate(f, x0)
        ax.plot(x0, v, "o", color=RUST if v < 0 else GREEN, ms=8)
        ax.text(x0 + 0.05, v + 0.6, f"f({x0}) = {v}")
    ax.set(ylim=(-2, 14), xlabel="x")
    _spines(ax)
    ax = axes[1]
    x = np.linspace(1.15, 1.35, 300)
    ax.plot(x, _val(f, x), color=BLUE, lw=2)
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    for xs, col, ms in (
        (np.arange(1.1, 1.31, 0.1), GOLD, 8),
        (np.arange(1.21, 1.255, 0.01), RUST, 5),
    ):
        ax.plot(xs, _val(f, xs), "o", color=col, ms=ms)
    ax.axvspan(1.24, 1.25, color=RUST, alpha=0.15)
    ax.set(xlabel="x", title="корінь у (1,24; 1,25)")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-descartes",
    node=NODE,
    caption="Правило Декарта (теорема 2). Ліворуч f = (x − 1)(x − 2)(x + 3)(x² − x + 1) = x⁵ − x⁴ − 6x³ + 13x² − 13x + 6. Коефіцієнти за спаданням степенів (стовпчики): знак змінюється L = 4 рази, а додатних коренів N = 2. Різниця парна (лема 1): квадратний множник без дійсних коренів «з'їдає» дві зміни. Праворуч — 2000 випадкових многочленів: точки (L, N) лежать лише на діагоналі й нижче на парні відстані. Для многочленів з лише дійсними коренями (сині) N = L точно.",
)
def descartes(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.4))
    f = P.mul(P.from_roots([1, 2, -3]), [1, -1, 1])
    ax = axes[0]
    desc = f[::-1]
    cols = [GREEN if a > 0 else RUST for a in desc]
    ax.bar(range(len(desc)), desc, color=cols)
    for k in range(1, len(desc)):
        if desc[k] * desc[k - 1] < 0:
            ax.annotate(
                "", xy=(k, 0), xytext=(k - 1, 0), arrowprops={"arrowstyle": "<->", "color": INK}
            )
    ax.set_xticks(range(len(desc)), [f"$a_{k}$" for k in range(len(desc))])
    ax.set(title=f"L = {P.descartes_bound(f)}, N = 2")
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    _spines(ax)
    ax = axes[1]
    pts, real_pts = {}, {}
    for _ in range(2000):
        n = int(rng.integers(2, 8))
        if rng.random() < 0.3:
            roots = list(rng.integers(-5, 6, size=n))
            g = P.from_roots(roots)
            key = (P.descartes_bound(g), sum(r > 0 for r in roots))
            real_pts[key] = real_pts.get(key, 0) + 1
        else:
            g = P.norm(list(rng.integers(-5, 6, size=n + 1)))
            if len(g) < 2:
                continue
            r = np.roots(np.asarray(g, float)[::-1])
            key = (P.descartes_bound(g), int(sum(abs(z.imag) < 1e-7 and z.real > 1e-9 for z in r)))
            pts[key] = pts.get(key, 0) + 1
    for d, col, off in ((pts, GOLD, -0.12), (real_pts, BLUE, 0.12)):
        k = np.array(list(d))
        ax.scatter(k[:, 0] + off, k[:, 1], s=8 * np.sqrt(list(d.values())), color=col, alpha=0.8)
    ax.plot([0, 7], [0, 7], color="#bbbbbb", ls="--")
    ax.set(
        xlabel="L (зміни знака)",
        ylabel="N (додатні корені)",
        aspect="equal",
        xlim=(-0.5, 7.5),
        ylim=(-0.5, 7.5),
    )
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-root-bounds",
    node=NODE,
    caption="Приклад 6: межі коренів f = x⁵ − 5x³ − 10x² + 2. Розклад f за степенями x − 3 має всі коефіцієнти додатні. Тому f і всі похідні додатні при x ≥ 3, і коренів правіше від 3 немає. Для f̄(x) = −f(−x) те саме виходить при x = 1, тож коренів f лівіше від −1 немає. Усі три дійсні корені — в (−1, 3). Задача 1: від'ємний серед них рівно один.",
)
def root_bounds(rng: np.random.Generator) -> plt.Figure:
    f = [2, 0, -10, -5, 0, 1]
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    x = np.linspace(-1.6, 3.3, 500)
    ax.plot(x, _val(f, x), color=BLUE, lw=2)
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.axvspan(-1, 3, color=GREEN, alpha=0.08)
    for r in np.roots(f[::-1]):
        if abs(r.imag) < 1e-9:
            ax.plot(r.real, 0, "o", color=RUST)
    for x0, lab in ((3, "f(3) = 20, усі $b_k$ > 0"), (-1, r"$\bar f$: усі $b_k$ > 0 у 1")):
        ax.axvline(x0, color=GREEN, ls="--")
        ax.text(x0 + 0.05, -45, lab, fontsize=9, color=GREEN)
    ax.set(ylim=(-50, 60), xlabel="x")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-fig7-unstable",
    node=NODE,
    caption="Рис. 7 Вінберга (зауваження 1): кратний корінь не можна встановити за наближеними коефіцієнтами. (а) x² + ε: за будь-якої точності ε може бути від'ємним (два корені), нулем (подвійний) або додатним (жодного). (б) x³ − εx: три прості корені, потрійний або один. Тому чисельні методи ніколи не відповідають «корінь кратний», а відповідь «так» можна отримати лише з точних коефіцієнтів (НСД(f, f′), §03.05).",
)
def fig7_unstable(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    x = np.linspace(-1, 1, 300)
    eps = 0.08
    for ax, fam, title in (
        (axes[0], lambda e: x**2 + e, "(а) $x^2+\\varepsilon$"),
        (axes[1], lambda e: x**3 - e * x, "(б) $x^3-\\varepsilon x$"),
    ):
        for e, col, lab in ((-eps, RUST, "ε < 0"), (0, INK, "ε = 0"), (eps, BLUE, "ε > 0")):
            ax.plot(x, fam(e), color=col, lw=2, label=lab)
        ax.axhline(0, color="#bbbbbb", lw=0.8)
        ax.set(xlim=(-0.6, 0.6), ylim=(-0.2, 0.25), title=title)
        ax.legend(frameon=False, fontsize=9)
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-sturm",
    node=NODE,
    caption="Задача 2: теорема Штурма для f = x⁴ + x² − 4x + 1. Ряд Штурма: f₀ = f, f₁ = f′, f_{k+1} = −(f_{k−1} mod f_k). V(x) — кількість змін знака в ряду (f₀(x), …, f_m(x)). V спадає на 1 рівно в коренях f (червоні), а в коренях проміжних f_k (сірі лінії) не змінюється. V(−∞) − V(+∞) = 2 — кількість різних дійсних коренів.",
)
def sturm(rng: np.random.Generator) -> plt.Figure:
    f = [1, -4, 1, 0, 1]
    seq = P.sturm_sequence(f)
    fig, axes = plt.subplots(
        2, 1, figsize=(8, 5.6), sharex=True, gridspec_kw={"height_ratios": [2, 1]}
    )
    x = np.linspace(-1.5, 2.5, 800)
    ax = axes[0]
    for k, g in enumerate(seq):
        y = _val([float(c) for c in g], x)
        ax.plot(x, y / np.abs(y).max(), color=PALETTE[k % 5], lw=1.6, label=f"$f_{k}$")
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.set(ylabel="$f_k$ / max $|f_k|$", ylim=(-1.1, 1.3))
    ax.legend(frameon=False, ncol=len(seq), fontsize=9, loc="upper center")
    _spines(ax)
    ax = axes[1]
    v = [P._sturm_signs_at(seq, float(t)) for t in x]
    ax.step(x, v, color=INK, where="post")
    for r in np.roots(f[::-1]):
        if abs(r.imag) < 1e-9:
            for a in axes:
                a.axvline(r.real, color=RUST, ls="--", lw=1)
    ax.set(xlabel="x", ylabel="V(x)", yticks=range(len(seq)))
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-inertia",
    node=NODE,
    caption="Задача 3: у симетричної матриці всі власні числа дійсні (гл. 6), тож правило Декарта для det(xE − S) точне. Кількість змін знака коефіцієнтів дорівнює кількості додатних власних чисел. Для випадкової 5×5 матриці: графік характеристичного многочлена з власними числами (ліворуч) і знаки коефіцієнтів (праворуч). Так рахують інерцію форми без обчислення власних чисел.",
)
def inertia(rng: np.random.Generator) -> plt.Figure:
    m = np.random.default_rng(3).integers(-3, 4, size=(5, 5))
    s = m + m.T
    char = np.round(np.poly(s)).astype(int)
    eig = np.linalg.eigvalsh(s)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    x = np.linspace(eig.min() - 1, eig.max() + 1, 500)
    y = np.polyval(char, x)
    ax.plot(x, np.sign(y) * np.log1p(np.abs(y)), color=BLUE, lw=2)
    for e in eig:
        ax.plot(e, 0, "o", color=GREEN if e > 0 else RUST, ms=8)
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.axvline(0, color="#bbbbbb", lw=0.8)
    ax.set(
        xlabel="λ", ylabel="sign·log(1+|χ(λ)|)", title=f"додатних власних чисел: {(eig > 0).sum()}"
    )
    _spines(ax)
    ax = axes[1]
    ax.bar(range(len(char)), char, color=[GREEN if a > 0 else RUST for a in char])
    ax.set_xticks(range(len(char)), [f"$x^{len(char) - 1 - k}$" for k in range(len(char))])
    ax.set_yscale("symlog")
    ax.set(title=f"L = {P.sign_changes(list(char))}")
    _spines(ax)
    fig.tight_layout()
    return fig
