"""Гл. II §12 — теорема про нерухому точку: контрприклади на умови, ітерація-стиск, параметр,
застосування (IFS, DEQ) і задачі (Кеплер, value iteration, PageRank, Пікар).
Павутинка для cos і сцена Manim — у an_02_topology.py / an_02_topology_manim.py."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np

from mathkit.core import fixed_point as fp
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.12"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


@figure(
    f"{NODE}-counterexamples",
    node=NODE,
    caption="Кожна умова теореми Банаха потрібна. (1) k = 1: тотожне відображення має всі точки нерухомими, зсув x ↦ x + 1 — жодної. (2) Стала k < 1 має бути рівномірною: f(x) = x + 1/x на [1, +∞[ зменшує відстані (|f′| = 1 − 1/x² < 1), але sup|f′| = 1, і орбіта тікає на нескінченність, x_n ≈ √(2n). (3) Повнота: x ↦ x/2 стискає ]0, 1], але орбіта прямує до 0 ∉ ]0, 1].",
)
def counterexamples(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.2))
    ax = axs[0]
    x = np.linspace(-2, 2, 10)
    ax.plot(x, x, color=BLUE, lw=2, label="$f = \\mathrm{id}$: усі нерухомі")
    ax.plot(x, x + 1, color=RUST, lw=2, label="$f(x) = x + 1$: жодної")
    ax.plot(x, x, color=FAINT, ls=":", lw=1)
    ax.set(title="$k = 1$", xlabel="$x$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    ax = axs[1]
    xs = fp.orbit(lambda t: t + 1 / t, 1.0, 400)
    ns = np.arange(len(xs))
    ax.plot(ns, xs, color=BLUE, lw=2, label="$x_n$, $x_{n+1} = x_n + 1/x_n$")
    ax.plot(ns, np.sqrt(2 * ns + 1), color=RUST, ls="--", lw=1.2, label="$\\sqrt{2n + 1}$")
    ax.set(title="$d(fx, fy) < d(x, y)$, але $\\sup k = 1$", xlabel="$n$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    ax = axs[2]
    xs = fp.orbit(lambda t: t / 2, 1.0, 12)
    ax.plot(range(len(xs)), xs, "o-", color=BLUE, ms=4)
    ax.axhline(0, color=RUST, lw=2)
    ax.text(6, 0.05, "$0 \\notin\\ ]0, 1]$", color=RUST)
    ax.set(title="$E = ]0, 1]$ неповний, $f(x) = x/2$", xlabel="$n$", ylim=(-0.08, 1.05))
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-iterate-contraction",
    node=NODE,
    caption="Зауваження 2°: досить, щоб стиском була якась ітерація f_p. На всій ℝ cos не стиск: |cos′| = |sin| досягає 1. Але |(cos∘cos)′(x)| = |sin(cos x)|·|sin x| ≤ 0,461 (ліворуч). Тож cos∘cos — стиск, і cos має на ℝ єдину нерухому точку x* ≈ 0,7391. Праворуч: орбіти cos з дуже різних стартів (−40, 3, 25) за кілька кроків потрапляють у [cos 1, 1] і далі збігаються до x*.",
)
def iterate_contraction(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    ax = axs[0]
    x = np.linspace(-2 * math.pi, 2 * math.pi, 2000)
    ax.plot(x, np.abs(np.sin(x)), color=RUST, lw=1.6, label="$|\\cos'(x)| = |\\sin x|$")
    ax.plot(
        x,
        np.abs(np.sin(np.cos(x)) * np.sin(x)),
        color=BLUE,
        lw=2,
        label="$|(\\cos\\circ\\cos)'(x)|$",
    )
    ax.axhline(1, color=FAINT, ls=":")
    ax.axhline(fp.coscos_contraction_constant(), color=BLUE, ls="--", lw=1)
    ax.text(-6.2, 0.5, "$\\approx 0.461$", color=BLUE)
    ax.set(xlabel="$x$", ylim=(0, 1.15))
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    _spines(ax)
    ax = axs[1]
    for x0, col in ((-40.0, BLUE), (3.0, GREEN), (25.0, RUST)):
        xs = fp.orbit(math.cos, x0, 25)
        ax.semilogy(
            range(1, 26),
            [abs(v - fp.DOTTIE) + 1e-17 for v in xs[1:]],
            "o-",
            color=col,
            ms=3,
            label=f"$x_0 = {x0:g}$",
        )
    ax.set(xlabel="$n$", ylabel="$|x_n - x^*|$")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-parameter",
    node=NODE,
    caption="Теорема 46₂: якщо f(x, λ) — стиск по x зі сталою k, не залежною від λ, і неперервна по λ, то нерухома точка a_λ неперервно залежить від λ. Ліворуч: f_λ(x) = λ + ½cos x; графіки f_λ для кількох λ перетинають діагональ у точках a_λ, а крива λ ↦ a_λ неперервна. Нахил ≤ 1/(1 − k) = 2 — оцінка (II, 12; 8). Праворуч: шар deep equilibrium z* = tanh(Wz* + Ux), ‖W‖₂ < 1. Його вихід z*(x) — неперервна функція входу x, саме за теоремою 46₂.",
)
def parameter(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.4))
    ax = axs[0]
    x = np.linspace(-3, 3, 400)
    ax.plot(x, x, color=FAINT, ls=":")
    for lam, col in ((-1.0, BLUE), (0.0, GREEN), (1.0, RUST)):
        ax.plot(x, lam + 0.5 * np.cos(x), color=col, lw=1.4, label=f"$f_{{{lam:g}}}$")
        a = fp.param_fixed_point(lam)
        ax.plot(a, a, "o", color=col)
    lams = np.linspace(-2.5, 2.5, 200)
    ax.plot(
        lams,
        [fp.param_fixed_point(lam) for lam in lams],
        color=INK,
        lw=2.2,
        label="$\\lambda \\mapsto a_\\lambda$",
    )
    ax.set(xlim=(-3, 3), ylim=(-3, 3), aspect="equal", xlabel="$x$ / $\\lambda$")
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    _spines(ax)
    ax = axs[1]
    w = np.array([[0.3, -0.4], [0.2, 0.5]])
    u = np.array([[1.0], [0.5]])
    xs = np.linspace(-3, 3, 200)
    zs = np.array([fp.deq_fixed_point(np.array([t]), w, u) for t in xs])
    ax.plot(xs, zs[:, 0], color=BLUE, lw=2, label="$z^*_1(x)$")
    ax.plot(xs, zs[:, 1], color=RUST, lw=2, label="$z^*_2(x)$")
    ax.set(xlabel="вхід $x$", title=f"DEQ: $\\|W\\|_2 = {np.linalg.norm(w, 2):.2f} < 1$")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-ifs",
    node=NODE,
    caption="Фрактал як нерухома точка. Оператор Гатчінсона H(A) = ⋃ (A + v_i)/2 (v_i — вершини трикутника) стискає вдвічі в метриці Гаусдорфа на просторі непорожніх компактів площини. Цей простір повний. За теоремою Банаха H має єдину нерухому точку — трикутник Серпінського, і ітерації з будь-якого компакта (тут — трьох вершин) збігаються до нього. Відстань Гаусдорфа між сусідніми ітераціями ділиться навпіл.",
)
def ifs(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(14, 3.6))
    sets = fp.orbit(fp.hutchinson, fp.SIERPINSKI.copy(), 7)
    for ax, k in zip(axs[:3], (1, 3, 7), strict=True):
        pts = sets[k]
        ax.plot(pts[:, 0], pts[:, 1], ".", color=BLUE, ms=max(0.6, 6 / (k + 1)))
        ax.set(
            aspect="equal",
            xticks=[],
            yticks=[],
            title=f"$H^{{{k}}}(A_0)$: {len(np.unique(pts.round(12), axis=0))} точок",
        )
        for s in ("top", "right", "left", "bottom"):
            ax.spines[s].set_visible(False)
    ax = axs[3]
    dists = [fp.hausdorff(a, b) for a, b in itertools.pairwise(sets)]
    ax.semilogy(range(len(dists)), dists, "o-", color=RUST)
    ax.set(xlabel="$n$", title="$d_H(H^n A_0, H^{n+1} A_0)$")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-kepler",
    node=NODE,
    caption="Задача 2: рівняння Кеплера E = M + e·sin E як стиск зі сталою e. Ліворуч — павутинка для M = 1, e = 0,5. Праворуч — похибка для e = 0,2; 0,5; 0,9 і апріорні оцінки (пунктир). Що ближче e до 1 (витягнута орбіта), то повільніше: потрібна кількість кроків росте як 1/ln(1/e). Бісекція з §02.10 від e не залежить, а метод Ньютона збігається квадратично.",
)
def kepler(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.4))
    ax = axs[0]
    m, e = 1.0, 0.5
    f = fp.kepler_map(m, e)
    x = np.linspace(0.8, 1.8, 300)
    ax.plot(x, [f(t) for t in x], color=BLUE, lw=2, label="$M + e\\sin E$")
    ax.plot(x, x, color=FAINT, ls="--")
    xs = fp.orbit(f, m, 8)
    px, py = [xs[0]], [xs[0]]
    for a, b in itertools.pairwise(xs):
        px += [a, b]
        py += [b, b]
    ax.plot(px, py, color=RUST, lw=1)
    ax.set(xlabel="$E$", aspect="equal", xlim=(0.8, 1.8), ylim=(0.8, 1.8))
    ax.legend(frameon=False, loc="upper left")
    _spines(ax)
    ax = axs[1]
    for e, col in ((0.2, GREEN), (0.5, BLUE), (0.9, RUST)):
        f = fp.kepler_map(m, e)
        star = fp.solve(f, m, k=e, tol=1e-15).x
        xs = fp.orbit(f, m, 60)
        d01 = abs(xs[1] - xs[0])
        ns = np.arange(61)
        ax.semilogy(ns, [abs(v - star) + 1e-17 for v in xs], color=col, lw=1.8, label=f"$e = {e}$")
        ax.semilogy(ns, fp.a_priori_bound(e, d01, ns), color=col, ls=":", lw=1)
    ax.set(xlabel="$n$", ylabel="$|E_n - E|$", ylim=(1e-16, 10))
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-value-iteration",
    node=NODE,
    caption="Задача 3: value iteration. Оператор Беллмана T — γ-стиск у sup-нормі на ℝ^S. Тож V_{n+1} = T V_n з будь-якого старту збігається до єдиної V* (рівняння Беллмана V* = T V*). Ліворуч — значення трьох станів при γ = 0,9 прямують до (8,1; 9; 10). Праворуч — похибка ‖V_n − V*‖_∞ і апріорна оцінка γⁿ/(1 − γ)·‖V₁ − V₀‖: вона гарантує 10⁻⁶ за 153 кроки, при γ = 0,99 — уже за 1604.",
)
def value_iteration(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    gamma = 0.9
    vs = np.array(fp.value_iteration(gamma, 120))
    vstar = fp.toy_mdp_values(gamma)
    ax = axs[0]
    for s, col in zip(range(3), (BLUE, GREEN, RUST), strict=True):
        ax.plot(vs[:, s], color=col, lw=2, label=f"$V_n(s_{s})$")
        ax.axhline(vstar[s], color=col, ls=":", lw=1)
    ax.set(xlabel="$n$")
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    ns = np.arange(len(vs))
    for g, col in ((0.5, GREEN), (0.9, BLUE), (0.99, RUST)):
        vv = np.array(fp.value_iteration(g, 120))
        vs_ = fp.toy_mdp_values(g)
        ax.semilogy(
            ns, np.max(np.abs(vv - vs_), axis=1) + 1e-17, color=col, lw=2, label=f"$\\gamma = {g}$"
        )
        ax.semilogy(ns, fp.a_priori_bound(g, 1.0, ns), color=col, ls=":", lw=1)
    ax.set(xlabel="$n$", ylabel="$\\|V_n - V^*\\|_\\infty$", ylim=(1e-12, 1e3))
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-pagerank",
    node=NODE,
    caption="Задача 4: PageRank як нерухома точка. Крок r ↦ 0,85·Pᵀr + 0,15/N — стиск зі сталою 0,85 в ‖·‖₁ на симплексі ймовірностей. Тож ранг існує, єдиний і знаходиться степеневими ітераціями. Ліворуч — граф з 5 сторінок, розмір вузла пропорційний рангу. Праворуч — збіжність ітерацій з рівномірного старту.",
)
def pagerank(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.4))
    r = fp.pagerank()
    pos = np.array([[0, 0], [1.2, 0.9], [1.6, -0.4], [0.6, -1.4], [-1.0, -1.0]])
    ax = axs[0]
    for a, b in fp.PAGERANK_EDGES:
        ax.annotate(
            "",
            xy=pos[b],
            xytext=pos[a],
            arrowprops={
                "arrowstyle": "-|>",
                "color": FAINT,
                "lw": 1.2,
                "shrinkA": 14,
                "shrinkB": 16,
            },
        )
    for i, (x, y) in enumerate(pos):
        ax.scatter(x, y, s=4000 * r[i], color=BLUE, alpha=0.6, zorder=3)
        ax.text(x, y, f"{i}\n{r[i]:.3f}", ha="center", va="center", fontsize=9, zorder=4)
    ax.set(xlim=(-1.7, 2.2), ylim=(-1.9, 1.5), aspect="equal")
    ax.axis("off")
    ax = axs[1]
    rs = np.array(fp.orbit(fp.google_step, np.full(5, 0.2), 40))
    for i, col in zip(range(5), (BLUE, RUST, GREEN, PURPLE, GOLD), strict=True):
        ax.plot(rs[:, i], color=col, lw=1.8, label=f"сторінка {i}")
    ax.set(xlabel="ітерація", ylabel="ранг")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-picard",
    node=NODE,
    caption="Задача 5: ітерації Пікара для y′ = y, y(0) = 1 на [0, 2]. Оператор (Φy)(t) = 1 + ∫₀ᵗ y має в sup-нормі сталу Ліпшиця T = 2 і стиском не є. Але Φⁿ має сталу Tⁿ/n!, і вже Φ⁴ — стиск (16/24 = 2/3 < 1). За зауваженням 2° розв'язок існує, єдиний і є границею ітерацій. Ліворуч — ітерації Φⁿ(1), многочлени Тейлора, що прямують до e^t. Праворуч — Tⁿ/n! (стовпчики) і похибка sup|e^t − Φⁿ(1)|.",
)
def picard(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    t = np.linspace(0, 2, 400)
    ax = axs[0]
    ax.plot(t, np.exp(t), color=INK, lw=2.4, label="$e^t$")
    for n, col in zip((0, 1, 2, 4, 6), (FAINT, BLUE, GREEN, PURPLE, RUST), strict=True):
        ax.plot(t, fp.picard_taylor(n, t), color=col, lw=1.5, label=f"$\\Phi^{{{n}}}(1)$")
    ax.set(xlabel="$t$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    ax = axs[1]
    ns = np.arange(1, 13)
    ax.bar(
        ns,
        [fp.picard_iterate_lipschitz(2.0, int(n)) for n in ns],
        color=BLUE,
        alpha=0.4,
        label="$T^n/n!$",
    )
    ax.axhline(1, color=RUST, ls="--", lw=1)
    errs = [np.max(np.abs(np.exp(t) - fp.picard_taylor(int(n), t))) for n in ns]
    ax.semilogy(ns, errs, "o-", color=RUST, label="$\\sup|e^t - \\Phi^n(1)|$")
    ax.set(xlabel="$n$", yscale="log")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig
