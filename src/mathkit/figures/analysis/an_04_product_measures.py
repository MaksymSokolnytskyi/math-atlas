"""Шварц, гл. IV §8 — тензорний добуток мір: розкладна функція u ⊗ v і носій H × K, теорема
густини 74 (розбиття одиниці ⇔ білінійна інтерполяція), повторне інтегрування й перестановка
порядку (теорема 75, (IV, 8; 16)), атомарні та змішані добутки (IV, 8; 17–18), носій A × B
(теорема 76), обертова webp «Гаусс ⊗ Гаусс ізотропний, Лаплас ⊗ Лаплас — ні», контрприклад
(x² − y²)/(x² + y²)²; задача — розкладні наближення ядер (SVD, DeepONet); частина 2 — принцип
Кавальєрі (обертова webp), неінтегровність і подвійний ряд, Фрулані, перерізи множин; частина 3 —
нуль-міра прямої, об'єм конуса (webp), широка збіжність добутків, Вейєрштрасс у ℝ²."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import SymLogNorm
from matplotlib.patches import Rectangle

from mathkit.core import product_measures as P
from mathkit.core import radon as R
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.08"
GREY = "#bbbbbb"


def _wavy(cx=0.0, cy=0.0, r=1.0, k=3.0):
    def phi(x, y):
        xi, eta = (x - cx) / r, (y - cy) / r
        return (
            np.maximum(0.0, 1 - xi**2) ** 2 * np.maximum(0.0, 1 - eta**2) ** 2 * np.cos(k * x * y)
        )

    return phi


@figure(
    f"{NODE}-decomposable",
    node=NODE,
    caption="Розкладна функція (u ⊗ v)(x, y) = u(x)v(y) (IV, 8; 2): u — шапочка з носієм H = [0, 2], v — трапеція з носієм K = [1, 4]. Функція неперервна (добуток неперервних композицій) і має носій рівно H × K (рамка). Її «зріз» при фіксованому x — пропорційний v, при фіксованому y — пропорційний u: усі рядки матриці значень пропорційні, ранг 1. Тензорний добуток мір має задовольняти (μ ⊗ ν)(u ⊗ v) = μ(u)ν(v) (IV, 8; 4–5).",
)
def decomposable(rng: np.random.Generator) -> plt.Figure:
    u, v = R.bump(0.0, 2.0), R.plateau(1.0, 4.0, 0.8)
    xs, ys = np.linspace(-0.5, 2.5, 300), np.linspace(0.5, 4.5, 300)
    gx, gy = np.meshgrid(xs, ys)
    fig = plt.figure(figsize=(7.4, 6.6))
    gs = fig.add_gridspec(2, 2, width_ratios=(4, 1), height_ratios=(1, 4), wspace=0.05, hspace=0.05)
    ax = fig.add_subplot(gs[1, 0])
    top = fig.add_subplot(gs[0, 0], sharex=ax)
    right = fig.add_subplot(gs[1, 1], sharey=ax)
    ax.contourf(gx, gy, u(gx) * v(gy), levels=14, cmap="Blues")
    ax.add_patch(Rectangle((0, 1), 2, 3, fill=False, ec=RUST, lw=2, ls="--"))
    ax.annotate(
        r"$H\times K$",
        (2.0, 4.0),
        xytext=(6, -14),
        textcoords="offset points",
        color=RUST,
        fontsize=12,
    )
    ax.set(xlabel="$x$", ylabel="$y$")
    top.plot(xs, u(xs), color=BLUE, lw=2)
    top.fill_between(xs, u(xs), color=BLUE, alpha=0.15)
    top.set_ylabel("$u(x)$")
    right.plot(v(ys), ys, color=GREEN, lw=2)
    right.fill_betweenx(ys, v(ys), color=GREEN, alpha=0.15)
    right.set_xlabel("$v(y)$")
    for a in (top, right):
        a.spines[["top", "right"]].set_visible(False)
    top.tick_params(labelbottom=False)
    right.tick_params(labelleft=False)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-density",
    node=NODE,
    caption="Теорема 74 (густина): φ ∈ 𝒞_{H₀×K₀}, H₀ = K₀ = [−1, 1] — нерозкладна функція (1 − x²)₊²(1 − y²)₊² cos 5xy. Її наближення Φ(x, y) = Σ αᵢ(x)βⱼ(y)φ(xᵢ, yⱼ) (IV, 8; 7) — сума 9 × 9 = 81 розкладної функції; αᵢ, βⱼ — розбиття одиниці «шапочками» з кроком η (точки (xᵢ, yⱼ) — на середньому рисунку). Для шапочок Φ — кусково-білінійна інтерполяція φ. Праворуч: рівномірна похибка |Φ − φ| і модуль неперервності ω(η) — оцінка (IV, 8; 8): похибка ≤ ω(η) → 0. Носій Φ лежить в околі H × K = [−1.25, 1.25]².",
)
def density(rng: np.random.Generator) -> plt.Figure:
    phi = _wavy(k=5.0)
    xs = np.linspace(-1.3, 1.3, 260)
    gx, gy = np.meshgrid(xs, xs)
    grid = np.linspace(-1.25, 1.25, 9)
    big = P.partition_approx(phi, grid, grid)
    fig, axes = plt.subplots(1, 3, figsize=(15.0, 4.6))
    lim = float(np.abs(phi(gx, gy)).max())
    for ax, z, title in (
        (axes[0], phi(gx, gy), r"$\varphi$"),
        (axes[1], big(gx, gy), r"$\Phi=\sum\alpha_i\otimes\beta_j\,\varphi(x_i,y_j)$"),
    ):
        ax.contourf(gx, gy, z, levels=np.linspace(-lim, lim, 21), cmap="RdBu_r")
        ax.set_aspect("equal")
        ax.set_title(title, fontsize=12)
        ax.add_patch(Rectangle((-1, -1), 2, 2, fill=False, ec=INK, lw=1, ls=":"))
    pgx, pgy = np.meshgrid(grid, grid)
    axes[1].plot(pgx, pgy, ".", color=INK, ms=3)
    hs, errs, oms = [], [], []
    for n in (5, 7, 9, 13, 17, 25, 33, 49, 65):
        g = np.linspace(-1.25, 1.25, n)
        h = g[1] - g[0]
        hs.append(h)
        errs.append(P.sup_error(phi, P.partition_approx(phi, g, g), (-1.3, 1.3, -1.3, 1.3)))
        oms.append(P.modulus_of_continuity(phi, (-1.3, 1.3, -1.3, 1.3), h))
    ax = axes[2]
    ax.loglog(hs, oms, "o-", color=RUST, label=r"$\omega(\eta)$")
    ax.loglog(hs, errs, "s-", color=BLUE, label=r"$\sup|\Phi-\varphi|$")
    ax.set(xlabel=r"mesh $\eta$", title="error (IV, 8; 8)")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def _mu_nu():
    mu = R.Measure(((-0.4, 0.6), (0.5, 0.8)), lambda x: 0.5 + 0.3 * np.cos(2 * x))
    nu = R.Measure(((0.2, 1.0),), lambda y: 0.6 * np.exp(-((y + 0.3) ** 2)))
    return mu, nu


@figure(
    f"{NODE}-iterated",
    node=NODE,
    caption="Теорема 75 і (IV, 8; 16): μ = 0.6δ_(−0.4) + 0.8δ_(0.5) + (0.5 + 0.3 cos 2x)dx на осі x, ν = δ_(0.2) + 0.6e^{−(y+0.3)²}dy на осі y; φ — нерозкладна функція з компактним носієм. Внизу — ψ(x) = ∫φ(x, y)dν(y) (IV, 8; 9): неперервна, з носієм у проєкції носія φ. Праворуч — θ(y) = ∫φ(x, y)dμ(x) (IV, 8; 14). Тоді μ(ψ) = ν(θ) = (μ ⊗ ν)(φ): міра, побудована «спочатку по y», збігається з мірою «спочатку по x», бо обидві задовольняють (IV, 8; 5), а така міра єдина (наслідок теореми 74). Вертикальні лінії — атоми μ, горизонтальна — атом ν: ψ(x) містить доданок φ(x, 0.2), а θ(y) — доданки 0.6φ(−0.4, y) + 0.8φ(0.5, y). Обидві функції неперервні, як і стверджує теорема 75.",
)
def iterated(rng: np.random.Generator) -> plt.Figure:
    mu, nu = _mu_nu()
    phi = _wavy(0.0, 0.0, r=1.0, k=2.5)
    xs = np.linspace(-1.1, 1.1, 120)
    psi = np.array([P.partial_integral(nu, phi, x, (-1, 1)) for x in xs])
    theta = np.array([R.apply_fn(mu, lambda x, y=y: phi(x, y), -1, 1) for y in xs])
    total = P.tensor_apply(mu, nu, phi, (-1, 1), (-1, 1))
    fig = plt.figure(figsize=(8.2, 7.4))
    gs = fig.add_gridspec(
        2, 2, width_ratios=(4, 1.3), height_ratios=(4, 1.3), wspace=0.08, hspace=0.08
    )
    ax = fig.add_subplot(gs[0, 0])
    bot = fig.add_subplot(gs[1, 0], sharex=ax)
    right = fig.add_subplot(gs[0, 1], sharey=ax)
    gx, gy = np.meshgrid(xs, xs)
    m = float(np.abs(phi(gx, gy)).max())
    ax.contourf(gx, gy, phi(gx, gy), levels=np.linspace(-m, m, 21), cmap="RdBu_r")
    for a, c in mu.atoms:
        ax.axvline(a, color=GOLD, lw=1.2 + 2 * c, alpha=0.8)
    for b, d in nu.atoms:
        ax.axhline(b, color=GREEN, lw=1.2 + 2 * d, alpha=0.8)
    ax.set_title(rf"$(\mu\otimes\nu)(\varphi)={total:.4f}$", fontsize=12)
    ax.tick_params(labelbottom=False)
    bot.plot(xs, psi, color=BLUE, lw=2)
    bot.set(xlabel="$x$", ylabel=r"$\psi(x)$")
    right.plot(theta, xs, color=RUST, lw=2)
    right.set(xlabel=r"$\theta(y)$")
    right.tick_params(labelleft=False)
    for a in (bot, right):
        a.axhline(0, color=GREY, lw=0.6) if a is bot else a.axvline(0, color=GREY, lw=0.6)
        a.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-atomic-mixed",
    node=NODE,
    caption="Приклади (IV, 8; 17–18). Ліворуч: μ = Σcᵢδ_(aᵢ) (маси на осі x), ν = Σdⱼδ_(bⱼ) (на осі y); μ ⊗ ν = Σcᵢdⱼδ_(aᵢ,bⱼ) — атоми у вузлах «решітки», площа кружка ∝ |cᵢdⱼ|, колір — знак. Праворуч — змішані добутки: δ_(1) ⊗ p(y)dy зосереджена на вертикальному відрізку {1} × supp p (вона «одновимірна»), p(x)dx ⊗ δ_(−1) — на горизонтальному, а dx ⊗ dy з густинами — двовимірна густина p(x)q(y) на прямокутнику. Усі три — міри Радона на ℝ², і жодну не можна задати густиною відносно dx dy, крім останньої.",
)
def atomic_mixed(rng: np.random.Generator) -> plt.Figure:
    mu = R.atomic([-1.5, -0.3, 0.8, 1.7], [0.8, -0.5, 1.2, 0.4])
    nu = R.atomic([-1.2, 0.4, 1.5], [1.0, -0.7, 0.6])
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.0, 5.4))
    for (a, b), c in P.tensor_atoms(mu, nu):
        a1.scatter(a, b, s=900 * abs(c), color=BLUE if c > 0 else RUST, alpha=0.75, ec=INK, lw=0.6)
    for a, c in mu.atoms:
        a1.scatter(a, -2.2, s=600 * abs(c), color=BLUE if c > 0 else RUST, marker="s", alpha=0.6)
    for b, d in nu.atoms:
        a1.scatter(-2.3, b, s=600 * abs(d), color=BLUE if d > 0 else RUST, marker="s", alpha=0.6)
    a1.set(
        xlim=(-2.7, 2.3),
        ylim=(-2.6, 2.1),
        title=r"$\sum c_i\delta_{a_i}\otimes\sum d_j\delta_{b_j}$",
    )
    a1.set_aspect("equal")
    a1.spines[["top", "right"]].set_visible(False)

    def p(t):
        return np.exp(-((t - 0.3) ** 2) / 0.5)

    ys = np.linspace(-1.5, 2.0, 300)
    a2.scatter(
        np.ones_like(ys), ys, c=p(ys), cmap="Blues", vmin=-0.3, vmax=1, s=22, marker="s", lw=0
    )
    xs = np.linspace(-2.0, 0.6, 300)
    a2.scatter(
        xs,
        -np.ones_like(xs),
        c=p(xs + 0.6),
        cmap="Greens",
        vmin=-0.3,
        vmax=1,
        s=22,
        marker="s",
        lw=0,
    )
    gx, gy = np.meshgrid(np.linspace(-2, -0.2, 60), np.linspace(0.2, 1.9, 60))
    a2.contourf(gx, gy, p(gx + 1.1) * p(gy - 0.8), levels=12, cmap="Oranges")
    a2.annotate(
        r"$\delta_{(1)}\otimes p(y)\,dy$",
        (1.0, 1.9),
        xytext=(8, 0),
        textcoords="offset points",
        fontsize=11,
    )
    a2.annotate(
        r"$p(x)\,dx\otimes\delta_{(-1)}$",
        (-2.0, -1.0),
        xytext=(0, -18),
        textcoords="offset points",
        fontsize=11,
    )
    a2.annotate(
        r"$p(x)q(y)\,dx\,dy$", (-2.0, 1.9), xytext=(0, 6), textcoords="offset points", fontsize=11
    )
    a2.set(xlim=(-2.4, 2.4), ylim=(-1.8, 2.4), title="mixed products")
    a2.set_aspect("equal")
    a2.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-support",
    node=NODE,
    caption="Теорема 76: supp(μ ⊗ ν) = supp μ × supp ν. Тут μ = 1_[0,1]dx + δ_(2) + (x − 3)1_[3,3.5]dx, A = [0, 1] ∪ {2} ∪ [3, 3.5]; ν = 1_[0,0.6]dy + 2δ_(1.4), B = [0, 0.6] ∪ {1.4}. Добуток A × B складається з прямокутників (густина ⊗ густина), відрізків (атом ⊗ густина) і точок (атом ⊗ атом). Доведення: поза A × B міра нульова (теорема 13 — нульовість у кожному з двох відкритих шматків доповнення), а в кожній точці (a, b) ∈ A × B пробна u ⊗ v з μ(u) ≠ 0, ν(v) ≠ 0 дає (μ ⊗ ν)(u ⊗ v) ≠ 0 (теорема 14). Пунктиром — окіл 𝒜 × ℬ однієї точки й носій u ⊗ v у ньому.",
)
def support(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.6, 5.0))
    a_int = [(0.0, 1.0), (3.0, 3.5)]
    a_pts = [2.0]
    b_int = [(0.0, 0.6)]
    b_pts = [1.4]
    for x0, x1 in a_int:
        for y0, y1 in b_int:
            ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, color=BLUE, alpha=0.45))
        for b in b_pts:
            ax.plot([x0, x1], [b, b], color=GREEN, lw=3)
    for a in a_pts:
        for y0, y1 in b_int:
            ax.plot([a, a], [y0, y1], color=GREEN, lw=3)
        for b in b_pts:
            ax.plot(a, b, "o", color=RUST, ms=10)
    for x0, x1 in a_int:
        ax.plot([x0, x1], [-0.25, -0.25], color=INK, lw=4)
    ax.plot(a_pts, [-0.25], "o", color=INK, ms=7)
    for y0, y1 in b_int:
        ax.plot([-0.35, -0.35], [y0, y1], color=INK, lw=4)
    ax.plot([-0.35], b_pts, "o", color=INK, ms=7)
    ax.text(1.7, -0.45, "$A=\\mathrm{supp}\\,\\mu$", fontsize=11)
    ax.text(-0.75, 1.0, "$B$", fontsize=12)
    ax.add_patch(Rectangle((1.75, 1.15), 0.5, 0.5, fill=False, ec=INK, ls="--", lw=1))
    ax.annotate(
        r"$U\times V$", (2.25, 1.65), xytext=(4, 2), textcoords="offset points", fontsize=11
    )
    ax.set(xlim=(-0.9, 4.0), ylim=(-0.6, 1.9), title=r"$\mathrm{supp}(\mu\otimes\nu)=A\times B$")
    ax.set_aspect("equal")
    ax.spines[["top", "right"]].set_visible(False)
    return fig


@figure(
    f"{NODE}-gaussian-product",
    node=NODE,
    caption="Тензорний добуток ймовірнісних мір — закон пари незалежних величин. Ліворуч: N(0, 1) ⊗ N(0, 1) має густину e^{−(x²+y²)/2}/2π — вона залежить лише від x² + y², тобто інваріантна щодо поворотів; лінії рівня — кола. Праворуч: Лаплас ⊗ Лаплас, густина e^{−|x|−|y|}/4 — лінії рівня ромби, поворот змінює закон. Теорема Гершеля — Максвелла: серед добутків p(x)p(y) з неперервною p ізотропні лише гаусові (вправа 4).",
    kind="webp",
    fps=12,
)
def gaussian_product(rng: np.random.Generator) -> FuncAnimation:
    t = np.linspace(-3, 3, 70)
    gx, gy = np.meshgrid(t, t)
    zs = [P.gaussian(gx) * P.gaussian(gy), P.laplace(gx) * P.laplace(gy)]
    titles = [r"$N(0,1)\otimes N(0,1)$", r"Laplace$\otimes$Laplace"]
    cmaps = ["Blues", "Oranges"]
    fig = plt.figure(figsize=(11.0, 5.4))
    axes = [fig.add_subplot(1, 2, k + 1, projection="3d", computed_zorder=False) for k in range(2)]
    fig.subplots_adjust(0, 0, 1, 0.92, wspace=0.02)

    def update(fr):
        for ax, z, title, cm in zip(axes, zs, titles, cmaps, strict=True):
            ax.clear()
            ax.plot_surface(
                gx, gy, z, cmap=cm, rstride=1, cstride=1, lw=0, antialiased=True, alpha=0.95
            )
            ax.contour(gx, gy, z, levels=6, zdir="z", offset=0, colors=[INK], linewidths=0.6)
            ax.set(xlim=(-3, 3), ylim=(-3, 3), zlim=(0, float(z.max())))
            ax.set_axis_off()
            ax.view_init(elev=28, azim=-60 + 6 * fr)
            ax.set_title(title, fontsize=12)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-fubini-counter",
    node=NODE,
    caption="Без компактного носія (і без інтегровності) порядок інтегрування важливий. f(x, y) = (x² − y²)/(x² + y²)² неперервна на ]0, 1]², але не інтегровна: біля 0 вона як 1/r², а ∫∫|f| ~ ln(1/ε). Внутрішні інтеграли обчислюються явно: ∫₀¹f dy = 1/(1 + x²) (синя) і ∫₀¹f dx = −1/(1 + y²) (іржава), звідки повторні інтеграли π/4 і −π/4. Теорема 75 сюди не застосовна: f не продовжується до неперервної функції з компактним носієм у ]0, 1]², а теорема Фубіні — Лебега (частина 2) вимагає інтегровності f відносно μ ⊗ ν.",
)
def fubini_counter(rng: np.random.Generator) -> plt.Figure:
    xs = np.linspace(0.005, 1, 400)
    gx, gy = np.meshgrid(xs, xs)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.0, 4.8))
    im = a1.pcolormesh(
        gx,
        gy,
        P.fubini_counter_f(gx, gy),
        cmap="RdBu_r",
        norm=SymLogNorm(1.0, vmin=-1e4, vmax=1e4),
        shading="auto",
        rasterized=True,
    )
    fig.colorbar(im, ax=a1, shrink=0.85)
    a1.plot([0, 1], [0, 1], color=INK, lw=0.8, ls="--")
    a1.set(xlabel="$x$", ylabel="$y$", title=r"$f=(x^2-y^2)/(x^2+y^2)^2$")
    a1.set_aspect("equal")
    a2.plot(xs, P.fubini_counter_inner_y(xs), color=BLUE, lw=2, label=r"$\int_0^1 f\,dy=1/(1+x^2)$")
    a2.plot(
        xs, -P.fubini_counter_inner_y(xs), color=RUST, lw=2, label=r"$\int_0^1 f\,dx=-1/(1+y^2)$"
    )
    a2.fill_between(xs, P.fubini_counter_inner_y(xs), color=BLUE, alpha=0.12)
    a2.fill_between(xs, -P.fubini_counter_inner_y(xs), color=RUST, alpha=0.12)
    a2.axhline(0, color=GREY, lw=0.7)
    a2.text(0.35, 0.45, r"$+\pi/4$", color=BLUE, fontsize=14)
    a2.text(0.35, -0.55, r"$-\pi/4$", color=RUST, fontsize=14)
    a2.set(xlabel="$x$ (resp. $y$)", title="iterated integrals differ")
    a2.legend(frameon=False, loc="center right", fontsize=10)
    a2.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-svd",
    node=NODE,
    caption="Задача 3: скільки розкладних доданків потрібно? Теорема 74 гарантує наближення сумами u ⊗ v, а найкращу суму r доданків на сітці дає SVD (Еккарт — Янг): похибка σ_{r+1}. Ліворуч — σₖ/σ₁ для ядер на [−1, 1]²: гладке гаусове exp(−(x − y)²/0.18) — спад експоненціальний, 10⁻³ досягається при r = 9; ядро |x − y| зі зламом на діагоналі — степеневий спад, r = 25. Праворуч — перші чотири «моди» uₖ(x) гаусового ядра: саме такі функції вчить trunk-мережа DeepONet, що подає оператор як Σbₖ(u)tₖ(y).",
)
def task_svd(rng: np.random.Generator) -> plt.Figure:
    xs = np.linspace(-1, 1, 200)
    gx, gy = np.meshgrid(xs, xs, indexing="ij")

    def gk(x, y):
        return np.exp(-((x - y) ** 2) / (2 * 0.3**2))

    s1 = P.separable_svd(gk, xs, xs)
    s2 = P.separable_svd(lambda x, y: np.abs(x - y), xs, xs)
    u, _s, _vt = np.linalg.svd(gk(gx, gy))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.0, 4.4))
    k = np.arange(1, 41)
    a1.semilogy(k, s1[:40] / s1[0], "o-", color=BLUE, ms=4, label=r"$e^{-(x-y)^2/0.18}$")
    a1.semilogy(k, s2[:40] / s2[0], "s-", color=RUST, ms=4, label=r"$|x-y|$")
    a1.axhline(1e-3, color=GREY, ls="--", lw=1)
    a1.axvline(10, color=BLUE, lw=0.8, ls=":")
    a1.axvline(26, color=RUST, lw=0.8, ls=":")
    a1.set(xlabel="$k$", ylabel=r"$\sigma_k/\sigma_1$", ylim=(1e-12, 2), title="singular values")
    a1.legend(frameon=False)
    for j, c in enumerate((BLUE, RUST, GREEN, PURPLE)):
        a2.plot(
            xs, u[:, j] * np.sign(u[len(xs) // 2 + 20, j] or 1), color=c, lw=2, label=f"$u_{j + 1}$"
        )
    a2.set(xlabel="$x$", title="separable modes of the Gaussian kernel", ylim=(-0.13, 0.17))
    a2.legend(frameon=False, ncol=4, fontsize=10, loc="upper center")
    for a in (a1, a2):
        a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


# ══ Частина 2: Фубіні — Лебег і Фубіні — Фату ═══════════════════════════════════════════


@figure(
    f"{NODE}-cavalieri",
    node=NODE,
    caption="(IV, 8; 35₂) — принцип Кавальєрі: (μ ⊗ ν)(A) = ∫ν(A(x))dμ(x). Ліворуч — куля x² + y² + z² ≤ 1: переріз A(x) — круг площі π(1 − x²), об'єм ∫π(1 − x²)dx = 4π/3. Праворуч — тіло Штейнмеца, перетин циліндрів x² + y² ≤ 1 і x² + z² ≤ 1 (задача 7): переріз — квадрат зі стороною 2√(1 − x²), об'єм ∫4(1 − x²)dx = 16/3. Тут μ = dx, а ν = dy ⊗ dz — площа в перерізі; вимірність A забезпечує, що x ↦ ν(A(x)) вимірна.",
    kind="webp",
    fps=12,
)
def cavalieri(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(11.0, 5.4))
    axes = [fig.add_subplot(1, 2, k + 1, projection="3d", computed_zorder=False) for k in range(2)]
    fig.subplots_adjust(0, 0, 1, 0.92, wspace=0.0)
    u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 40), np.linspace(0, np.pi, 20))
    slices = np.linspace(-0.8, 0.8, 5)
    t = np.linspace(0, 2 * np.pi, 80)

    def update(fr):
        for k, ax in enumerate(axes):
            ax.clear()
            if k == 0:
                ax.plot_wireframe(
                    np.cos(v), np.sin(v) * np.cos(u), np.sin(v) * np.sin(u), color=GREY, lw=0.4
                )
                for x0 in slices:
                    r = np.sqrt(1 - x0 * x0)
                    ax.plot(np.full_like(t, x0), r * np.cos(t), r * np.sin(t), color=BLUE, lw=2)
                ax.set_title(r"ball: $A(x)$ = disc, $\pi(1-x^2)$", fontsize=11)
            else:
                xs = np.linspace(-1, 1, 40)
                for x0 in slices:
                    s = np.sqrt(1 - x0 * x0)
                    sq = np.array([[-s, -s], [s, -s], [s, s], [-s, s], [-s, -s]])
                    ax.plot(np.full(5, x0), sq[:, 0], sq[:, 1], color=RUST, lw=2)
                for sgn_y in (-1, 1):
                    for sgn_z in (-1, 1):
                        ax.plot(
                            xs,
                            sgn_y * np.sqrt(1 - xs**2),
                            sgn_z * np.sqrt(1 - xs**2),
                            color=GREY,
                            lw=1,
                        )
                ax.set_title(r"Steinmetz: $A(x)$ = square, $4(1-x^2)$", fontsize=11)
            ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
            ax.set_box_aspect((1, 1, 1))
            ax.set_axis_off()
            ax.view_init(elev=20, azim=-60 + 6 * fr)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-non-integrable",
    node=NODE,
    caption="Зауваження 2° (IV, 8; 26)–(31): чому теорема 77 вимагає інтегровності. Ліворуч: ∫∫|f| по чверті кільця ε < r < 1 для f = (x² − y²)/(x² + y²)² дорівнює ln(1/ε) — пряма в логарифмічному масштабі, маса нескінченна. Праворуч — дискретний аналог з лічильними мірами на ℕ × ℕ: aᵢᵢ = 1, aᵢ,ᵢ₊₁ = −1. Сума кожного рядка — 0, отже Σᵢ(Σⱼaᵢⱼ) = 0; сума першого стовпця — 1, решти — 0, отже Σⱼ(Σᵢaᵢⱼ) = 1. Як і в теоремі 59 гл. II про сумування блоками, переставляти можна лише абсолютно збіжні (інтегровні) «ряди» — або ряди з невід'ємними членами (теорема 78).",
)
def non_integrable(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.0, 4.6))
    eps = np.logspace(-6, -0.3, 40)
    a1.semilogx(eps, [P.polar_abs_mass(e) for e in eps], color=RUST, lw=2)
    a1.set(
        xlabel=r"$\varepsilon$",
        ylabel=r"$\iint_{\varepsilon<r<1}|f|$",
        title=r"$\ln(1/\varepsilon)\to\infty$",
    )
    a1.invert_xaxis()
    a1.spines[["top", "right"]].set_visible(False)
    a = P.double_series_counter(7)[:, :7]
    a2.imshow(a, cmap="RdBu_r", vmin=-1.5, vmax=1.5)
    for i in range(7):
        for j in range(7):
            if a[i, j]:
                a2.text(j, i, f"{a[i, j]:+.0f}", ha="center", va="center", fontsize=11)
        a2.text(7.0, i, "0", ha="center", va="center", color=BLUE, fontsize=11)
    for j in range(7):
        a2.text(j, 7.0, "1" if j == 0 else "0", ha="center", va="center", color=RUST, fontsize=11)
    a2.text(7.0, 7.0, "0 ≠ 1", ha="center", va="center", fontsize=11)
    a2.set(xlim=(-0.6, 7.6), ylim=(7.6, -0.6), title=r"rows sum to 0, columns to $(1,0,0,\dots)$")
    a2.set_xticks([])
    a2.set_yticks([])
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-frullani",
    node=NODE,
    caption="Теорема 78 (Фубіні — Фату) у дії — інтеграл Фрулані (задача 5). Функція e^{−xy} ≥ 0 на ]0, ∞[ × [1, 2] (ліворуч). Спершу за y: ψ(x) = (e^{−x} − e^{−2x})/x — інтеграл від ψ «незручний». Спершу за x: θ(y) = ∫₀^∞e^{−xy}dx = 1/y, і ∫₁²dy/y = ln 2. Оскільки f ≥ 0, теорема 78 дозволяє переставити порядок без перевірки інтегровності, тож ∫₀^∞(e^{−x} − e^{−2x})/x dx = ln 2 (заштриховані площі рівні).",
)
def frullani(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(15.0, 4.2))
    xs = np.linspace(0.001, 5, 300)
    ys = np.linspace(1, 2, 100)
    gx, gy = np.meshgrid(xs, ys)
    axes[0].contourf(gx, gy, np.exp(-gx * gy), levels=20, cmap="Blues")
    axes[0].set(xlabel="$x$", ylabel="$y$", title=r"$e^{-xy}$ on $]0,\infty[\times[1,2]$")
    psi = (np.exp(-xs) - np.exp(-2 * xs)) / xs
    axes[1].plot(xs, psi, color=BLUE, lw=2)
    axes[1].fill_between(xs, psi, color=BLUE, alpha=0.2)
    axes[1].set(xlabel="$x$", title=r"$\psi(x)=(e^{-x}-e^{-2x})/x$")
    axes[2].plot(ys, 1 / ys, color=RUST, lw=2)
    axes[2].fill_between(ys, 1 / ys, color=RUST, alpha=0.2)
    axes[2].set(xlabel="$y$", title=r"$\theta(y)=1/y$", ylim=(0, 1.1))
    axes[1].text(0.55, 0.5, r"area $=\ln 2$", transform=axes[1].transAxes, fontsize=13)
    axes[2].text(0.35, 0.25, r"area $=\ln 2$", transform=axes[2].transAxes, fontsize=13)
    for ax in axes:
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-sections",
    node=NODE,
    caption="Перерізи множин і наслідок 3. Ліворуч — задача 4: область між y = x² і y = √x; вертикальний переріз A(x) = [x², √x], горизонтальний A^y = [y², √y], тож ∫₀¹dx∫_{x²}^{√x}xy dy = ∫₀¹dy∫_{y²}^{√y}xy dx = 1/12. Посередині — тонелівський приклад теореми 78: f = e^{−x}·1_{y<x} — розривна, але вимірна; перерізи — відрізок [0, x] і промінь [y, ∞[. Праворуч — наслідок 3: графік неперервної функції (sin на [0, 2π]) має міру 0, бо кожен вертикальний переріз — точка; покриття 8 і 32 прямокутниками має площу π ≈ 3.14 і π/4 ≈ 0.79 (для гладкої f площа ~ C/n).",
)
def sections(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(15.0, 4.6))
    ax = axes[0]
    t = np.linspace(0, 1, 200)
    ax.fill_between(t, t**2, np.sqrt(t), color=BLUE, alpha=0.25)
    ax.plot(t, t**2, color=BLUE)
    ax.plot(t, np.sqrt(t), color=BLUE)
    ax.plot([0.4, 0.4], [0.16, np.sqrt(0.4)], color=RUST, lw=3, label=r"$A(x)$")
    ax.plot([0.36, np.sqrt(0.6)], [0.6, 0.6], color=GREEN, lw=3, label=r"$A^y$")
    ax.set(xlim=(0, 1), ylim=(0, 1), title=r"$x^2\leq y\leq\sqrt{x}$")
    ax.set_aspect("equal")
    ax.legend(frameon=False, loc="lower right")
    ax = axes[1]
    xs = np.linspace(0, 4, 200)
    gx, gy = np.meshgrid(xs, xs)
    ax.contourf(gx, gy, np.where(gy < gx, np.exp(-gx), np.nan), levels=15, cmap="Oranges")
    ax.plot([2.5, 2.5], [0, 2.5], color=RUST, lw=3)
    ax.plot([1.2, 4], [1.2, 1.2], color=GREEN, lw=3)
    ax.set(xlim=(0, 4), ylim=(0, 4), title=r"$e^{-x}\,1_{y<x}$")
    ax.set_aspect("equal")
    ax = axes[2]
    xx = np.linspace(0, 2 * np.pi, 400)
    ax.plot(xx, np.sin(xx), color=INK, lw=1.5)
    for n, col, a in ((8, GOLD, 0.25), (32, PURPLE, 0.45)):
        edges = np.linspace(0, 2 * np.pi, n + 1)
        for lo, hi in itertools.pairwise(edges):
            v = np.sin(np.linspace(lo, hi, 30))
            ax.add_patch(Rectangle((lo, v.min()), hi - lo, v.max() - v.min(), color=col, alpha=a))
    ax.set(title="graph of sin: measure 0")
    for a_ in axes:
        a_.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


# ══ Частина 3: f(x)g(y), кратні інтеграли, теореми 80 і 80₂ ═════════════════════════════


@figure(
    f"{NODE}-null-strip",
    node=NODE,
    caption="Лема с. 674 і наслідок 1 теореми 79: якщо μ(A) = 0, то (μ ⊗ ν)(A × Y) = 0, навіть коли ν(Y) = ∞. Пряма {0} × ℝ на площині: смуга [k − 1, k] (і симетрична) накривається прямокутником ширини 2δₖ, δₖ = ε·2^{−k−3}, — що далі від нуля, то вужчий. Сумарна площа < ε/2 для будь-якого ε. Тому в (IV, 8; 45) приймають 0·∞ = 0: «площа» прямої дорівнює нулю, хоча вона нескінченно довга. Справа — графік сумарної площі покриття від ε.",
)
def null_strip(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.0, 5.0), gridspec_kw={"width_ratios": [1.3, 1]})
    eps = 0.8
    for k in range(1, 7):
        d = eps * 2.0 ** (-k - 3)
        for lo in (k - 1, -k):
            a1.add_patch(Rectangle((-d, lo), 2 * d, 1, color=BLUE, alpha=0.35))
        a1.text(0.12, k - 0.6, rf"$\delta_{k}={d:.4f}$", fontsize=9, color=BLUE)
    a1.axvline(0, color=RUST, lw=1.5)
    a1.set(
        xlim=(-0.3, 0.6),
        ylim=(-6, 6),
        title=r"$\{0\}\times\mathbb{R}$ covered, total area $<\varepsilon/2$",
    )
    a1.spines[["top", "right"]].set_visible(False)
    es = np.logspace(-6, 0, 30)
    a2.loglog(es, [P.null_strip_cover(e, 60) for e in es], color=RUST, lw=2)
    a2.loglog(es, es, color=GREY, ls="--", lw=1)
    a2.set(xlabel=r"$\varepsilon$", ylabel="total area", title=r"area $=\varepsilon/2\to0$")
    a2.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-cone",
    node=NODE,
    caption="(IV, 8; 51)–(54): об'єм двома способами (задача 9). Конус радіуса r = 1 і висоти h = 2. Синім — горизонтальні перерізи A(z), круги площі S(z) = πr²(1 − z/h)²: V = ∫S(z)dz. Іржавим — вертикальні «стовпчики» над точками (x, y) основи, довжиною l(x, y) = h(1 − ρ/r): V = ∫∫l(x, y)dx dy. Обидва способи — теорема Фубіні — Фату для індикатора конуса на ℝ × ℝ × ℝ з мірою dx ⊗ dy ⊗ dz, згрупованою як (dx ⊗ dy) ⊗ dz чи dx ⊗ dy ⊗ (dz); відповідь πr²h/3.",
    kind="webp",
    fps=12,
)
def cone(rng: np.random.Generator) -> FuncAnimation:
    r, h = 1.0, 2.0
    t = np.linspace(0, 2 * np.pi, 60)
    fig = plt.figure(figsize=(6.6, 6.2))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 1)
    sticks = [
        (x, y)
        for x in np.linspace(-0.8, 0.8, 5)
        for y in np.linspace(-0.8, 0.8, 5)
        if np.hypot(x, y) < 0.95
    ]

    def update(fr):
        ax.clear()
        for ang in np.linspace(0, 2 * np.pi, 13)[:-1]:
            ax.plot([r * np.cos(ang), 0], [r * np.sin(ang), 0], [0, h], color=GREY, lw=0.6)
        ax.plot(r * np.cos(t), r * np.sin(t), 0 * t, color=GREY, lw=1)
        for z in np.linspace(0.2, 1.6, 5):
            rr = r * (1 - z / h)
            ax.plot(rr * np.cos(t), rr * np.sin(t), z + 0 * t, color=BLUE, lw=2)
        for x, y in sticks:
            ax.plot([x, x], [y, y], [0, h * (1 - np.hypot(x, y) / r)], color=RUST, lw=1.6)
        ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(0, 2))
        ax.set_box_aspect((1, 1, 1))
        ax.set_axis_off()
        ax.view_init(elev=18, azim=-60 + 6 * fr)
        ax.set_title(r"$V=\int S(z)\,dz=\iint l(x,y)\,dx\,dy=\pi r^2h/3$", fontsize=12)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-tensor-narrow",
    node=NODE,
    caption="Теорема 80: широка збіжність тензорних добутків. ρₙ = (1/n)Σδ_{k/n} → dx на [0, 1] (суми Рімана), νₙ = N(½, 1/n²) dy → δ_{½}. Добуток ρₙ ⊗ νₙ — n «вертикальних гаусових штрихів» з масою 1/n кожен (кольором — густина за y); він широко збігається до dx ⊗ δ_{½} — рівномірного розподілу маси на відрізку [0, 1] × {½} (праворуч). Похибка на пробній функції спадає як O(1/n) (тест `test_thm80_narrow_convergence_of_products`).",
)
def tensor_narrow(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 4, figsize=(15.0, 4.0), sharey=True)
    ys = np.linspace(0, 1, 300)
    for ax, n in zip(axes[:3], (4, 12, 40), strict=True):
        img = np.zeros((len(ys), 400))
        cols = (np.arange(n) / n * 399).astype(int)
        dens = n * np.exp(-(((ys - 0.5) * n) ** 2) / 2) / np.sqrt(2 * np.pi) / n
        for c in cols:
            img[:, c : c + 3] = dens[:, None]
        ax.imshow(img, extent=(0, 1, 0, 1), origin="lower", aspect="auto", cmap="Blues")
        ax.set(title=rf"$\rho_{{{n}}}\otimes\nu_{{{n}}}$", xlabel="$x$")
    axes[3].plot([0, 1], [0.5, 0.5], color=RUST, lw=4)
    axes[3].set(xlim=(0, 1), ylim=(0, 1), title=r"$dx\otimes\delta_{1/2}$", xlabel="$x$")
    axes[0].set_ylabel("$y$")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-weierstrass",
    node=NODE,
    caption="Наслідок теореми 80 і теорема 80₂ (Вейєрштрасс у ℝⁿ). Ліворуч: ядро Ландау Pₙ(x)Pₙ(y) при n = 24 — добуток одновимірних ядер (IV, 7; 31), многочлен ≥ 0; за теоремою 80 він широко збігається до δ в ℝ². Посередині: переріз y = 0 функції g(x, y) = (1 − 4(x² + y²))₊·cos 3x з компактним носієм (чорний) і многочленів Q = g ∗ (Pₙ ⊗ Pₙ) при n = 6, 24, 96 (степінь 2n за кожною змінною, формула (56)). Праворуч: max |Q − g| на компакті K = [−0.4, 0.4]² від n. Тут eₙ = n^0.45 — теорема 68 дозволяє будь-які eₙ → ∞ з eₙ/√n → 0; ширина ядра ~ 1/eₙ, тож збіжність повільна: доведення конструктивне, але не оптимальне.",
)
def weierstrass(rng: np.random.Generator) -> plt.Figure:
    from mathkit.core.narrow_convergence import landau_poly

    ts = np.linspace(-1, 1, 201)
    gx, gy = np.meshgrid(ts, ts, indexing="ij")

    def g_fn(x, y):
        return np.clip(1 - 4 * (x**2 + y**2), 0, None) * np.cos(3 * x)

    g = g_fn(gx, gy)
    fig, axes = plt.subplots(1, 3, figsize=(15.0, 4.6))
    n0 = 24
    w = landau_poly(ts, n0, n0**0.45)
    im0 = axes[0].imshow(np.outer(w, w).T, extent=(-1, 1, -1, 1), origin="lower", cmap="Oranges")
    axes[0].set_title(r"$P_{24}(x)P_{24}(y)$", fontsize=12)
    fig.colorbar(im0, ax=axes[0], shrink=0.8)
    xs = np.linspace(-0.8, 0.8, 81)
    axes[1].plot(xs, g_fn(xs, 0.0), color=INK, lw=2.2, label="$g(x,0)$")
    for n, col in ((6, GOLD), (24, BLUE), (96, RUST)):
        e = n**0.45
        q = [P.convolve_2d_direct(g, ts, n, e, x, 0.0) for x in xs]
        axes[1].plot(xs, q, color=col, lw=1.6, label=f"$Q$, $n={n}$")
    axes[1].legend(frameon=False, fontsize=10)
    axes[1].set(title="slice $y=0$", xlabel="$x$")
    k = np.linspace(-0.4, 0.4, 9)
    ns = np.array([4, 8, 16, 32, 64, 128, 256])
    errs = [
        max(abs(P.convolve_2d_direct(g, ts, n, n**0.45, x, y) - g_fn(x, y)) for x in k for y in k)
        for n in ns
    ]
    axes[2].loglog(ns, errs, "o-", color=RUST, lw=1.8)
    axes[2].set(xlabel="$n$", title=r"$\max_K|Q-g|$")
    for ax in axes[1:]:
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig
