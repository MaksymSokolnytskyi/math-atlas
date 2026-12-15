"""Гл. II §8 — неперервні функції на компактах: екстремуми (теорема 29) і контрприклади, відстань до
множини, Д'Аламбер, напівнеперервність, рівномірна неперервність, Гельдер; застосування й задачі."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Rectangle
from numpy.polynomial import Polynomial

from mathkit.core import compact_functions as F
from mathkit.figures import figure
from mathkit.figures.analysis.an_02_topology_open_closed import _bare
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.08"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


@figure(
    f"{NODE}-extrema",
    node=NODE,
    caption="Теорема 29 і контрприклад на кожну умову. (1) Неперервна на компакті [0, 3] — максимум і мінімум досягаються. (2) arctan неперервна й обмежена на некомпактній ℝ, але sup = π/2 не досягається. (3) f(x) = x на ]0, 1[ (обмежена, але не замкнена множина) — ні max, ні min. (4) 1/x на ]0, 1] і f(0) = 0: компакт [0, 1], скінченна в кожній точці, але розривна — і необмежена.",
)
def extrema(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(14, 3.4))
    ax = axs[0]
    x = np.linspace(0, 3, 600)
    y = np.sin(2 * x) + 0.4 * x
    ax.plot(x, y, color=BLUE, lw=2)
    i, j = y.argmax(), y.argmin()
    ax.plot(x[i], y[i], "o", color=RUST)
    ax.plot(x[j], y[j], "o", color=GREEN)
    ax.text(x[i], y[i] + 0.12, "max", color=RUST, ha="center")
    ax.text(x[j], y[j] - 0.3, "min", color=GREEN, ha="center")
    ax.set(title="$[0, 3]$: досягаються", ylim=(-0.8, 2.0))
    ax = axs[1]
    x = np.linspace(-12, 12, 600)
    ax.plot(x, np.arctan(x), color=BLUE, lw=2)
    ax.axhline(math.pi / 2, color=RUST, ls="--", lw=1)
    ax.text(-11, math.pi / 2 + 0.1, "$\\sup = \\pi/2$ — не досягається", color=RUST, fontsize=8)
    ax.set(title="$\\arctan$ на $\\mathbb{R}$", ylim=(-1.9, 2.1))
    ax = axs[2]
    x = np.linspace(0.001, 0.999, 100)
    ax.plot(x, x, color=BLUE, lw=2)
    ax.plot([0, 1], [0, 1], "o", mfc="white", mec=BLUE)
    ax.set(title="$x$ на $]0, 1[$", xlim=(-0.1, 1.1), ylim=(-0.1, 1.1))
    ax = axs[3]
    x = np.linspace(0.02, 1, 400)
    ax.plot(x, 1 / x, color=BLUE, lw=2)
    ax.plot(0, 0, "o", color=BLUE)
    ax.set(title="$1/x$, $f(0) = 0$ на $[0, 1]$", ylim=(-2, 50))
    for a in axs:
        _spines(a)
    fig.tight_layout()
    return fig


def _bump2(x, y):
    return np.exp(-((x - 0.6) ** 2 + (y + 0.2) ** 2) * 1.5) + 0.7 * np.exp(
        -((x + 0.9) ** 2 + (y - 0.7) ** 2) * 3
    )


@figure(
    f"{NODE}-max-anim",
    node=NODE,
    kind="webp",
    fps=2,
    caption="Друге доведення теореми 29: M = sup f, M_n ↑ M, F_n = {x : M_n ≤ f(x) ≤ M}. Множини F_n непорожні (бо M_n < sup), замкнені (прообраз [M_n, M]) і спадні. У компакті їх перетин непорожній, а він складається з точок, де f = M. На кадрах F_n стискаються до точки максимуму; другий горб відпадає, щойно M_n перевищує його висоту.",
)
def max_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(6, 5.2))
    g = np.linspace(-2, 2, 300)
    X, Y = np.meshgrid(g, g)
    Z = _bump2(X, Y)
    M = float(Z.max())
    cs = ax.contour(X, Y, Z, levels=12, colors=[FAINT], linewidths=0.6)
    cs.set_rasterized(True)
    levels = M - np.geomspace(0.9, 0.003, 14)
    holder = {"c": None}
    txt = ax.text(-1.9, 2.1, "")
    k = np.unravel_index(Z.argmax(), Z.shape)
    ax.plot(X[k], Y[k], "+", color=INK, ms=12)
    ax.set(xlim=(-2, 2), ylim=(-2, 2.3), aspect="equal", xticks=[], yticks=[])

    def update(i):
        if holder["c"] is not None:
            holder["c"].remove()
        holder["c"] = ax.contourf(X, Y, Z, levels=[levels[i], M + 1], colors=[RUST], alpha=0.35)
        holder["c"].set_rasterized(True)
        txt.set_text(
            f"$F_{{{i}}} = \\{{f \\geq M_{{{i}}}\\}}$,  $M - M_{{{i}}} = {M - levels[i]:.3f}$"
        )
        return (txt,)

    return FuncAnimation(fig, update, frames=len(levels), blit=False)


@figure(
    f"{NODE}-distance-function",
    node=NODE,
    caption="Відстань до замкненої множини a ↦ d(a, F): F — дуга параболи, відрізок і точка (чорні). За (II, 8; 1) функція 1-ліпшицева: лінії рівня ніде не згущуються більше, ніж у евклідової відстані до точки. d(a, F) = 0 рівно на F. Стрілки — найближчі точки: у ℝ² вони існують, бо замкнені кулі компактні. Уздовж «хребта» (сірий) найближчих точок дві — там d не диференційовна. Це і є signed distance function графіки й робототехніки.",
)
def distance_function(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7, 5.6))
    t = np.linspace(-1.2, 0.6, 300)
    par = np.c_[t, t**2 - 0.8]
    seg = np.c_[np.linspace(0.6, 1.8, 200), np.full(200, 0.9)]
    pts = np.r_[par, seg, [[1.5, -0.6]]]
    g = np.linspace(-2, 2.4, 260)
    X, Y = np.meshgrid(g, g - 0.2)
    D = F.dist_to_points(np.c_[X.ravel(), Y.ravel()], pts).reshape(X.shape)
    cf = ax.contourf(X, Y, D, levels=20, cmap="Blues_r", alpha=0.8)
    cf.set_rasterized(True)
    cs = ax.contour(X, Y, D, levels=np.arange(0.2, 2.5, 0.2), colors="white", linewidths=0.6)
    cs.set_rasterized(True)
    ax.plot(par[:, 0], par[:, 1], color=INK, lw=2.5)
    ax.plot(seg[:, 0], seg[:, 1], color=INK, lw=2.5)
    ax.plot(1.5, -0.6, "o", color=INK)
    for a in ((-1.5, 1.3), (0.3, 0.2), (2.1, -1.5), (1.0, 1.9)):
        d = np.linalg.norm(pts - np.array(a), axis=1)
        c = pts[d.argmin()]
        ax.annotate("", c, a, arrowprops=dict(arrowstyle="->", color=RUST, lw=1.4))
        ax.plot(*a, "o", color=RUST, ms=4)
    fig.colorbar(cf, ax=ax, shrink=0.8, label="$d(a, F)$")
    _bare(ax, ((-2, 2.4), (-2.2, 2.2)))
    return fig


@figure(
    f"{NODE}-dalembert",
    node=NODE,
    caption="Теорема 30 (Д'Аламбер) для P(z) = z³ − 3z + 3. Ліворуч — |P| на комплексній площині (темніше — менше), корені — білі хрестики. У z₀ = 1 маємо P'(1) = 0: на дійсній осі це мінімум |P| (= 1), але не на ℂ. Доведення Шварца дає напрям спуску: P(z) = 1 + 3(z − 1)² + (z − 1)³, тож k = 2 і крок іде вздовж уявної осі. Руда ламана — повторені кроки, що збігаються до кореня 1,052 + 0,565i. Праворуч — w = P(z) при z на колі Γ радіуса ρ навколо z₀: головний член 1 + 3(z − 1)² обходить коло радіуса 3ρ² навколо P(z₀) = 1 (двічі, бо k = 2) і перетинає відрізок [0, P(z₀)].",
)
def dalembert(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 5.2))
    co = [3, -3, 0, 1]
    p = Polynomial(co)
    ax = axs[0]
    g = np.linspace(-3, 2.5, 400)
    X, Y = np.meshgrid(g, np.linspace(-2, 2, 300))
    Z = np.abs(p(X + 1j * Y))
    cf = ax.contourf(X, Y, np.log10(Z + 1e-3), levels=30, cmap="viridis")
    cf.set_rasterized(True)
    for r in p.roots():
        ax.plot(r.real, r.imag, "x", color="white", ms=9, mew=2)
    path = np.array(F.descent_path(co, 1.0, 10))
    ax.plot(path.real, path.imag, "o-", color=RUST, ms=4, lw=1.5)
    ax.text(1.05, -0.25, "$z_0 = 1$", color="white")
    ax.set(xlabel="Re $z$", ylabel="Im $z$", aspect="equal")
    ax = axs[1]
    rho = 0.4
    th = np.linspace(0, 2 * np.pi, 600)
    z = 1 + rho * np.exp(1j * th)
    main = 1 + 3 * (z - 1) ** 2
    ax.plot(main.real, main.imag, color=BLUE, lw=1.5, ls="--", label="$P(z_0) + c_k(z - z_0)^k$")
    w = p(z)
    ax.plot(w.real, w.imag, color=RUST, lw=1.8, label="$P(z)$, $z \\in \\Gamma$")
    ax.add_patch(Circle((0, 0), 1, fc="none", ec=FAINT, ls=":"))
    ax.plot([0, 1], [0, 0], color=INK, lw=2)
    ax.plot(0, 0, "o", color=INK)
    ax.plot(1, 0, "o", color=BLUE)
    ax.text(1.02, 0.05, "$P(z_0) = 1$")
    ax.text(-0.05, -0.12, "$0$")
    ax.text(-0.95, 0.75, "$|w| = \\mu = 1$", color="#999999", fontsize=9)
    ax.legend(frameon=False, fontsize=9, loc="lower left")
    ax.set(xlabel="Re $w$", ylabel="Im $w$", aspect="equal", xlim=(-1.2, 1.8), ylim=(-1.2, 1.2))
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-semicontinuity",
    node=NODE,
    caption="Теорема 30₂. Ліворуч: f напівнеперервна зверху — у точці стрибка береться верхнє значення (суцільна точка), і максимум на [0, 2] досягається саме там. Праворуч: та сама функція, але в стрибку взято нижнє значення — вона напівнеперервна знизу, sup = 1 не досягається. Напівнеперервна зверху функція — це рівно та, в якої множини {f ≥ c} замкнені.",
)
def semicontinuity(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.6))
    for ax, top in zip(axs, (True, False), strict=True):
        x1 = np.linspace(0, 1, 100)
        x2 = np.linspace(1, 2, 100)
        ax.plot(x1, 0.4 + 0.6 * x1, color=BLUE, lw=2)
        ax.plot(x2, 0.5 - 0.3 * (x2 - 1), color=BLUE, lw=2)
        ax.plot(1, 1.0, "o", color=BLUE if top else "white", mec=BLUE, ms=7)
        ax.plot(1, 0.5, "o", color="white" if top else BLUE, mec=BLUE, ms=7)
        if top:
            ax.annotate(
                "max",
                (1, 1.0),
                (1.3, 1.1),
                arrowprops=dict(arrowstyle="->", color=RUST),
                color=RUST,
            )
            ax.set_title("напівнеперервна зверху: max досягається")
        else:
            ax.axhline(1, color=RUST, ls="--", lw=0.8)
            ax.text(1.3, 1.04, "$\\sup = 1$ не досягається", color=RUST)
            ax.set_title("напівнеперервна знизу: max немає")
        ax.set(ylim=(0, 1.3))
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-uniform-continuity",
    node=NODE,
    caption="Рівномірна неперервність (II, 8; 7): одне η на всю множину. Ліворуч — x² і прямокутники «η × ε» при ε = 3: щоб зміна f не перевищила ε, біля x потрібне η ≈ ε/(2x), і на ℝ спільного η немає. На компакті [0, R] воно є (теорема 31), але залежить від R: η = R − √(R² − ε). Праворуч — √x: η = ε² годиться всюди на [0, +∞[, бо √x гельдерова порядку 1/2.",
)
def uniform_continuity(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.6))
    ax = axs[0]
    x = np.linspace(0, 5, 400)
    ax.plot(x, x**2, color=BLUE, lw=2)
    eps = 3.0
    for a in (0.5, 1.5, 2.5, 3.5, 4.5):
        eta = math.sqrt(a * a + eps) - a
        ax.add_patch(Rectangle((a, a * a), eta, eps, fc=RUST, alpha=0.3, ec=RUST))
        ax.text(
            a + eta / 2,
            a * a + eps + 0.4,
            f"$\\eta = {eta:.2f}$",
            ha="center",
            fontsize=8,
            color=RUST,
        )
    ax.set(xlabel="$x$", title="$x^2$, $\\varepsilon = 3$: $\\eta \\to 0$")
    _spines(ax)
    ax = axs[1]
    x = np.linspace(0, 5, 400)
    ax.plot(x, np.sqrt(x), color=BLUE, lw=2)
    eps = 0.5
    for a in (0.0, 1.0, 2.5, 4.0):
        ax.add_patch(Rectangle((a, math.sqrt(a)), eps**2, eps, fc=GREEN, alpha=0.3, ec=GREEN))
    ax.text(2.6, 0.7, "$\\eta = \\varepsilon^2 = 0.25$ всюди", color=GREEN)
    ax.set(xlabel="$x$", title="$\\sqrt{x}$, $\\varepsilon = 0.5$", ylim=(0, 2.8))
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-holder",
    node=NODE,
    caption="Задача 4: f(x) = 1/|ln x|, f(0) = 0 — неперервна на компакті [0, 1/2], отже, рівномірно неперервна, але не гельдерова жодного порядку. Логарифмічна шкала по x: оцінка f(x) ≤ 10·x^0,1 виконується аж до x ≈ 7,7·10⁻²⁹, а лівіше ламається — x^α прямує до нуля швидше, ніж будь-яка степінь 1/|ln x|. Для α = 1/2, k = 1 оцінка не виконується ніде.",
)
def holder(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(9, 4.4))
    x = np.geomspace(1e-40, 0.5, 2000)
    ax.plot(x, F.inv_log(x), color=BLUE, lw=2, label="$1/|\\ln x|$")
    ax.plot(x, 10 * x**0.1, color=RUST, lw=1.6, label="$10\\, x^{0.1}$")
    ax.plot(x, x**0.5, color=GREEN, lw=1.4, ls="--", label="$x^{1/2}$")
    xv = F.holder_violation(0.1, 10)
    ax.axvline(xv, color=FAINT, ls=":")
    ax.text(xv * 3, 3, f"$x \\approx {xv:.1e}$", fontsize=9)
    ax.set(xscale="log", yscale="log", ylim=(1e-4, 30), xlabel="$x$")
    ax.legend(frameon=False, loc="upper left")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-problem-parabola",
    node=NODE,
    caption="Задача 1: найближча до a = (3, 0) точка параболи y = x² — c = (1, 1), d = √5. Коло радіуса √5 навколо a дотикається параболи в c і не має з нею інших спільних точок. Існування c гарантує компактність F ∩ B'(a, d + 1) (аргумент Шварца на с. 83).",
)
def problem_parabola(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6, 5.2))
    t = np.linspace(-2, 2.3, 400)
    ax.plot(t, t**2, color=BLUE, lw=2)
    x, y, d = F.nearest_on_parabola((3.0, 0.0))
    ax.add_patch(Circle((3, 0), d, fc="none", ec=RUST, lw=1.2))
    ax.add_patch(Circle((3, 0), d + 1, fc=GOLD, alpha=0.08, ec=GOLD, ls="--"))
    ax.plot([3, x], [0, y], color=RUST, lw=1.5)
    ax.plot(3, 0, "o", color=INK)
    ax.plot(x, y, "o", color=RUST)
    ax.text(3.1, -0.3, "$a = (3, 0)$")
    ax.text(x - 0.6, y + 0.15, "$c = (1, 1)$", color=RUST)
    ax.text(2.0, 0.65, "$\\sqrt{5}$", color=RUST)
    ax.text(4.2, 2.6, "$B'(a, d + 1)$", color=GOLD, fontsize=9)
    ax.axhline(0, color=FAINT, lw=0.5)
    ax.axvline(0, color=FAINT, lw=0.5)
    _bare(ax, ((-2, 6.5), (-3.4, 4.2)))
    return fig


@figure(
    f"{NODE}-problem-hyperbola",
    node=NODE,
    caption="Задача 5. Ліворуч: замкнені F₁ = гіпербола xy = 4 і F₂ = вісь Ox не перетинаються, але d(F₁, F₂) = inf 4/x = 0 і не досягається — жодна з них не компактна. Праворуч: F₁ — одиничний круг (компакт), F₂ — гіпербола: d = 2√2 − 1 ≈ 1,83 > 0, досягається на (√2/2, √2/2) і (2, 2).",
)
def problem_hyperbola(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
    x = np.linspace(0.6, 12, 400)
    ax = axs[0]
    ax.plot(x, 4 / x, color=BLUE, lw=2)
    ax.plot(-x, -4 / x, color=BLUE, lw=2)
    ax.axhline(0, color=RUST, lw=2)
    for xx in (3, 6, 10):
        ax.plot([xx, xx], [0, 4 / xx], color=GOLD, lw=1.2)
        ax.text(xx + 0.2, 2 / xx, f"${4 / xx:.2f}$", fontsize=8, color=GOLD)
    ax.set(xlim=(-12, 12), ylim=(-6, 6), title="$d = 0$, не досягається")
    _spines(ax)
    ax = axs[1]
    ax.add_patch(Circle((0, 0), 1, fc=GREEN, alpha=0.2, ec=GREEN, lw=1.5))
    x = np.linspace(0.5, 8, 300)
    ax.plot(x, 4 / x, color=BLUE, lw=2)
    s = math.sqrt(2) / 2
    ax.plot([s, 2], [s, 2], color=RUST, lw=2)
    ax.plot([s, 2], [s, 2], "o", color=RUST, ms=4)
    ax.text(1.5, 1.1, "$2\\sqrt{2} - 1$", color=RUST)
    ax.set(aspect="equal", xlim=(-1.5, 6), ylim=(-1.5, 6), title="компакт і замкнена: $d > 0$")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-approximation",
    node=NODE,
    caption="Застосування: наближення на компакті. Кусково-лінійна інтерполяція з n вузлами — це рівно одношарова ReLU-мережа з n нейронами. Похибка не більша за модуль неперервності ω(1/n), а скінченність ω(h) → 0 на компакті — це теорема 31. Для √x на [0, 1]: ω(h) = √h, і похибка справді спадає як n^(−1/2) (праворуч, log-log) — повільно через особливість у нулі, де √x не ліпшицева.",
)
def approximation(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.4))
    ax = axs[0]
    x = np.linspace(0, 1, 800)
    ax.plot(x, np.sqrt(x), color=BLUE, lw=2, label="$\\sqrt{x}$")
    nodes = np.linspace(0, 1, 6)
    ax.plot(nodes, np.sqrt(nodes), "o-", color=RUST, lw=1.4, ms=4, label="$L_5$ (5 нейронів ReLU)")
    ax.legend(frameon=False)
    ax.set(xlabel="$x$")
    _spines(ax)
    ax = axs[1]
    ns = np.unique(np.geomspace(2, 2000, 25).astype(int))
    err = [F.pl_interpolation_error(np.sqrt, 0, 1, int(n)) for n in ns]
    ax.plot(ns, err, "o", color=RUST, ms=4, label="$\\sup|f - L_n f|$")
    ax.plot(ns, np.sqrt(1 / ns), color=BLUE, lw=1.6, label="$\\omega(1/n) = n^{-1/2}$")
    ax.set(xscale="log", yscale="log", xlabel="$n$")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig
