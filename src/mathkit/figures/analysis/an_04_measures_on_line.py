"""Шварц, гл. IV §9 (с. 682–741) — міри Радона на прямій: невизначений інтеграл міри з атомами
(теорема 83 — неперервність зліва, стрибки = атоми), функція Хевісайда, повна варіація як
довжина вписаної ламаної (для векторних M — довжина кривої), неперервний зигзаг без обмеженої
варіації, функція варіації й розклад Жордана (теореми 84₂, 86), суми по дрібних розбиттях
(теорема 85) і контрприклад, функція розподілу змішаної випадкової величини, задачі.
Частина 2 (с. 694–706): варіація невизначеного інтеграла = ∫‖p‖ (теорема 87), похідна міра dM (теорема 88), довжина шляху й
вписані ламані, криволінійна абсциса й натуральна параметризація, нульова міра образу
спрямлюваного шляху (теорема 88₂).
Частина 3 (с. 706–720): похідна невизначеного інтеграла й теорема Лебега (теореми 89–90),
дотична до шляху і хорда ~ дуга (теорема 89₂), послідовні первісні (теорема 91), формула
Тейлора з інтегральним залишком, інтегрування частинами для мір (теорема 92, рис. 19).
Частина 4 (с. 720–741): немонотонна заміна змінної (теорема 93), sin x/x і степені (теорема 97),
критерій Абеля, спіраль Корню (інтеграли Френеля), головне значення (теорема 100), формула
Сохоцького — Племеля (теорема 101), задача 11."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Polygon

from mathkit.core import bounded_variation as B
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.09"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)


def _step_plot(ax, m, a, b, jumps, color, lw=2.0, n=400):
    """Графік функції з розривами в jumps: суцільні шматки, у точках стрибку — заповнена точка
    (значення) і порожня (інша одностороння границя)."""
    edges = [a, *sorted(j for j in jumps if a < j < b), b]
    h = 1e-6
    for lo, hi in itertools.pairwise(edges):
        xs = np.linspace(lo + h, hi - h, n)
        ax.plot(xs, [float(m(x)) for x in xs], color=color, lw=lw)
    for j in jumps:
        if a < j < b:
            val, lft, rgt = float(m(j)), float(m(j - h)), float(m(j + h))
            ax.plot(j, val, "o", color=color, ms=6)
            for other in (lft, rgt):
                if abs(other - val) > 1e-3:
                    ax.plot(j, other, "o", mfc="white", mec=color, ms=6, mew=1.5)


MU = B.LineMeasure(
    points=[-1.0, 0.5, 1.5],
    coeffs=[0.6, -0.4, 0.8],
    density=lambda x: 0.5 * np.exp(-((x - 0.3) ** 2)),
)


@figure(
    f"{NODE}-indefinite",
    node=NODE,
    caption="Теореми 82–83. Міра μ = 0.6δ₍₋₁₎ − 0.4δ₍₀.₅₎ + 0.8δ₍₁.₅₎ + ½e^{−(x−0.3)²}dx (ліворуч: атоми — стрілки, густина — заливка). Праворуч: її невизначений інтеграл M(x) = ∫₋₂ˣ dμ за конвенцією [a, b[ (IV, 9; 1). M неперервна зліва в кожній точці (заповнені точки — значення), а справа має стрибок рівно на μ({c}) (порожні точки — M(c + 0)); між атомами M гладка, бо густинна частина точкових мас не має (наслідок 1). Сіра штрихова — інший невизначений інтеграл, зсунутий на сталу (теорема 82).",
)
def indefinite(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0, 4.6))
    xs = np.linspace(-2, 2.5, 400)
    a1.fill_between(xs, MU.density(xs), color=BLUE, alpha=0.25)
    a1.plot(xs, MU.density(xs), color=BLUE, lw=1.5, label="density $p$")
    for x, c in zip(MU.points, MU.coeffs, strict=True):
        a1.annotate(
            "", xy=(x, c), xytext=(x, 0), arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2}
        )
        a1.text(x + 0.05, c, f"{c:+.1f}", color=RUST, fontsize=11)
    a1.axhline(0, color=GREY, lw=0.8)
    a1.set(title=r"$\mu=\sum c_\nu\delta_{(a_\nu)}+p\,dx$", xlabel="$x$", ylim=(-0.55, 0.95))
    _spines(a1)
    m = B.indefinite(MU, -2.0)
    _step_plot(a2, m, -2, 2.5, MU.points, RUST)
    m2 = B.indefinite(MU, -2.0, const=0.5)
    xs2 = np.linspace(-2, 2.5, 300)
    a2.plot(xs2, [float(m2(x)) for x in xs2], color=GREY, lw=1, ls="--", label="$M+$const")
    for x, c in zip(MU.points, MU.coeffs, strict=True):
        a2.annotate(
            rf"$\mu(\{{{x:g}\}})={c:+.1f}$",
            xy=(x, float(m(x)) + c / 2),
            xytext=(x + 0.12, float(m(x)) + c / 2 - 0.05),
            fontsize=10,
            color=INK,
        )
    a2.set(title=r"$M(x)=\int_{-2}^{x}d\mu$: left-continuous", xlabel="$x$")
    a2.legend(frameon=False, loc="upper left")
    _spines(a2)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-variation",
    node=NODE,
    caption="Повна варіація (IV, 9; 6) — супремум сум Σ d(M(cᵢ), M(c_{i+1})) по розбиттях. Ліворуч: для дійсної M це сума вертикальних приростів вписаної «ламаної»; уточнення розбиття (4 → 8 → 64 точки) суму лише збільшує: 1.65 → 5.13 → 5.70 ≈ V. Праворуч: для M зі значеннями в ℝ² сума — довжина вписаної в криву t ↦ M(t) ламаної, а V(M) — довжина кривої (так у §04.09 далі означено довжину шляху). Для кривої Ліссажу M(t) = (sin 2t, sin 3t), t ∈ [0, π], ламані з 6, 12 і 200 вершинами мають довжини, що зростають до довжини кривої.",
)
def variation(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0, 5.0))

    def m(x):
        return np.sin(3 * x) + 0.4 * x

    xs = np.linspace(0, 3, 400)
    a1.plot(xs, m(xs), color=INK, lw=2)
    for k, col in ((4, GOLD), (8, GREEN), (64, RUST)):
        cuts = np.linspace(0, 3, k)
        s = B.partition_sum(m, cuts)
        a1.plot(cuts, m(cuts), "o-", color=col, lw=1.2, ms=4, label=f"{k} points: sum = {s:.2f}")
    v = B.variation(m, 0, 3)
    a1.set(title=f"real $M$: $V(M)={v:.2f}$", xlabel="$x$")
    a1.legend(frameon=False, fontsize=10, loc="lower right")
    _spines(a1)
    t = np.linspace(0, np.pi, 600)
    a2.plot(np.sin(2 * t), np.sin(3 * t), color=INK, lw=2)

    def curve(s):
        return np.array([np.sin(2 * s), np.sin(3 * s)])

    for k, col in ((6, GOLD), (12, GREEN), (200, RUST)):
        cuts = np.linspace(0, np.pi, k)
        pts = np.array([curve(c) for c in cuts])
        s = B.partition_sum(curve, cuts)
        a2.plot(*pts.T, "o-", color=col, lw=1.2, ms=3, label=f"{k} vertices: length {s:.3f}")
    a2.set_aspect("equal")
    a2.set(title=r"$M(t)=(\sin 2t,\sin 3t)$: $V$ = arc length")
    a2.legend(frameon=False, fontsize=10, loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=3)
    a2.set_axis_off()
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-zigzag",
    node=NODE,
    caption="Зауваження на с. 689: неперервна функція без обмеженої варіації. M(1/n) = (−1)ⁿ/n, лінійна між сусідніми точками, M(0) = 0. Вона неперервна в 0, бо |M(x)| ≤ x; але сума приростів по розбиттю 0 < 1/N < … < 1/2 < 1 — це (1 + ½) + (½ + ⅓) + … ≈ 2 ln N → ∞. Праворуч: частинні суми (точки) і 2 ln N + const (лінія) у логарифмічному масштабі за N. Для порівняння x² sin(1/x) (задача 1) — ліпшицева на [0, 1], і її варіація скінченна.",
)
def zigzag(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0, 4.6))
    xs = np.concatenate([np.linspace(1e-4, 0.05, 3000), np.linspace(0.05, 1, 2000)])
    a1.plot(xs, B.zigzag(xs), color=RUST, lw=1.4)
    a1.plot(xs, xs, color=GREY, lw=0.8, ls="--")
    a1.plot(xs, -xs, color=GREY, lw=0.8, ls="--")
    ks = np.arange(1, 12)
    a1.plot(1 / ks, (-1.0) ** ks / ks, "o", color=INK, ms=4)
    a1.set(xlim=(0, 1.02), xlabel="$x$", title=r"$M(1/n)=(-1)^n/n$, $|M(x)|\leq x$")
    _spines(a1)
    ns = np.unique(np.logspace(0.4, 4, 30).astype(int))
    vs = [B.zigzag_partial_variation(n) for n in ns]
    a2.semilogx(ns, vs, "o", color=RUST, ms=5, label="partition sums")
    a2.semilogx(
        ns, 2 * np.log(ns) + (vs[-1] - 2 * np.log(ns[-1])), color=INK, lw=1, label=r"$2\ln N+$const"
    )
    a2.set(xlabel="$N$", title=r"$\sum_\Delta\to\infty$")
    a2.legend(frameon=False)
    _spines(a2)
    fig.tight_layout()
    return fig


def _jordan_fn(x):
    x = np.asarray(x, dtype=float)
    return np.sin(3 * x) + 0.3 * x + np.where(x > 1.2, -0.8, 0.0) + np.where(x > 2.4, 0.5, 0.0)


@figure(
    f"{NODE}-jordan",
    node=NODE,
    caption="Теореми 84₂ і 86. M (чорна) — гладка частина плюс стрибки в 1.2 (−0.8) і 2.4 (+0.5), неперервна зліва. Функція варіації V(x) = V([0, x]; M) (іржава, (IV, 9; 20)) зростає і стрибає в тих самих точках на |стрибок M|, лишаючись неперервною зліва — теорема 84₂. W = V − M (зелена) теж зростає, бо V(y) − V(x) ≥ M(y) − M(x) (IV, 9; 21). Отже, M = V − W — різниця двох зростаючих функцій (розклад Жордана). Штрих — додатна й від'ємна варіації (V ± M)/2.",
)
def jordan(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10.0, 5.2))
    jumps = (1.2, 2.4)
    grid = np.sort(np.concatenate([np.linspace(0, 3, 1201), [j + 1e-7 for j in jumps]]))
    v = B.variation_function(_jordan_fn, 0.0, grid, n=3001, extra=jumps)

    def vfun(x):
        return np.interp(x, grid, v)

    def wfun(x):
        return vfun(x) - _jordan_fn(x)

    for fn, col in ((_jordan_fn, INK), (vfun, RUST), (wfun, GREEN)):
        _step_plot(ax, fn, 0, 3, jumps, col)
    xs = np.linspace(0, 3, 601)
    ax.plot(xs, (vfun(xs) + _jordan_fn(xs)) / 2, color=RUST, lw=1, ls="--")
    ax.plot(xs, (vfun(xs) - _jordan_fn(xs)) / 2, color=GREEN, lw=1, ls="--")
    ax.text(2.8, float(vfun(2.8)) + 0.2, "$V$", color=RUST, fontsize=14)
    ax.text(2.6, float(wfun(2.6)) + 0.25, "$W=V-M$", color=GREEN, fontsize=14)
    ax.text(2.8, float(_jordan_fn(2.8)) + 0.25, "$M$", color=INK, fontsize=14)
    ax.set(xlabel="$x$", title="$M=V-W$, both increasing")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-fine-partitions",
    node=NODE,
    caption="Теорема 85: якщо M неперервна зліва, то суми (IV, 9; 6) по будь-яких розбиттях з кроком ≤ η прямують до V(M) при η → 0 — супремум можна замінити границею, як у сумах Рімана. Синя: мінімальна сума по 20 випадковим розбиттям для M = sin 6x + стрибки (неперервна зліва); відставання від V лінійне за η — у клітинці зі стрибком втрачається O(η·|M′|). Іржава: індикатор однієї ірраціональної точки — V = 2, але розбиття, що її оминають (а випадкові розбиття оминають її завжди), дають 0. Неперервність зліва в теоремі 85 суттєва.",
)
def fine_partitions(rng: np.random.Generator) -> plt.Figure:
    rng = np.random.default_rng(4)
    jumps = (0.31, 0.62, 0.77)

    def m(x):
        x = np.asarray(x, dtype=float)
        return np.sin(6 * x) + sum(np.where(x > j, 0.5, 0.0) for j in jumps)

    p = np.sqrt(2) / 3

    def spike(x):
        return np.where(np.abs(np.asarray(x, float) - p) < 1e-15, 1.0, 0.0)

    v = B.variation(m, 0, 1, n=8001, extra=jumps)
    etas = np.logspace(-0.5, -4, 12)
    sums = B.fine_partition_sums(m, 0.0, 1.0, etas, rng, trials=20)
    sp = B.fine_partition_sums(spike, 0.0, 1.0, etas, rng, trials=5)
    fig, ax = plt.subplots(figsize=(9.0, 4.8))
    ax.semilogx(etas, sums, "o-", color=BLUE, label=r"$\sin 6x+$jumps (left-continuous)")
    ax.axhline(v, color=BLUE, lw=0.8, ls="--")
    ax.text(etas[0], v + 0.08, f"V = {v:.3f}", color=BLUE)
    ax.semilogx(etas, sp, "s-", color=RUST, label=r"indicator of $\{\sqrt{2}/3\}$")
    ax.axhline(2.0, color=RUST, lw=0.8, ls="--")
    ax.text(etas[0], 2.08, "V = 2", color=RUST)
    ax.invert_xaxis()
    ax.set(xlabel=r"mesh $\eta$", ylabel=r"$\min\sum_\Delta$")
    ax.legend(frameon=False, loc="center right")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-cdf",
    node=NODE,
    caption="Функція розподілу як невизначений інтеграл міри. Закон μ = 0.3δ₀ + 0.7·e^{−x}dx (x > 0) — змішана випадкова величина (атом у нулі плюс експонента). За Шварцем M(x) = μ(]−∞, x[) — неперервна зліва (іржава, заповнена точка в 0 — значення 0); у ймовірнісній традиції F(x) = μ(]−∞, x]) — неперервна справа (синя, значення 0.3). Обидві — невизначені інтеграли тієї ж міри (теорема 82), різняться лише в атомі, і стрибок обох дорівнює μ({0}) = 0.3 (теорема 83). P(0 ≤ X < 1) = ∫₀¹ dμ = 0.3 + 0.7(1 − e^{−1}) — задача 4.",
)
def cdf(rng: np.random.Generator) -> plt.Figure:
    mu = B.LineMeasure([0.0], [0.3], lambda x: 0.7 * np.exp(-x) * (x > 0), kinks=(0.0,))
    m = B.indefinite(mu, -1.0)

    def f_right(x):
        return float(m(x)) + (0.3 if x == 0.0 else 0.0)

    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0, 4.4), sharey=True)
    for ax, fn, col, title in (
        (a1, m, RUST, r"Schwartz: $M(x)=\mu(]-\infty,x[)$"),
        (a2, f_right, BLUE, r"probability: $F(x)=\mu(]-\infty,x])$"),
    ):
        _step_plot(ax, fn, -1, 4, (0.0,), col)
        ax.set(title=title, xlabel="$x$", ylim=(-0.05, 1.05))
        ax.axhline(1, color=GREY, lw=0.8, ls=":")
        _spines(ax)
    a1.fill_between(
        np.linspace(0, 1, 50),
        0,
        [float(m(x)) for x in np.linspace(0, 1, 50)],
        color=GOLD,
        alpha=0.0,
    )
    a1.annotate(
        "",
        xy=(1.0, float(m(1.0))),
        xytext=(1.0, 0.0),
        arrowprops={"arrowstyle": "<->", "color": GOLD},
    )
    a1.text(1.08, 0.3, r"$\int_0^1 d\mu=M(1)-M(0)$", color=GOLD, fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-cos",
    node=NODE,
    caption="Задача 2: розклад Жордана для cos x на [0, 2π]. V(x) = 1 − cos x на [0, π], 3 + cos x на [π, 2π]; повна варіація 4. W = V − cos зростає: W = 1 − 2cos x на [0, π] і 3 на [π, 2π] — стала, бо там cos зростає і вся варіація «йде» в V.",
)
def task_cos(rng: np.random.Generator) -> plt.Figure:
    xs = np.linspace(0, 2 * np.pi, 801)
    v, w = B.jordan(np.cos, 0.0, xs, n=4001)
    fig, ax = plt.subplots(figsize=(9.0, 4.4))
    ax.plot(xs, np.cos(xs), color=INK, lw=2, label=r"$M=\cos x$")
    ax.plot(xs, v, color=RUST, lw=2, label="$V$")
    ax.plot(xs, w, color=GREEN, lw=2, label="$W=V-M$")
    ax.set_xticks([0, np.pi, 2 * np.pi], ["0", r"$\pi$", r"$2\pi$"])
    ax.legend(frameon=False, loc="upper left")
    _spines(ax)
    return fig


# ── Частина 2 ───────────────────────────────────────────────────────────────────────────


def _p87(t):
    return np.array([np.cos(3 * t) + 0.3, np.sin(2 * t)])


@figure(
    f"{NODE}-thm87",
    node=NODE,
    caption="Теорема 87 і наслідок (IV, 9; 35). Ліворуч: густина p(t) = (cos 3t + 0.3, sin 2t) і її норма ‖p(t)‖; площа під ‖p‖ на [0, x] — це ∫‖p‖. Праворуч: крива M(x) = ∫₀ˣ p dt (невизначений інтеграл векторної густини) з вписаними ламаними на 4, 8 і 64 ланки. Довжини ламаних (IV, 9; 24) не перевищують ∫‖p‖ — бо ‖∫p‖ ≤ ∫‖p‖ на кожному відрізку — і прямують до нього: V([0, 2π]; M) = ∫₀^{2π}‖p‖ dt. Нерівність строга, коли p «повертає» всередині відрізка розбиття (скорочення в ∫p).",
)
def thm87(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0, 5.0), gridspec_kw={"width_ratios": [1.15, 1]})
    T = 2 * np.pi
    ts = np.linspace(0, T, 600)
    pv = np.array([_p87(t) for t in ts])
    nrm = np.linalg.norm(pv, axis=1)
    a1.plot(ts, pv[:, 0], color=BLUE, lw=1.3, label="$p_1$")
    a1.plot(ts, pv[:, 1], color=GREEN, lw=1.3, label="$p_2$")
    a1.fill_between(ts, nrm, color=RUST, alpha=0.18)
    a1.plot(ts, nrm, color=RUST, lw=2, label=r"$\|p\|$")
    a1.axhline(0, color=GREY, lw=0.8)
    a1.set(xlabel="$t$", title=r"density $p$ and $\|p\|$")
    a1.legend(frameon=False, ncol=3, loc="upper right")
    _spines(a1)
    m = B.indefinite(B.LineMeasure(density=_p87), 0.0)
    curve = np.array([m(t) for t in ts])
    a2.plot(curve[:, 0], curve[:, 1], color=INK, lw=2.2, label="$M$")
    _, total = B.variation_of_density_integral(_p87, 0, T, n=8001)
    for k, col in ((4, GOLD), (8, PURPLE), (64, BLUE)):
        cuts = np.linspace(0, T, k + 1)
        poly = np.array([m(c) for c in cuts])
        length = B.partition_sum(m, cuts)
        a2.plot(
            poly[:, 0],
            poly[:, 1],
            "o-",
            color=col,
            lw=1.2,
            ms=3.5,
            alpha=0.9,
            label=f"{k} chords: {length:.3f}",
        )
    a2.set_title(rf"$\int_0^{{2\pi}}\|p\|\,dt={total:.3f}$")
    a2.set_aspect("equal")
    a2.legend(frameon=False, fontsize=9, loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=2)
    _spines(a2)
    fig.tight_layout()
    return fig


def _m88(x):
    x = float(x)
    return 0.4 * np.sin(2 * x) + 0.5 * x + (0.7 if x > 0.8 else 0.0) - (0.5 if x > 2.2 else 0.0)


@figure(
    f"{NODE}-derivative-measure",
    node=NODE,
    caption="Теорема 88: кожна неперервна зліва функція локально обмеженої варіації — невизначений інтеграл єдиної міри dM («похідна міра»). Ліворуч: M(x) = 0.4 sin 2x + 0.5x + 0.7·[x > 0.8] − 0.5·[x > 2.2]. Праворуч: відновлена dM — атоми +0.7 у 0.8 і −0.5 у 2.2 (стрибки M, теорема 83) плюс густина M′(x) = 0.8 cos 2x + 0.5 на гладких шматках. Знизу: |dM| (найменша абсолютна мажоранта) має функцією розподілу варіацію V([0, x]; M) — формула (IV, 9; 36).",
)
def derivative_measure(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(2, 2, figsize=(13.0, 7.4), sharex=True)
    a, b = 0.0, 3.0
    jumps = [0.8, 2.2]
    _step_plot(axs[0, 0], _m88, a, b, jumps, RUST)
    axs[0, 0].set_title("$M$: left-continuous, BV")
    pts, masses, xs, dens = B.derivative_measure(_m88, a, b, n=3001)
    ax = axs[0, 1]
    ax.fill_between(xs, dens, color=BLUE, alpha=0.2)
    ax.plot(xs, dens, color=BLUE, lw=1.6, label="density $M'(x)$")
    for x, c in zip(pts, masses, strict=True):
        ax.annotate(
            "", xy=(x, c), xytext=(x, 0), arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2}
        )
        ax.text(x + 0.05, c * 0.85, rf"${c:+.1f}\,\delta_{{({x:.1f})}}$", color=RUST, fontsize=11)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set_title(r"$dM=\sum c_\nu\delta_{(a_\nu)}+M'(x)\,dx$")
    ax.set_ylim(-0.7, 1.45)
    ax.legend(frameon=False, loc="lower left")
    ax = axs[1, 1]
    ax.fill_between(xs, np.abs(dens), color=PURPLE, alpha=0.2)
    ax.plot(xs, np.abs(dens), color=PURPLE, lw=1.6, label="$|M'(x)|$")
    for x, c in zip(pts, masses, strict=True):
        ax.annotate(
            "",
            xy=(x, abs(c)),
            xytext=(x, 0),
            arrowprops={"arrowstyle": "-|>", "color": PURPLE, "lw": 2},
        )
    ax.set(title=r"$|dM|$ (least absolute majorant)", xlabel="$x$")
    ax.legend(frameon=False, loc="upper right")
    ax = axs[1, 0]
    grid = np.linspace(a, b, 301)
    vf = B.variation_function(_m88, a, grid, n=6001, extra=jumps)
    ax.plot(grid, vf, color=PURPLE, lw=2, label=r"$V([0,x];M)=|dM|([0,x[)$")
    ax.set(xlabel="$x$", title="variation function")
    ax.legend(frameon=False, loc="upper left")
    for ax in axs.flat:
        _spines(ax)
    fig.tight_layout()
    return fig


def _lissajous(t):
    return np.array([np.sin(3 * t), np.sin(2 * t + 0.4)])


@figure(
    f"{NODE}-path-length",
    node=NODE,
    caption="Довжина шляху (с. 701–703) — повна варіація M, тобто точна верхня грань довжин вписаних ламаних; за теоремою 85 (M неперервна) — і границя при дрібнішанні розбиття. Ліворуч: крива Ліссажу M(t) = (sin 3t, sin(2t + 0.4)), t ∈ [0, 2π], і вписані ламані на 7, 13, 48 ланок. Праворуч: довжина ламаної як функція числа ланок (рівномірні й випадкові розбиття): для вкладених розбиттів вона не спадає, а при дрібнішанні прямує до довжини кривої — і для випадкових розбиттів теж.",
)
def path_length(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0, 5.2))
    T = 2 * np.pi
    ts = np.linspace(0, T, 800)
    cur = np.array([_lissajous(t) for t in ts])
    a1.plot(cur[:, 0], cur[:, 1], color=INK, lw=2.2)
    for k, col in ((7, GOLD), (13, PURPLE), (48, BLUE)):
        cuts = np.linspace(0, T, k + 1)
        poly = np.array([_lissajous(c) for c in cuts])
        a1.plot(poly[:, 0], poly[:, 1], "o-", color=col, lw=1.3, ms=3.5, label=f"{k} chords")
    a1.set_aspect("equal")
    a1.legend(frameon=False, fontsize=9, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    a1.set_title("inscribed polygons")
    _spines(a1)
    total = B.path_length(_lissajous, 0, T, n=20001)
    ks = np.unique(np.geomspace(2, 400, 30).astype(int))
    unif = [B.partition_sum(_lissajous, np.linspace(0, T, k + 1)) for k in ks]
    rand = [B.partition_sum(_lissajous, np.sort(np.r_[0, rng.uniform(0, T, k - 1), T])) for k in ks]
    a2.semilogx(ks, unif, "o-", color=BLUE, ms=4, label="uniform partitions")
    a2.semilogx(ks, rand, "s", color=GOLD, ms=4, alpha=0.8, label="random partitions")
    a2.axhline(total, color=RUST, ls="--", lw=1.5, label=f"length $V(M)={total:.3f}$")
    a2.set(xlabel="number of chords", ylabel="polygon length", title="sup = limit (Theorem 85)")
    a2.legend(frameon=False, loc="lower right")
    _spines(a2)
    fig.tight_layout()
    return fig


def _stop_path(t):
    u = np.clip(t, 0, 1.5) + np.clip(t - 2.5, 0, 1.5)
    return np.array([np.cos(2 * u) * (1 + 0.3 * u), np.sin(2 * u) * (1 + 0.3 * u)])


@figure(
    f"{NODE}-arc-length",
    node=NODE,
    caption="Криволінійна абсциса (с. 703–704). Шлях M(t) — спіраль, яка на t ∈ [1.5, 2.5] стоїть на місці. Ліворуч: точки M(tₖ) для рівномірних tₖ (нерівномірні на кривій) і для рівномірних значень s (натуральна параметризація M₀: рівні дуги). Праворуч: s(t) = V([0, t]; M) — неперервна (теорема 84₂) і зростає, але не строго: на плато M стала, тож M(t) = M₀(s(t)) з 1-ліпшицевою M₀ (IV, 9; 37₃). Міра ds на осі t — це «похідна міра» s: на плато вона нульова.",
)
def arc_length(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0, 5.2))
    T = 4.0
    ts = np.linspace(0, T, 800)
    cur = np.array([_stop_path(t) for t in ts])
    a1.plot(cur[:, 0], cur[:, 1], color=GREY, lw=4, alpha=0.6)
    tk = np.linspace(0, T, 25)
    pk = np.array([_stop_path(t) for t in tk])
    a1.plot(pk[:, 0], pk[:, 1], "o", color=RUST, ms=6, label="$M(t_k)$, uniform $t$")
    s_grid, p0 = B.natural_parametrization(_stop_path, 0, T, n=4001)
    sel = np.linspace(0, len(s_grid) - 1, 25).astype(int)
    a1.plot(p0[sel, 0], p0[sel, 1], "D", color=BLUE, ms=4, label="$M_0(s_k)$, uniform $s$")
    a1.set_aspect("equal")
    a1.legend(frameon=False, loc="upper left", bbox_to_anchor=(0.0, -0.08), ncol=2)
    a1.set_title("natural parametrization")
    _spines(a1)
    grid = np.linspace(0, T, 401)
    s = B.arc_length_function(_stop_path, grid, n=8001)
    a2.plot(grid, s, color=PURPLE, lw=2.2, label="$s(t)=V([0,t];M)$")
    a2.axvspan(1.5, 2.5, color=GOLD, alpha=0.15, label="$M$ stops: $s$ constant")
    a2.set(xlabel="$t$", ylabel="$s$", title="curvilinear abscissa")
    a2.legend(frameon=False, loc="upper left")
    _spines(a2)
    fig.tight_layout()
    return fig


def _rect_curve(t):
    return np.array([np.cos(t) + 0.35 * np.cos(5 * t), np.sin(t) + 0.35 * np.sin(5 * t)])


@figure(
    f"{NODE}-thm88-2",
    node=NODE,
    caption="Теорема 88₂: образ спрямлюваного шляху в ℝⁿ (n ≥ 2) має нульову міру dx₁ ⊗ … ⊗ dxₙ. У натуральній параметризації ділимо дугу на шматки довжини ≤ η; кожен шматок лежить у кубі (квадраті) зі стороною η з центром у середині дуги — бо відстань до середини не більша за половину довжини дуги. Сумарна площа ≤ η·L → 0. Ліворуч — 12, посередині — 48 квадратів; праворуч — сума площ ηL проти η. Для неспрямлюваних шляхів це хибно (крива Пеано, §10).",
)
def thm88_2(rng: np.random.Generator) -> plt.Figure:
    from matplotlib.patches import Rectangle

    fig, axs = plt.subplots(1, 3, figsize=(14.5, 4.8), gridspec_kw={"width_ratios": [1, 1, 1.1]})
    T = 2 * np.pi
    s_grid, p0 = B.natural_parametrization(_rect_curve, 0, T, n=6001)
    total = s_grid[-1]
    for ax, k in ((axs[0], 12), (axs[1], 48)):
        ax.plot(p0[:, 0], p0[:, 1], color=INK, lw=1.8)
        eta = total / k
        for i in range(k):
            mid = np.searchsorted(s_grid, (i + 0.5) * eta).clip(0, len(s_grid) - 1)
            cx, cy = p0[mid]
            ax.add_patch(
                Rectangle(
                    (cx - eta / 2, cy - eta / 2), eta, eta, fc=BLUE, ec=BLUE, alpha=0.25, lw=0.8
                )
            )
        ax.set_aspect("equal")
        ax.set_title(rf"{k} squares, $\eta={eta:.2f}$, area $\leq {k * eta**2:.2f}$")
        _spines(ax)
    ks = np.geomspace(8, 2000, 25)
    etas = total / ks
    axs[2].loglog(etas, ks * etas**2, "o-", color=RUST, ms=4, label=r"$\sum\eta^2=\eta L$")
    axs[2].set(xlabel=r"$\eta$", ylabel="covering area", title=r"area $\to 0$ as $\eta\to 0$")
    axs[2].legend(frameon=False)
    _spines(axs[2])
    fig.tight_layout()
    return fig


# ── Частина 3 ───────────────────────────────────────────────────────────────────────────


def _step3(x):
    return float(np.floor(3 * x) % 2)


@figure(
    f"{NODE}-thm89",
    node=NODE,
    caption="Теореми 89 і 90. Ліворуч: f — ступінчаста (0 і 1 по черзі на [k/3, (k+1)/3[) і її невизначений інтеграл F (ламана). Різницеві частки (F(c + h) − F(c))/h при h → 0 прямують до f(c) там, де f неперервна (зелені точки), а у точках стрибку — праві до f(c + 0), ліві до f(c − 0): F має лише односторонні похідні. Праворуч: |F′| для F(x) = x² sin(1/x²) — функція диференційовна всюди (F′(0) = 0), але її похідна необмежена й не інтегровна за Лебегом (зауваження 3°): F не є невизначеним інтегралом своєї похідної.",
)
def thm89(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0, 4.8))
    mu = B.LineMeasure(density=_step3, kinks=(1 / 3, 2 / 3, 1.0, 4 / 3))
    big_f = B.indefinite(mu, 0.0)
    xs = np.linspace(0, 1.5, 301)
    a1.plot(
        xs,
        [_step3(x) for x in xs],
        color=GREY,
        lw=4,
        alpha=0.6,
        label="$f$",
        drawstyle="steps-post",
    )
    a1.plot(xs, [float(big_f(x)) for x in xs], color=BLUE, lw=2, label="$F=\\int_0^x f$")
    for c in (0.15, 0.5, 0.85, 1.2):
        q = float(B.difference_quotient(big_f, c, 1e-4))
        a1.plot(c, q, "o", color=GREEN, ms=7)
    for c in (1 / 3, 2 / 3, 1.0):
        a1.plot(c, float(B.difference_quotient(big_f, c, 1e-4)), ">", color=RUST, ms=8)
        a1.plot(c, float(B.difference_quotient(big_f, c, -1e-4)), "<", color=PURPLE, ms=8)
    a1.plot([], [], "o", color=GREEN, label="$F'(c)=f(c)$")
    a1.plot([], [], ">", color=RUST, label="right quotient")
    a1.plot([], [], "<", color=PURPLE, label="left quotient")
    a1.set(xlabel="$x$", title="derivative of an indefinite integral")
    a1.legend(frameon=False, loc="upper left", fontsize=9)
    _spines(a1)
    x2 = np.linspace(0.02, 0.6, 20000)
    d = 2 * x2 * np.sin(1 / x2**2) - 2 / x2 * np.cos(1 / x2**2)
    a2.plot(x2, np.abs(d), color=RUST, lw=0.6)
    a2.plot(x2, 2 / x2, color=INK, lw=1.2, ls="--", label="$2/x$ envelope")
    a2.set(
        xlabel="$x$",
        ylabel="$|F'(x)|$",
        title=r"$F=x^2\sin(1/x^2)$: $F'$ exists, $\int|F'|=\infty$",
        yscale="log",
        ylim=(1e-2, 2e2),
    )
    a2.legend(frameon=False, loc="upper right")
    _spines(a2)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-repeated-primitive",
    node=NODE,
    caption="Теорема 91. Ліворуч: f(x) = cos 3x + x і її послідовні первісні F₁, F₂, F₃ з нулями похідних у c = 0, обчислені одним інтегралом (IV, 9; 41) F_m(x) = ∫₀ˣ (x − ξ)^{m−1}/(m − 1)! f(ξ) dξ (лінії) і повторним інтегруванням (точки). Праворуч — доведення: подвійний інтеграл по трикутнику A = {c ≤ ξ ≤ t ≤ x} (IV, 9; 44); інтегруючи спершу по t (горизонтальні відрізки від ξ до x), отримуємо ядро (x − ξ)^{m−1}/(m − 1)! (теорема Фубіні, (IV, 9; 45)).",
)
def repeated_primitive(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0, 5.0), gridspec_kw={"width_ratios": [1.3, 1]})

    def f(x):
        return np.cos(3 * x) + x

    xs = np.linspace(0, 2, 801)
    a1.plot(xs, f(xs), color=GREY, lw=3, alpha=0.7, label="$f$")
    it = [B.iterated_primitive(f, 0.0, m, xs)[:, 0] for m in (1, 2, 3)]
    for m, col in zip((1, 2, 3), (BLUE, GREEN, RUST), strict=True):
        vals = [float(B.repeated_primitive(f, 0.0, m, x)[0]) for x in xs[::40]]
        a1.plot(xs[::40], vals, "o", color=col, ms=5)
        a1.plot(xs, it[m - 1], color=col, lw=1.8, label=f"$F_{m}$")
    a1.set(xlabel="$x$", title=r"$F_m(x)=\int_0^x\frac{(x-\xi)^{m-1}}{(m-1)!}f(\xi)\,d\xi$")
    a1.legend(frameon=False, loc="upper left")
    _spines(a1)
    x = 1.0
    a2.add_patch(Polygon([[0, 0], [x, x], [0, x]], closed=True, fc=BLUE, alpha=0.18, ec=BLUE))
    for xi in np.linspace(0.05, 0.95, 10):
        a2.annotate(
            "",
            xy=(xi, x),
            xytext=(xi, xi),
            arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 1},
        )
    a2.plot([0, 1.1], [0, 1.1], color=GREY, lw=1)
    a2.text(0.12, 0.8, "$A$", fontsize=15, color=BLUE)
    a2.text(0.78, 0.66, r"$\xi=t$", fontsize=11, color=INK, rotation=45)
    a2.set(
        xlabel=r"$\xi$",
        ylabel="$t$",
        xlim=(-0.05, 1.15),
        ylim=(-0.05, 1.15),
        title=r"$c\leq\xi\leq t\leq x$: integrate $t$ first",
    )
    a2.set_aspect("equal")
    _spines(a2)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-taylor",
    node=NODE,
    caption="Наслідок 2 (IV, 9; 47): формула Тейлора з інтегральним залишком для sin навколо c = 0. Ліворуч: многочлени Тейлора степенів 1, 3, 5, 7 і sin. Праворуч: залишок R_m(x) = ∫₀ˣ (x − ξ)^m/m! sin^{(m+1)}(ξ) dξ, обчислений квадратурою (лінії), збігається з sin x − P_m(x) (точки), а сіра штрихова — оцінка (IV, 9; 51) |x|^{m+1}/(m + 1)!. Для дійсних функцій залишок можна записати у формі Лагранжа (50) з θ ∈ ]0, 1[; для векторних — лише інтегральна форма або оцінка.",
)
def taylor(rng: np.random.Generator) -> plt.Figure:
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0, 4.8))
    derivs = [np.sin, np.cos, lambda t: -np.sin(t), lambda t: -np.cos(t)] * 3
    xs = np.linspace(-4, 4, 401)
    a1.plot(xs, np.sin(xs), color=INK, lw=2.5, label=r"$\sin$")
    cols = [GOLD, GREEN, BLUE, RUST]
    for m, col in zip((1, 3, 5, 7), cols, strict=True):
        poly = [float(B.taylor_integral(derivs, 0.0, x, m)[0]) for x in xs]
        a1.plot(xs, poly, color=col, lw=1.6, label=f"$P_{m}$")
    a1.set(ylim=(-2.5, 2.5), xlabel="$x$", title="Taylor polynomials")
    a1.legend(frameon=False, loc="lower right", ncol=2)
    _spines(a1)
    xr = np.linspace(0.05, 4, 40)
    for m, col in zip((1, 3, 5, 7), cols, strict=True):
        rem = [abs(float(B.taylor_integral(derivs, 0.0, x, m)[1][0])) for x in xr]
        true = [abs(np.sin(x) - float(B.taylor_integral(derivs, 0.0, x, m)[0])) for x in xr[::4]]
        a2.semilogy(xr, rem, color=col, lw=1.6, label=f"$|R_{m}|$")
        a2.semilogy(xr[::4], true, "o", color=col, ms=4)
        a2.semilogy(xr, xr ** (m + 1) / math.factorial(m + 1), color=col, lw=1, ls="--", alpha=0.6)
    a2.set(xlabel="$x$", title="integral remainder vs bound (51)")
    a2.legend(frameon=False, loc="lower right", ncol=2)
    _spines(a2)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-by-parts",
    node=NODE,
    caption="Теорема 92, 2° — інтегрування частинами для мір (рис. 19). Квадрат [a, b[ × [a, b[ з мірою λ₀ ⊗ λ₀ розбито на трикутник 1 (y < x), трикутник 2 (x < y) і діагональ 3. Інтеграл B(f(x), g(y)) по квадрату — це B(M(b) − M(a), N(b) − N(a)) (59); по 1 і 2 — два доданки формули (55); по діагоналі — Σ B(μ({x}), ν({x})) (64). Ліворуч — μ і ν без спільних атомів: діагональ нічого не дає. Праворуч — спільний атом у c: діагональ дає μ({c})ν({c}), і формула ламається (тест `test_thm92_common_atom_breaks_formula`).",
)
def by_parts(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12.0, 5.6))
    for ax, common in zip(axs, (False, True), strict=True):
        ax.add_patch(Polygon([[0, 0], [1, 0], [1, 1]], closed=True, fc=BLUE, alpha=0.15, ec="none"))
        ax.add_patch(
            Polygon([[0, 0], [0, 1], [1, 1]], closed=True, fc=GREEN, alpha=0.15, ec="none")
        )
        ax.plot([0, 1], [0, 1], color=RUST, lw=2.5)
        ax.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], color=INK, lw=1)
        ax.text(0.7, 0.25, "1", fontsize=18, color=BLUE)
        ax.text(0.25, 0.7, "2", fontsize=18, color=GREEN)
        ax.text(0.52, 0.42, "3", fontsize=16, color=RUST)
        mu_atoms = [0.3, 0.55]
        nu_atoms = [0.75] if not common else [0.55]
        for x in mu_atoms:
            ax.axvline(x, color=BLUE, lw=1, ls=":")
            ax.plot(x, -0.04, "^", color=BLUE, ms=8, clip_on=False)
        for y in nu_atoms:
            ax.axhline(y, color=GREEN, lw=1, ls=":")
            ax.plot(-0.04, y, ">", color=GREEN, ms=8, clip_on=False)
        for x in mu_atoms:
            for y in nu_atoms:
                on_diag = abs(x - y) < 1e-9
                ax.plot(x, y, "o", color=RUST if on_diag else GREY, ms=11 if on_diag else 6)
        ax.set(
            xlim=(-0.08, 1.05),
            ylim=(-0.08, 1.05),
            xlabel="$x$ (measure $\\mu$)",
            ylabel="$y$ (measure $\\nu$)",
        )
        ax.set_aspect("equal")
        ax.set_title(
            "no common atoms: diagonal = 0"
            if not common
            else r"common atom $c$: diagonal $=\mu(\{c\})\nu(\{c\})$",
            fontsize=11,
        )
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-tangent",
    node=NODE,
    caption="Теорема 89₂. Ліворуч: шлях M(t) = (cos t + 0.4 cos 3t, sin t − 0.4 sin 3t) класу C¹ і одиничні вектори дотичної M′/‖M′‖ = dM₀/ds (IV, 9; 40₃). Дотична — до шляху в точці t, а не до образу: у точці самоперетину образ має дві дотичні (дві «гілки»). Посередині: вістря M(t) = (t², t³), де M′(0) = 0 — обидві півхорди прямують до одного й того самого напрямку (1, 0). Праворуч: відношення хорда/дуга → 1 при t′, t″ → t₀ (40₇) для гладкої точки.",
)
def tangent(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(15.0, 4.8), gridspec_kw={"width_ratios": [1.1, 1, 1]})

    def m(t):
        return np.array([np.cos(t) + 0.4 * np.cos(3 * t), np.sin(t) - 0.4 * np.sin(3 * t)])

    def dm(t):
        return np.array([-np.sin(t) - 1.2 * np.sin(3 * t), np.cos(t) - 1.2 * np.cos(3 * t)])

    ts = np.linspace(0, 2 * np.pi, 600)
    cur = np.array([m(t) for t in ts])
    ax = axs[0]
    ax.plot(*cur.T, color=INK, lw=2)
    for t in np.linspace(0, 2 * np.pi, 18, endpoint=False):
        p, u = m(t), B.unit_tangent(dm, t)
        ax.annotate(
            "",
            xy=p + 0.35 * u,
            xytext=p,
            arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 1.4},
        )
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax.set_title("unit tangent $M'/\\|M'\\|=dM_0/ds$", fontsize=11)
    ax = axs[1]
    tt = np.linspace(-1, 1, 400)
    cusp = np.array([[t**2, t**3] for t in tt])
    ax.plot(*cusp.T, color=INK, lw=2)
    for h, col in ((0.6, GOLD), (0.3, GREEN), (0.1, BLUE)):
        for sg in (1, -1):
            p = np.array([h**2, (sg * h) ** 3])
            ax.plot([0, p[0]], [0, p[1]], color=col, lw=2.2)
    ax.plot([0, 1.05], [0, 0], color=RUST, lw=1.2, ls="--")
    ax.text(0.62, 0.03, "half-tangents\n(both $\\to(1,0)$)", fontsize=9, color=RUST)
    ax.plot(0, 0, "o", color=RUST, ms=7)
    ax.set_title(r"cusp $(t^2,t^3)$: $M'(0)=0$", fontsize=11)
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax = axs[2]
    hs = np.geomspace(1e-3, 1.0, 30)

    def mm(t):
        return np.array([t, np.sin(2 * t)])

    def dmm(t):
        return np.array([1.0, 2 * np.cos(2 * t)])

    ax.semilogx(hs, [B.chord_arc_ratio(mm, dmm, 0.6, h) for h in hs], "o-", color=BLUE, ms=4)
    ax.axhline(1, color=GREY, ls="--")
    ax.set(
        xlabel="$h$ ($t'=t_0-h$, $t''=t_0+h$)",
        ylabel="chord / arc",
        title="(40$_7$): chord ~ arc",
        ylim=(0.85, 1.01),
    )
    _spines(ax)
    fig.tight_layout()
    return fig


# ── Частина 4 (с. 720–741): заміна змінної, невласні інтеграли, v.p. ───────────────────────


@figure(
    f"{NODE}-change-of-var",
    node=NODE,
    caption="Теорема 93 (IV, 9; 67) для немонотонної заміни ξ(t) = sin t на [α, β] = [0, 2π/3]: a = ξ(α) = 0, b = ξ(β) = √3/2. Ліворуч: ξ виходить за [a, b] — до 1 (сіра смуга), тож f має бути визначена на всьому образі ξ([α, β]), а не лише на [a, b] (прогалина у формулюванні). Посередині: ∫_a^b f dx для f(x) = 1 + x². Праворуч: f(ξ(t))ξ′(t) — додатна площа, поки ξ зростає (синя), від'ємна, поки спадає (руда); «зайвий» шматок [b, 1] проходиться двічі в протилежних напрямках і скорочується.",
)
def change_of_var(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(15.0, 4.6))
    al, be = 0.0, 2 * math.pi / 3
    b = math.sin(be)

    def f(x):
        return 1 + x**2

    ts = np.linspace(al, be, 400)
    ax = axs[0]
    ax.axhspan(b, 1.0, color=GREY, alpha=0.35, lw=0)
    ax.plot(ts, np.sin(ts), color=INK, lw=2.2)
    ax.axhline(b, color=RUST, lw=1, ls="--")
    ax.text(0.05, b + 0.02, "$b=\\xi(\\beta)$", color=RUST)
    ax.text(0.15, 0.925, "image leaves $[a,b]$", fontsize=10)
    ax.set(xlabel="$t$", ylabel="$x=\\xi(t)$", title="$\\xi(t)=\\sin t$ on $[0,2\\pi/3]$")
    _spines(ax)
    ax = axs[1]
    xs = np.linspace(0, 1, 300)
    ax.plot(xs, f(xs), color=INK, lw=2)
    xb = np.linspace(0, b, 200)
    ax.fill_between(xb, f(xb), color=GREEN, alpha=0.35)
    ax.axvline(b, color=RUST, lw=1, ls="--")
    val = b + b**3 / 3
    ax.set(xlabel="$x$", title=rf"$\int_a^b f\,dx={val:.4f}$", ylim=(0, 2.1))
    _spines(ax)
    ax = axs[2]
    g = f(np.sin(ts)) * np.cos(ts)
    ax.plot(ts, g, color=INK, lw=2)
    ax.fill_between(ts, g, where=g >= 0, color=BLUE, alpha=0.35)
    ax.fill_between(ts, g, where=g < 0, color=RUST, alpha=0.35)
    ax.axhline(0, color=GREY, lw=0.8)
    _lhs, rhs = B.change_of_variable(f, np.sin, np.cos, al, be)
    ax.set(xlabel="$t$", title=rf"$\int_\alpha^\beta f(\xi)\xi'\,dt={float(rhs[0]):.4f}$")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-improper",
    node=NODE,
    caption="Теорема 97 і наслідок 1. Ліворуч: невласний інтеграл ∫_0^{→b′} sin x/x → π/2 (синій), але ∫_0^{b′} |sin x|/x росте як (2/π) ln b′ (рудий): функція не інтегровна за Лебегом, тож писати ∫_{[0,+∞[} sin x/x dx некоректно — лише ∫_{[0,→+∞[} (виноска на с. 726). Праворуч: ∫_ε^1 dx/x^α і ∫_1^R dx/x^α за формулою (76) у логарифмічних осях: біля нуля скінченна границя лише при α < 1, на нескінченності — лише при α > 1; на ]0, +∞[ x^{−α} не інтегровна ні при якому α.",
)
def improper(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(13.0, 4.8))
    ax = axs[0]
    bs = np.geomspace(1, 2000, 400)
    si = np.array([B.sine_integral(x) for x in bs])
    ns = np.unique(np.geomspace(1, 600, 40).astype(int))
    ab = np.array([B.abs_sine_integral(int(n)) for n in ns])
    ax.semilogx(bs, si, color=BLUE, lw=2, label=r"$\int_0^{b'}\sin x/x\,dx$")
    ax.semilogx(
        ns * np.pi, ab, "o-", color=RUST, ms=3, lw=1.5, label=r"$\int_0^{b'}|\sin x|/x\,dx$"
    )
    ax.axhline(math.pi / 2, color=BLUE, lw=1, ls="--")
    ax.text(1.2, math.pi / 2 + 0.1, r"$\pi/2$", color=BLUE)
    ax.set(xlabel="$b'$", title="conditionally convergent, not Lebesgue")
    ax.legend(frameon=False, loc="upper left")
    _spines(ax)
    ax = axs[1]
    eps = np.geomspace(1e-8, 1, 200)
    rr = np.geomspace(1, 1e8, 200)
    for alpha, col in ((0.5, GREEN), (1.0, GOLD), (2.0, PURPLE)):
        near = np.array([B.power_integral(alpha, e, 1.0) for e in eps])
        far = np.array([B.power_integral(alpha, 1.0, r) for r in rr])
        ax.loglog(
            1 / eps,
            near,
            color=col,
            lw=2,
            label=rf"$\alpha={alpha:g}$: $\int_\varepsilon^1$ vs $1/\varepsilon$",
        )
        ax.loglog(rr, far, color=col, lw=2, ls="--")
    ax.set(
        xlabel=r"$1/\varepsilon$ (solid), $R$ (dashed)",
        ylabel="partial integral",
        title=r"$\int dx/x^\alpha$: $\alpha<1$ at $0$, $\alpha>1$ at $\infty$",
    )
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-abel",
    node=NODE,
    caption="Критерій Абеля (наслідок теореми 98) для u(x) = 1/(1 + x) і v(x) = sin 2x. Ліворуч: u спадає до 0 (обмежена варіація U(c) = u(c)), а «пелюстки» u·v по [kπ/λ, (k+1)π/λ] мають знаки (−1)ᵏ і спадні площі (виноска 2 на с. 733) — це знакозмінний ряд. Праворуч: частинні інтеграли ∫_c^d e^{iλx}u dx на комплексній площині при зростанні d: крива закручується до границі й не виходить із кола радіуса U(c)·2/λ (оцінка (84)).",
)
def abel(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(13.0, 4.8), gridspec_kw={"width_ratios": [1.5, 1]})
    lam = 2.0

    def u(x):
        return 1 / (1 + x)

    ax = axs[0]
    xs = np.linspace(0, 6 * np.pi, 1200)
    y = u(xs) * np.sin(lam * xs)
    ax.plot(xs, u(xs), color=GREY, lw=1.5, ls="--", label="$u$")
    ax.plot(xs, y, color=INK, lw=1.5)
    ax.fill_between(xs, y, where=y >= 0, color=BLUE, alpha=0.35)
    ax.fill_between(xs, y, where=y < 0, color=RUST, alpha=0.35)
    blocks = B.alternating_blocks(u, lam, 6)
    for k, val in enumerate(blocks):
        xm = (k + 0.5) * np.pi / lam
        ax.text(xm, -0.07 if val > 0 else 0.03, f"{val:+.2f}", ha="center", fontsize=9)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set(xlabel="$x$", title=r"$u(x)\sin\lambda x$: alternating lobes", xlim=(0, 6 * np.pi))
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    c = 1.0
    ds = np.linspace(c, c + 30, 600)
    from scipy import integrate

    vals = [0j]
    for lo, hi in itertools.pairwise(ds):
        re = integrate.quad(lambda x: u(x) * math.cos(lam * x), lo, hi)[0]
        im = integrate.quad(lambda x: u(x) * math.sin(lam * x), lo, hi)[0]
        vals.append(vals[-1] + complex(re, im))
    vals = np.array(vals)
    r = u(c) * 2 / lam
    th = np.linspace(0, 2 * np.pi, 200)
    ax.plot(r * np.cos(th), r * np.sin(th), color=RUST, lw=1.2, ls="--")
    ax.plot(vals.real, vals.imag, color=BLUE, lw=1.4)
    ax.plot(vals[-1].real, vals[-1].imag, "o", color=INK, ms=5)
    ax.set_aspect("equal")
    ax.set(
        title=r"$\int_c^d e^{i\lambda x}u\,dx$, $|\cdot|\leq U(c)\cdot 2/\lambda$",
        xlabel="Re",
        ylabel="Im",
    )
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-fresnel",
    node=NODE,
    caption="Інтеграли Френеля (IV, 9; 89)–(90), λ = 1. Ліворуч: cos x² і sin x² не прямують до нуля «за модулем» — вони коливаються дедалі частіше (нулі sin x² — у точках √(nπ), відстань між ними ~ √π/(2√n), виноска 3 на с. 735). Праворуч: точка (∫_0^b cos x², ∫_0^b sin x²) на площині — спіраль Корню (клотоїда); при b → ∞ вона накручується на граничну точку (½√(π/2), ½√(π/2)). Збіжність — умовна; заміна x = √t (теорема 99) зводить її до (87₂).",
    kind="webp",
    fps=12,
)
def fresnel(rng: np.random.Generator) -> FuncAnimation:
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.8), gridspec_kw={"width_ratios": [1.4, 1]})
    bmax = 6.0
    xs = np.linspace(0, bmax, 1500)
    spiral = np.array([B.fresnel_partial(x) for x in xs])
    lim = 0.5 * math.sqrt(math.pi / 2)
    frames = 60

    def update(fr):
        for ax in axs:
            ax.clear()
        b = bmax * (fr + 1) / frames
        m = xs <= b
        ax = axs[0]
        ax.plot(xs, np.cos(xs**2), color=BLUE, lw=1, alpha=0.4)
        ax.plot(xs, np.sin(xs**2), color=RUST, lw=1, alpha=0.4)
        ax.fill_between(xs[m], np.cos(xs[m] ** 2), color=BLUE, alpha=0.3, lw=0)
        ax.fill_between(xs[m], np.sin(xs[m] ** 2), color=RUST, alpha=0.3, lw=0)
        ax.axvline(b, color=INK, lw=1)
        ax.set(
            xlim=(0, bmax),
            ylim=(-1.1, 1.1),
            xlabel="$x$",
            title=r"$\cos x^2$ (blue), $\sin x^2$ (rust)",
        )
        _spines(ax)
        ax = axs[1]
        ax.plot(*spiral.T, color=GREY, lw=0.8)
        ax.plot(*spiral[m].T, color=PURPLE, lw=1.8)
        ax.plot(*spiral[m][-1], "o", color=INK, ms=6)
        ax.plot(lim, lim, "*", color=GOLD, ms=14)
        ax.set(
            xlim=(0, 1.0),
            ylim=(0, 1.0),
            xlabel=r"$\int_0^b\cos x^2$",
            ylabel=r"$\int_0^b\sin x^2$",
            title=f"Cornu spiral, $b={b:.2f}$",
        )
        ax.set_aspect("equal")
        _spines(ax)

    return FuncAnimation(fig, update, frames=frames)


@figure(
    f"{NODE}-principal-value",
    node=NODE,
    caption="Головне значення Коші (с. 736–738). Ліворуч: 1/x на [−1, 1] з вирізаним околом нуля. Симетричне вирізання ]−δ, δ[ — площі по обидва боки рівні й скорочуються (v.p. = 0 при кожному δ); вирізання ]−δ, 2δ[ лишає непарну «смужку» [δ, 2δ] з площею ln 2 (рудий) — тому невласного інтеграла з незалежними δ, δ′ немає. Праворуч, теорема 100: симетричні суми ∫_{δ<|x|<1} f для f = 1/x + |x|^{−1/2} (парна частина інтегровна — границя 4) і для f = 1/x + 1/|x| (парна частина 1/|x| не інтегровна — ростуть як 2 ln(1/δ)).",
)
def principal_value(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(13.0, 4.8))
    ax = axs[0]
    d = 0.12
    xl = np.linspace(-1, -d, 300)
    xr = np.linspace(2 * d, 1, 300)
    xm = np.linspace(d, 2 * d, 100)
    ax.fill_between(xl, 1 / xl, color=BLUE, alpha=0.3, lw=0)
    ax.fill_between(xr, 1 / xr, color=BLUE, alpha=0.3, lw=0)
    ax.fill_between(xm, 1 / xm, color=RUST, alpha=0.45, lw=0)
    xx = np.linspace(-1, -0.08, 300)
    ax.plot(xx, 1 / xx, color=INK, lw=2)
    ax.plot(-xx, -1 / xx, color=INK, lw=2)
    for x0 in (-d, d, 2 * d):
        ax.axvline(x0, color=GREY, lw=0.8, ls=":")
    for x0, lab in ((-d, r"$-\delta$"), (d, r"$\delta$"), (2 * d, r"$2\delta$")):
        ax.text(x0, -11.5, lab, ha="center")
    ax.text(0.17, 6.0, r"area $\ln 2$", color=RUST, fontsize=11)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set(
        ylim=(-12, 12),
        xlabel="$x$",
        title=r"$1/x$: symmetric cut $\Rightarrow 0$; cut $]-\delta,2\delta[\ \Rightarrow -\ln 2$",
    )
    _spines(ax)
    ax = axs[1]
    ds = np.geomspace(1e-8, 0.5, 40)
    g = [B.principal_value_sym(lambda x: 1 / x + abs(x) ** -0.5, 0, -1, 1, dd) for dd in ds]
    h = [B.principal_value_sym(lambda x: 1 / x + 1 / abs(x), 0, -1, 1, dd) for dd in ds]
    ax.semilogx(ds, g, "o-", color=GREEN, ms=3, label=r"$1/x+|x|^{-1/2}$ (v.p. $=4$)")
    ax.semilogx(ds, h, "o-", color=RUST, ms=3, label=r"$1/x+1/|x|$ (diverges)")
    ax.axhline(4, color=GREEN, lw=1, ls="--")
    ax.invert_xaxis()
    ax.set(
        xlabel=r"$\delta$", title=r"Theorem 100: v.p. exists $\Leftrightarrow$ even part integrable"
    )
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-sokhotski",
    node=NODE,
    caption="Теорема 101 (формула Сохоцького — Племеля). 1/(x + iy) = x/(x² + y²) − i·y/(x² + y²). При y → 0+ дійсна частина (синя) прямує до 1/x — в інтегралі це v.p.∫ f/x; уявна (руда, «лоренціан») має площу π при будь-якому y і стискається в точку — в інтегралі дає −iπ f(0). Праворуч: значення ∫_{−1}^{2} f(x)/(x + iy) dx для f(x) = e^{x}/(1 + x²) на комплексній площині при спаданні y; зірка — границя v.p.∫ f/x − iπ f(0) (98).",
    kind="webp",
    fps=12,
)
def sokhotski(rng: np.random.Generator) -> FuncAnimation:
    fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.8), gridspec_kw={"width_ratios": [1.4, 1]})
    frames = 60
    ys = np.geomspace(1.0, 0.01, frames)
    xs = np.linspace(-2, 2, 2001)

    def f(x):
        return math.exp(x) / (1 + x * x)

    a, b = -1.0, 2.0
    vals = np.array([B.sokhotski(f, a, b, y) for y in ys])
    target = complex(B.pv_cauchy(f, 0.0, a, b), -math.pi * f(0.0))

    def update(fr):
        for ax in axs:
            ax.clear()
        y = ys[fr]
        ax = axs[0]
        re = xs / (xs**2 + y**2)
        im = -y / (xs**2 + y**2)
        ax.plot(xs, re, color=BLUE, lw=1.8, label=r"$\mathrm{Re}=x/(x^2+y^2)$")
        ax.fill_between(xs, im, color=RUST, alpha=0.35, lw=0)
        ax.plot(xs, im, color=RUST, lw=1.8, label=r"$\mathrm{Im}=-y/(x^2+y^2)$, area $-\pi$")
        ax.plot(xs[xs > 0.05], 1 / xs[xs > 0.05], color=GREY, lw=1, ls="--")
        ax.plot(xs[xs < -0.05], 1 / xs[xs < -0.05], color=GREY, lw=1, ls="--")
        ax.set(ylim=(-12, 6), xlim=(-2, 2), xlabel="$x$", title=f"$1/(x+iy)$, $y={y:.3f}$")
        ax.legend(frameon=False, loc="lower left", fontsize=9)
        _spines(ax)
        ax = axs[1]
        ax.plot(vals.real, vals.imag, color=GREY, lw=1)
        ax.plot(vals[: fr + 1].real, vals[: fr + 1].imag, color=PURPLE, lw=2)
        ax.plot(vals[fr].real, vals[fr].imag, "o", color=INK, ms=6)
        ax.plot(target.real, target.imag, "*", color=GOLD, ms=15)
        ax.set(
            xlabel="Re", ylabel="Im", title=r"$\int_{-1}^{2} f/(x+iy)\to$ v.p.$\int f/x-i\pi f(0)$"
        )
        _spines(ax)

    return FuncAnimation(fig, update, frames=frames)


@figure(
    f"{NODE}-task-powers",
    node=NODE,
    caption="Задача 11. Область збіжності ∫_0^{→∞} xᵖ/(1 + x^q) dx на площині (p, q), q > 0: біля нуля підінтегральна функція ~ xᵖ (потрібно p > −1, наслідок 1 теореми 97), на нескінченності ~ x^{p−q} (потрібно q − p > 1). Усередині смуги інтеграл абсолютно збіжний, тобто це інтеграл Лебега, і дорівнює π/(q sin(π(p+1)/q)); точки — значення в кількох вузлах.",
)
def task_powers(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.0, 5.2))
    qs = np.linspace(0, 4.5, 200)
    ax.fill_between(qs, -1, np.maximum(qs - 1, -1), color=GREEN, alpha=0.3, lw=0)
    ax.plot(qs, -np.ones_like(qs), color=BLUE, lw=2, label="$p=-1$: diverges at $0$")
    ax.plot(qs, qs - 1, color=RUST, lw=2, label=r"$p=q-1$: diverges at $\infty$")
    for q, p in ((2.0, 0.0), (2.0, 0.5), (3.0, 1.0), (4.0, -0.5)):
        v = math.pi / (q * math.sin(math.pi * (p + 1) / q))
        ax.plot(q, p, "o", color=INK, ms=6)
        ax.annotate(f"{v:.3f}", (q, p), xytext=(6, 4), textcoords="offset points", fontsize=10)
    ax.set(
        xlabel="$q$",
        ylabel="$p$",
        xlim=(0, 4.5),
        ylim=(-2, 3.5),
        title=r"$\int_0^{\to\infty}x^p/(1+x^q)\,dx$ converges",
    )
    ax.legend(frameon=False, loc="upper left")
    _spines(ax)
    fig.tight_layout()
    return fig
