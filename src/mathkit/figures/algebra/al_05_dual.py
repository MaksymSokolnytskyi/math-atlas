"""Гл. 5 §3 Вінберга — спряжений простір: лінійна функція як сім'я рівнобіжних ліній рівня,
спряжений базис до косого базису, заміна базису (вектори і форми змінюються навпаки — анімація),
анулятор прямої в ℝ³ (пучок площин, обертова анімація), спряжені базиси Лагранжа і Тейлора;
задачі: квадратурні ваги і шаблони скінченних різниць як коефіцієнти функціонала."""

from __future__ import annotations

from fractions import Fraction

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import dual as D
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.05.03"
GREY = "#bbbbbb"


def _plain(ax, lim=2.2):
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.axis("off")


def _arrow(ax, v, c, lab=None, off=(0.06, 0.06), lw=2.2):
    ax.annotate("", tuple(v), (0, 0), arrowprops={"arrowstyle": "-|>", "color": c, "lw": lw})
    if lab:
        ax.text(v[0] + off[0], v[1] + off[1], lab, color=c, fontsize=13)


def _levels(ax, a, c, lim=2.2, ks=range(-4, 5), lw=1.0, label=True):
    """Лінії рівня α(x) = k для форми з коефіцієнтами a (у стандартних координатах)."""
    a = np.asarray(a, dtype=float)
    t = np.linspace(-3 * lim, 3 * lim, 2)
    nrm = a @ a
    d = np.array([-a[1], a[0]])
    for k in ks:
        p0 = a * k / nrm
        pts = p0[:, None] + np.outer(d / np.sqrt(nrm), t)
        ax.plot(*pts, color=c, lw=lw * (1.8 if k == 0 else 1), alpha=0.85 if k else 1)
        if label and k in (1, 2) and abs(p0[0]) < lim and abs(p0[1]) < lim:
            ax.text(p0[0] + 0.05, p0[1] - 0.18, str(k), color=c, fontsize=9)


E = [[1.0, 0.2], [0.6, 1.0]]  # косий базис e₁, e₂ (рядки — вектори)


@figure(
    f"{NODE}-covector",
    node=NODE,
    caption="Лінійна функція на ℝ² — сім'я рівнобіжних рівновіддалених прямих α(x) = k. Значення α(x) — скільки прямих перетинає вектор x (з урахуванням знаку). Ліворуч — α(x) = x₁ + 2x₂: прямі тим густіші, чим «більша» форма. Праворуч — лінійність: α(x + y) = α(x) + α(y), бо прямі рівнобіжні й рівновіддалені; ядро α (товста пряма) — підпростір розмірності 1.",
)
def covector(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))
    a = np.array([1.0, 2.0])
    for ax in axes:
        _plain(ax)
        _levels(ax, a, BLUE)
    x, y = np.array([1.2, 0.3]), np.array([-0.4, 0.9])
    _arrow(axes[0], x, RUST, rf"$x$: $\alpha(x)$ = {a @ x:.1f}")
    axes[0].set_title(r"$\alpha(x)=x_1+2x_2$: лінії $\alpha=k$", fontsize=12)
    _arrow(axes[1], x, RUST, "$x$", off=(0.05, -0.25))
    _arrow(axes[1], y, GREEN, "$y$", off=(-0.3, 0.05))
    _arrow(axes[1], x + y, PURPLE, "$x+y$")
    axes[1].plot([x[0], x[0] + y[0]], [x[1], x[1] + y[1]], color=GREEN, ls=":", lw=1.2)
    axes[1].set_title(
        rf"$\alpha(x)$ = {a @ x:.1f}, $\alpha(y)$ = {a @ y:.1f}, $\alpha(x+y)$ = {a @ (x + y):.1f}",
        fontsize=12,
    )
    axes[1].text(-2.0, 1.0, r"$\mathrm{Ker}\,\alpha$", color=BLUE, fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-dual-basis",
    node=NODE,
    caption="Спряжений базис до косого базису e₁, e₂. ε₁ (синя) — сім'я прямих, рівнобіжних e₂: ε₁(e₂) = 0, а e₁ перетинає рівно одну смугу, ε₁(e₁) = 1. ε₂ (зелена) — рівнобіжна e₁. Координати x — номери ліній, на яких лежить кінець x: x = ε₁(x)e₁ + ε₂(x)e₂ (формула (6)). Зверніть увагу: ε₁ не перпендикулярна e₁ — спряжений базис не залежить від жодного скалярного добутку.",
)
def dual_basis(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.5, 7.5))
    _plain(ax, 2.4)
    eps = np.array(
        D.dual_basis([[Fraction(v).limit_denominator() for v in r] for r in E]), dtype=float
    )
    _levels(ax, eps[0], BLUE, 2.4)
    _levels(ax, eps[1], GREEN, 2.4)
    e1, e2 = np.array(E[0]), np.array(E[1])
    _arrow(ax, e1, BLUE, r"$e_1$", off=(0.05, -0.2), lw=3)
    _arrow(ax, e2, GREEN, r"$e_2$", off=(-0.3, 0.05), lw=3)
    x = 1.5 * e1 + 1.0 * e2
    _arrow(ax, x, RUST, r"$x=\varepsilon_1(x)e_1+\varepsilon_2(x)e_2$", off=(-0.6, 0.12))
    ax.plot([1.5 * e1[0], x[0]], [1.5 * e1[1], x[1]], color=GREEN, ls=":", lw=1.5)
    c = np.array(D.double_dual_coords(list(x), [list(e1), list(e2)]), dtype=float)
    ax.set_title(
        rf"$\varepsilon_1$ — сині, $\varepsilon_2$ — зелені; $\varepsilon_i(x)$ = ({c[0]:.1f}, {c[1]:.1f})",
        fontsize=12,
    )
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-covariance",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Чому немає природного ізоморфізму V → V*. Розтягуємо базисний вектор e₁ ↦ t·e₁ (t від 1 до 3). Вектор x (рудий) і форма α (сині лінії рівня) не змінюються, але координата x₁ = ε₁(x) ділиться на t, а коефіцієнт a₁ = α(e₁) множиться на t. Добуток a₁x₁ + a₂x₂ = α(x) сталий. Відображення «вектор з координатами (x₁, x₂) ↦ форма з коефіцієнтами (x₁, x₂)» залежить від вибору базису; V → V** такої вади не має (теорема 1).",
)
def covariance(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(7, 7))
    a = np.array([1.0, 0.6])
    x = np.array([1.5, 1.0])
    ts = np.concatenate([np.linspace(1, 3, 30), np.linspace(3, 1, 30)])

    def update(fr):
        ax.clear()
        _plain(ax, 3.2)
        t = ts[fr]
        _levels(ax, a, BLUE, 3.2, ks=range(-6, 7), label=False)
        e1, e2 = np.array([t, 0.0]), np.array([0.0, 1.0])
        for k in range(-3, 4):
            ax.plot([k * t, k * t], [-3.2, 3.2], color=GREY, lw=0.6)
        _arrow(ax, e1, GREEN, r"$e_1$", off=(0.0, -0.3), lw=3)
        _arrow(ax, e2, GREEN, r"$e_2$", off=(-0.35, 0.0), lw=3)
        _arrow(ax, x, RUST, r"$x$")
        x1, a1 = x[0] / t, a[0] * t
        ax.text(-3.1, 2.75, rf"$t$ = {t:.2f}", fontsize=13)
        ax.text(-3.1, 2.35, rf"$x_1=\varepsilon_1(x)$ = {x1:.2f}", color=RUST, fontsize=13)
        ax.text(-3.1, 1.95, rf"$a_1=\alpha(e_1)$ = {a1:.2f}", color=BLUE, fontsize=13)
        ax.text(
            -3.1, 1.55, rf"$a_1x_1+a_2x_2$ = {a1 * x1 + a[1] * x[1]:.2f}", color=INK, fontsize=13
        )

    return FuncAnimation(fig, update, frames=len(ts))


@figure(
    f"{NODE}-annihilator-3d",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Анулятор прямої U ⊂ ℝ³. Форма α ≠ 0 зануляється на U ⇔ її ядро — площина, що містить U. Такі площини утворюють пучок навколо U, а самі форми — двовимірний підпростір U⁰ ⊂ (ℝ³)*: dim U⁰ = 3 − 1 = 2 (теорема 2). Перетин ядер усіх форм з U⁰ — знову U: (U⁰)⁰ = U (теорема 3), тобто пряма — множина розв'язків системи двох рівнянь (теорема 4).",
)
def annihilator_3d(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(6.6, 6.2))
    ax = fig.add_subplot(projection="3d")
    fig.subplots_adjust(0, 0, 1, 1)
    u = np.array([1.0, 1.0, 1.0]) / np.sqrt(3)
    forms = np.array(D.annihilator([[1, 1, 1]], 3), dtype=float)
    cols = [BLUE, GREEN, PURPLE, GOLD]
    angles = np.linspace(0, np.pi, 4, endpoint=False)
    s = np.linspace(-1.4, 1.4, 2)

    def update(fr):
        ax.clear()
        for th, c in zip(angles, cols, strict=True):
            a = np.cos(th) * forms[0] + np.sin(th) * forms[1]
            w = np.cross(a, u)
            w /= np.linalg.norm(w)
            S, T = np.meshgrid(s, s)
            P = S[..., None] * u + T[..., None] * w
            ax.plot_surface(P[..., 0], P[..., 1], P[..., 2], color=c, alpha=0.2, edgecolor="none")
        ln = np.outer(np.linspace(-1.9, 1.9, 2), u).T
        ax.plot(*ln, color=RUST, lw=3.5)
        ax.text(*(1.9 * u + 0.1), r"$U$", color=RUST, fontsize=15)
        ax.set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), zlim=(-1.3, 1.3))
        ax.set_box_aspect((1, 1, 1))
        ax.set_axis_off()
        ax.view_init(elev=20, azim=-60 + 6 * fr)
        ax.set_title(r"$\ker\alpha\supset U$ для $\alpha\in U^0$", fontsize=13)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-lagrange",
    node=NODE,
    caption="Задача 2 Вінберга. На просторі многочленів степеня ≤ 3 функції εᵢ(f) = f(xᵢ) у вузлах x = −1, 0, 1, 2 утворюють базис V*. Спряжений базис V — многочлени Лагранжа Lⱼ: Lⱼ(xᵢ) = δᵢⱼ (кожен дорівнює 1 у «своєму» вузлі й 0 в інших). Формула (6) x = Σ εᵢ(x)eᵢ стає інтерполяційною формулою Лагранжа f = Σ f(xᵢ)Lᵢ (праворуч: f = x³ − 2x + 1 відновлюється з чотирьох значень).",
)
def lagrange(rng: np.random.Generator) -> plt.Figure:
    xs = [-1, 0, 1, 2]
    ls = D.lagrange_dual_basis(xs)
    t = np.linspace(-1.4, 2.4, 400)
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.6))
    for ax in (ax0, ax1):
        ax.spines[["top", "right"]].set_visible(False)
        ax.axhline(0, color=GREY, lw=0.8)
        for x in xs:
            ax.axvline(x, color=GREY, lw=0.6, ls=":")
    for L, c, x in zip(ls, PALETTE, xs, strict=False):
        ax0.plot(
            t,
            [float(D.poly_eval(L, v)) for v in t],
            color=c,
            lw=1.8,
            label=rf"$L_{{{xs.index(x)}}}$",
        )
        ax0.plot(xs, [float(D.poly_eval(L, Fraction(v))) for v in xs], "o", color=c, ms=6)
    ax0.set_ylim(-1.2, 1.6)
    ax0.legend(frameon=False, ncol=4, loc="upper center")
    ax0.set_title(r"$L_j(x_i)=\delta_{ij}$", fontsize=12)
    f = [1, -2, 0, 1]
    ax1.plot(t, [D.poly_eval(f, v) for v in t], color=INK, lw=2.2, label=r"$f=x^3-2x+1$")
    for L, c, x in zip(ls, PALETTE, xs, strict=False):
        fx = D.poly_eval(f, x)
        ax1.plot(t, [fx * float(D.poly_eval(L, v)) for v in t], color=c, lw=1, ls="--")
        ax1.plot([x], [fx], "o", color=c, ms=7)
    ax1.legend(frameon=False, loc="upper left")
    ax1.set_title(r"$f=\sum_i f(x_i)\,L_i$ (пунктир — доданки)", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-taylor",
    node=NODE,
    caption="Задача 3 Вінберга. Функції εᵢ(f) = f⁽ⁱ⁾(x₀) (char K = 0) — базис V*, спряжений базис — (x − x₀)ʲ/j!: i-та похідна в x₀ від (x − x₀)ʲ/j! дорівнює δᵢⱼ. Формула (6) стає формулою Тейлора f = Σ f⁽ⁱ⁾(x₀)(x − x₀)ⁱ/i!. Ліворуч — спряжений базис при x₀ = 1; праворуч — f = x³ − 2x + 1 і її часткові суми Тейлора в x₀ = 1 (остання збігається з f точно).",
)
def taylor(rng: np.random.Generator) -> plt.Figure:
    x0, n = 1, 3
    basis = D.taylor_dual_basis(x0, n)
    t = np.linspace(-1.2, 3.0, 400)
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.6))
    for ax in (ax0, ax1):
        ax.spines[["top", "right"]].set_visible(False)
        ax.axhline(0, color=GREY, lw=0.8)
        ax.axvline(x0, color=GREY, lw=0.6, ls=":")
    for j, (b, c) in enumerate(zip(basis, PALETTE, strict=False)):
        ax0.plot(
            t,
            [float(D.poly_eval(b, Fraction(v).limit_denominator(10**6))) for v in t],
            color=c,
            lw=1.8,
            label=rf"$(x-1)^{j}/{j}!$",
        )
    ax0.set_ylim(-1.5, 2.5)
    ax0.legend(frameon=False, ncol=2, loc="upper left")
    ax0.set_title(r"спряжений до $f\mapsto f^{(i)}(1)$", fontsize=12)
    f = [1, -2, 0, 1]
    vals = D.taylor_functionals(f, x0, n)
    ax1.plot(t, [D.poly_eval(f, v) for v in t], color=INK, lw=2.4, label=r"$f=x^3-2x+1$")
    partial = np.zeros_like(t)
    for j, (v, b, c) in enumerate(zip(vals, basis, PALETTE, strict=False)):
        partial = partial + float(v) * np.array(
            [float(D.poly_eval(b, Fraction(s).limit_denominator(10**6))) for s in t]
        )
        ax1.plot(t, partial, color=c, lw=1.3, ls="--", label=rf"до степеня {j}")
    ax1.set_ylim(-3, 8)
    ax1.legend(frameon=False, loc="upper left", fontsize=9)
    ax1.set_title(rf"$f^{{(i)}}(1)$ = {', '.join(str(v) for v in vals)}", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-quadrature",
    node=NODE,
    caption="Задача 1 нотатки. Інтеграл I(f) = ∫₀ⁿ f — елемент V* для V = многочлени степеня ≤ n. Його координати в базисі εᵢ(f) = f(i) — ваги wᵢ = I(Lᵢ) = ∫Lᵢ: I = Σ wᵢεᵢ, тож ∫f = Σ wᵢ f(i) точно на V (формули Ньютона — Котеса). Ліворуч — ваги для n = 1 (трапеції), 2 (Сімпсон 1/3, 4/3, 1/3), 4 і 8, нормовані на довжину. При n = 8 з'являються від'ємні ваги, тож формули високого порядку на рівномірній сітці нестійкі. Праворуч — площа під L₁ при n = 2 дорівнює вазі 4/3.",
)
def task_quadrature(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.6))
    ax0.spines[["top", "right"]].set_visible(False)
    for n, c, off in ((1, BLUE, -0.3), (2, GREEN, -0.1), (4, PURPLE, 0.1), (8, RUST, 0.3)):
        w = [float(v) / n for v in D.quadrature_weights(list(range(n + 1)), 0, n)]
        ax0.bar(np.linspace(0, 1, n + 1) + off * 0.05, w, width=0.018, color=c, label=f"n = {n}")
    ax0.axhline(0, color=INK, lw=0.8)
    ax0.set_xlabel(r"вузол $i/n$")
    ax0.set_ylabel(r"$w_i/n$")
    ax0.set_ylim(-0.25, 0.85)
    ax0.legend(frameon=False, ncol=4, loc="upper center")
    ax0.set_title(
        "ваги Ньютона — Котеса = коефіцієнти $\\int$ у базисі $\\{\\varepsilon_i\\}$", fontsize=11
    )
    ax1.spines[["top", "right"]].set_visible(False)
    xs = [0, 1, 2]
    L1 = D.lagrange_dual_basis(xs)[1]
    t = np.linspace(0, 2, 300)
    y = np.array([float(D.poly_eval(L1, Fraction(v).limit_denominator(10**6))) for v in t])
    ax1.fill_between(t, 0, y, color=GREEN, alpha=0.3)
    ax1.plot(t, y, color=GREEN, lw=2)
    w1 = D.quadrature_weights(xs, 0, 2)[1]
    ax1.set_title(rf"$\int_0^2 L_1=w_1$ = {w1}", fontsize=12)
    ax1.plot(xs, [0, 1, 0], "o", color=INK)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-stencil",
    node=NODE,
    caption="Задача 2 нотатки. Функціонал f ↦ f′(0) на многочленах степеня ≤ n у базисі εᵢ(f) = f(xᵢ) має коефіцієнти wᵢ = Lᵢ′(0) — це шаблон скінченної різниці: f′(0) ≈ Σ wᵢ f(h·xᵢ)/h. Ліворуч — шаблони на 3 і 5 вузлах: (−1/2, 0, 1/2) і (1/12, −2/3, 0, 2/3, −1/12). Праворуч — похибка для f = sin у x₀ = 0,7: нахил 2 і 4 на логарифмічній шкалі. Шаблон, точний на многочленах степеня ≤ n, має порядок hⁿ; при дуже малих h верх бере округлення.",
)
def task_stencil(rng: np.random.Generator) -> plt.Figure:
    import math

    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.6))
    for ax in (ax0, ax1):
        ax.spines[["top", "right"]].set_visible(False)
    for offs, c, dx in (([-1, 0, 1], BLUE, -0.12), ([-2, -1, 0, 1, 2], RUST, 0.12)):
        w = [float(v) for v in D.derivative_weights(offs, 0)]
        ax0.bar(
            np.array(offs) + dx,
            w,
            width=0.22,
            color=c,
            label="3 вузли" if len(offs) == 3 else "5 вузлів",
        )
    ax0.axhline(0, color=INK, lw=0.8)
    ax0.set_xlabel("вузол $x_i$ (у кроках $h$)")
    ax0.set_ylabel(r"$w_i=L_i'(0)$")
    ax0.legend(frameon=False)
    hs = np.logspace(-4, -0.3, 40)
    for offs, c in (([-1, 0, 1], BLUE), ([-2, -1, 0, 1, 2], RUST)):
        w = D.derivative_weights(offs, 0)
        err = [D.stencil_error(w, offs, h, math.sin, math.cos, 0.7) for h in hs]
        ax1.loglog(hs, err, "o-", color=c, ms=3, label="3 вузли" if len(offs) == 3 else "5 вузлів")
    ax1.loglog(hs, 0.2 * hs**2, color=BLUE, ls=":", lw=1, label=r"$\sim h^2$")
    ax1.loglog(hs, 0.05 * hs**4, color=RUST, ls=":", lw=1, label=r"$\sim h^4$")
    ax1.set_xlabel("h")
    ax1.set_ylabel(r"$|$шаблон$-f'(x_0)|$")
    ax1.legend(frameon=False, fontsize=9)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-change-basis",
    node=NODE,
    caption="Задача 3. Ліворуч — стандартний базис: x = (3, 1), форма α = 2x₁ + 5x₂ (лінії рівня), α(x) = 11. Праворуч — базис e₁′ = (1, 1), e₂′ = (1, −1) (сітка нахилена): координати вектора стали (2, 1) — x′ = C⁻¹x, коефіцієнти форми — (7, −3) — a′ = aC. Лінії рівня й вектор ті самі, змінилися лише числа, а a′·x′ = 14 − 3 = 11.",
)
def task_change_basis(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))
    a = np.array([2.0, 5.0])
    x = np.array([3.0, 1.0])
    for ax, basis, ttl in (
        (axes[0], (np.array([1.0, 0.0]), np.array([0.0, 1.0])), r"$x=(3,1)$, $a=(2,5)$"),
        (axes[1], (np.array([1.0, 1.0]), np.array([1.0, -1.0])), r"$x'=(2,1)$, $a'=(7,-3)$"),
    ):
        _plain(ax, 4.0)
        _levels(ax, a, BLUE, 4.0, ks=range(-20, 21, 5), label=False)
        e1, e2 = basis
        for k in range(-5, 6):
            for d, o in ((e1, e2), (e2, e1)):
                p = np.outer(np.linspace(-6, 6, 2), d).T + (k * o)[:, None]
                ax.plot(*p, color=GREY, lw=0.5)
        _arrow(ax, e1, GREEN, r"$e_1$", off=(0.05, -0.35), lw=3)
        _arrow(ax, e2, GREEN, r"$e_2$", off=(-0.4, 0.05), lw=3)
        _arrow(ax, x, RUST, r"$x$", lw=2.5)
        ax.set_title(ttl + r",  $\alpha(x)=11$", fontsize=13)
    fig.tight_layout()
    return fig
