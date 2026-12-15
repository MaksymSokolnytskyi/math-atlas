"""Гл. II §15 — функціональні простори: sup-метрика як «трубка», поточкова проти рівномірної
збіжності (зсуви, намети, x^n), теорема 65 (ε/3), ознака Вейєрштрасса, теорема Абеля 67;
застосування (Гіббс, Гливенко–Кантеллі, Бернштейн)."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from scipy.stats import norm

from mathkit.core import uniform as U
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.15"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


@figure(
    f"{NODE}-sup-tube",
    node=NODE,
    caption="Відстань (II, 15; 3) у просторі (F^E)_b — це найбільше вертикальне розходження графіків: d(f, g) = sup_x |f(x) − g(x)|. Куля радіуса ε навколо f — «трубка» ширини 2ε навколо графіка. g лежить у кулі, якщо її графік увесь у трубці. Ліворуч: функція g (синя) в трубці, h (руда) виходить за неї в одній точці, тож d(f, h) > ε, хоча майже всюди h близька до f.",
)
def sup_tube(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(0, 1, 1000)
    f = np.sin(2 * np.pi * x) * 0.6 + 0.3 * x
    g = f + 0.12 * np.sin(9 * x + 1)
    h = f + 0.05 * np.cos(7 * x) + 0.45 * np.exp(-(((x - 0.72) / 0.015) ** 2))
    eps = 0.2
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    for ax, other, c, name in [(axs[0], g, BLUE, "g"), (axs[1], h, RUST, "h")]:
        ax.fill_between(x, f - eps, f + eps, color=FAINT, alpha=0.25, label="$B(f, \\varepsilon)$")
        ax.plot(x, f, color=INK, lw=1.5, label="$f$")
        ax.plot(x, other, color=c, lw=1.2, label=f"${name}$")
        i = np.argmax(np.abs(other - f))
        ax.annotate("", xy=(x[i], other[i]), xytext=(x[i], f[i]),
                    arrowprops={"arrowstyle": "<->", "color": c})  # fmt: skip
        ax.text(x[i] + 0.02, (other[i] + f[i]) / 2, f"$d(f,{name}) = {np.abs(other - f).max():.2f}$",
                color=c)  # fmt: skip
        ax.set(xlabel="$x$", title=f"$\\varepsilon = {eps}$")
        ax.legend(frameon=False, loc="lower left")
        _spines(ax)
    return fig


@figure(
    f"{NODE}-shifts",
    node=NODE,
    caption="Приклад 1: зсуви τ_n g функції g(x) = 1/(1 + x²) (n = 0, 2, 4, …). У кожній точці x значення τ_n g(x) → 0, тобто послідовність збігається поточково до нуля, (II, 15; 14). Проте sup-відстань до нуля завжди 1 (горб просто «тікає» вправо), тож рівномірної збіжності немає. На півпрямій ]−∞, b] (ліворуч від пунктиру b = 3) збіжність рівномірна: sup ≤ 1/(1 + (b − n)²).",
)
def shifts(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-4, 22, 2000)
    fig, axs = plt.subplots(1, 2, figsize=(12, 3.8))
    ax = axs[0]
    for i, n in enumerate(range(0, 20, 4)):
        ax.plot(x, U.shift_bump(x, n), color=PALETTE[i % 5], lw=1.3, label=f"$n = {n}$")
    ax.axvline(3, color=FAINT, ls="--")
    ax.text(3.2, 0.9, "$b = 3$", color=FAINT)
    ax.set(xlabel="$x$", title="$\\tau_n g$")
    ax.legend(frameon=False, fontsize=8)
    _spines(ax)
    ax = axs[1]
    n = np.arange(0, 40)
    ax.plot(
        n, np.ones_like(n, float), "o-", color=RUST, ms=3, label="$\\sup_{\\mathbb{R}} \\tau_n g$"
    )
    ax.plot(n, [U.shift_halfline_bound(k, 3) for k in n], "o-", color=BLUE, ms=3,
            label="$\\sup_{x\\leq 3} \\tau_n g$")  # fmt: skip
    ax.set(xlabel="$n$", ylim=(0, 1.1))
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-tents",
    node=NODE,
    caption="Приклад 2 і контрприклад 1°: «намети» f_n висоти n^α над [0, 1/n]. Ліворуч (α = 1): f_n → 0 поточково, бо для кожного x > 0 намет рано чи пізно звужується лівіше за x; але sup-норма n^α → ∞. Праворуч: три норми як функції n (log-log) для α = 1/2. sup-норма росте, як n^{1/2}; L² стала, 1/√3; L¹ спадає, як n^{−1/2}/2. Отже, на C[0, 1] ці норми не еквівалентні: послідовність може прямувати до нуля в одній нормі й розбігатися в іншій.",
)
def tents(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-0.05, 1, 4000)
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    ax = axs[0]
    for i, n in enumerate([1, 2, 4, 8, 16]):
        ax.plot(x, U.tent(x, n, 1.0), color=PALETTE[i], lw=1.3, label=f"$n = {n}$")
    ax.plot([0.3], [0], "o", color=INK)
    ax.annotate("$f_n(0.3) = 0$ для $n \\geq 4$", (0.3, 0), xytext=(0.36, 4), fontsize=9,
                arrowprops={"arrowstyle": "->", "color": FAINT})  # fmt: skip
    ax.set(xlabel="$x$", title="$\\alpha = 1$")
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    n = np.geomspace(1, 1e4, 50)
    sup, l1, l2 = np.array([U.tent_norms(k, 0.5) for k in n]).T
    ax.loglog(n, sup, color=RUST, label="$|||f_n||| = n^{1/2}$")
    ax.loglog(n, l2, color=GREEN, label="$\\|f_n\\|_2 = 1/\\sqrt{3}$")
    ax.loglog(n, l1, color=BLUE, label="$N(f_n) = n^{-1/2}/2$")
    ax.set(xlabel="$n$", title="$\\alpha = 1/2$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-powers-anim",
    node=NODE,
    kind="webp",
    fps=6,
    caption="Контрприклад 2° і зауваження до теореми 65: x^n на [0, 1] збігається поточково до розривної функції (0 при x < 1, 1 при x = 1). Сіра трубка — ε-окіл границі на [0, 1[ (ε = 0.1). Хоч яке велике n, біля x = 1 графік виходить із трубки, тож sup-відстань дорівнює 1. Рівномірна границя неперервних функцій була б неперервною (теорема 65). Звідси ж одинична куля C[0, 1] не компактна: послідовність x^n не має рівномірно збіжної підпослідовності.",
)
def powers_anim(rng: np.random.Generator) -> FuncAnimation:
    x = np.linspace(0, 1, 2000)
    fig, ax = plt.subplots(figsize=(7.5, 4.4))
    ax.fill_between(x[:-1], -0.1, 0.1, color=FAINT, alpha=0.3)
    ax.plot([1], [1], "o", color=INK)
    ax.plot(x[:-1], 0 * x[:-1], color=INK, lw=1)
    (line,) = ax.plot([], [], color=BLUE, lw=1.6)
    (bad,) = ax.plot([], [], color=RUST, lw=3)
    txt = ax.text(0.05, 0.85, "")
    ax.set(xlim=(0, 1.02), ylim=(-0.15, 1.1), xlabel="$x$")
    _spines(ax)
    frames = [1, 2, 3, 5, 8, 12, 20, 30, 50, 80, 130, 200, 320, 500, 800]

    def update(n):
        y = x**n
        line.set_data(x, y)
        mask = y > 0.1
        bad.set_data(x[mask], y[mask])
        txt.set_text(f"$x^{{{n}}}$: поза трубкою при $x > {0.1 ** (1 / n):.4f}$")
        return line, bad, txt

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-thresholds",
    node=NODE,
    caption="Задача 3: щоб x^m ≤ ε, потрібно m ≥ ln ε / ln x. Поріг m(x, ε) залежить від x і необмежений при x → 1 (для ε = 0.01: 44 при x = 0.9, 459 при 0.99, 4603 при 0.999). Це і є різниця між (II, 15; 8) і (II, 15; 9): у поточковій збіжності m вибирають після x. На [0, q] з q < 1 достатньо m(q, ε), тож збіжність рівномірна на кожному компакті в [0, 1[.",
)
def thresholds(rng: np.random.Generator) -> plt.Figure:
    x = 1 - np.geomspace(1e-4, 0.9, 300)
    fig, ax = plt.subplots(figsize=(7.5, 4))
    for eps, c in [(0.1, BLUE), (0.01, RUST), (0.001, GREEN)]:
        ax.loglog(
            1 - x, [U.power_threshold(t, eps) for t in x], color=c, label=f"$\\varepsilon = {eps}$"
        )
    for t in (0.9, 0.99, 0.999):
        ax.plot(1 - t, U.power_threshold(t, 0.01), "o", color=RUST)
        ax.annotate(f"{U.power_threshold(t, 0.01)}", (1 - t, U.power_threshold(t, 0.01)),
                    textcoords="offset points", xytext=(6, 4), fontsize=9)  # fmt: skip
    ax.invert_xaxis()
    ax.set(xlabel="$1 - x$", ylabel="$m(x, \\varepsilon)$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-eps-third",
    node=NODE,
    caption="Доведення теореми 65 «на три ε/3». Нехай f_m рівномірно ε/3-близька до f (трубка навколо f_m), (II, 15; 16). Неперервність f_m в a дає окіл V, на якому f_m відхиляється від f_m(a) не більше ніж на ε/3, (II, 15; 17). Тоді для x ∈ V маємо |f(x) − f(a)| ≤ |f(x) − f_m(x)| + |f_m(x) − f_m(a)| + |f_m(a) − f(a)| ≤ ε, (II, 15; 18). Рівномірність потрібна саме в першому доданку: x пробігає весь окіл.",
)
def eps_third(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(0, 1, 1000)
    fm = 0.5 + 0.3 * np.sin(5 * x)
    f = fm + 0.07 * np.sin(31 * x)
    e3 = 0.09
    a = 0.45
    fig, ax = plt.subplots(figsize=(8, 4.4))
    ax.fill_between(
        x, fm - e3, fm + e3, color=FAINT, alpha=0.25, label="$|f - f_m| \\leq \\varepsilon/3$"
    )
    ax.plot(x, fm, color=BLUE, lw=1.5, label="$f_m$ (неперервна)")
    ax.plot(x, f, color=RUST, lw=1.2, label="$f$")
    fa = 0.5 + 0.3 * np.sin(5 * a)
    v = (a - 0.055, a + 0.055)
    ax.axvspan(*v, color=GREEN, alpha=0.12, label="окіл $V$ точки $a$")
    ax.axhspan(fa - e3, fa + e3, xmin=0, xmax=1, color=GREEN, alpha=0.08)
    ax.plot([a], [fa], "o", color=INK)
    ax.text(a + 0.01, fa - 0.05, "$f_m(a)$")
    ax.set(xlabel="$x$", ylim=(0.0, 1.05))
    ax.legend(frameon=False, loc="lower left", fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-weierstrass",
    node=NODE,
    caption="Задача 4: функція Вейєрштрасса W(x) = Σ 2^{−k} cos(3^k πx). Ряд нормально збіжний (|k-й член| ≤ 2^{−k}), отже, за ознакою Вейєрштрасса й теоремою 65 W неперервна. Хвіст після N членів рівномірно ≤ 2^{1−N}, тож для точності 10^{−3} досить 11 членів. Ліворуч часткові суми W_N. Праворуч збільшений фрагмент: дрібні зубці на всіх масштабах — W ніде не диференційовна.",
)
def weierstrass_fig(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    x = np.linspace(-1, 1, 6000)
    ax = axs[0]
    for i, n in enumerate([1, 2, 4, 11]):
        ax.plot(x, U.weierstrass(x, n_terms=n), color=PALETTE[i], lw=0.9 + 0.2 * (i == 3),
                label=f"$N = {n}$")  # fmt: skip
    ax.set(xlabel="$x$")
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    _spines(ax)
    ax = axs[1]
    xz = np.linspace(0.3, 0.36, 4000)
    ax.plot(xz, U.weierstrass(xz, n_terms=14), color=INK, lw=0.7)
    ax.set(xlabel="$x$", title="$[0.3, 0.36]$, $N = 14$")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-abel",
    node=NODE,
    caption="Теорема 67 і задача 5. Ліворуч: часткові суми ряду ln(1 + x) = x − x²/2 + … на [0, 1]. Ряд збігається в x = 1, тож за Абелем — рівномірно на всьому [0, 1]; похибка ≤ 1/(m + 1) і найбільша саме в x = 1. Праворуч: обернене хибне. Σ(−1)^n x^n = 1/(1 + x) → 1/2 при x → 1⁻ (середнє за Абелем), а часткові суми в x = 1 коливаються між 1 і 0.",
)
def abel_fig(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    x = np.linspace(0, 1, 500)
    ax = axs[0]
    ax.plot(x, np.log1p(x), color=INK, lw=2, label="$\\ln(1+x)$")
    for i, m in enumerate([1, 2, 3, 6, 15]):
        ax.plot(x, U.log1p_partial(x, m), color=PALETTE[i], lw=1, label=f"$m = {m}$")
    ax.set(xlabel="$x$", ylim=(0, 1))
    ax.legend(frameon=False, fontsize=8)
    _spines(ax)
    ax = axs[1]
    xs = np.linspace(0, 0.999, 300)
    c = (-1.0) ** np.arange(20_000)
    ax.plot(xs, [U.abel_mean(c, t) for t in xs], color=BLUE, label="$\\sum(-1)^n x^n = 1/(1+x)$")
    ax.plot(np.ones(10), np.cumsum(c[:10]), "o", color=RUST, label="часткові суми в $x=1$")
    ax.axhline(0.5, color=FAINT, ls=":")
    ax.set(xlabel="$x$", ylim=(-0.1, 1.1))
    ax.legend(frameon=False, loc="lower left")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-gibbs",
    node=NODE,
    caption="Сигнали: часткові суми ряду Фур'є прямокутної хвилі sign(sin x) — неперервні функції, тож рівномірно до розривної границі збігатися не можуть (теорема 65). Біля стрибка лишається викид ≈ 1.179 (явище Гіббса). Він не зменшується, а лише звужується з ростом N. На відрізку [δ, π − δ] збіжність рівномірна (локально рівномірна на ]0, π[).",
)
def gibbs(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    x = np.linspace(-np.pi, np.pi, 6000)
    ax = axs[0]
    ax.plot(x, np.sign(np.sin(x)), color=INK, lw=1.5, ls="--")
    for i, n in enumerate([3, 10, 50]):
        ax.plot(x, U.square_partial(x, n), color=PALETTE[i], lw=1, label=f"$N = {n}$")
    ax.set(xlabel="$x$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    ax = axs[1]
    xz = np.linspace(0, 0.6, 3000)
    for i, n in enumerate([10, 50, 250]):
        ax.plot(xz, U.square_partial(xz, n), color=PALETTE[i], lw=1, label=f"$N = {n}$")
    ax.axhline(U.GIBBS_PEAK, color=RUST, ls=":", label=f"${U.GIBBS_PEAK:.3f}$")
    ax.axhline(1, color=INK, ls="--", lw=1)
    ax.set(xlabel="$x$", ylim=(0, 1.3))
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-glivenko",
    node=NODE,
    caption="Ймовірність: емпірична функція розподілу F_n збігається до справжньої F рівномірно (теорема Гливенка–Кантеллі), тобто як точки простору (ℝ^ℝ)_b. Відстань D_n = sup|F_n − F| — статистика Колмогорова–Смирнова. Нерівність DKW P(D_n > ε) ≤ 2e^{−2nε²} дає трубку довіри. Для ε = 0.05 з рівнем 95 % потрібно n = 738 (задача 2). Вибірки з N(0, 1).",
)
def glivenko(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    x = np.linspace(-3.5, 3.5, 1000)
    ax = axs[0]
    ax.plot(x, norm.cdf(x), color=INK, lw=2, label="$F$")
    for i, n in enumerate([20, 200, 2000]):
        s = np.sort(rng.normal(size=n))
        ax.step(s, np.arange(1, n + 1) / n, where="post", color=PALETTE[i], lw=1,
                label=f"$n = {n}$, $D_n = {U.ks_statistic(s, norm.cdf):.3f}$")  # fmt: skip
    ax.set(xlabel="$x$", xlim=(-3.5, 3.5))
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    ax = axs[1]
    ns = np.unique(np.geomspace(10, 5000, 25).astype(int))
    d = [[U.ks_statistic(rng.normal(size=n), norm.cdf) for _ in range(40)] for n in ns]
    ax.loglog(ns, np.median(d, axis=1), "o-", color=BLUE, ms=3, label="медіана $D_n$")
    ax.loglog(ns, np.sqrt(np.log(2 / 0.05) / (2 * ns)), color=RUST, ls="--", label="DKW, 95 %")
    ax.axhline(0.05, color=FAINT, ls=":")
    ax.axvline(738, color=FAINT, ls=":")
    ax.set(xlabel="$n$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-bernstein",
    node=NODE,
    caption="Теорема Вейєрштрасса про наближення: многочлени щільні в (C[0, 1], sup-норма). Конструктивне доведення — многочлени Бернштейна B_n f(x) = E f(S_n/n), S_n ~ Bin(n, x). Для f(x) = |x − 1/2| похибка рівномірно прямує до нуля, як ≈ 1/√(2πn), і найбільша в куті x = 1/2. Саме рівномірна (а не середньоквадратична) близькість гарантує, що наближення не «вистрілить» у жодній точці.",
)
def bernstein_fig(rng: np.random.Generator) -> plt.Figure:
    def f(t):
        return np.abs(t - 0.5)

    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    x = np.linspace(0, 1, 801)
    ax = axs[0]
    ax.plot(x, f(x), color=INK, lw=2, label="$f$")
    for i, n in enumerate([4, 16, 64, 256]):
        ax.plot(x, U.bernstein(f, n, x), color=PALETTE[i], lw=1, label=f"$B_{{{n}}}f$")
    ax.set(xlabel="$x$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    ax = axs[1]
    ns = np.unique(np.geomspace(2, 2000, 30).astype(int))
    err = [U.sup_dist(U.bernstein(f, n, x), f(x)) for n in ns]
    ax.loglog(ns, err, "o", color=BLUE, ms=4, label="$|||B_nf - f|||$")
    ax.loglog(ns, 1 / np.sqrt(2 * np.pi * ns), color=RUST, ls="--", label="$1/\\sqrt{2\\pi n}$")
    ax.set(xlabel="$n$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig
