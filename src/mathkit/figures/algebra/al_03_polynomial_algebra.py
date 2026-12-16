"""Гл. 3 §1 Вінберга — алгебра многочленів: інтерполяція як перетин площин у просторі коефіцієнтів
(обертова 3D-сцена), многочлени й функції над 𝔽ₚ, ділення кутом (анімація), Горнер і чисельна
стійкість, множення як згортка (кубики, біноміальні коефіцієнти), задачі."""

from __future__ import annotations

from fractions import Fraction

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import polynomials as P
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.03.01"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _fmt(c) -> str:
    c = Fraction(c)
    return str(c.numerator) if c.denominator == 1 else f"{c.numerator}/{c.denominator}"


def _poly_str(f) -> str:
    """Многочлен за спаданням степенів у вигляді mathtext."""
    terms = []
    for k in range(len(f) - 1, -1, -1):
        c = Fraction(f[k])
        if c == 0:
            continue
        sign = "-" if c < 0 else "+"
        a = abs(c)
        coef = "" if (a == 1 and k > 0) else _fmt(a)
        mono = "" if k == 0 else ("x" if k == 1 else f"x^{{{k}}}")
        terms.append((sign, coef + mono))
    if not terms:
        return "$0$"
    s = ("-" if terms[0][0] == "-" else "") + terms[0][1]
    for sign, t in terms[1:]:
        s += f" {sign} {t}"
    return f"${s}$"


@figure(
    f"{NODE}-coefficient-space",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Інтерполяція в просторі коефіцієнтів. Многочлен степеня ≤ 2 — точка (a₀, a₁, a₂) ∈ ℝ³. Умова f(xᵢ) = yᵢ, тобто a₀ + a₁xᵢ + a₂xᵢ² = yᵢ, — площина. Для трьох різних вузлів площини попарно перетинаються по прямих (чорні), і всі три прямі проходять через одну точку, бо визначник Вандермонда ≠ 0 (теорема 1, задача 1). Камера обертається, щоб було видно, що площини не паралельні й мають спільну точку.",
)
def coefficient_space(rng: np.random.Generator) -> FuncAnimation:
    xs, ys = [-1.0, 0.5, 1.5], [1.0, -0.5, 2.0]
    sol = np.linalg.solve(np.vander(xs, increasing=True), ys)
    fig = plt.figure(figsize=(5.6, 5.0))
    ax = fig.add_subplot(projection="3d")
    u, v = np.meshgrid(np.linspace(-2.5, 2.5, 12), np.linspace(-2.5, 2.5, 12))
    for x, y, col in zip(xs, ys, (BLUE, RUST, GREEN), strict=True):
        # a0 = y − a1 x − a2 x²: параметризуємо площину через (a1, a2)
        a0 = y - u * x - v * x**2
        mask = np.abs(a0) <= 3
        ax.plot_surface(
            np.where(mask, a0, np.nan), u, v, color=col, alpha=0.35, lw=0, label=f"f({x:g}) = {y:g}"
        )
    # прямі попарного перетину площин — усі проходять через розв'язок
    normals = [np.array([1.0, x, x**2]) for x in xs]
    for i, j in ((0, 1), (1, 2), (0, 2)):
        d = np.cross(normals[i], normals[j])
        d /= np.linalg.norm(d)
        seg = sol[:, None] + d[:, None] * np.linspace(-2.2, 2.2, 2)
        ax.plot(*seg, color=INK, lw=1, alpha=0.7)
    ax.scatter(*sol, color=INK, s=60, depthshade=False)
    ax.text(*(sol + np.array([0.2, 0.2, 0.3])), "  f", fontsize=12)
    ax.set(
        xlabel="$a_0$",
        ylabel="$a_1$",
        zlabel="$a_2$",
        xlim=(-3, 3),
        ylim=(-2.5, 2.5),
        zlim=(-2.5, 2.5),
    )
    ax.legend(loc="upper left", fontsize=9)
    f = P.norm([Fraction(c).limit_denominator(100) for c in sol])
    ax.set_title(f"f = {_poly_str(f)}", fontsize=11)
    ax.view_init(20, -60)
    return spin(fig, frames=48)


@figure(
    f"{NODE}-fp-functions",
    node=NODE,
    caption="Многочлен ≠ функція над скінченним полем. Рядки — функції x ↦ xᵏ на 𝔽₅ (стовпці — x = 0, …, 4). З k = 1 рядки повторюються з періодом 4 = p − 1: x⁵ і x, x⁶ і x² задають одну функцію (мала теорема Ферма), хоча як многочлени різні. Справа — над ℝ функції xᵏ усі різні (теорема 1: поле нескінченне).",
)
def fp_functions(rng: np.random.Generator) -> plt.Figure:
    p, kmax = 5, 10
    table = np.array([P.function_table(P.monomial(k), p) for k in range(kmax)])
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.6), gridspec_kw={"width_ratios": [1, 1.3]})
    ax = axes[0]
    ax.imshow(table, cmap="Blues", vmin=-1, vmax=p)
    for k in range(kmax):
        for x in range(p):
            ax.text(x, k, str(table[k, x]), ha="center", va="center", fontsize=10)
    ax.set_xticks(range(p))
    ax.set_yticks(range(kmax), [f"$x^{{{k}}}$" for k in range(kmax)])
    ax.set_xlabel(r"$x \in$ GF(5)")
    for k in (1, 5, 9):
        ax.add_patch(plt.Rectangle((-0.5, k - 0.5), p, 1, fill=False, ec=RUST, lw=1.8))
    ax.set_title("x, x⁵, x⁹ — та сама функція")
    ax = axes[1]
    t = np.linspace(-1.2, 1.2, 300)
    for k, col in zip((1, 5, 9), (RUST, GOLD, PURPLE), strict=True):
        ax.plot(t, t**k, color=col, label=f"$x^{{{k}}}$")
    ax.axhline(0, color="#cccccc", lw=0.8)
    ax.set(title="над R — різні функції", ylim=(-1.5, 1.5))
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-long-division",
    node=NODE,
    kind="webp",
    fps=1,
    caption="Теорема 2: ділення кутом. На кожному кроці старший член остачі ділимо на старший член g і віднімаємо відповідне кратне g. Степінь остачі строго падає, тож процес скінченний і зупиняється, щойно deg r < deg g. Над полем ділення старших коефіцієнтів завжди можливе.",
)
def long_division(rng: np.random.Generator) -> FuncAnimation:
    f = [5, 8, -7, -19, -11, 0, 2]  # 2x⁶ − 11x⁴ − 19x³ − 7x² + 8x + 5
    g = [1, -1, 1]  # x² − x + 1
    steps = P.division_steps(f, g)
    frames = steps + [steps[-1]] * 2
    fig, ax = plt.subplots(figsize=(7.5, 3.4))

    def update(k):
        ax.clear()
        ax.axis("off")
        q, r = frames[k]
        ax.text(0.02, 0.85, f"f = {_poly_str(f)}", fontsize=13, transform=ax.transAxes)
        ax.text(0.02, 0.68, f"g = {_poly_str(g)}", fontsize=13, transform=ax.transAxes)
        ax.text(0.02, 0.42, f"q = {_poly_str(q)}", fontsize=13, color=BLUE, transform=ax.transAxes)
        ax.text(0.02, 0.22, f"r = {_poly_str(r)}", fontsize=13, color=RUST, transform=ax.transAxes)
        done = P.deg(r) < P.deg(g)
        ax.set_title(
            f"крок {min(k, len(steps) - 1)}: deg r = {P.deg(r):g}"
            + ("  <  deg g — зупинка" if done else "  ≥ deg g — ділимо далі"),
            fontsize=11,
        )

    return FuncAnimation(fig, update, frames=len(frames), blit=False)


