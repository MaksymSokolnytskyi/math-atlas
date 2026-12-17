"""Гл. IV §4 Шварца, частина 1 — граничні теореми: Єгоров (анімація xⁿ), чому не можна прибрати
лише нуль-множину і чому потрібен компакт, властивість Лузіна, «голки» n^α і мажоранта [1/x]^α,
монотонна збіжність і її межі, ряд з Σ∫|uₙ| < ∞ (теорема 37), «друкарська машинка» (теорема 38);
задачі: диференціювання під інтегралом, градієнт порогової втрати."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import convergence as C
from mathkit.core import measure_sets as M
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.04"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


@figure(
    f"{NODE}-egorov",
    node=NODE,
    kind="webp",
    caption="Теорема Єгорова на xⁿ → 0 (м. в. на [0, 1]). На всьому [0, 1[ збіжність не рівномірна: біля 1 завжди є точки, де xⁿ > ε. Але досить викинути смужку ]1 − δ, 1] міри δ (рудувата) — і на компакті K_δ = [0, 1 − δ] графік лягає в ε-смугу, щойно n ≥ ln ε / ln(1 − δ). Праворуч: sup на K_δ спадає геометрично для кожного δ > 0, а для δ = 0 стоїть на 1.",
)
def egorov(rng: np.random.Generator) -> FuncAnimation:
    ns = [1, 2, 3, 5, 8, 12, 18, 27, 40, 60]
    delta, eps = 0.1, 0.1
    xs = np.linspace(0, 1, 800)
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 4.6))
    n_star = C.egorov_index(delta, eps)

    def draw(k):
        n = ns[k]
        for ax in (ax0, ax1):
            ax.clear()
            _spines(ax)
        ax0.axvspan(1 - delta, 1, color=RUST, alpha=0.15, lw=0)
        ax0.axhspan(0, eps, color=GREEN, alpha=0.15, lw=0)
        for m in ns[:k]:
            ax0.plot(xs, xs**m, color=GREY, lw=0.8)
        ax0.plot(xs, xs**n, color=BLUE, lw=2)
        inside = C.egorov_power(delta, n) <= eps
        ax0.plot(1 - delta, (1 - delta) ** n, "o", color=GREEN if inside else RUST, ms=7)
        ax0.set_xlim(0, 1)
        ax0.set_ylim(0, 1.05)
        ax0.text(1 - delta / 2, 0.5, r"$\delta$", ha="center", color=RUST, fontsize=13)
        ax0.text(0.03, eps + 0.02, r"$\varepsilon$-смуга", color=GREEN, fontsize=10)
        ax0.set_title(
            rf"$f_n=x^n$, n = {n}:  sup на $K_\delta$ = {(1 - delta) ** n:.3f}", fontsize=11
        )
        nn = np.arange(1, 61)
        for d, c in ((0.0, RUST), (0.05, PURPLE), (0.1, BLUE), (0.3, GREEN)):
            ax1.plot(nn, (1 - d) ** nn, color=c, lw=1.6, label=rf"$\delta$ = {d}")
        ax1.axhline(eps, color=GREY, ls="--", lw=1)
        ax1.axvline(n, color=INK, lw=0.8)
        ax1.axvline(n_star, color=BLUE, lw=0.8, ls=":")
        ax1.text(n_star + 0.8, 0.85, rf"$n^*$ = {n_star}", color=BLUE, fontsize=10)
        ax1.set_xlim(1, 60)
        ax1.set_ylim(0, 1.05)
        ax1.set_xlabel("n")
        ax1.set_title(r"$\sup_{[0,\,1-\delta]} x^n=(1-\delta)^n$", fontsize=11)
        ax1.legend(frameon=False, fontsize=9, loc="center right")

    return FuncAnimation(fig, draw, frames=len(ns))


@figure(
    f"{NODE}-egorov-remarks",
    node=NODE,
    caption="Зауваження до теореми Єгорова. Ліворуч: fₙ = 1 на ]0, 1/n[ прямує до 0 у кожній точці, але множина {fₙ = 1} має міру 1/n > 0 для кожного n — викинути доводиться множину додатної (хоч і як завгодно малої) міри, нуль-множини мало. Праворуч: fₙ = 1 на [n, ∞[ теж → 0 поточково, але «сходинка» тікає на нескінченність, і {fₙ = 1} має нескінченну міру: на некомпактному X теорема хибна.",
)
def egorov_remarks(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 4.0))
    for ax in (ax0, ax1):
        _spines(ax)
    cols = [BLUE, PURPLE, GREEN, GOLD]
    for k, (n, c) in enumerate(zip((1, 2, 4, 8), cols, strict=True)):
        ax0.plot([0, 1 / n, 1 / n, 1], [1 - 0.03 * k] * 2 + [0, 0], color=c, lw=2, label=f"n = {n}")
    ax0.set_xlim(-0.02, 1.02)
    ax0.set_ylim(-0.05, 1.15)
    ax0.set_title(r"$f_n=\chi_{]0,1/n[}$:  $\mu\{f_n=1\}=1/n>0$", fontsize=11)
    ax0.legend(frameon=False, fontsize=9)
    for k, (n, c) in enumerate(zip((1, 3, 6, 10), cols, strict=True)):
        ax1.plot([0, n, n, 14], [0, 0] + [1 - 0.03 * k] * 2, color=c, lw=2, label=f"n = {n}")
    ax1.annotate("", (14, 0.5), (11, 0.5), arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2})
    ax1.text(11, 0.56, r"$\to\infty$", color=RUST, fontsize=12)
    ax1.set_xlim(0, 14)
    ax1.set_ylim(-0.05, 1.15)
    ax1.set_title(r"$f_n=\chi_{[n,\infty[}$:  $\mu\{f_n=1\}=\infty$", fontsize=11)
    ax1.legend(frameon=False, fontsize=9, loc="center left")
    fig.tight_layout()
    return fig


def _staircase(x):
    """Сходинкова функція з нескінченною кількістю стрибків біля 0: sign sin(1/x)."""
    with np.errstate(divide="ignore"):
        return np.sign(np.sin(1 / x))


@figure(
    f"{NODE}-lusin",
    node=NODE,
    caption="Властивість Лузіна. Функція sign sin(1/x) розривна в кожній точці 1/(kπ) і в 0. Викинемо відкритий проміжок [0, a[ біля нуля і малі відкриті околи кожного стрибку так, щоб їх сумарна довжина була ≤ δ; на компакті K_δ, що лишився (сині відрізки), функція локально стала, тож неперервна. Знизу — 1_ℚ: прибравши околи довжини δ·2^(−k−2) навколо раціональних rₖ, отримаємо компакт, на якому 1_ℚ ≡ 0.",
)
def lusin(rng: np.random.Generator) -> plt.Figure:
    delta = 0.12
    fig, (ax0, ax1) = plt.subplots(2, 1, figsize=(12, 5.6), gridspec_kw={"height_ratios": [3, 1.2]})
    xs = np.linspace(1e-4, 1, 20000)
    ax0.plot(xs, _staircase(xs), color=GREY, lw=0.7)
    jumps = [1 / (k * math.pi) for k in range(1, 200)]
    a = delta / 2
    removed = [(0.0, a)]
    js = [j for j in jumps if j > a]
    r = delta / 2 / (2 * len(js))
    removed += [(j - r, j + r) for j in js]
    keep = np.ones_like(xs, dtype=bool)
    for lo, hi in removed:
        keep &= ~((xs >= lo) & (xs <= hi))
    y = np.where(keep, _staircase(xs), np.nan)
    ax0.plot(xs, y, color=BLUE, lw=2)
    for lo, hi in removed:
        ax0.axvspan(lo, hi, color=RUST, alpha=0.25, lw=0)
    ax0.set_xlim(0, 1)
    ax0.set_ylim(-1.3, 1.3)
    total = M.union_length(removed)
    ax0.set_title(
        rf"$f=\mathrm{{sign}}\,\sin(1/x)$:  викинуто міру {total:.3f} $\leq\delta$ = {delta}",
        fontsize=11,
    )
    _spines(ax0)
    qs = [float(q) for q in M.rationals(40)]
    cover = list(zip(qs, [delta * 2.0 ** -(k + 2) for k in range(len(qs))], strict=True))
    for q, rad in cover:
        ax1.add_patch(plt.Rectangle((q - rad, 0), 2 * rad, 1, color=RUST, alpha=0.45, lw=0))
        ax1.plot([q], [1.15], "|", color=RUST, ms=6)
    ax1.axhline(0, color=BLUE, lw=3)
    ax1.set_xlim(0, 1)
    ax1.set_ylim(-0.2, 1.4)
    ax1.set_yticks([])
    ax1.set_title(
        r"$\chi_{\mathbb{Q}}$: околи раціональних сумарної довжини $\leq\delta/2$", fontsize=10
    )
    _spines(ax1)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-spikes",
    node=NODE,
    caption="Чому теоремі Лебега потрібна інтегровна мажоранта. «Голки» fₙ = n^α на ]0, 1/n] прямують до 0 у кожній точці, а ∫fₙ = n^(α−1). Найменша спільна мажоранта — сходинки g = [1/x]^α (сіра). При α < 1 вона інтегровна, і ∫fₙ → 0, як і обіцяє теорема. При α = 1 g ≥ 1/x − 1 не інтегровна, і ∫fₙ ≡ 1: маса не зникає, а стискається в точку 0.",
)
def spikes(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.2))
    for ax, alpha in zip(axes[:2], (0.5, 1.0), strict=True):
        _spines(ax)
        xs = np.linspace(1e-3, 1, 4000)
        g = np.floor(1 / xs) ** alpha
        ax.fill_between(xs, 0, g, color=GREY, alpha=0.35, lw=0, step="pre")
        for n, c in zip((2, 4, 8), (BLUE, PURPLE, GREEN), strict=True):
            ax.plot(
                [0, 0, 1 / n, 1 / n, 1],
                [0, n**alpha, n**alpha, 0, 0],
                color=c,
                lw=2,
                label=f"n = {n}",
            )
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 9)
        ax.set_title(rf"$\alpha$ = {alpha}: мажоранта $[1/x]^\alpha$", fontsize=11)
        ax.legend(frameon=False, fontsize=9)
    ax = axes[2]
    _spines(ax)
    nn = np.arange(1, 201)
    for alpha, c in ((0.5, GREEN), (0.9, BLUE), (1.0, RUST), (1.2, PURPLE)):
        ax.plot(
            nn,
            [C.spike_integral(alpha, n) for n in nn],
            color=c,
            lw=1.8,
            label=rf"$\alpha$ = {alpha}",
        )
    ax.set_yscale("log")
    ax.set_xscale("log")
    ax.set_xlabel("n")
    ax.set_title(r"$\int f_n=n^{\alpha-1}$", fontsize=11)
    ax.legend(frameon=False, fontsize=9)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-monotone",
    node=NODE,
    caption="Теорема 36 (у Шварца — «теорема Фату», сьогодні — теорема про монотонну збіжність). Ліворуч: fₙ = min(n, x^(−1/2)) зростають до f, і ∫fₙ = 2 − 1/n ↑ 2 = ∫f; жодної мажоранти не потрібно, жодної вимірності теж — рівність тримається для верхніх інтегралів. Праворуч: для спадних послідовностей теорема хибна: fₙ = 1_[n,∞[ ↓ 0, але ∫fₙ = ∞ для кожного n. Наслідок 1 тому вимагає інтегровності fₙ.",
)
def monotone(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 4.3))
    for ax in (ax0, ax1):
        _spines(ax)
    xs = np.geomspace(1e-4, 1, 3000)
    cols = [GREEN, BLUE, PURPLE, RUST]
    for n, c in zip((1, 2, 4, 8), cols, strict=True):
        ax0.fill_between(xs, 0, np.minimum(n, xs**-0.5), color=c, alpha=0.18, lw=0)
        ax0.plot(
            xs,
            np.minimum(n, xs**-0.5),
            color=c,
            lw=1.6,
            label=rf"n = {n}: $\int$ = {2 - 1 / n:.3f}",
        )
    ax0.plot(xs, xs**-0.5, color=INK, lw=1, ls="--", label=r"$f=x^{-1/2}$: $\int$ = 2")
    ax0.set_xlim(0, 0.6)
    ax0.set_ylim(0, 10)
    ax0.legend(frameon=False, fontsize=9)
    ax0.set_title(r"зростають: $\int f_n\uparrow\int f$", fontsize=11)
    for k, (n, c) in enumerate(zip((0, 2, 4, 6), cols, strict=True)):
        ax1.fill_between([n, 12], 0, 1 - 0.15 * k, color=c, alpha=0.25, lw=0)
        ax1.plot(
            [n, n, 12],
            [0, 1 - 0.15 * k, 1 - 0.15 * k],
            color=c,
            lw=1.6,
            label=rf"n = {n}: $\int=\infty$",
        )
    ax1.set_xlim(0, 12)
    ax1.set_ylim(0, 1.15)
    ax1.legend(frameon=False, fontsize=9, loc="lower right")
    ax1.set_title(r"спадають до 0, але $\int f_n=\infty\not\to0$", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-series",
    node=NODE,
    caption="Теорема 37. Ряд S = Σ 2^(−n)|x − rₙ|^(−1/2) по раціональних rₙ ∈ [0, 1]: кожен доданок нескінченний у своїй точці, тож S необмежена на кожному відрізку і ніде не неперервна як функція в ℝ̄. Але Σ∫|uₙ| ≤ 4√2 < ∞, тому ряд збігається майже скрізь, S інтегровна і ∫S = Σ∫uₙ. Сірі — часткові суми; праворуч — інтеграли часткових сум прямують до межі.",
)
def series(rng: np.random.Generator) -> plt.Figure:
    rs = [float(q) for q in M.rationals(25)]
    xs = np.linspace(0, 1, 6001)[1:-1]
    xs = xs[~np.isin(np.round(xs, 12), np.round(rs, 12))]
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 4.3), gridspec_kw={"width_ratios": [2, 1]})
    for ax in (ax0, ax1):
        _spines(ax)
    for m, c in ((1, GREY), (3, GREY), (8, PURPLE), (25, BLUE)):
        lw = 2.4 if c == PURPLE else (1.0 if c == GREY else 1.2)
        s = C.rational_spikes(rs[:m], xs)
        ax0.plot(xs, s, color=c, lw=lw, label=f"m = {m}")
    for r in rs:
        ax0.plot([r], [0.2], "|", color=RUST, ms=8)
    ax0.set_ylim(0, 25)
    ax0.set_xlim(0, 1)
    ax0.legend(frameon=False, fontsize=9)
    ax0.set_title(r"$S_m=\sum_{n<m}2^{-n}|x-r_n|^{-1/2}$", fontsize=11)
    parts = np.cumsum([2.0**-n * C.spike_term_integral(r) for n, r in enumerate(rs)])
    ax1.plot(np.arange(1, len(parts) + 1), parts, "o-", color=BLUE, ms=4)
    ax1.axhline(4 * math.sqrt(2), color=RUST, ls="--", lw=1)
    ax1.text(
        9,
        4 * math.sqrt(2) - 0.6,
        r"оцінка $\sum 2^{-n}\cdot 2\sqrt{2}=4\sqrt{2}$",
        color=RUST,
        fontsize=10,
    )
    ax1.set_ylim(0, 6.3)
    ax1.set_xlabel("m")
    ax1.set_title(r"$\int_0^1 S_m=\sum_{n<m}\int u_n$", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-typewriter",
    node=NODE,
    kind="webp",
    caption="Зауваження до теореми 38 («друкарська машинка»). На колі довжини 1 fₙ — індикатор дуги [Hₙ, Hₙ₊₁] довжини 1/(n+1), Hₙ = 1 + ½ + … + 1/n. ∫fₙ → 0, тобто fₙ → 0 в L¹. Але Σ 1/n = ∞, тож дуги обходять коло безліч разів, і в кожній точці fₙ(x) = 1 нескінченно часто: поточкової збіжності немає ніде. Підпослідовність дуг, що накривають фіксовану точку c (руда), збігається до 0 скрізь, крім c.",
)
def typewriter(rng: np.random.Generator) -> FuncAnimation:
    arcs = C.harmonic_arcs(60)
    c = 0.3
    sub = set(C.typewriter_subsequence(c, 60))
    fig = plt.figure(figsize=(12, 5))
    ax0 = fig.add_subplot(1, 2, 1, projection="polar")
    ax1 = fig.add_subplot(1, 2, 2)
    x0 = 0.75

    def draw(k):
        ax0.clear()
        ax1.clear()
        ax0.set_yticks([])
        ax0.set_xticks([])
        ax0.set_ylim(0, 1.25)
        th = np.linspace(0, 2 * np.pi, 400)
        ax0.plot(th, np.ones_like(th), color=GREY, lw=1)
        for j in range(k + 1):
            a, b = arcs[j]
            t = 2 * np.pi * np.linspace(a, b, 60)
            last = j == k
            r = 1.0 + (0.12 if last else 0.02 * (j % 4))
            col = BLUE if last else (RUST if (j + 1) in sub else GREY)
            ax0.plot(
                t, np.full_like(t, r), color=col, lw=4 if last else 1.2, alpha=1 if last else 0.6
            )
        ax0.plot([2 * np.pi * c], [1], "o", color=RUST, ms=8)
        ax0.plot([2 * np.pi * x0], [1], "o", color=GREEN, ms=8)
        ax0.set_title(f"n = {k + 1}: дуга довжини 1/{k + 2}", fontsize=11)
        _spines(ax1)
        ns = np.arange(1, k + 2)
        vals = [1.0 if C.on_arc(x0, arcs[j - 1]) else 0.0 for j in ns]
        ax1.step(ns, vals, where="mid", color=GREEN, lw=1.5, label=rf"$f_n(x_0)$, $x_0$ = {x0}")
        ax1.plot(ns, [1 / (j + 1) for j in ns], color=BLUE, lw=1.5, label=r"$\int f_n=1/(n+1)$")
        sv = [j for j in ns if j in sub]
        ax1.plot(
            sv,
            [0.0 if not C.on_arc(x0, arcs[j - 1]) else 1.0 for j in sv],
            "o",
            color=RUST,
            ms=5,
            label="підпослідовність через c",
        )
        ax1.set_xlim(1, 60)
        ax1.set_ylim(-0.1, 1.15)
        ax1.set_xlabel("n")
        ax1.legend(frameon=False, fontsize=9, loc="center right")

    return FuncAnimation(fig, draw, frames=range(0, 60, 2))


@figure(
    f"{NODE}-task-gauss-fourier",
    node=NODE,
    caption="Задача: F(t) = ∫e^(−x²)cos(tx)dx. Різницеві відношення (cos((t+h)x) − cos(tx))/h·e^(−x²) мажоруються |x|e^(−x²) (теорема Лагранжа), а це інтегровна функція — тож теорема Лебега дозволяє внести похідну під інтеграл. Звідси F' = −(t/2)F і F(t) = √π·e^(−t²/4). Точки — квадратура, лінії — точна відповідь.",
)
def task_gauss_fourier(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 4.2))
    for ax in (ax0, ax1):
        _spines(ax)
    xs = np.linspace(-4, 4, 800)
    for t, c in ((0.0, BLUE), (2.0, PURPLE), (4.0, GREEN)):
        ax0.plot(xs, np.exp(-(xs**2)) * np.cos(t * xs), color=c, lw=1.5, label=f"t = {t:g}")
    ax0.fill_between(
        xs,
        -np.abs(xs) * np.exp(-(xs**2)),
        np.abs(xs) * np.exp(-(xs**2)),
        color=GOLD,
        alpha=0.25,
        lw=0,
        label=r"$\pm|x|e^{-x^2}$",
    )
    ax0.legend(frameon=False, fontsize=9)
    ax0.set_title(r"$e^{-x^2}\cos tx$ і мажоранта похідної по $t$", fontsize=11)
    ts = np.linspace(0, 5, 200)
    ax1.plot(
        ts,
        [C.gauss_fourier_exact(t) for t in ts],
        color=BLUE,
        lw=1.6,
        label=r"$\sqrt{\pi} e^{-t^2/4}$",
    )
    ax1.plot(
        ts, [-t / 2 * C.gauss_fourier_exact(t) for t in ts], color=RUST, lw=1.6, label=r"$F'(t)$"
    )
    tq = np.linspace(0, 5, 11)
    ax1.plot(tq, [C.gauss_fourier(t) for t in tq], "o", color=BLUE, ms=5)
    ax1.plot(tq, [C.gauss_fourier_derivative(t) for t in tq], "s", color=RUST, ms=5)
    ax1.axhline(0, color=GREY, lw=0.8)
    ax1.legend(frameon=False, fontsize=9)
    ax1.set_xlabel("t")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-threshold",
    node=NODE,
    caption="Задача: ℓ(θ, x) = 1[x < θ], x ~ U(0, 1). Середня втрата E ℓ = θ має похідну 1, а поточкова похідна ∂ℓ/∂θ = 0 майже скрізь — «градієнт за вибіркою» дорівнює нулю. Різницеві відношення — голки висоти 1/h на смужці [θ, θ + h[ (праворуч), їх найменша мажоранта не інтегровна: теорема Лебега не дозволяє переставити похідну й очікування. Звідси straight-through оцінки й згладжування сходинок у навчанні мереж.",
)
def task_threshold(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 4.2))
    for ax in (ax0, ax1):
        _spines(ax)
    xs = rng.random(4000)
    th = np.linspace(0, 1, 101)
    ax0.plot(
        th,
        [np.mean(xs < t) for t in th],
        color=BLUE,
        lw=1.8,
        label=r"$\mathbb{E}\,\ell(\theta)\approx\theta$",
    )
    ax0.plot(
        th, np.zeros_like(th), color=RUST, lw=1.8, label=r"$\mathbb{E}\,\partial_\theta\ell=0$"
    )
    ax0.legend(frameon=False, fontsize=10)
    ax0.set_xlabel(r"$\theta$")
    ax0.set_title("середня втрата проти середнього градієнта", fontsize=11)
    theta = 0.4
    grid = np.linspace(0, 1, 2001)
    for h, c in ((0.2, GREEN), (0.1, PURPLE), (0.05, RUST)):
        q = np.where((grid >= theta) & (grid < theta + h), 1 / h, 0.0)
        ax1.plot(grid, q, color=c, lw=1.6, label=f"h = {h}: висота {1 / h:g}, площа 1")
    ax1.set_xlabel("x")
    ax1.set_title(r"$(\ell(\theta+h,x)-\ell(\theta,x))/h$", fontsize=11)
    ax1.legend(frameon=False, fontsize=9)
    fig.tight_layout()
    return fig
