"""Гл. IV §1 Шварца — інтеграл Рімана на прямій: ступінчасті функції й подрібнення, верхній
інтеграл, Діріхле проти Тома, векторнозначний інтеграл, правильні функції як рівномірні границі
ступінчастих, sin(1/x), суми Коші — Рімана, середнє значення."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle

from mathkit.core import riemann as R
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.01"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _draw_step(ax, f: R.Step, color, lw=2.0, label=None, alpha=1.0):
    for k, (a, b, v) in enumerate(zip(f.cuts[:-1], f.cuts[1:], f.vals, strict=True)):
        ax.plot(
            [float(a), float(b)],
            [float(v), float(v)],
            color=color,
            lw=lw,
            alpha=alpha,
            label=label if k == 0 else None,
        )
        ax.plot(
            [float(a), float(b)],
            [float(v), float(v)],
            "o",
            color=color,
            mfc="white",
            ms=4,
            alpha=alpha,
        )


@figure(
    f"{NODE}-steps",
    node=NODE,
    caption="Теорема 1. Ступінчасті f і g мають свої допустимі розбиття Δ′ і Δ″ (риски внизу). Їхнє об'єднання Δ — спільне подрібнення, на якому обидві функції, а отже й f + g, сталі на кожному інтервалі. Інтеграл (IV, 1; 4) — сума площ зі знаком — від подрібнення не змінюється (IV, 1; 5). Значення в самих точкам розбиття (кружки) на інтеграл не впливають.",
)
def steps(rng: np.random.Generator) -> plt.Figure:
    f = R.step([0, 1, 2.5, 4], [1.0, -0.5, 2.0])
    g = R.step([0.5, 2, 3, 5], [0.8, 1.5, -1.0])
    s = R.add(f, g)
    fig, axes = plt.subplots(3, 1, figsize=(8, 6.4), sharex=True)
    for ax, h, col, lab in zip(
        axes, (f, g, s), (BLUE, GREEN, RUST), ("f", "g", "f + g"), strict=True
    ):
        for a, b, v in zip(h.cuts[:-1], h.cuts[1:], h.vals, strict=True):
            ax.add_patch(
                Rectangle((float(a), 0), float(b - a), float(v), color=col, alpha=0.18, lw=0)
            )
        _draw_step(ax, h, col, label=lab)
        for c in h.cuts:
            ax.plot([float(c)], [-1.9], "|", color=col, ms=12, mew=2)
        ax.axhline(0, color="#bbbbbb", lw=0.8)
        ax.text(
            5.1, 1.6, f"∫{lab} = {float(R.integral(h)):.2f}", color=col, fontsize=11, ha="right"
        )
        ax.set(ylim=(-2.1, 3.6), xlim=(-0.5, 5.6))
        ax.legend(frameon=False, loc="upper left")
        _spines(ax)
    axes[-1].set_xlabel("x")
    fig.tight_layout()
    return fig


def _bump(x):
    return np.where(
        (x > 0) & (x < 3),
        np.sin(np.pi * np.clip(x, 0, 3) / 3) ** 2 * (1 + 0.4 * np.sin(4 * x)),
        0.0,
    )


@figure(
    f"{NODE}-upper",
    node=NODE,
    kind="webp",
    fps=6,
    caption="Верхній інтеграл (IV, 1; 8) — точна нижня межа ∫f₁ по ступінчастих мажорантах f₁ ≥ f. Для правильної f вона збігається з точною верхньою межею інтегралів мінорант. На анімації розбиття подрібнюється: мажоранта (іржаве) і міноранта (зелене) стискаються до f, і різниця їх інтегралів (заголовок) прямує до 0. Це (IV, 1; 38).",
)
def upper(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    xs = np.linspace(-0.3, 3.3, 800)
    ns = [2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64]

    def draw(k):
        ax.clear()
        n = ns[k]
        cuts = R.uniform_cuts(0.0, 3.0, n)
        up = R.majorant(_bump, cuts)
        lo = R.step(
            cuts,
            [float(np.min(_bump(np.linspace(a, b, 64)))) for a, b in itertools.pairwise(cuts)],
        )
        for a, b, v in zip(up.cuts[:-1], up.cuts[1:], up.vals, strict=True):
            ax.add_patch(Rectangle((a, 0), b - a, v, color=RUST, alpha=0.18, lw=0))
        for a, b, v in zip(lo.cuts[:-1], lo.cuts[1:], lo.vals, strict=True):
            ax.add_patch(Rectangle((a, 0), b - a, v, color=GREEN, alpha=0.35, lw=0))
        _draw_step(ax, up, RUST, lw=1.5)
        _draw_step(ax, lo, GREEN, lw=1.5)
        ax.plot(xs, _bump(xs), color=INK, lw=2)
        gap = float(R.integral(up) - R.integral(lo))
        ax.set_title(f"n = {n}:  ∫f₁ − ∫f₂ = {gap:.4f}", fontsize=12)
        ax.set(xlim=(-0.3, 3.3), ylim=(-0.05, 1.55), xlabel="x")
        _spines(ax)

    return FuncAnimation(fig, draw, frames=len(ns))


@figure(
    f"{NODE}-dirichlet",
    node=NODE,
    caption="Зауваження 2°–4°. Ліворуч — функція Тома (1/q у точках p/q, 0 в ірраціональних) і її найкраща ступінчаста мажоранта на розбитті з n = 12. Праворуч — верхні (суцільні) і нижні (пунктир) суми на рівних розбиттях. У функції Діріхле χ_ℚ на будь-якому розбитті верхня сума 1, нижня 0: вона не інтегровна. У функції Тома верхні суми прямують до 0: вона інтегровна, і ∫ = 0, хоча розривна в кожній раціональній точці.",
)
def dirichlet(rng: np.random.Generator) -> plt.Figure:
    from fractions import Fraction

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    pts = {}
    for q in range(1, 40):
        for p in range(0, q + 1):
            fr = Fraction(p, q)
            pts[fr] = Fraction(1, fr.denominator)
    xs = [float(k) for k in pts]
    ys = [float(v) for v in pts.values()]
    ax.scatter(xs, ys, s=[60 * y + 2 for y in ys], color=BLUE, alpha=0.7, lw=0)
    cuts = R.uniform_cuts(0, 1, 12)
    maj = R.majorant(None, cuts, R.thomae_sup_inf)
    for a, b, v in zip(maj.cuts[:-1], maj.cuts[1:], maj.vals, strict=True):
        ax.add_patch(Rectangle((float(a), 0), float(b - a), float(v), color=RUST, alpha=0.15, lw=0))
    _draw_step(ax, maj, RUST, lw=1.5)
    ax.set(xlabel="x", title="функція Тома і мажоранта (n = 12)", ylim=(0, 1.08))
    _spines(ax)
    ax = axes[1]
    ns = [2, 4, 8, 16, 32, 64, 128, 256, 512]
    th = [float(R.darboux(None, R.uniform_cuts(0, 1, n), R.thomae_sup_inf)[0]) for n in ns]
    ax.plot(ns, [1] * len(ns), "-o", color=RUST, label="Діріхле: верхня сума")
    ax.plot(ns, [0] * len(ns), "--o", color=RUST, mfc="white", label="Діріхле: нижня сума")
    ax.plot(ns, th, "-o", color=BLUE, label="Тома: верхня сума")
    ax.plot(ns, [0] * len(ns), "--", color=BLUE, lw=1, label="Тома: нижня сума")
    ax.set(xscale="log", xlabel="n (кількість інтервалів)", ylim=(-0.08, 1.12))
    ax.legend(frameon=False, fontsize=9, loc="center right")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-vector",
    node=NODE,
    caption="Теорема 5 для f(x) = (cos x, sin x) на [0, π]. Сума Коші — Рімана Σ Δᵢ f(ξᵢ) — ланцюжок векторів (n = 12, тонкі стрілки). Його кінець наближає ∫f = (0, 2) (товста стрілка). Довжина ланцюжка дорівнює ∫‖f‖ = π, а ‖∫f‖ = 2 — відстань від початку до кінця. Нерівність ‖∫f‖ ≤ ∫‖f‖ (IV, 1; 17) — це «пряма коротша за ламану».",
)
def vector(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.6, 5))
    n = 12
    cuts = R.uniform_cuts(0.0, math.pi, n)
    p = np.zeros(2)
    for a, b in itertools.pairwise(cuts):
        xi = (a + b) / 2
        v = (b - a) * np.array([math.cos(xi), math.sin(xi)])
        ax.annotate(
            "", xy=p + v, xytext=p, arrowprops={"arrowstyle": "->", "color": BLUE, "lw": 1.4}
        )
        p = p + v
    ax.annotate(
        "", xy=(0, 2), xytext=(0, 0), arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 3}
    )
    ax.text(0.08, 1.0, "∫f = (0, 2)", color=RUST, fontsize=12)
    ax.text(0.9, 1.7, "ламана довжини π", color=BLUE, fontsize=11)
    ax.set(
        aspect="equal",
        xlim=(-1.3, 1.9),
        ylim=(-0.2, 2.3),
        xlabel="1-ша координата",
        ylabel="2-га координата",
    )
    _spines(ax)
    return fig


@figure(
    f"{NODE}-helix",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Векторнозначний інтеграл у ℝ³: f(t) = (cos 2t, sin 2t, 0,3) на [0, 2]. Ланцюжок векторів Δᵢ f(ξᵢ) (сума Коші — Рімана, n = 16) лягає на гвинтову лінію — криву з дотичною f. Вектор ∫f з'єднує її кінці. Камера обертається: в одній проєкції видно, що ланцюжок намотується на циліндр, в іншій — що ∫f набагато коротший за ланцюжок.",
)
def helix(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(5.4, 5.2))
    ax = fig.add_subplot(projection="3d")

    def f(t):
        return np.array([math.cos(2 * t), math.sin(2 * t), 0.3])

    ts = np.linspace(0, 2, 400)
    curve = np.array([[math.sin(2 * t) / 2, (1 - math.cos(2 * t)) / 2, 0.3 * t] for t in ts])
    ax.plot(*curve.T, color="#bbbbbb", lw=1)
    cuts = R.uniform_cuts(0.0, 2.0, 16)
    p = np.zeros(3)
    for a, b in itertools.pairwise(cuts):
        v = (b - a) * f((a + b) / 2)
        ax.quiver(*p, *v, color=BLUE, lw=1.5, arrow_length_ratio=0.25)
        p = p + v
    ax.quiver(0, 0, 0, *curve[-1], color=RUST, lw=3, arrow_length_ratio=0.12)
    ax.set(xlabel="x", ylabel="y", zlabel="z", xlim=(-0.6, 0.6), ylim=(-0.1, 1.1), zlim=(0, 0.7))
    ax.set_box_aspect((1.2, 1.2, 0.7))
    return spin(fig, frames=48)


@figure(
    f"{NODE}-regulated",
    node=NODE,
    caption="Теорема 8. Ліворуч — правильна функція f(x) = ⌊x⌋ + sin(2x)/3 на [0, 4]: розриви першого роду в 1, 2, 3. Її ступінчасте наближення g за побудовою з доведення (n = 16) лежить у смузі ‖f − g‖ ≤ ε (сіре). Праворуч — рівномірна відстань ‖f − gₙ‖_∞ для рівних розбиттів. Вона падає як O(1/n), якщо точки розриву потрапляють у точки розбиття, і стоїть на висоті стрибка, якщо ні (n непарне: точки 1 і 3 не потрапляють у розбиття). Тому в доведенні розбиття будують навколо розривів, а не рівномірне.",
)
def regulated(rng: np.random.Generator) -> plt.Figure:
    def f(x):
        return np.floor(x) + np.sin(2 * x) / 3

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    xs = np.linspace(0, 3.999, 1600)
    ys = f(xs)
    ys[np.abs(xs - np.round(xs)) < 0.004] = np.nan
    n = 16
    cuts = R.uniform_cuts(0.0, 4.0, n)
    g = R.step(cuts, [float(f((a + b) / 2)) for a, b in itertools.pairwise(cuts)])
    eps = R.sup_distance(f, g, 0.0, 4.0)
    ax.fill_between(xs, ys - eps, ys + eps, color="#dddddd", lw=0)
    ax.plot(xs, ys, color=INK, lw=1.5, label="f")
    _draw_step(ax, g, BLUE, lw=2, label="g (n = 16)")
    ax.set(xlabel="x", title=f"ε = $\\|f-g\\|_\\infty$ = {eps:.3f}")
    ax.legend(frameon=False, loc="upper left")
    _spines(ax)
    ax = axes[1]
    ns = list(range(4, 81))
    ds = []
    for m in ns:
        cuts = R.uniform_cuts(0.0, 4.0, m)
        gm = R.step(cuts, [float(f((a + b) / 2)) for a, b in itertools.pairwise(cuts)])
        ds.append(R.sup_distance(f, gm, 0.0, 4.0, samples=2001))
    ax.plot(
        [m for m in ns if m % 4 == 0],
        [d for m, d in zip(ns, ds, strict=True) if m % 4 == 0],
        "o-",
        color=BLUE,
        label="розриви в точках розбиття (4 | n)",
    )
    ax.plot(
        [m for m in ns if m % 2 == 1],
        [d for m, d in zip(ns, ds, strict=True) if m % 2 == 1],
        "s",
        color=RUST,
        ms=4,
        label="n непарне",
    )
    ax.set(xlabel="n", ylabel="$\\|f-g_n\\|_\\infty$", yscale="log")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-sin-inv",
    node=NODE,
    caption="sin(1/x) на ]0, 1] (і 0 поза ним) — не правильна: у 0 немає границі справа. Але розрив лише один, тож за теоремою 9 вона інтегровна. Доведення: обнуляємо функцію на [0, η] (сіра смуга). Решта неперервна, а похибка ∫‖f − g‖ ≤ M·η = η. Праворуч: ∫_η^1 sin(1/x) dx прямує до ∫₀¹ = sin 1 − Ci(1) ≈ 0,50407 (пунктир) зі швидкістю, не гіршою за η (сірий конус).",
)
def sin_inv(rng: np.random.Generator) -> plt.Figure:
    from scipy.integrate import quad
    from scipy.special import sici

    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    ax = axes[0]
    xs = np.concatenate([np.geomspace(1e-3, 0.05, 4000), np.linspace(0.05, 1, 800)])
    ax.plot(xs, np.sin(1 / xs), color=BLUE, lw=0.8)
    eta = 0.08
    ax.axvspan(0, eta, color="#dddddd", lw=0)
    ax.text(eta / 2, 1.12, "η", ha="center", fontsize=12)
    ax.set(xlabel="x", ylim=(-1.2, 1.25), xlim=(-0.02, 1))
    _spines(ax)
    ax = axes[1]
    exact = math.sin(1) - sici(1)[1]
    etas = np.geomspace(1e-3, 0.5, 60)
    vals = [quad(lambda x: math.sin(1 / x), e, 1, limit=400)[0] for e in etas]
    ax.fill_between(etas, exact - etas, exact + etas, color="#eeeeee", lw=0)
    ax.plot(etas, vals, color=BLUE, lw=2, label="∫_η^1 sin(1/x) dx")
    ax.axhline(exact, color=INK, ls="--", lw=1)
    ax.set(xscale="log", xlabel="η", ylim=(0.0, 1.0))
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-sums",
    node=NODE,
    caption="Теорема 10. Похибка суми Коші — Рімана залежно від дрібності розбиття h. Ліворуч — гладка f = eˣ на [0, 1]: ліві точки дають O(h), середини — O(h²) (це вже квадратурна формула, а не теорема Шварца). Випадкові точки на практиці кращі за O(h): похибки окремих інтервалів мають різні знаки й частково знищуються, але гарантована лише O(h). Праворуч — випадкові розбиття й точки (хмара) для кусково-сталої f зі стрибком: O(h), бо помиляється лише інтервал зі стрибком. Теорема 10 гарантує лише збіжність; швидкість залежить від гладкості f.",
)
def sums(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    ns = np.unique(np.geomspace(4, 4000, 20).astype(int))
    exact = math.e - 1
    for rule, col, mk in (("left", RUST, "o"), ("mid", GREEN, "s"), ("random", BLUE, ".")):
        errs = [
            abs(R.riemann_sum(math.exp, R.uniform_cuts(0.0, 1.0, int(n)), rule, rng) - exact)
            for n in ns
        ]
        ax.loglog(1 / ns, errs, mk + "-", color=col, ms=4, label=rule)
    ax.loglog(1 / ns, 1 / ns, ":", color=INK, lw=1, label="h")
    ax.loglog(1 / ns, (1 / ns) ** 2 / 10, "--", color=INK, lw=1, label="h²/10")
    ax.set(xlabel="h", ylabel="похибка", title="f = $e^x$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    ax = axes[1]

    def g(x):
        return 1.0 if x < 1 / math.sqrt(2) else 3.0

    hs, es = [], []
    for _ in range(400):
        h = 10 ** rng.uniform(-3.5, -0.7)
        cuts = R.random_partition(0.0, 1.0, h, rng)
        hs.append(R.mesh(cuts))
        es.append(
            abs(
                R.riemann_sum(g, cuts, "random", rng)
                - (1 / math.sqrt(2) + 3 * (1 - 1 / math.sqrt(2)))
            )
            + 1e-16
        )
    ax.loglog(hs, es, ".", color=BLUE, alpha=0.5)
    hh = np.geomspace(min(hs), max(hs), 10)
    ax.loglog(hh, 2 * hh, ":", color=INK, label="2h = (стрибок)·h")
    ax.set(xlabel="h (дрібність)", title="f зі стрибком, випадкові розбиття")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-mean",
    node=NODE,
    caption="Середнє значення (IV, 1; 39). Ліворуч: прямокутник висоти 𝔐(sin; [0, π]) = 2/π має ту саму площу, що й під графіком. За неперервністю 𝔐 = f(c) для деякого c (точки). Праворуч — виноска Шварца до теореми про середнє: для f = g = x на [−1, 1] маємо ∫fg = 2/3, але M∫g = 1·0 = 0. Нерівність (IV, 1; 29) хибна, бо g змінює знак.",
)
def mean(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    ax = axes[0]
    xs = np.linspace(0, math.pi, 400)
    m = 2 / math.pi
    ax.fill_between(xs, np.sin(xs), color=BLUE, alpha=0.25, lw=0)
    ax.add_patch(Rectangle((0, 0), math.pi, m, fill=False, ec=RUST, lw=2))
    ax.plot(xs, np.sin(xs), color=BLUE, lw=2)
    c = math.asin(m)
    ax.plot([c, math.pi - c], [m, m], "o", color=RUST)
    ax.text(math.pi / 2, m + 0.05, "$\\mathfrak{M}$ = 2/π", color=RUST, ha="center", fontsize=12)
    ax.set(xlabel="x", ylim=(0, 1.15))
    _spines(ax)
    ax = axes[1]
    xs = np.linspace(-1, 1, 400)
    ax.fill_between(xs, xs * xs, color=GREEN, alpha=0.3, lw=0, label="fg = x²: ∫ = 2/3")
    ax.fill_between(xs, xs, color=RUST, alpha=0.25, lw=0, label="g = x: ∫ = 0")
    ax.plot(xs, xs * xs, color=GREEN, lw=2)
    ax.plot(xs, xs, color=RUST, lw=2)
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.set(xlabel="x")
    ax.legend(frameon=False, loc="upper center")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-limit-sum",
    node=NODE,
    caption="Задача 1: Σ_{k=1}^{n} n/(n² + k²) — права сума Коші — Рімана функції 1/(1 + x²) на [0, 1] з h = 1/n. Ліворуч — прямокутники для n = 8. Праворуч — сума прямує до ∫₀¹ dx/(1 + x²) = π/4 знизу (функція спадає, праві точки дають міноранту). Похибка ≈ (f(0) − f(1))/(2n) = 1/(4n) (сірим).",
)
def limit_sum(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    ax = axes[0]
    n = 8
    xs = np.linspace(0, 1, 300)
    for k in range(1, n + 1):
        x = k / n
        ax.add_patch(
            Rectangle(((k - 1) / n, 0), 1 / n, 1 / (1 + x * x), color=BLUE, alpha=0.25, ec=BLUE)
        )
    ax.plot(xs, 1 / (1 + xs**2), color=INK, lw=2)
    ax.set(xlabel="x", ylim=(0, 1.08))
    _spines(ax)
    ax = axes[1]
    ns = np.arange(1, 81)
    s = [sum(n / (n * n + k * k) for k in range(1, n + 1)) for n in ns]
    ax.plot(ns, s, "o", color=BLUE, ms=3)
    ax.plot(ns, math.pi / 4 - 1 / (4 * ns), color="#999999", lw=1)
    ax.axhline(math.pi / 4, color=RUST, ls="--", label="π/4")
    ax.set(xlabel="n", ylim=(0.5, 0.82))
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig
