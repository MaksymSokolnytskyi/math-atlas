"""Гл. II §5 — послідовності, границі, збіжність: ε–n₀, подвійні границі, границя вздовж множини,
теореми 15–16; застосування (порядок границь, Гіббс, Монте-Карло) і задачі."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Polygon

from mathkit.core import sequences as S
from mathkit.figures import figure
from mathkit.figures.analysis.an_02_topology_open_closed import _bare
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.05"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _alt(n):
    return 1 + (-1.0) ** n / n


# ── 1°: означення ─────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-convergence",
    node=NODE,
    caption="Два обличчя збіжності x_n → l. Ліворуч — метричне: для смуги [l − ε, l + ε] є номер n₀, після якого всі члени в смузі (тут x_n = 1 + (−1)ⁿ/n, ε = 0,08, n₀ = 13). Праворуч — топологічне: будь-який окіл 𝒱 точки l містить усі члени, крім скінченної кількості (рудим — ті, що зовні). Друге формулювання не згадує метрики, тож збіжність — топологічне поняття.",
)
def convergence(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.3))
    ax = axs[0]
    n = np.arange(1, 41)
    x = _alt(n)
    eps = 0.08
    n0 = S.tail_index(x, 1.0, eps) + 1  # номер, не індекс масиву
    ax.axhspan(1 - eps, 1 + eps, color=BLUE, alpha=0.12)
    ax.axhline(1, color=BLUE, lw=0.8)
    inside = np.abs(x - 1) <= eps
    ax.plot(n[inside], x[inside], "o", color=BLUE, ms=4)
    ax.plot(n[~inside], x[~inside], "o", color=RUST, ms=4)
    ax.axvline(n0, color=INK, ls=":", lw=1)
    ax.text(n0 + 0.5, 1.4, f"$n_0 = {n0}$")
    ax.text(30, 1 + eps + 0.03, "$l + \\varepsilon$", color=BLUE, fontsize=10)
    ax.set(xlabel="$n$", ylabel="$x_n$", ylim=(-0.1, 1.6))
    _spines(ax)
    ax = axs[1]
    k = np.arange(1, 60)
    r = 1.6 / k**0.8
    pts = np.c_[r * np.cos(0.9 * k), r * np.sin(0.9 * k)]
    t = np.linspace(0, 2 * np.pi, 300)
    blob = np.c_[0.5 * np.cos(t) + 0.12 * np.cos(3 * t), 0.38 * np.sin(t) + 0.1 * np.sin(2 * t)]
    ax.add_patch(Polygon(blob, closed=True, fc=GREEN, alpha=0.12, ec=GREEN))
    from matplotlib.path import Path

    inside = Path(blob).contains_points(pts)
    ax.plot(*pts[inside].T, "o", color=BLUE, ms=3)
    ax.plot(*pts[~inside].T, "o", color=RUST, ms=4)
    for j in np.flatnonzero(~inside)[:6]:
        ax.text(pts[j, 0] + 0.05, pts[j, 1] + 0.05, f"$x_{{{j + 1}}}$", fontsize=9, color=RUST)
    ax.plot(0, 0, "+", color=INK, ms=10)
    ax.text(0.04, -0.12, "$l$")
    ax.text(0.35, 0.4, "$\\mathcal{V}$", color=GREEN, fontsize=13)
    _bare(ax, ((-1.6, 1.8), (-1.5, 1.5)))
    return fig


@figure(
    f"{NODE}-convergence-anim",
    node=NODE,
    kind="webp",
    fps=6,
    caption="ε зменшується — n₀ росте. Для x_n = 1 + (−1)ⁿ/n найменший n₀ дорівнює ⌊1/ε⌋ + 1: квантор «∀ε ∃n₀» означає, що для кожної смуги знайдеться свій хвіст, а не один n₀ на всіх.",
)
def convergence_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(7, 4))
    n = np.arange(1, 81)
    x = _alt(n)
    epss = np.geomspace(0.5, 0.0135, 30)
    band = ax.axhspan(0.5, 1.5, color=BLUE, alpha=0.12)
    ax.axhline(1, color=BLUE, lw=0.8)
    pts_in = ax.plot([], [], "o", color=BLUE, ms=4)[0]
    pts_out = ax.plot([], [], "o", color=RUST, ms=4)[0]
    vline = ax.axvline(1, color=INK, ls=":")
    txt = ax.text(45, 1.45, "")
    ax.set(xlabel="$n$", ylabel="$x_n$", ylim=(-0.1, 1.6), xlim=(0, 81))
    _spines(ax)

    def update(i):
        eps = epss[i]
        band.set_y(1 - eps)
        band.set_height(2 * eps)
        ok = np.abs(x - 1) <= eps
        pts_in.set_data(n[ok], x[ok])
        pts_out.set_data(n[~ok], x[~ok])
        n0 = S.tail_index(x, 1.0, eps) + 1
        vline.set_xdata([n0, n0])
        txt.set_text(f"$\\varepsilon = {eps:.3f}$,  $n_0 = {n0}$")
        return pts_in, pts_out, vline, txt

    return FuncAnimation(fig, update, frames=len(epss), blit=False)


# ── 2°–3°: подвійні послідовності ─────────────────────────────────────────────


@figure(
    f"{NODE}-double-limits",
    node=NODE,
    caption="Подвійні послідовності x_{m,n}, m, n = 1…40: синім — клітинки з |x_{m,n}| ≤ ε = 0,1. Збіжність «коли m і n → ∞» (2°) вимагає, щоб синім був кут m, n ≥ k; «коли m або n → ∞» (3°) — смуга «m ≥ k або n ≥ k» (Г-подібна зона). 1/(m + n) збігається в обох сенсах; 1/m + 1/n і (−1)^m/n — лише в першому (рядок n = 1 ніколи не малий); m/(m + n) не збігається взагалі: повторні границі 0 і 1 різні.",
)
def double_limits(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(14, 3.9))
    size, eps, k = 40, 0.1, 25
    m, n = np.meshgrid(np.arange(1, size + 1), np.arange(1, size + 1), indexing="ij")
    for ax, (name, f) in zip(axs, S.DOUBLE.items(), strict=True):
        good = np.abs(f(m.astype(float), n.astype(float))) <= eps
        ax.imshow(good.T, origin="lower", cmap=plt.matplotlib.colors.ListedColormap(["#f3e6dc", "#c9d7e6"]),
                  extent=(0.5, size + 0.5, 0.5, size + 0.5))  # fmt: skip
        ax.plot([k, k, size + 0.5], [size + 0.5, k, k], color=INK, lw=1.2)
        ax.plot([k, k], [0.5, size + 0.5], color=PURPLE, lw=0.9, ls="--")
        ax.plot([0.5, size + 0.5], [k, k], color=PURPLE, lw=0.9, ls="--")
        a = S.double_index(f, 0.0, eps, "and")
        o = S.double_index(f, 0.0, eps, "or")
        verdict = ("і: так" if a else "і: ні") + ", " + ("або: так" if o else "або: ні")
        ax.set_title(f"${name}$\n{verdict}", fontsize=10)
        ax.set(xlabel="$m$", ylabel="$n$" if ax is axs[0] else "")
    axs[0].text(k + 1, k + 1, "$m, n \\geq k$", fontsize=9)
    return fig


# ── загальне означення ───────────────────────────────────────────────────────


@figure(
    f"{NODE}-limit-along-set",
    node=NODE,
    caption="Загальне означення Шварца: f(x) → l, коли x → a по значеннях з A (a ∈ Ā). (а) Випадок 4°: A = ]a, +∞[ — границя справа; у стрибка ліва й права границі різні. (б) Випадок 5°: X = ℝ̄, A = ℝ, a = +∞ — sin x/x → 0 (смуга ±ε і поріг A). (в) Тонкість виноски 4: Шварц не виколює a. Для f, рівної 1 у нулі й 0 поза ним, границя вздовж A = ℝ ∖ {0} дорівнює 0, а вздовж A = ℝ її немає: кожен окіл нуля містить і значення 1, і значення 0.",
)
def limit_along_set(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(14, 3.8))
    ax = axs[0]
    x = np.linspace(-1, 1, 400)
    ax.plot(x[x < 0], 0.3 + 0.2 * x[x < 0], color=INK, lw=1.6)
    ax.plot(x[x > 0], 1 + 0.4 * x[x > 0] ** 2, color=BLUE, lw=2.2)
    ax.plot(0, 0.3, "o", mfc="white", mec=INK)
    ax.plot(0, 1, "o", mfc="white", mec=BLUE)
    ax.axvspan(0, 1, color=BLUE, alpha=0.07)
    ax.text(0.35, 0.55, "$A = ]a, +\\infty[$", color=BLUE)
    ax.text(0.05, 1.08, "$l_+ = 1$", color=BLUE, fontsize=10)
    ax.text(-0.95, 0.38, "$l_- = 0.3$", fontsize=10)
    ax.set(title="(а) границя справа", xlabel="$x$", ylim=(0, 1.6))
    _spines(ax)
    ax = axs[1]
    x = np.linspace(0.3, 60, 1500)
    eps = 0.05
    ax.plot(x, np.sin(x) / x, color=INK, lw=1.2)
    ax.axhspan(-eps, eps, color=BLUE, alpha=0.12)
    big_a = 1 / eps
    ax.axvline(big_a, color=RUST, ls=":")
    ax.text(big_a + 1, 0.6, "$x \\geq A = 1/\\varepsilon$", color=RUST)
    ax.set(title="(б) $x \\to +\\infty$: $\\sin x / x \\to 0$", xlabel="$x$", ylim=(-0.3, 1.0))
    _spines(ax)
    ax = axs[2]
    x = np.linspace(-1, 1, 200)
    ax.plot(x, 0 * x, color=INK, lw=1.6)
    ax.plot(0, 0, "o", mfc="white", mec=INK)
    ax.plot(0, 1, "o", color=RUST)
    ax.axvspan(-0.25, 0.25, color=GREEN, alpha=0.1)
    ax.text(
        -0.95, 0.75, "уздовж $\\mathbb{R} \\setminus \\{0\\}$: $\\to 0$", color=BLUE, fontsize=10
    )
    ax.text(-0.95, 0.55, "уздовж $\\mathbb{R}$: границі немає", color=RUST, fontsize=10)
    ax.text(0.05, 1.03, "$f(0) = 1$", color=RUST, fontsize=10)
    ax.set(title="(в) виколювати $a$ чи ні", xlabel="$x$", ylim=(-0.3, 1.3))
    _spines(ax)
    return fig


# ── теореми 15–16 ────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-closure-sequences",
    node=NODE,
    caption="Теорема 15: a ∈ Ā ⇔ є послідовність з A, що збігається до a. Тут A — відкритий круг, a = (1, 0) на межі (a ∈ Ā ∖ A). Доведення будує її явно: куля B(a, 1/n) перетинає A, беремо x_n у перетині. Без метрики (і зліченної бази околів) так зробити не можна — виноска Шварца.",
)
def closure_sequences(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.add_patch(Circle((0, 0), 1, fc=BLUE, alpha=0.1, ec=BLUE, ls="--"))
    a = np.array([1.0, 0.0])
    pts = rng.uniform(-1, 1, (80000, 2))
    disc = pts[np.linalg.norm(pts, axis=1) < 1]
    xs = S.witness_sequence(a, disc, 8)
    for k in range(1, 9):
        ax.add_patch(Circle(a, 1 / k, fc="none", ec=RUST, lw=0.7, alpha=0.7))
    ax.plot(*xs.T, "o-", color=RUST, ms=4, lw=0.8)
    for k in (1, 2, 3):
        ax.text(xs[k - 1, 0] - 0.05, xs[k - 1, 1] + 0.06, f"$x_{k}$", color=RUST, fontsize=10)
    ax.plot(*a, "o", color=INK)
    ax.text(1.03, -0.12, "$a$")
    ax.text(-0.6, 0.2, "$A$", color=BLUE, fontsize=14)
    ax.text(1.4, 0.75, "$B(a, 1/n)$", color=RUST, fontsize=10)
    _bare(ax, ((-1.2, 2.1), (-1.15, 1.15)))
    return fig


def _parabola_panel(ax):
    x = np.linspace(-1, 1, 401)
    xx, yy = np.meshgrid(x, x)
    z = S.parabola_fn(xx, yy)
    cs = ax.contourf(xx, yy, z, levels=np.linspace(-0.5, 0.5, 21), cmap="RdBu_r")
    cs.set_rasterized(True)
    t = np.linspace(-1, 1, 100)
    for k in (0.5, 2, -1):
        ax.plot(t, k * t, color=INK, lw=0.8, ls="--")
    ax.plot(t, t**2, color=GOLD, lw=2)
    n = np.arange(1, 9)
    ax.plot(1 / n, 1 / n**2, "o", color=INK, mec="white", ms=7)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), aspect="equal", xlabel="$x$", ylabel="$y$")
    return cs


@figure(
    f"{NODE}-sequential-continuity",
    node=NODE,
    caption="Теорема 16: f неперервна в a ⇔ f(x_n) → f(a) для кожної послідовності x_n → a. f(x, y) = x²y/(x⁴ + y²), f(0, 0) = 0: уздовж кожної прямої (пунктир) f → 0, тож «перевірка прямими» нічого не виявляє. А на параболі y = x² (золота) f ≡ 1/2, і послідовність (1/n, 1/n²) → 0 дає f → 1/2 ≠ 0: f розривна. Праворуч — значення вздовж прямих і параболи при підході до нуля.",
)
def sequential_continuity(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.8))
    cs = _parabola_panel(axs[0])
    fig.colorbar(cs, ax=axs[0], shrink=0.8)
    ax = axs[1]
    t = np.geomspace(1, 1e-4, 300)
    for k, col in ((0.5, BLUE), (2.0, GREEN), (-1.0, PURPLE)):
        ax.semilogx(t, S.parabola_fn(t, k * t), color=col, label=f"$y = {k:g}x$")
    ax.semilogx(t, S.parabola_fn(t, t**2), color=GOLD, lw=2.2, label="$y = x^2$")
    ax.invert_xaxis()
    ax.set(xlabel="$x \\to 0$", ylabel="$f$ уздовж кривої")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig


# ── застосування ────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-limit-order",
    node=NODE,
    caption="Порядок границь у фізиці: іграшкова намагніченість m(N, h) = tanh(Nh) для N спінів у полі h. При фіксованому N і h → 0 намагніченість зникає: lim_N lim_h m = 0. Але якщо спершу N → ∞ (термодинамічна границя), то при будь-якому h > 0 вже m ≈ 1, і lim_h lim_N m = 1. Різні повторні границі — це спонтанне порушення симетрії, а подвійної границі (2°) немає, як у m/(m + n).",
)
def limit_order(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8, 4.2))
    h = np.linspace(-0.2, 0.2, 801)
    for nn, col in zip((5, 20, 100, 1000), PALETTE, strict=False):
        ax.plot(h, S.magnet(nn, h), color=col, label=f"$N = {nn}$")
    ax.axhline(0, color=FAINT, lw=0.5)
    ax.axvline(0, color=FAINT, lw=0.5)
    ax.set(xlabel="поле $h$", ylabel="$m(N, h)$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-gibbs",
    node=NODE,
    caption="Явище Гіббса як подвійна границя. Частинні суми Фур'є S_N меандра збігаються до 1 у кожній точці x > 0 (поточково), але максимум у точці x_N = π/(2N) прямує до (2/π)·Si(π) ≈ 1,179, а не до 1. Тобто S_N(x) → 1, коли «N → ∞, а потім x → 0», і не → 1 уздовж діагоналі (N, x_N): збіжності за 2° немає. Звідси «дзвін» біля розривів у реконструкції сигналів і зображень.",
)
def gibbs(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.2))
    ax = axs[0]
    x = np.linspace(-0.6, 0.6, 2000)
    ax.plot(x, np.sign(x), color=INK, lw=1, ls="--")
    for nn, col in zip((5, 20, 80), (BLUE, GREEN, RUST), strict=True):
        ax.plot(x, S.square_partial(x, nn), color=col, lw=1.2, label=f"$N = {nn}$")
        ax.plot(
            np.pi / (2 * nn),
            S.square_partial(np.array([np.pi / (2 * nn)]), nn)[0],
            "o",
            color=col,
            ms=4,
        )
    ax.axhline(S.gibbs_limit(), color=PURPLE, ls=":", lw=1)
    ax.text(-0.58, S.gibbs_limit() + 0.04, "$1.179$", color=PURPLE)
    ax.set(xlabel="$x$", ylim=(-1.35, 1.35))
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    _spines(ax)
    ax = axs[1]
    ns = np.unique(np.geomspace(2, 2000, 40).astype(int))
    peak = [S.square_partial(np.array([np.pi / (2 * nn)]), nn)[0] for nn in ns]
    fixed = [S.square_partial(np.array([0.3]), nn)[0] for nn in ns]
    ax.semilogx(ns, peak, "o-", color=RUST, ms=3, label="$S_N(\\pi/2N)$ — діагональ")
    ax.semilogx(ns, fixed, "o-", color=BLUE, ms=3, label="$S_N(0.3)$ — фіксоване $x$")
    ax.axhline(1, color=FAINT, ls="--")
    ax.axhline(S.gibbs_limit(), color=PURPLE, ls=":")
    ax.set(xlabel="$N$", ylim=(0.8, 1.3))
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-monte-carlo",
    node=NODE,
    caption="Закон великих чисел як збіжність послідовності: середні x̄_n = (X₁ + … + X_n)/n нормальних величин прямують до 0. Для ε = 0,02 смуга досягається лише при n порядку 10⁴: помилка спадає як 1/√n (пунктир — ±2/√n), тож n₀(ε) ~ 1/ε². Це й ціна точності методу Монте-Карло. На відміну від детермінованих послідовностей, n₀ тут випадковий.",
)
def monte_carlo(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(9, 4.2))
    n = np.arange(1, 50001)
    eps = 0.02
    for col in (BLUE, RUST, GREEN):
        m = S.running_mean(rng.standard_normal(len(n)))
        ax.semilogx(n, m, color=col, lw=0.9)
        n0 = S.tail_index(m, 0.0, eps)
        if n0:
            ax.plot(n0 + 1, m[n0], "o", color=col, ms=5)
    ax.fill_between(n, -eps, eps, color=FAINT, alpha=0.25)
    ax.semilogx(n, 2 / np.sqrt(n), color=INK, ls="--", lw=0.8)
    ax.semilogx(n, -2 / np.sqrt(n), color=INK, ls="--", lw=0.8)
    ax.set(xlabel="$n$", ylabel="$\\bar{x}_n$", ylim=(-1, 1))
    ax.text(2, 0.06, "$\\pm\\varepsilon$", color=INK, fontsize=10)
    _spines(ax)
    return fig


# ── задачі ──────────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-problem-e",
    node=NODE,
    caption="Задача 1: e − (1 + 1/n)ⁿ спадає як e/(2n) (пунктир). Для ε = 10⁻³ перший номер — n₀ = 1359, і завдяки монотонності він годиться для всіх n ≥ n₀; для ε = 10⁻⁴ — n₀ = 13 591. Збіжність повільна: кожен новий десятковий знак коштує вдесятеро більше членів.",
)
def problem_e(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8, 4.2))
    n = np.unique(np.geomspace(1, 1e6, 400).astype(int))
    err = math.e - S.compound(n)
    ax.loglog(n, err, color=BLUE, lw=2, label="$e - (1 + 1/n)^n$")
    ax.loglog(n, math.e / (2 * n), color=INK, ls="--", lw=0.8, label="$e/(2n)$")
    for eps, col in ((1e-3, RUST), (1e-4, GREEN)):
        n0 = S.e_index(eps)
        ax.axhline(eps, color=col, ls=":", lw=1)
        ax.plot(n0, math.e - S.compound(n0), "o", color=col)
        ax.text(n0 * 1.4, eps * 1.4, f"$n_0 = {n0}$", color=col)
    ax.set(xlabel="$n$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-problem-sin",
    node=NODE,
    caption="Задача 2: множина {sin n : n ∈ ℕ} щільна в [−1, 1], тож за теоремою 15 будь-яке t ∈ [−1, 1] — границя підпослідовності sin n_k. Ліворуч — точки (n, sin n) для n ≤ 400 і перші n з |sin n − 0,5| < 1/k² (рудим). Праворуч — гістограма sin n для n ≤ 10⁶ і густина арксинуса 1/(π√(1 − t²)): sin n рівномірно розподілені «за кутом».",
)
def problem_sin(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.2))
    ax = axs[0]
    n = np.arange(1, 401)
    ax.plot(n, np.sin(n), ".", color=BLUE, ms=3)
    sub = S.sin_subsequence(0.5, 6)
    sub_vis = [k for k in sub if k <= 400]
    ax.plot(sub_vis, np.sin(sub_vis), "o", color=RUST, ms=6, mfc="none")
    ax.axhline(0.5, color=RUST, ls=":", lw=1)
    ax.text(300, 0.58, "$t = 0.5$", color=RUST)
    ax.set(xlabel="$n$", ylabel="$\\sin n$")
    _spines(ax)
    ax = axs[1]
    v = np.sin(np.arange(1, 10**6 + 1))
    ax.hist(v, bins=80, density=True, color=BLUE, alpha=0.5)
    t = np.linspace(-0.995, 0.995, 400)
    ax.plot(t, 1 / (np.pi * np.sqrt(1 - t**2)), color=RUST, lw=1.6, label="$1/(\\pi\\sqrt{1-t^2})$")
    ax.set(xlabel="$t$", ylim=(0, 2.5))
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-problem-double",
    node=NODE,
    caption="Задача 4: повторні границі m/(m + n). Кожна крива — n ↦ x_{m,n} при фіксованому m; при n → ∞ усі прямують до 0 (тож lim_m lim_n = 0). Якщо ж фіксувати n і пустити m → ∞, отримаємо 1. На діагоналі m = n значення 1/2, на m = n² → 1, на n = m² → 0: подвійної границі немає.",
)
def problem_double(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.2))
    f = S.DOUBLE["m/(m+n)"]
    ax = axs[0]
    nn = np.arange(1, 201)
    for m, col in zip((1, 5, 25, 125), PALETTE, strict=False):
        ax.plot(nn, f(m, nn.astype(float)), color=col, label=f"$m = {m}$")
    ax.set(xlabel="$n$", ylabel="$m/(m+n)$", ylim=(0, 1.02))
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    ax = axs[1]
    k = np.arange(1, 60).astype(float)
    ax.plot(k, f(k, k), "o-", color=BLUE, ms=3, label="$m = n$: $1/2$")
    ax.plot(k, f(k**2, k), "o-", color=RUST, ms=3, label="$m = n^2$: $\\to 1$")
    ax.plot(k, f(k, k**2), "o-", color=GREEN, ms=3, label="$n = m^2$: $\\to 0$")
    ax.set(xlabel="$k$", ylim=(0, 1.02))
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig
