"""Гл. IV §2 Шварца — міри Радона: атомарні й розсіяні міри, функція-свідок норми (IV, 2; 16),
𝒞([a, b]) проти 𝒞_[a,b](ℝ), δ як границя густин, локальні норми, дійсна й комплексна норми,
векторна міра, міри в механіці й фізиці, слабка збіжність без збіжності за нормою."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Rectangle

from mathkit.core import radon as R
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.02"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _example_measure():
    """μ = 0,4 δ_(0,25) − 0,3 δ_(0,7) + p dx, p(x) = sin 2πx + 0,4 на [0, 1]."""
    p = lambda x: math.sin(2 * math.pi * x) + 0.4  # noqa: E731
    return R.atomic([0.25, 0.7], [0.4, -0.3]) + R.lebesgue(p), p


def _stems(ax, mu, scale=1.0, color=RUST):
    for a, c in mu.atoms:
        c = float(np.real(c))
        ax.annotate(
            "",
            xy=(a, scale * c),
            xytext=(a, 0),
            arrowprops=dict(arrowstyle="-|>", color=color, lw=2.2),
        )
        ax.text(a + 0.012, scale * c, f"{c:+.1f}δ", color=color, fontsize=10, va="center")


@figure(
    f"{NODE}-atomic-diffuse",
    node=NODE,
    caption="Міра μ = 0,4 δ_(0,25) − 0,3 δ_(0,7) + p dx (IV, 2; 15) на [0, 1]: дві точкові маси (стрілки, одна від'ємна) і розсіяна частина з густиною p (заливка: синя — p > 0, руда — p < 0). Міра — не функція точки, а правило, що кожній пробній φ ставить число μ(φ) = Σ cᵥ φ(aᵥ) + ∫ pφ dx. Справа: та сама міра на двох пробних функціях — «шапочці» біля 0,25 і «шапочці» біля 0,7.",
)
def atomic_diffuse(rng: np.random.Generator) -> plt.Figure:
    mu, p = _example_measure()
    xs = np.linspace(0, 1, 600)
    ps = np.array([p(x) for x in xs])
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.2), gridspec_kw={"width_ratios": [1.2, 1]})
    ax = axes[0]
    ax.fill_between(xs, ps, 0, where=ps > 0, color=BLUE, alpha=0.3, lw=0)
    ax.fill_between(xs, ps, 0, where=ps < 0, color=RUST, alpha=0.3, lw=0)
    ax.plot(xs, ps, color=BLUE, lw=1.6, label="густина p")
    _stems(ax, mu, scale=2.5)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set_title(r"$\mu=\sum c_\nu\delta_{(a_\nu)}+p\,dx$  (маси ×2,5 для видимості)", fontsize=11)
    ax.legend(frameon=False, loc="lower left")
    _spines(ax)
    ax = axes[1]
    for (lo, hi), col in (((0.1, 0.4), GREEN), ((0.55, 0.85), PURPLE)):
        phi = R.bump(lo, hi)
        ax.plot(xs, phi(xs), color=col, lw=2, label=f"φ на [{lo}, {hi}]:  μ(φ) = {mu(phi):+.3f}")
    ax.plot(xs, ps / 3, color=BLUE, lw=1, alpha=0.5)
    _stems(ax, mu, scale=1.0)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.legend(frameon=False, loc="upper right", fontsize=9)
    ax.set_title("μ — лінійна форма: число на кожній φ", fontsize=11)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-norm-witness",
    node=NODE,
    kind="webp",
    fps=3,
    caption="Доведення (IV, 2; 16): чому ‖μ‖ = Σ|cᵥ| + ∫|p|. Будуємо φ з |φ| ≤ 1 так, щоб pφ ≈ |p| і cᵥφ(aᵥ) = |cᵥ|. Для цього p наближаємо ступінчастою q (16₂). На кожному інтервалі сталості φ = sgn q (у комплексному випадку q̄/|q|), біля кінців — афінний перехід (16₃). У точці атома φ(aᵥ) = sgn cᵥ, а на кінцях φ(0) = φ(1) = 0, як вимагає 𝒞_[0,1](ℝ). З подрібненням розбиття μ(φ) (заголовок) прямує до ‖μ‖.",
)
def norm_witness(rng: np.random.Generator) -> FuncAnimation:
    mu, p = _example_measure()
    target = R.norm_formula(mu, 0, 1)
    xs = np.linspace(0, 1, 1500)
    ps = np.array([p(x) for x in xs])
    fig, ax = plt.subplots(figsize=(9, 4.4))
    ns = [1, 2, 3, 4, 6, 8, 12, 16, 24, 40]

    def draw(k):
        ax.clear()
        n = ns[k]
        w = R.norm_witness(mu, 0, 1, n=n, shrink=0.06)
        ax.plot(xs, ps, color=BLUE, lw=1.2, alpha=0.6, label="p")
        cuts = np.linspace(0, 1, n + 1)
        for lo, hi in itertools.pairwise(cuts):
            ax.plot([lo, hi], [p((lo + hi) / 2)] * 2, color=BLUE, lw=2.2)
        ax.plot(xs, np.real(w(xs)), color=RUST, lw=2, label="φ (свідок)")
        _stems(ax, mu, scale=2.5, color=PURPLE)
        ax.axhline(0, color=GREY, lw=0.8)
        ax.set_ylim(-1.4, 1.6)
        ax.legend(frameon=False, loc="lower left")
        ax.set_title(
            rf"$n = {n}$:  $\mu(\varphi) = {mu(w):.4f}$   $\to$   $\|\mu\| = \sum|c| + \int|p| = {target:.4f}$",
            fontsize=12,
        )
        _spines(ax)

    return FuncAnimation(fig, draw, frames=len(ns))


@figure(
    f"{NODE}-ck-vs-c",
    node=NODE,
    caption="Рис. 13–14 Шварца і наслідок для норм. Зліва: φ₁ ∈ 𝒞([a, b]) — неперервна на самому відрізку, але продовжена нулем на ℝ має розриви в a і b. Посередині: φ₂ ∈ 𝒞_[a,b](ℝ) — неперервна на всій прямій, носій у [a, b], тому φ₂(a) = φ₂(b) = 0. Справа: тому ‖δ_(a)‖_[a,b] = 0 — атом на межі компакта «не видно» жодній φ ∈ 𝒞_[a,b](ℝ). А для dx трапеції φ_δ дають ∫φ_δ → b − a, і супремум не досягається.",
)
def ck_vs_c(rng: np.random.Generator) -> plt.Figure:
    a, b = 1.0, 3.0
    xs = np.linspace(0, 4, 800)
    fig, axes = plt.subplots(1, 3, figsize=(14, 3.8))
    ax = axes[0]
    inside = (xs >= a) & (xs <= b)
    f1 = 0.7 + 0.3 * np.sin(3 * xs)
    ax.plot(xs[inside], f1[inside], color=BLUE, lw=2.2)
    ax.plot(xs[xs < a], 0 * xs[xs < a], color=BLUE, lw=2.2, ls=":")
    ax.plot(xs[xs > b], 0 * xs[xs > b], color=BLUE, lw=2.2, ls=":")
    for x0 in (a, b):
        ax.plot([x0, x0], [0, 0.7 + 0.3 * math.sin(3 * x0)], color=RUST, lw=1, ls="--")
    ax.set_title(r"$\varphi_1\in\mathscr{C}([a,b])$: на $\mathbb{R}$ — розриви", fontsize=11)
    ax = axes[1]
    f2 = np.where(
        inside,
        np.sin(np.pi * (xs - a) / (b - a)) ** 2 * np.sin(2 * np.pi * (xs - a) / (b - a)) * 1.6,
        0,
    )
    ax.plot(xs, f2, color=GREEN, lw=2.2)
    ax.set_title(
        r"$\varphi_2\in\mathscr{C}_{[a,b]}(\mathbb{R})$: $\varphi_2(a)=\varphi_2(b)=0$", fontsize=11
    )
    ax = axes[2]
    for d, al in ((0.6, 0.35), (0.25, 0.6), (0.06, 1.0)):
        phi = R.plateau(a, b, d)
        ax.plot(
            xs,
            phi(xs),
            color=PURPLE,
            lw=1.8,
            alpha=al,
            label=f"δ = {d}: ∫φ = {R.lebesgue()(phi):.2f}",
        )
    ax.annotate(
        "", xy=(a, 1.25), xytext=(a, 0), arrowprops=dict(arrowstyle="-|>", color=RUST, lw=2)
    )
    ax.text(a - 0.1, 1.32, r"$\delta_{(a)}$: $\mu(\varphi)=\varphi(a)=0$", color=RUST, fontsize=10)
    ax.legend(frameon=False, loc="lower center", fontsize=9)
    ax.set_title(f"трапеції: ∫φ $\\to$ b − a = {b - a:.0f}, але не досягає", fontsize=11)
    for ax in axes:
        ax.axhline(0, color=GREY, lw=0.8)
        ax.set_xticks([a, b], ["a", "b"])
        ax.set_ylim(-1.3, 1.6)
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-dirac-limit",
    node=NODE,
    kind="webp",
    fps=5,
    caption="Міра Дірака як границя густин: pₙ(x) = n·max(0, 1 − n|x|) — трикутник площі 1. Мірі pₙ dx пробна φ дає ∫pₙφ → φ(0) = δ(φ) (числа в заголовку). Самої «функції δ» немає: границя густин не є функцією, але границя мір — міра Радона δ_(0). Це перший приклад широкої збіжності мір (§04.07).",
)
def dirac_limit(rng: np.random.Generator) -> FuncAnimation:
    xs = np.linspace(-1.5, 1.5, 1201)
    phi = R.TestFn(
        tuple(np.linspace(-1.2, 1.2, 241)),
        tuple(
            np.cos(np.linspace(-1.2, 1.2, 241)) ** 2
            * (1 + 0.5 * np.linspace(-1.2, 1.2, 241))
            * (1 - (np.linspace(-1.2, 1.2, 241) / 1.2) ** 2)
        ),
    )
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ns = [1, 1.5, 2, 3, 4, 6, 8, 12, 16, 24, 32]

    def draw(k):
        ax.clear()
        n = ns[k]
        pn = np.maximum(0, 1 - n * np.abs(xs)) * n
        ax.fill_between(xs, pn, color=BLUE, alpha=0.25, lw=0)
        ax.plot(xs, pn, color=BLUE, lw=1.6, label=r"$p_n$ (площа 1)")
        ax.plot(xs, phi(xs), color=RUST, lw=2, label=r"$\varphi$")
        mu = R.lebesgue(lambda x, n=n: n * max(0.0, 1 - n * abs(x)), kinks=(-1 / n, 0.0, 1 / n))
        ax.set_ylim(0, 8.5)
        ax.legend(frameon=False, loc="upper right")
        ax.set_title(
            rf"$n={n}$:  $\int p_n\varphi\,dx = {mu(phi):.4f}$   $\to$   $\varphi(0)={phi(0.0):.4f}$",
            fontsize=12,
        )
        _spines(ax)

    return FuncAnimation(fig, draw, frames=len(ns))


@figure(
    f"{NODE}-local-norms",
    node=NODE,
    caption="Міри на локально компактному просторі: важливі лише локальні норми ‖μ‖_K. Зліва: e^{x²} dx — міра Радона на ℝ, бо кожна ‖μ‖_[−r,r] = ∫_{−r}^{r} e^{x²} dx скінченна; але ‖μ‖ = sup_K = +∞ (IV, 2; 19). Справа: Σ δ_(1/n). На X = ]0, ∞[ компакт [ε, 1] містить скінченно атомів — це міра Радона. На X = ℝ компакт [0, 1] містить їх усі, і Σ|cᵥ| = ∞ — це вже не міра. Та сама формула, різні простори.",
)
def local_norms(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    ax = axes[0]
    rs = np.linspace(0.1, 3, 60)
    mu = R.lebesgue(lambda x: math.exp(x * x))
    ax.semilogy(rs, [R.norm_formula(mu, -r, r) for r in rs], color=BLUE, lw=2)
    ax.set_xlabel("r")
    ax.set_title(r"$\|e^{x^2}dx\|_{[-r,r]}$: скінченні, але $\to\infty$", fontsize=11)
    _spines(ax)
    ax = axes[1]
    pts = [1 / n for n in range(1, 60)]
    for x in pts:
        ax.plot([x, x], [0, 1], color=RUST, lw=1)
    ax.add_patch(Rectangle((0.1, -0.15), 0.9, 0.1, color=GREEN, alpha=0.5))
    ax.text(
        0.55,
        -0.3,
        r"K = [0,1; 1] $\subset$ ]0, ∞[: 10 атомів",
        ha="center",
        color=GREEN,
        fontsize=10,
    )
    ax.add_patch(Rectangle((0.0, -0.55), 1.0, 0.1, color=PURPLE, alpha=0.5))
    ax.text(
        0.5,
        -0.7,
        r"K = [0, 1] $\subset\mathbb{R}$: нескінченно атомів",
        ha="center",
        color=PURPLE,
        fontsize=10,
    )
    ax.set_xlim(-0.05, 1.1)
    ax.set_ylim(-0.85, 1.15)
    ax.set_yticks([])
    ax.set_title(r"$\sum\delta_{(1/n)}$: міра на $]0,\infty[$, але не на $\mathbb{R}$", fontsize=11)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-complex-real-norm",
    node=NODE,
    caption="Виноска Шварца (с. 451–452): норма залежить від поля скалярів. μ = δ_(a) + iδ_(b) дає μ(φ) = φ(a) + iφ(b). Для дійсних φ з |φ| ≤ 1 значення заповнюють квадрат [−1, 1] + i[−1, 1], і найбільший модуль — √2 у куті. Для комплексних φ — суму двох одиничних кругів, тобто круг радіуса 2. Отже ‖μ‖ = 2, а ‖μ_ℝ‖ = √2.",
)
def complex_real_norm(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.add_patch(Circle((0, 0), 2, color=BLUE, alpha=0.15))
    ax.add_patch(Circle((0, 0), 2, fill=False, color=BLUE, lw=1.6))
    ax.add_patch(Rectangle((-1, -1), 2, 2, color=RUST, alpha=0.3))
    ax.add_patch(Circle((0, 0), math.sqrt(2), fill=False, color=RUST, ls="--", lw=1.4))
    ax.plot([0, 1], [0, 1], color=RUST, lw=2)
    ax.text(0.55, 0.35, r"$\sqrt{2}$", color=RUST, fontsize=13)
    ax.plot([0, -2 / math.sqrt(2)], [0, 2 / math.sqrt(2)], color=BLUE, lw=2)
    ax.text(-1.0, 0.55, "2", color=BLUE, fontsize=13)
    ax.text(0, -1.35, r"дійсні $\varphi$: квадрат", ha="center", color=RUST, fontsize=11)
    ax.text(0, -2.3, r"комплексні $\varphi$: круг радіуса 2", ha="center", color=BLUE, fontsize=11)
    ax.axhline(0, color=GREY, lw=0.6)
    ax.axvline(0, color=GREY, lw=0.6)
    ax.set_xlim(-2.5, 2.5)
    ax.set_ylim(-2.6, 2.5)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(r"значення $\varphi(a)+i\varphi(b)$, $|\varphi|\leq1$", fontsize=12)
    return fig


@figure(
    f"{NODE}-vector-measure",
    node=NODE,
    caption="Векторна міра p⃗ dx зі значеннями в ℝ², p⃗(x) = (cos x, sin x) на [0, 2π]. Шварц оцінює норму зверху: ‖p⃗ dx‖ ≤ ∫‖p⃗‖ = 2π. Зліва — вектори p⃗(x). Справа — множина всіх μ⃗(φ) = ∫φ p⃗ для дійсних |φ| ≤ 1 (опукла: «зоноїд»). Це круг радіуса 4 = max_u ∫|⟨p⃗, u⟩|, тож ‖μ⃗‖ = 4 < 2π. Для скалярних мір (16) — рівність; для векторних, що «обертаються», — ні.",
)
def vector_measure(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.2))
    ax = axes[0]
    ts = np.linspace(0, 2 * np.pi, 25)[:-1]
    for t in ts:
        ax.annotate(
            "",
            xy=(t + 0.35 * math.cos(t), 0.35 * math.sin(t)),
            xytext=(t, 0),
            arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4),
        )
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set_xlim(-0.5, 6.8)
    ax.set_ylim(-1, 1)
    ax.set_aspect("equal")
    ax.set_title(r"$\vec p(x)=(\cos x,\ \sin x)$ уздовж $[0,2\pi]$", fontsize=11)
    _spines(ax)
    ax = axes[1]
    pts = []
    knots = np.linspace(0, 2 * np.pi, 241)
    # φ лінійна між вузлами, тож інтеграл точний: ∫ шапочка(x − xₖ)·p⃗ dx = 2(1 − cos h)/h · p⃗(xₖ)
    step = knots[1]
    moments = 2 * (1 - math.cos(step)) / step * np.stack([np.cos(knots), np.sin(knots)])
    for _ in range(500):
        th, k, t = rng.uniform(0, 2 * np.pi), rng.uniform(1, 30), rng.uniform(0, 1) ** 0.5
        vals = t * np.clip(k * np.cos(knots - th), -1, 1)
        vals[0] = vals[-1] = 0
        pts.append(moments @ vals)
    pts = np.array(pts)
    ax.scatter(
        *pts.T,
        s=6,
        color=GREY,
        alpha=0.7,
        label=r"$\vec\mu(\varphi)$, $\varphi=t\cdot$clip$(k\cos(x-\theta))$",
    )
    ax.add_patch(Circle((0, 0), 4, fill=False, color=RUST, lw=2, label=r"$\|\vec\mu\| = 4$"))
    ax.add_patch(
        Circle(
            (0, 0),
            2 * math.pi,
            fill=False,
            color=BLUE,
            lw=1.6,
            ls="--",
            label=r"$\int\|\vec p\| = 2\pi$",
        )
    )
    ax.set_xlim(-6.8, 6.8)
    ax.set_ylim(-6.8, 6.8)
    ax.set_aspect("equal")
    ax.legend(frameon=False, loc="upper right", fontsize=9)
    ax.set_title(r"множина $\{\int\varphi\vec p\,dx:\ |\varphi|\leq1\}$", fontsize=11)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-physics",
    node=NODE,
    caption="Механіка й фізика (с. 450): розподіл зарядів на площині як міра Радона μ = e₁δ_(a₁) + e₂δ_(a₂) + p ds. Тут два точкові заряди (+ і −) і кільце з лінійною густиною p(θ) = 1 + cos θ (IV, 2; 21). Ізолінії — логарифмічний потенціал U(y) = ∫ ln(1/|x − y|) dμ(x), тобто значення μ на функції x ↦ ln(1/|x − y|). Маса (заряд) — μ(1), центр мас — μ(x)/μ(1).",
)
def physics(rng: np.random.Generator) -> plt.Figure:
    th = np.linspace(0, 2 * np.pi, 720, endpoint=False)
    ring = np.column_stack([1.5 * np.cos(th), 1.5 * np.sin(th)])
    w = (1 + np.cos(th)) * 1.5 * (2 * np.pi / len(th)) * 0.4
    charges = [((-2.6, 1.2), 1.5), ((2.4, -1.6), -1.5)]
    gx, gy = np.meshgrid(np.linspace(-4, 4, 260), np.linspace(-3.2, 3.2, 210))
    u = np.zeros_like(gx)
    for (x, y), m in zip(ring, w, strict=True):
        u += -m * np.log(np.hypot(gx - x, gy - y) + 1e-9)
    for (x, y), m in charges:
        u += -m * np.log(np.hypot(gx - x, gy - y) + 1e-9)
    fig, ax = plt.subplots(figsize=(8.5, 6.6))
    lv = np.linspace(np.percentile(u, 3), np.percentile(u, 97), 26)
    ax.contour(gx, gy, u, levels=lv, cmap="coolwarm", linewidths=1)
    sc = ax.scatter(*ring.T, c=1 + np.cos(th), cmap="viridis", s=6)
    fig.colorbar(sc, ax=ax, shrink=0.6, label="лінійна густина p(θ)")
    for (x, y), m in charges:
        ax.scatter(x, y, s=160, color=RUST if m > 0 else BLUE, zorder=4)
        ax.text(
            x,
            y,
            "+" if m > 0 else "−",
            ha="center",
            va="center",
            color="white",
            fontsize=13,
            zorder=5,
        )
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(
        r"$\mu=e_1\delta_{(a_1)}+e_2\delta_{(a_2)}+p\,ds$: потенціал $\mu(\ln(1/|x-y|))$",
        fontsize=12,
    )
    return fig


@figure(
    f"{NODE}-weak-not-norm",
    node=NODE,
    caption="Суми Коші — Рімана як міри: μₙ = Σ (1/n)·δ_(k/n). Зліва: μₙ(φ) → ∫φ dx для кожної φ, тобто μₙ → dx «на кожній пробній функції». Справа: але ‖μₙ − dx‖ не прямує до 0. За (IV, 2; 16) вона дорівнює Σ|cᵥ| + ∫|p| ≈ 1 + 1 = 2, і функція-свідок (руда) це показує: вона дорівнює −1 майже скрізь і +1 у вузьких піках в атомах. Збіжність мір за нормою — занадто сильна вимога; природна — широка (§04.07).",
)
def weak_not_norm(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.2))
    ax = axes[0]
    phi = R.TestFn((0.0, 2**-0.5, 1.0), (0.0, 1.0, 0.0))
    exact = 0.5
    ns = np.unique(np.logspace(0, 3, 25).astype(int))
    errs = [abs(R.riemann_measure(0, 1, int(n))(phi) - exact) for n in ns]
    ax.loglog(ns, errs, "o-", color=BLUE, ms=4)
    ax.set_xlabel("n")
    ax.set_title(r"$|\mu_n(\varphi)-\int\varphi\,dx|\to0$", fontsize=11)
    _spines(ax)
    ax = axes[1]
    n = 8
    diff = R.riemann_measure(0, 1, n) - R.lebesgue()
    w = R.norm_witness(diff, -0.02, 1.02, n=4 * n, shrink=0.02)
    ax.plot(
        w.xs,
        np.real(w.vals),
        color=RUST,
        lw=1.8,
        label=f"свідок: $(\\mu_n - dx)(\\varphi)$ = {diff(w):.3f}",
    )
    for a, _c in diff.atoms:
        ax.annotate(
            "", xy=(a, 1.25), xytext=(a, 0), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4)
        )
    ax.axhline(-1, color=GREY, lw=0.8, ls="--")
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set_ylim(-1.3, 1.5)
    ax.legend(frameon=False, loc="lower right", fontsize=9)
    ax.set_title(r"$n=8$: $\|\mu_n-dx\|\approx2$ для всіх $n$", fontsize=11)
    _spines(ax)
    fig.tight_layout()
    return fig


_ = INK
