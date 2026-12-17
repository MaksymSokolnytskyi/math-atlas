"""Гл. IV §3 Шварца, частина 3 — інтеграл Лебега: вертикальні суми Рімана проти горизонтальних
сум Лебега, зрізки f_(M,K) (анімація), нерівність Маркова (теорема 26), лема 2 (рампи),
побудова теореми 30 (анімація), L¹ проти рівномірної відстані (теорема 32), sin x / x;
задачі: «пиріг шарів», викиди градієнтів, обрізання важкого хвоста."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import lebesgue_integral as I
from mathkit.core import radon as R
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.03"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _wiggle(x):
    return 0.55 + 0.3 * np.sin(5 * x) + 0.12 * np.sin(17 * x)


@figure(
    f"{NODE}-riemann-vs-lebesgue",
    node=NODE,
    caption="Ріман ріже область визначення: стовпчики над відрізками осі x, висота — значення f на відрізку. Лебег ріже область значень: шар між рівнями tₖ і tₖ₊₁ має «ширину» μ{f ≥ tₖ} — міру множини, де f вища за рівень (жовті відрізки на осі x). Ця множина може бути будь-якою вимірною: тому сумам Лебега байдуже, як сильно «перемішана» f.",
)
def riemann_vs_lebesgue(rng: np.random.Generator) -> plt.Figure:
    xs = np.linspace(0, 1, 2000)
    f = _wiggle(xs)
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 4.6), sharey=True)
    for ax in (ax0, ax1):
        ax.plot(xs, f, color=INK, lw=1.6, zorder=5)
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1.05)
        _spines(ax)
    cuts = np.linspace(0, 1, 13)
    for a, b in itertools.pairwise(cuts):
        seg = _wiggle(np.linspace(a, b, 50))
        ax0.add_patch(plt.Rectangle((a, 0), b - a, seg.min(), color=BLUE, alpha=0.35, lw=0))
        ax0.add_patch(
            plt.Rectangle((a, seg.min()), b - a, seg.max() - seg.min(), color=RUST, alpha=0.25)
        )
    ax0.set_title("Ріман: розбиваємо вісь $x$", fontsize=11)
    levels = np.linspace(0, 1, 9)
    h = xs[1] - xs[0]
    for k, (t0, t1) in enumerate(itertools.pairwise(levels)):
        above = f >= t1
        ax1.fill_between(xs, t0, t1, where=above, color=GREEN, alpha=0.18 + 0.04 * k, lw=0)
        ax1.axhline(t1, color=GREY, lw=0.6)
        if k == 4:
            ax1.fill_between(xs, -0.03, -0.005, where=f >= t1, color=GOLD, lw=0, clip_on=False)
            ax1.annotate(
                rf"$\mu\{{f\geq t_5\}}\approx{above.sum() * h:.2f}$",
                (0.62, 0.97),
                fontsize=10,
                color=INK,
            )
    ax1.set_title("Лебег: розбиваємо вісь значень", fontsize=11)
    return fig


@figure(
    f"{NODE}-truncation",
    node=NODE,
    kind="webp",
    caption="Верхній інтеграл необмеженої функції — межа інтегралів зрізок f_(M,K) = min(f, M) на K. Ліворуч f = x^(−1/2): площа 2 − 1/M → 2, функція інтегровна. Праворуч f = 1/x: площа 1 + ln M → ∞, хоча f скінченна в кожній точці ]0, 1]. Різниця — у товщині хвоста біля нуля.",
)
def truncation(rng: np.random.Generator) -> FuncAnimation:
    Ms = [1.5, 2, 3, 5, 8, 13, 21, 34]
    xs = np.geomspace(1e-5, 1, 3000)
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.6))
    cases = [
        (lambda x: x**-0.5, I.sqrt_truncated_exact, r"$f=x^{-1/2}$", 2.0),
        (lambda x: 1 / x, I.harmonic_truncated_exact, r"$f=1/x$", None),
    ]

    def draw(k):
        M = Ms[k]
        for ax, (f, exact, name, lim) in zip(axes, cases, strict=True):
            ax.clear()
            _spines(ax)
            ax.plot(xs, f(xs), color=GREY, lw=1.2)
            ax.fill_between(xs, 0, np.minimum(f(xs), M), color=BLUE, alpha=0.35, lw=0)
            ax.axhline(M, color=RUST, lw=1, ls="--")
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 36)
            tail = r"  $\to$ 2" if lim else r"  $\to\infty$"
            ax.set_title(
                f"{name}:  M = {M},  " + rf"$\int f_{{M,K}}$ = {exact(M):.3f}" + tail, fontsize=11
            )

    return FuncAnimation(fig, draw, frames=len(Ms))


@figure(
    f"{NODE}-markov",
    node=NODE,
    caption="Теорема 26 через нерівність Маркова (IV, 3; 19). Прямокутник висоти t над множиною A_t = {f ≥ t} лежить під графіком f, тому t · μ(A_t) ≤ ∫ f. Якщо ∫ f < ∞, то μ{f = +∞} ≤ ∫ f / t для кожного t, тобто ця множина нульова. Якщо ∫ f = 0, то кожен шар {f ≥ 1/k} нульовий.",
)
def markov(rng: np.random.Generator) -> plt.Figure:
    xs = np.linspace(0, 1, 3000)
    f = 0.25 + 1.6 * np.exp(-((xs - 0.3) ** 2) / 0.004) + 0.9 * np.exp(-((xs - 0.72) ** 2) / 0.01)
    t = 0.8
    fig, ax = plt.subplots(figsize=(8.5, 4.4))
    _spines(ax)
    ax.fill_between(xs, 0, f, color=BLUE, alpha=0.18, lw=0)
    ax.plot(xs, f, color=INK, lw=1.6)
    ax.fill_between(xs, 0, t, where=f >= t, color=RUST, alpha=0.45, lw=0)
    ax.axhline(t, color=RUST, lw=1, ls="--")
    ax.fill_between(xs, -0.06, -0.02, where=f >= t, color=GOLD, lw=0, clip_on=False)
    ax.text(0.86, t + 0.04, "$t$", color=RUST, fontsize=13)
    ax.text(0.5, -0.17, r"$A_t=\{f\geq t\}$", color=INK, fontsize=11, ha="center")
    area = (f * (xs[1] - xs[0])).sum()
    rect = t * (f >= t).sum() * (xs[1] - xs[0])
    ax.set_title(rf"$t\,\mu(A_t)={rect:.3f}\ \leq\ \int f={area:.3f}$", fontsize=12)
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.08, 2.0)
    return fig


@figure(
    f"{NODE}-lemma2-ramps",
    node=NODE,
    caption="Лема 2 (с. 528): етажну функцію g (сіра) замінюємо неперервною γ (синя), що відрізняється від g лише на рампах біля стрибків — на множині міри ≤ δ (жовта). Відхилення там обмежене стрибком, тож ∫|g − γ| ≤ δ · NM. Для g ≥ 0 і γ ≥ 0. Так Шварц переходить від етажних функцій, з якими будував інтеграл, назад до 𝒞(X), де визначена μ.",
)
def lemma2_ramps(rng: np.random.Generator) -> plt.Figure:
    cuts = [0.0, 1.0, 1.6, 2.7, 3.2, 4.0]
    vals = [1.0, 2.4, 0.6, 1.8, 1.1]
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.2), sharey=True)
    xs = np.linspace(-0.5, 4.5, 6001)
    g = I.step_eval(cuts, vals, xs)
    for ax, delta in zip(axes, (1.0, 0.25), strict=True):
        _spines(ax)
        gam = I.ramp_continuous(cuts, vals, delta)(xs)
        ax.plot(xs, g, color=GREY, lw=2.4, drawstyle="steps-post")
        ax.plot(xs, gam, color=BLUE, lw=1.6)
        bad = np.abs(g - gam) > 1e-12
        ax.fill_between(xs, -0.25, -0.1, where=bad, color=GOLD, lw=0)
        meas = bad.sum() * (xs[1] - xs[0])
        ax.set_title(rf"$\delta={delta}$:  $\mu\{{g\neq\gamma\}}\approx{meas:.2f}$", fontsize=11)
        ax.set_ylim(-0.3, 2.7)
    return fig


@figure(
    f"{NODE}-thm30-cover",
    node=NODE,
    kind="webp",
    caption="Побудова теореми 30 для мішаної міри μ = (1 + x²) dx + 0,7 δ₀,₃ + 0,2 δ₋₀,₅ (атоми — стрілки). Неперервна φ з компактним носієм; околи V_(aᵢ), на яких φ коливається менше ніж ε, перетворюємо на неперетинні Cᵢ = Vᵢ ∖ (V₁ ∪ … ∪ Vᵢ₋₁), і f_ε = φ(aᵢ) на Cᵢ. Етажна f_ε рівномірно ε-близька до φ, і Σ φ(aᵢ) μ(Cᵢ) → μ(φ). Так інтеграл Лебега продовжує вихідну лінійну форму.",
)
def thm30_cover(rng: np.random.Generator) -> FuncAnimation:
    mu = R.lebesgue(lambda x: 1 + x * x) + R.dirac(0.3, 0.7) + R.dirac(-0.5, 0.2)
    phi = R.TestFn((-1.0, -0.2, 0.4, 1.0), (0.0, 1.0, -0.5, 0.0))
    exact = mu(phi)
    epss = [0.4, 0.25, 0.15, 0.08, 0.04, 0.02]
    xs = np.linspace(-1.3, 1.3, 2000)
    fig, ax = plt.subplots(figsize=(9.5, 4.6))

    def draw(k):
        ax.clear()
        _spines(ax)
        eps = epss[k]
        cells, vals = I.cover_step(phi, -1, 1, eps)
        ax.plot(xs, phi(xs), color=INK, lw=1.6, zorder=5)
        for (c0, c1), v in zip(cells, vals, strict=True):
            ax.plot([c0, c1], [v, v], color=BLUE, lw=2.2)
            ax.fill_between([c0, c1], v - eps, v + eps, color=BLUE, alpha=0.08, lw=0)
        for p, c in mu.atoms:
            ax.annotate(
                "", (p, -0.75 + c), (p, -0.75), arrowprops={"arrowstyle": "->", "color": RUST}
            )
        approx = I.cover_step_integral(mu, phi, -1, 1, eps)
        ax.set_title(
            rf"$\varepsilon={eps}$:  $\sum\varphi(a_i)\mu(C_i)={approx:.4f}$,  "
            rf"$\mu(\varphi)={exact:.4f}$",
            fontsize=11,
        )
        ax.set_xlim(-1.35, 1.35)
        ax.set_ylim(-0.8, 1.25)

    return FuncAnimation(fig, draw, frames=len(epss))


@figure(
    f"{NODE}-l1-vs-sup",
    node=NODE,
    caption="Теорема 32: кожна інтегровна функція — L¹-границя неперервних функцій з компактним носієм. Індикатор 1_[0,1] наближаємо трапеціями з рампами ширини δ. Відстань ∫|f − g| = δ → 0, але sup |f − g| = 1 для кожного δ: рівномірно розрив не наблизити. Наближення в середньому слабше за рівномірне — і саме тому охоплює всі інтегровні функції.",
)
def l1_vs_sup(rng: np.random.Generator) -> plt.Figure:
    xs = np.linspace(-0.4, 1.4, 4000)
    f = I.indicator(0, 1)
    fig, ax = plt.subplots(figsize=(9, 4.2))
    _spines(ax)
    ax.plot(xs, f(xs), color=GREY, lw=3, drawstyle="steps-post")
    for d, c in zip((0.3, 0.12, 0.04), (GOLD, GREEN, BLUE), strict=True):
        g = R.plateau(0, 1, d)
        ax.plot(xs, g(xs), color=c, lw=1.6, label=rf"$\delta={d}$:  $\int|f-g|={d}$")
    ax.legend(frameon=False, fontsize=10, loc="center")
    ax.set_title(r"$\|f-g\|_{L^1}\to 0$, але $\sup|f-g|=1$", fontsize=11)
    return fig


@figure(
    f"{NODE}-sinc",
    node=NODE,
    caption="sin x / x має невласний інтеграл Рімана π/2: частинні інтеграли (синя) коливаються і сходяться. Але ∫₀^(nπ) |sin x|/x (жовта) росте як (2/π) ln n. Функція не інтегровна за Лебегом: інтеграл Лебега завжди абсолютний, ‖f‖ інтегровна разом з f (теорема 29). Невласна збіжність тримається на взаємному скороченні позитивних і негативних хвиль.",
)
def sinc(rng: np.random.Generator) -> plt.Figure:
    ns = np.arange(1, 61)
    signed, absolute = [], []
    acc_s = acc_a = 0.0
    for k in range(60):
        lo, hi = k * math.pi, (k + 1) * math.pi
        grid = np.linspace(lo, hi, 400)
        vals = np.where(grid == 0, 1.0, np.sin(grid) / np.where(grid == 0, 1, grid))
        acc_s += np.trapezoid(vals, grid)
        acc_a += np.trapezoid(np.abs(vals), grid)
        signed.append(acc_s)
        absolute.append(acc_a)
    fig, ax = plt.subplots(figsize=(9, 4.2))
    _spines(ax)
    ax.plot(ns, signed, "o-", color=BLUE, ms=3, lw=1, label=r"$\int_0^{n\pi}\sin x/x$")
    ax.axhline(math.pi / 2, color=BLUE, lw=0.8, ls="--")
    ax.plot(ns, absolute, "o-", color=GOLD, ms=3, lw=1, label=r"$\int_0^{n\pi}|\sin x|/x$")
    ax.plot(ns, 2 / math.pi * np.log(ns) + absolute[0], color=RUST, lw=1, ls=":",
            label=r"$\frac{2}{\pi}\ln n+$const")  # fmt: skip
    ax.set_xlabel("$n$")
    ax.legend(frameon=False, fontsize=10)
    return fig


@figure(
    f"{NODE}-task-layer-cake",
    node=NODE,
    caption="Задача 7: E ReLU(Z) = ∫₀^∞ P(Z > t) dt. Площа під хвостом гаусового розподілу (синя) дорівнює 1/√(2π) ≈ 0,399. Це «пиріг шарів»: сума Лебега, у якої шари стали нескінченно тонкими.",
)
def task_layer_cake(rng: np.random.Generator) -> plt.Figure:
    ts = np.linspace(0, 4, 400)
    surv = np.array([0.5 * math.erfc(t / math.sqrt(2)) for t in ts])
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 4.2))
    z = rng.standard_normal(4000)
    ax0.hist(np.maximum(z, 0), bins=60, color=GREY, density=True)
    ax0.set_title(r"ReLU$(Z)$: атом маси ½ у нулі + хвіст", fontsize=11)
    _spines(ax0)
    ax1.fill_between(ts, 0, surv, color=BLUE, alpha=0.35, lw=0)
    ax1.plot(ts, surv, color=BLUE, lw=1.6)
    ax1.set_title(
        rf"$\int_0^\infty P(Z>t)\,dt={I.layer_cake(lambda t: 0.5 * math.erfc(t / math.sqrt(2)), 12):.4f}$"
        r"$\ =1/\sqrt{2\pi}$",
        fontsize=11,
    )
    _spines(ax1)
    return fig


@figure(
    f"{NODE}-task-markov-outliers",
    node=NODE,
    caption="Задача 8: якщо середня норма градієнта 1, то частка батчів з нормою ≥ t не більша за 1/t. Емпіричні хвости (експоненційний і обрізаний Коші) лежать під межею Маркова; екстремаль (маса 1/t у точці t) її досягає.",
)
def task_markov_outliers(rng: np.random.Generator) -> plt.Figure:
    ts = np.linspace(1, 20, 200)
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    _spines(ax)
    ax.plot(ts, 1 / ts, color=RUST, lw=2, label="межа Маркова $1/t$")
    for sample, c, name in (
        (rng.exponential(1.0, 10**5), BLUE, "експоненційний"),
        (np.abs(rng.standard_cauchy(10**5)).clip(0, 50), GREEN, "|Коші|, обрізаний"),
    ):
        s = sample / sample.mean()
        ax.plot(ts, [(s >= t).mean() for t in ts], color=c, lw=1.6, label=name)
    ax.set_yscale("log")
    ax.set_xlabel(r"$t$")
    ax.set_ylabel(r"$P(\|g\|\geq t)$")
    ax.legend(frameon=False, fontsize=10)
    return fig


@figure(
    f"{NODE}-task-clipping",
    node=NODE,
    caption="Задача 9: оцінюємо ∫₀¹ x^(−1/2) dx = 2 методом Монте-Карло. Дисперсія f(X) нескінченна, бо ∫ 1/x = ∞. Обрізаючи f на рівні M (зрізка f_(M,K)), отримуємо зсув 1/M і дисперсію ≈ 2 ln M. MSE мінімальна при M* ≈ √n (точки). Це той самий компроміс, що в gradient clipping.",
)
def task_clipping(rng: np.random.Generator) -> plt.Figure:
    Ms = np.geomspace(1, 1e5, 400)
    fig, ax = plt.subplots(figsize=(8.5, 4.4))
    _spines(ax)
    for n, c in zip((10**2, 10**4, 10**6), (GOLD, GREEN, BLUE), strict=True):
        ax.loglog(
            Ms,
            [I.clipped_mse(M, n) for M in Ms],
            color=c,
            lw=1.6,
            label=rf"$n=10^{{{round(math.log10(n))}}}$",
        )
        M = I.best_clip(n)
        ax.plot(M, I.clipped_mse(M, n), "o", color=c)
        ax.axvline(math.sqrt(n), color=c, lw=0.7, ls=":")
    ax.set_xlabel("рівень обрізання $M$")
    ax.set_ylabel("MSE")
    ax.legend(frameon=False, fontsize=10)
    return fig