@figure(
    f"{NODE}-horner",
    node=NODE,
    caption="Схема Горнера. Зліва — таблиця прикладу 1: кожне число другого рядка — число над ним плюс c × число ліворуч; останнє — f(3) = 20. Це n множень замість ~n²/2 «в лоб». Справа — чисельна стійкість у float: (x − 1)⁷, обчислений за розкритими коефіцієнтами (Горнером), біля x = 1 тоне в похибках округлення ~10⁻¹⁴. Факторизована форма точна. Алгебраїчно однакові вирази не однакові чисельно.",
)
def horner(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4), gridspec_kw={"width_ratios": [1.2, 1]})
    ax = axes[0]
    ax.axis("off")
    a = [2, 0, -11, -19, -7, 8, 5]
    b = P.horner_table(a, 3)
    for j, (x, y) in enumerate(zip(a, b, strict=True)):
        ax.text(j + 1, 1, str(x), ha="center", fontsize=13)
        ax.text(j + 1, 0, str(y), ha="center", fontsize=13, color=RUST if j == len(a) - 1 else BLUE)
        if j > 0:
            ax.annotate(
                "",
                xy=(j + 0.75, 0.15),
                xytext=(j + 0.25, 0.15),
                arrowprops={"arrowstyle": "->", "color": "#999999"},
            )
    ax.text(0.2, 0, "c = 3", fontsize=12)
    ax.plot([0.6, len(a) + 0.5], [0.6, 0.6], color=INK, lw=0.8)
    ax.set(xlim=(0, len(a) + 0.8), ylim=(-0.6, 1.6), title="приклад 1: f(3) = 20")
    ax = axes[1]
    expanded = np.array(P.power([-1, 1], 7), dtype=float)
    x = np.linspace(0.985, 1.015, 801)
    ax.plot(x, np.polyval(expanded[::-1], x), color=RUST, lw=0.8, label="розкриті коефіцієнти")
    ax.plot(x, (x - 1) ** 7, color=BLUE, lw=2, label="$(x-1)^7$")
    ax.set(xlabel="x", ylim=(-2e-14, 2e-14), title="float: однакові алгебраїчно, різні чисельно")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-interpolation",
    node=NODE,
    caption="Задача 1: інтерполяція. Зліва — базисні многочлени Лагранжа ℓᵢ (ℓᵢ(xⱼ) = δᵢⱼ) для 4 вузлів та інтерполянт f = Σ yᵢℓᵢ. Справа — чому висока степінь небезпечна: функція Рунге 1/(1 + 25x²) на 11 рівновіддалених вузлах дає осциляції біля країв, а на чебишовських вузлах — збіжність. Існування й єдиність (Вандермонд) нічого не кажуть про якість наближення.",
)
def interpolation(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.2))
    xs = [Fraction(v) for v in (-1, 0, 1, 2)]
    ys = [1, -1, 2, 0]
    t = np.linspace(-1.3, 2.3, 300)
    ax = axes[0]
    for i, col in enumerate(PALETTE[:4]):
        b = np.array(P.lagrange_basis(xs, i), dtype=float)
        ax.plot(t, np.polyval(b[::-1], t), color=col, lw=1, ls="--", label=rf"$\ell_{i + 1}$")
    f = np.array(P.lagrange(xs, ys), dtype=float)
    ax.plot(t, np.polyval(f[::-1], t), color=INK, lw=2.2, label="f")
    ax.plot([float(x) for x in xs], ys, "o", color=INK, ms=7)
    ax.axhline(0, color="#cccccc", lw=0.8)
    ax.set(ylim=(-3, 4), title="базис Лагранжа")
    ax.legend(frameon=False, ncol=5, fontsize=9, loc="upper center")
    _spines(ax)
    ax = axes[1]
    runge = lambda x: 1 / (1 + 25 * x**2)  # noqa: E731
    t = np.linspace(-1, 1, 600)
    n = 11
    for nodes, col, lab in (
        (np.linspace(-1, 1, n), RUST, "рівновіддалені"),
        (np.cos((2 * np.arange(n) + 1) * np.pi / (2 * n)), GREEN, "Чебишова"),
    ):
        c = np.polyfit(nodes, runge(nodes), n - 1)
        ax.plot(t, np.polyval(c, t), color=col, label=lab)
        ax.plot(nodes, runge(nodes), "o", color=col, ms=4)
    ax.plot(t, runge(t), color=INK, lw=2, label="1/(1+25x²)")
    ax.set(ylim=(-0.6, 1.6), title="феномен Рунге, n = 11")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-convolution",
    node=NODE,
    caption="Множення многочленів = згортка коефіцієнтів (зауваження 4). Зліва: кубик — g(x) = (x + x² + … + x⁶)/6. Коефіцієнти gⁿ — розподіл суми n кубиків: для n = 1, 2, 3, 6 він «розпливається» до гаусіани (центральна гранична теорема). Справа: біноміальні коефіцієнти (1 + x)ⁿ. Твірні функції перетворюють згортку розподілів на добуток многочленів, а швидке множення через FFT — на O(n log n).",
)
def convolution(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4))
    die = [Fraction(0)] + [Fraction(1, 6)] * 6
    ax = axes[0]
    for n, col in zip((1, 2, 3, 6), (BLUE, GREEN, GOLD, RUST), strict=True):
        c = np.array(P.power(die, n), dtype=float)
        k = np.arange(len(c))
        ax.plot(k / n, c * n, "o-", color=col, ms=3, lw=1, label=f"n = {n}")
    ax.set(xlabel="сума / n", ylabel="ймовірність × n", title="кубики: коефіцієнти $g^n$")
    ax.legend(frameon=False)
    _spines(ax)
    ax = axes[1]
    for n, col in zip((4, 10, 20), (BLUE, GREEN, RUST), strict=True):
        c = np.array(P.power([1, 1], n), dtype=float)
        ax.bar(
            np.arange(n + 1) / n,
            c / c.sum(),
            width=0.8 / n,
            color=col,
            alpha=0.6,
            label=f"$(1+x)^{{{n}}}$",
        )
    ax.set(xlabel="k / n", title="біноміальні коефіцієнти, нормовані")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-tangent-remainder",
    node=NODE,
    caption="Задача 2: остача від ділення xⁿ на (x − 1)² — це nx − (n − 1), дотична до xⁿ у точці 1. Загалом остача від ділення f на (x − c)² — дотична f(c) + f′(c)(x − c): многочлен Тейлора першого порядку. Ділення з остачею на (x − c)^k алгебраїчно дає многочлен Тейлора степеня < k.",
)
def tangent_remainder(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7, 4.2))
    t = np.linspace(0, 1.35, 300)
    for n, col in zip((2, 4, 7), (BLUE, GREEN, RUST), strict=True):
        _, r = P.divmod_poly(P.monomial(n), [1, -2, 1])
        r = np.array(r, dtype=float)
        ax.plot(t, t**n, color=col, lw=2, label=f"$x^{n}$")
        ax.plot(
            t,
            np.polyval(r[::-1], t),
            color=col,
            ls="--",
            lw=1.2,
            label=f"остача {_poly_str(P.norm(list(map(int, r))))}",
        )
    ax.plot(1, 1, "o", color=INK)
    ax.set(ylim=(-1, 4), xlabel="x")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    fig.tight_layout()
    return fig
