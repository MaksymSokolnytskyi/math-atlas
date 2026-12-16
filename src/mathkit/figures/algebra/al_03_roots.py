"""Гл. 3 §2 Вінберга — корені многочленів: кратність на графіку (рис. 2), корені з одиниці й cos 2π/5
(приклад 1), поверхня кубічних многочленів з кратним коренем (обертова 3D), розклад за степенями
x − c (приклад 3), задачі: Вільсон, кратність 3, нестійкість кратних коренів."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import polynomials as P
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.03.02"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


@figure(
    f"{NODE}-multiplicity",
    node=NODE,
    caption="Рис. 2 Вінберга: кратність кореня на графіку. Біля кореня c кратності k многочлен поводиться як b(x − c)ᵏ. При k = 1 графік просто перетинає вісь. При k > 1 він дотикається до осі з порядком k − 1. При непарному k знак змінюється, при парному — ні.",
)
def multiplicity(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 4, figsize=(12, 3.2), sharey=True)
    x = np.linspace(-1.2, 1.6, 400)
    for ax, k, col in zip(axes, (1, 2, 3, 4), (BLUE, GREEN, RUST, PURPLE), strict=True):
        y = (x - 0.3) ** k * (1.2 + 0.5 * x)
        ax.plot(x, y, color=col, lw=2)
        ax.axhline(0, color="#bbbbbb", lw=0.8)
        ax.plot(0.3, 0, "o", color=INK, ms=5)
        ax.set_title(f"k = {k}: " + ("змінює знак" if k % 2 else "не змінює знак"), fontsize=11)
        ax.set(ylim=(-1.2, 1.5), xticks=[0.3], xticklabels=["c"])
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-roots-of-unity",
    node=NODE,
    caption="Приклад 1: корені x⁵ − 1 — вершини правильного п'ятикутника. За першою формулою Вієта (коефіцієнт при x⁴ нульовий) їхня сума — нуль: вектори, складені «голова до хвоста», замикаються (праворуч). Сума дійсних частин 1 + 2cos(2π/5) + 2cos(4π/5) = 0 разом з cos(4π/5) = 2cos²(2π/5) − 1 дає 4x² + 2x − 1 = 0 і cos(2π/5) = (√5 − 1)/4.",
)
def roots_of_unity(rng: np.random.Generator) -> plt.Figure:
    eps = np.exp(2j * np.pi * np.arange(5) / 5)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.6))
    ax = axes[0]
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(t), np.sin(t), color="#cccccc", lw=1)
    for k, z in enumerate(eps):
        ax.annotate(
            "",
            xy=(z.real, z.imag),
            xytext=(0, 0),
            arrowprops={"arrowstyle": "-|>", "color": BLUE, "lw": 1.6},
        )
        ax.text(
            1.15 * z.real,
            1.15 * z.imag,
            rf"$\varepsilon_{k}$",
            ha="center",
            va="center",
            fontsize=12,
        )
    c = np.cos(2 * np.pi / 5)
    ax.plot([c, c], [0, np.sin(2 * np.pi / 5)], color=RUST, ls="--", lw=1)
    ax.text(
        c, -0.4, r"$\cos\frac{2\pi}{5}=\frac{\sqrt{5}-1}{4}$", color=RUST, ha="center", fontsize=10
    )
    ax.set(xlim=(-1.4, 1.4), ylim=(-1.4, 1.4), aspect="equal", title="корені $x^5 - 1$")
    _spines(ax)
    ax = axes[1]
    pos = 0j
    for k, z in enumerate(eps):
        ax.annotate(
            "",
            xy=((pos + z).real, (pos + z).imag),
            xytext=(pos.real, pos.imag),
            arrowprops={"arrowstyle": "-|>", "color": PALETTE[k], "lw": 2},
        )
        pos += z
    ax.plot(0, 0, "o", color=INK)
    ax.set(
        xlim=(-1.2, 2.2),
        ylim=(-0.8, 2.4),
        aspect="equal",
        title=r"$\sum \varepsilon_k = -a_1/a_0 = 0$",
    )
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-discriminant-surface",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Простір нормованих кубічних многочленів x³ + ax² + bx + c — це ℝ³. Многочлени з кратним коренем, (x − t)²(x − s), утворюють поверхню (синя). Її ребро звороту — многочлени з потрійним коренем (x − t)³ (червона крива). Поверхня розділяє простір на дві області: з одним і з трьома дійсними коренями. Перетинаючи її, два корені зливаються й ідуть у комплексну площину. Камера обертається, бо зі статичного ракурсу ребро звороту не видно.",
)
def discriminant_surface(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(5.4, 5.0))
    ax = fig.add_subplot(projection="3d")
    t, s = np.meshgrid(np.linspace(-1.0, 1.0, 40), np.linspace(-1.2, 1.2, 40))
    a, b, c = -(2 * t + s), t**2 + 2 * t * s, -(t**2) * s
    ax.plot_surface(a, b, c, color=BLUE, alpha=0.35, lw=0)
    tt = np.linspace(-1.0, 1.0, 200)
    ax.plot(-3 * tt, 3 * tt**2, -(tt**3), color=RUST, lw=2.5, label="потрійний корінь")
    # два зразки: з трьома й з одним дійсним коренем
    for coeffs, col, lab in (
        ((0.0, -1.0, 0.0), GREEN, "x³ − x: 3 корені"),
        ((0.0, 1.0, 0.0), GOLD, "x³ + x: 1 корінь"),
    ):
        ax.scatter(*coeffs, color=col, s=50, depthshade=False, label=lab)
    ax.set(xlabel="a", ylabel="b", zlabel="c", xlim=(-3.2, 3.2), ylim=(-1.2, 3.2), zlim=(-1.3, 1.3))
    ax.legend(loc="upper left", fontsize=9)
    ax.view_init(18, -50)
    return spin(fig, frames=48)


@figure(
    f"{NODE}-taylor-shift",
    node=NODE,
    caption="Приклад 3: послідовні ділення Горнером на x − 2 дають розклад f = x⁵ − 5x⁴ + 7x³ − 2x² + 4x − 8 за степенями x − 2: f = 7(x − 2)³ + 5(x − 2)⁴ + (x − 2)⁵. Перші три коефіцієнти нульові, тож 2 — потрійний корінь, і біля нього f ≈ 7(x − 2)³ (справа). Остачі — значення f⁽ᵏ⁾(2)/k!.",
)
def taylor_shift(rng: np.random.Generator) -> plt.Figure:
    f = [-8, 4, -2, 7, -5, 1]
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.2), gridspec_kw={"width_ratios": [1.1, 1]})
    ax = axes[0]
    ax.axis("off")
    rows = [f[::-1]]
    g = f
    rems = []
    while g:
        q, r = P.horner(g, 2)
        rows.append([*q[::-1], r])
        rems.append(r)
        g = q
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            last = i > 0 and j == len(row) - 1
            ax.text(
                j + 1,
                -i,
                str(v),
                ha="center",
                fontsize=12,
                color=RUST if last else (INK if i == 0 else BLUE),
            )
    ax.text(0.2, -1, "c = 2", fontsize=11)
    ax.set(
        xlim=(0, 7),
        ylim=(-len(rows) + 0.3, 0.8),
        title="b = (" + ", ".join(str(int(r)) for r in rems) + ")",
    )
    ax = axes[1]
    x = np.linspace(1.2, 2.8, 400)
    ax.plot(x, np.polyval(f[::-1], x), color=BLUE, lw=2, label="f")
    ax.plot(x, 7 * (x - 2) ** 3, color=RUST, ls="--", label="$7(x-2)^3$")
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.set(ylim=(-4, 4), xlabel="x")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-wilson",
    node=NODE,
    caption="Задача 1 (теорема Вільсона), p = 13. Ненульові елементи 𝔽ₚ — усі корені x^{p−1} − 1. За останньою формулою Вієта їхній добуток (p − 1)! дорівнює (−1)^{p−1}·(−1) = −1. Наочно: кожен елемент, крім ±1, з'єднується зі своїм оберненим (дуги), пари дають добуток 1, і лишається 1·(−1) = −1.",
)
def wilson(rng: np.random.Generator) -> plt.Figure:
    p = 13
    fig, ax = plt.subplots(figsize=(5.4, 5.4))
    ang = {c: np.pi / 2 - 2 * np.pi * (c - 1) / (p - 1) for c in range(1, p)}
    pos = {c: np.array([np.cos(a), np.sin(a)]) for c, a in ang.items()}
    done = set()
    for c in range(1, p):
        inv = pow(c, -1, p)
        if inv == c:
            ax.plot(*pos[c], "o", color=RUST, ms=16, zorder=3)
        elif c not in done:
            done |= {c, inv}
            ax.plot(*np.c_[pos[c], pos[inv]], color=BLUE, lw=1.2, alpha=0.8)
            ax.plot(*pos[c], "o", color="#dde6f0", ms=16, zorder=3)
            ax.plot(*pos[inv], "o", color="#dde6f0", ms=16, zorder=3)
    for c in range(1, p):
        ax.text(*pos[c], str(c), ha="center", va="center", fontsize=10, zorder=4)
    ax.set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), aspect="equal", title=r"$12! \equiv -1$ (mod 13)")
    ax.axis("off")
    return fig


@figure(
    f"{NODE}-multiple-root-family",
    node=NODE,
    caption="Задача 2: многочлен f = x²ⁿ − nxⁿ⁺¹ + nxⁿ⁻¹ − 1 має в x = 1 корінь кратності рівно 3 при будь-якому n ≥ 2: f(1) = f′(1) = f″(1) = 0, f‴(1) ≠ 0. Біля 1 графіки поводяться як c(x − 1)³ — перетинають вісь, лишаючись дотичними до неї.",
)
def multiple_root_family(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7, 4.2))
    x = np.linspace(0.6, 1.4, 400)
    for n, col in zip((2, 3, 5, 8), (BLUE, GREEN, GOLD, RUST), strict=True):
        y = x ** (2 * n) - n * x ** (n + 1) + n * x ** (n - 1) - 1
        ax.plot(x, y, color=col, lw=1.8, label=f"n = {n}")
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.plot(1, 0, "o", color=INK)
    ax.set(ylim=(-1.5, 1.5), xlabel="x")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-ill-conditioned",
    node=NODE,
    caption="Задача 3: кратні корені погано обумовлені. Корені (x − 1)ᵏ − ε лежать на колі радіуса ε^{1/k} навколо 1 (зліва, ε = 10⁻⁶). Справа — зсув кореня від ε у логарифмічних осях: нахил 1/k. Збурення коефіцієнта на 10⁻¹² (машинна точність) зсуває 4-кратний корінь на 10⁻³. Тому чисельно «шукати кратний корінь» безглуздо: спершу виділяють кратність через НСД(f, f′).",
)
def ill_conditioned(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4))
    ax = axes[0]
    eps = 1e-6
    for k, col in zip((2, 3, 4, 6), (BLUE, GREEN, GOLD, RUST), strict=True):
        c = np.poly(np.ones(k))
        c[-1] -= eps
        r = np.roots(c) - 1
        rad = eps ** (1 / k)
        t = np.linspace(0, 2 * np.pi, 200)
        ax.plot(rad * np.cos(t), rad * np.sin(t), color=col, lw=0.8, alpha=0.6)
        ax.plot(r.real, r.imag, "o", color=col, label=f"k = {k}: r = {rad:.0e}")
    ax.set(aspect="equal", title="корені $(x-1)^k - 10^{-6}$ мінус 1")
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    _spines(ax)
    ax = axes[1]
    es = np.logspace(-15, -1, 30)
    for k, col in zip((1, 2, 3, 4, 6), (INK, BLUE, GREEN, GOLD, RUST), strict=True):
        ax.loglog(es, es ** (1 / k), color=col, label=f"k = {k}")
    ax.axvline(1e-12, color="#bbbbbb", ls=":")
    ax.set(
        xlabel="ε (збурення коефіцієнта)", ylabel="зсув кореня", title="зсув = $\\varepsilon^{1/k}$"
    )
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    fig.tight_layout()
    return fig
