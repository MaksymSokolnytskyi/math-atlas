"""Гл. 3 §10 Вінберга — поле раціональних дробів: поле відношень як прямі в решітці, ціла частина,
простіші дроби (приклад 2), полюси в ℂ, формула (36) для 1/(xⁿ − 1), розклад 1/(xᵖ − x) над 𝔽_p,
інтеграл через розклад."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import ratfunc as R
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.03.10"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _f_ex2(x):
    return x / ((x + 1) * (x**2 + 1) ** 2)


@figure(
    f"{NODE}-quot",
    node=NODE,
    caption="Поле відношень для A = ℤ. Пара (a, b), b ≠ 0, — точка (b, a) решітки. Еквівалентність a₁b₂ = a₂b₁ означає, що точки лежать на одній прямій через початок координат. Отже дріб — це пряма, а a/b — її нахил. Нескоротний вигляд — найближча до 0 точка решітки на прямій (кружок). За пропозицією 1 усі інші точки прямої — її цілі кратні (c·a₀, c·b₀).",
)
def quot(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7, 6))
    N = 8
    for b in range(-N, N + 1):
        for a in range(-N, N + 1):
            if b:
                ax.plot(b, a, ".", color="#cccccc", ms=4)
    for (a0, b0), col in zip(
        ((1, 2), (-2, 3), (3, 1), (0, 1)), (BLUE, GREEN, RUST, GOLD), strict=True
    ):
        t = np.linspace(-N / max(abs(a0), abs(b0)), N / max(abs(a0), abs(b0)), 2)
        ax.plot(b0 * t, a0 * t, color=col, lw=1.5, alpha=0.7, label=f"{a0}/{b0}")
        for c in range(-N, N + 1):
            if c and abs(c * a0) <= N and abs(c * b0) <= N:
                ax.plot(c * b0, c * a0, "o", color=col, ms=5)
        ax.plot(b0, a0, "o", mfc="white", mec=col, mew=2.5, ms=11)
    ax.axvline(0, color=RUST, lw=1, ls="--")
    ax.text(0.2, N - 0.6, "b = 0 вилучено", color=RUST, fontsize=9)
    ax.set(
        xlabel="b (знаменник)",
        ylabel="a (чисельник)",
        aspect="equal",
        xlim=(-N - 0.5, N + 0.5),
        ylim=(-N - 0.5, N + 0.5),
    )
    ax.legend(frameon=False, loc="lower right")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-integer-part",
    node=NODE,
    caption="Пропозиція 2 для (x³ + 2)/(x² − 1) = x + (x + 2)/(x² − 1). Ціла частина q = x — похила асимптота (пунктир). Правильний дріб r/g прямує до 0 на нескінченності (праворуч), тож многочлен і правильний дріб не можуть збігатися. На цьому стоїть єдиність розкладу. Вертикальні асимптоти — нулі знаменника x = ±1.",
)
def integer_part(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4))
    x = np.linspace(-5, 5, 2000)
    y = (x**3 + 2) / (x**2 - 1)
    y[np.abs(x**2 - 1) < 0.02] = np.nan
    ax = axes[0]
    ax.plot(x, y, color=BLUE, lw=2, label="f/g")
    ax.plot(x, x, "--", color=RUST, lw=1.5, label="q = x")
    for c in (-1, 1):
        ax.axvline(c, color="#bbbbbb", lw=0.8, ls=":")
    ax.set(ylim=(-10, 10), xlabel="x")
    ax.legend(frameon=False)
    _spines(ax)
    ax = axes[1]
    r = (x + 2) / (x**2 - 1)
    r[np.abs(x**2 - 1) < 0.02] = np.nan
    ax.plot(x, r, color=GREEN, lw=2, label="r/g = (x+2)/(x²−1)")
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.set(ylim=(-5, 5), xlabel="x")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-example2",
    node=NODE,
    caption="Приклад 2: x/((x + 1)(x² + 1)²) = −1/(4(x + 1)) + (x − 1)/(4(x² + 1)) + (x + 1)/(2(x² + 1)²). Тонкі лінії — три простіші дроби, товста — їх сума, що збігається з вихідним дробом (пунктир). Біля x = −1 «працює» лише перший доданок (простий полюс). Біля нуля й на нескінченності основний внесок дають два доданки з x² + 1.",
)
def example2(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8, 4.6))
    x = np.linspace(-3, 3, 1500)
    mask = np.abs(x + 1) < 0.03
    parts = [-1 / (4 * (x + 1)), (x - 1) / (4 * (x**2 + 1)), (x + 1) / (2 * (x**2 + 1) ** 2)]
    labs = ["$-\\frac{1}{4(x+1)}$", "$\\frac{x-1}{4(x^2+1)}$", "$\\frac{x+1}{2(x^2+1)^2}$"]
    for y, col, lab in zip(parts, (RUST, GREEN, GOLD), labs, strict=True):
        if col == RUST:
            y = np.where(mask, np.nan, y)
        ax.plot(x, y, color=col, lw=1.2, label=lab)
    s = np.where(mask, np.nan, sum(parts))
    ax.plot(x, s, color=BLUE, lw=3, alpha=0.5, label="сума")
    ax.plot(
        x,
        np.where(mask, np.nan, _f_ex2(x)),
        "--",
        color=INK,
        lw=1.2,
        label="$\\frac{x}{(x+1)(x^2+1)^2}$",
    )
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.set(ylim=(-1.2, 1.2), xlabel="x")
    ax.legend(frameon=False, fontsize=11, ncol=2)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-poles",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Модуль |R(z)| дробу з прикладу 2 над комплексною площиною (логарифмічна шкала, обрізана зверху). Простий полюс z = −1 і подвійні полюси z = ±i — «шпилі»; нуль z = 0 — «ямка». Теорема 1 каже: R — сума внесків окремих полюсів, і простіший дріб зі знаменником (x² + 1)ᵏ над ℝ — це пара комплексних полюсів ±i разом. Камера обертається, щоб розрізнити шпилі за висотою: подвійний полюс росте як 1/|z − i|², а простий — як 1/|z + 1|.",
)
def poles(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(5.4, 5.0))
    ax = fig.add_subplot(projection="3d")
    re, im = np.meshgrid(np.linspace(-2, 1.5, 120), np.linspace(-1.8, 1.8, 120))
    z = re + 1j * im
    w = np.log10(np.abs(_f_ex2(z)) + 1e-12)
    w = np.clip(w, -2, 1.2)
    ax.plot_surface(re, im, w, cmap="viridis", lw=0, rstride=2, cstride=2, alpha=0.9)
    for zz, lab in ((-1, "−1"), (1j, "i"), (-1j, "−i")):
        ax.text(
            zz.real if isinstance(zz, complex) else zz,
            zz.imag if isinstance(zz, complex) else 0,
            1.4,
            lab,
            fontsize=10,
        )
    ax.set(xlabel="Re z", ylabel="Im z", zlabel="$\\log_{10}|R|$")
    ax.view_init(elev=30, azim=-60)
    return spin(fig, frames=48)


@figure(
    f"{NODE}-residues",
    node=NODE,
    caption="Задача 3 при n = 6: 1/(x⁶ − 1) = (1/6)Σ εᵢ/(x − εᵢ). Корені εᵢ — вершини правильного шестикутника; коефіцієнт (лишок) при 1/(x − εᵢ) дорівнює εᵢ/6. Це вектор довжини 1/6, спрямований від початку координат (стрілки, збільшені в 3 рази). За (36) коефіцієнт дорівнює 1/g′(εᵢ) = 1/(6εᵢ⁵) = εᵢ/6. Сума всіх лишків — 0: це коефіцієнт при xⁿ⁻¹ у чисельнику, тобто 0.",
)
def residues(rng: np.random.Generator) -> plt.Figure:
    n = 6
    eps = np.exp(2j * np.pi * np.arange(n) / n)
    res = R.residues_simple([1], list(eps))
    fig, ax = plt.subplots(figsize=(6, 6))
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(t), np.sin(t), color="#dddddd")
    for k, (e, r) in enumerate(zip(eps, res, strict=True)):
        ax.plot(e.real, e.imag, "o", color=BLUE, ms=9)
        ax.annotate(
            "",
            xy=(e.real + 3 * r.real, e.imag + 3 * r.imag),
            xytext=(e.real, e.imag),
            arrowprops={"arrowstyle": "->", "color": RUST, "lw": 2},
        )
        ax.text(1.18 * e.real - 0.08, 1.18 * e.imag, f"$\\varepsilon_{k}$", fontsize=11)
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.axvline(0, color="#bbbbbb", lw=0.8)
    ax.set(aspect="equal", xlim=(-1.8, 1.8), ylim=(-1.8, 1.8), xlabel="Re", ylabel="Im")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-fp",
    node=NODE,
    caption="Задача 4 при p = 7. Чисельники розкладу 1/g, g = Π(x − a) по a = 0, …, 6, за (36) — 1/g′(a). Ліворуч над ℚ (ті самі корені 0…6): g′(a) = Π_{b≠a}(a − b) — різні числа, і коефіцієнти 1/g′(a) різні (масштаб логарифмічний за модулем). Праворуч над 𝔽₇: g = x⁷ − x, g′ = 7x⁶ − 1 ≡ −1. Тому всі коефіцієнти дорівнюють −1 = 6, і 1/(xᵖ − x) = −Σ 1/(x − a).",
)
def fp(rng: np.random.Generator) -> plt.Figure:
    p = 7
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    roots = list(range(p))
    q_res = R.residues_simple([1], roots)
    ax = axes[0]
    ax.bar(roots, [abs(float(r)) for r in q_res], color=[BLUE if r > 0 else RUST for r in q_res])
    for a, r in zip(roots, q_res, strict=True):
        ax.text(a, abs(float(r)) * 1.3, f"{r}", ha="center", fontsize=8)
    ax.set(
        yscale="log", xlabel="a", title="над $\\mathbb{Q}$: 1/g′(a)", xticks=roots, ylim=(1e-4, 0.1)
    )
    _spines(ax)
    ax = axes[1]
    terms = R.partial_fractions([1], [([(-a) % p, 1], 1) for a in range(p)], p)
    vals = {(-q[0]) % p: r[0] for q, _, r in terms}
    ax.bar(roots, [vals[a] for a in roots], color=GREEN)
    ax.set(
        xlabel="a",
        title="над $\\mathbb{F}_7$: усі коефіцієнти = 6 $\\equiv$ −1",
        xticks=roots,
        yticks=range(7),
        ylim=(0, 7),
    )
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-integral",
    node=NODE,
    caption="Задача 3: ∫₀^∞ x dx/((x + 1)(x² + 1)²) = 1/4. Ліворуч — підінтегральна функція і площа під нею. Праворуч — первісна F(x) = −¼ ln(x + 1) + ⅛ ln(x² + 1) + (x − 1)/(4(x² + 1)) з розкладу прикладу 2: арктангенси від двох доданків скорочуються. F(0) = −1/4, F(∞) = 0, тож інтеграл дорівнює 1/4 (пунктир).",
)
def integral(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    x = np.linspace(0, 8, 600)
    ax = axes[0]
    ax.plot(x, _f_ex2(x), color=BLUE, lw=2)
    ax.fill_between(x, _f_ex2(x), color=BLUE, alpha=0.2)
    ax.text(2, 0.06, "площа = 1/4", color=BLUE, fontsize=12)
    ax.set(xlabel="x")
    _spines(ax)
    ax = axes[1]
    xx = np.linspace(0, 60, 800)
    F = -0.25 * np.log(xx + 1) + 0.125 * np.log(xx**2 + 1) + (xx - 1) / (4 * (xx**2 + 1))
    ax.plot(xx, F, color=RUST, lw=2, label="F(x)")
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.axhline(-0.25, color=INK, lw=0.8, ls="--")
    ax.text(30, -0.235, "F(0) = −1/4", fontsize=10)
    ax.set(xlabel="x", ylim=(-0.3, 0.05))
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    assert abs(F[-1]) < 0.01 and math.isclose(F[0], -0.25)
    return fig
