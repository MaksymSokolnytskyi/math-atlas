"""Гл. IV §4 Шварца, частина 3 — простори 𝓛ᵖ: нерівність Юнга як серце Гельдера, тричлен
Коші — Шварца, відсутність вкладень (x^(−1/2) на [0, 1], 1/√(1 + x²) на ℝ), «намети» рис. 16 і
нееквівалентність норм Nₚ, інтерполяція; задачі — x^(−a)(1 + x)^(−b) і моменти Стьюдента."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np

from mathkit.core import lp as L
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.04"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


@figure(
    f"{NODE}-young-holder",
    node=NODE,
    caption="Звідки береться Гельдер. Ліворуч — нерівність Юнга ab ≤ aᵖ/p + b^q/q (1/p + 1/q = 1): прямокутник a × b покривається двома криволінійними площами під кривою y = x^(p−1) і під оберненою до неї; рівність — коли b = a^(p−1) (кут прямокутника на кривій). Праворуч — Гельдер для функцій: нормуємо f, g до Nₚ(f) = N_q(g) = 1, застосовуємо Юнга в кожній точці й інтегруємо: ∫|fg| ≤ 1/p + 1/q = 1. Синя крива — |f|ᵖ/p + |g|^q/q, руда — |fg| ≤ синьої.",
)
def young_holder(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 5))
    for ax in (ax0, ax1):
        _spines(ax)
    p = 3.0
    q = L.conjugate(p)
    a, b = 1.6, 1.9
    x = np.linspace(0, 2.2, 400)
    ax0.plot(x, x ** (p - 1), color=INK, lw=1.8, label=r"$y=x^{p-1}$")
    xa = np.linspace(0, a, 200)
    ax0.fill_between(xa, 0, xa ** (p - 1), color=BLUE, alpha=0.3, label=r"$a^p/p$")
    yb = np.linspace(0, b, 200)
    ax0.fill_betweenx(yb, 0, yb ** (q - 1), color=GREEN, alpha=0.3, label=r"$b^q/q$")
    ax0.plot([0, a, a, 0, 0], [0, 0, b, b, 0], color=RUST, lw=2, label=r"$ab$")
    ax0.set_xlim(0, 2.2)
    ax0.set_ylim(0, 3.2)
    ax0.legend(frameon=False, loc="upper left")
    ax0.set_title(rf"$p$ = 3: $ab$ = {a * b:.2f} $\leq$ {a**p / p + b**q / q:.2f}", fontsize=12)
    t = np.linspace(0, 1, 2001)[1:]
    dt = t[1] - t[0]
    f = 1 + np.sin(5 * t)
    g = t**0.3 * (2 - t)
    f = f / L.grid_norm(f, dt, p)
    g = g / L.grid_norm(g, dt, q)
    ax1.plot(
        t, np.abs(f) ** p / p + np.abs(g) ** q / q, color=BLUE, lw=1.8, label=r"$|f|^p/p+|g|^q/q$"
    )
    ax1.plot(t, np.abs(f * g), color=RUST, lw=1.8, label=r"$|fg|$")
    ax1.fill_between(
        t, np.abs(f * g), np.abs(f) ** p / p + np.abs(g) ** q / q, color=GOLD, alpha=0.25
    )
    ax1.legend(frameon=False)
    ax1.set_title(rf"$\int|fg|$ = {np.sum(np.abs(f * g)) * dt:.3f} $\leq1$", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-cauchy-schwarz",
    node=NODE,
    caption="Коші — Шварц через тричлен (IV, 4; 59)–(IV, 4; 60), дійсний випадок: Q(λ) = ∫(f + λg)² = N₂(f)² + 2λ∫fg + λ²N₂(g)² ≥ 0 для всіх λ, тож дискримінант ≤ 0, тобто (∫fg)² ≤ N₂(f)²N₂(g)². Сині параболи — f і g не пропорційні: парабола вище нуля, нерівність строга. Руда — g = −2f: парабола торкається нуля в λ = 1/2, бо f + ½g = 0 — випадок рівності.",
)
def cauchy_schwarz(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8, 5))
    _spines(ax)
    t = np.linspace(0, 1, 2001)
    dt = t[1] - t[0]
    f = np.sin(3 * t) + 0.5
    lam = np.linspace(-1.5, 2.0, 300)
    for g, c, lab in (
        (t**2 - 0.2, BLUE, r"$g=x^2-0.2$"),
        (np.cos(4 * t), GREEN, r"$g=\cos 4x$"),
        (-2 * f, RUST, r"$g=-2f$"),
    ):
        Q = [np.sum((f + la * g) ** 2) * dt for la in lam]
        ax.plot(lam, Q, color=c, lw=1.8, label=lab)
    ax.axhline(0, color=INK, lw=0.8)
    ax.set_xlabel(r"$\lambda$")
    ax.set_ylabel(r"$\int(f+\lambda g)^2$")
    ax.set_ylim(-0.1, 3)
    ax.legend(frameon=False)
    ax.set_title(r"$f=\sin 3x+0.5$ на $[0,1]$", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-lp-no-inclusion",
    node=NODE,
    caption="Зауваження 1°–2°: між 𝓛ᵖ немає «оберненого» вкладення, а при нескінченній мірі — жодного. Ліворуч — на [0, 1] f = x^(−1/2): |f| має скінченну площу (2), а |f|² = 1/x — нескінченну (біля нуля). Праворуч — на ℝ f = 1/√(1 + x²): |f|² = 1/(1 + x²) має площу π, а |f| спадає як 1/|x|, і площа нескінченна (на хвостах). Висоти «ламають» 𝓛ᵖ при великих p, хвости — при малих.",
)
def lp_no_inclusion(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.6))
    for ax in (ax0, ax1):
        _spines(ax)
    x = np.linspace(1e-3, 1, 2000)
    ax0.fill_between(x, 0, x**-0.5, color=BLUE, alpha=0.3, label=r"$|f|=x^{-1/2}$: $\int$ = 2")
    ax0.plot(x, 1 / x, color=RUST, lw=1.8, label=r"$|f|^2=1/x$: $\int=\infty$")
    ax0.set_ylim(0, 12)
    ax0.legend(frameon=False)
    ax0.set_title(r"$[0,1]$: $\mathscr{L}^1\not\subset\mathscr{L}^2$", fontsize=12)
    y = np.linspace(-30, 30, 3000)
    ax1.fill_between(y, 0, 1 / (1 + y**2), color=BLUE, alpha=0.35, label=r"$|f|^2$: $\int=\pi$")
    ax1.plot(
        y, 1 / np.sqrt(1 + y**2), color=RUST, lw=1.8, label=r"$|f|=1/\sqrt{1+x^2}$: $\int=\infty$"
    )
    ax1.legend(frameon=False)
    ax1.set_title(r"$\mathbb{R}$: $\mathscr{L}^2\not\subset\mathscr{L}^1$", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-tents",
    node=NODE,
    caption="Зауваження 3° і рис. 16: на C[0, 1] норми Nₚ при різних p не еквівалентні. «Намети» fₙ(x) = n(1 − nx) на [0, 1/n]: Nₚ(fₙ) = n^(1−1/p)(p + 1)^(−1/p). Ліворуч — f₂, f₄, f₈. Праворуч — Nₚ(fₙ) у логарифмічному масштабі: N₁ ≡ 1/2 стала, а N₂ ~ √n, N₃ ~ n^(2/3) ростуть. Тому N_q(fₙ)/Nₚ(fₙ) ~ n^(1/p − 1/q) → ∞, і жодна стала k не дасть N_q ≤ kNₚ (теорема 12 гл. II).",
)
def tents(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.6))
    for ax in (ax0, ax1):
        _spines(ax)
    x = np.linspace(0, 1, 4001)
    for n, c in ((2, BLUE), (4, GREEN), (8, PURPLE)):
        ax0.fill_between(x, 0, L.tent(n, x), color=c, alpha=0.3, label=f"$f_{n}$")
        ax0.plot(x, L.tent(n, x), color=c, lw=1.4)
    ax0.legend(frameon=False)
    ax0.set_xlim(0, 0.7)
    ns = np.logspace(0, 4, 40)
    for p, c in ((1, BLUE), (2, GREEN), (3, PURPLE), (6, RUST)):
        ax1.loglog(ns, [L.tent_norm(n, p) for n in ns], color=c, lw=1.8, label=rf"$N_{{{p}}}(f_n)$")
    ax1.set_xlabel("n")
    ax1.legend(frameon=False)
    ax1.set_title(r"$N_p(f_n)=n^{1-1/p}(p+1)^{-1/p}$", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-lp-range",
    node=NODE,
    caption="Задача 8: f = x^(−a)(1 + x)^(−b) на ]0, ∞[ лежить у 𝓛ᵖ ⇔ ap < 1 < (a + b)p, тобто p ∈ ]1/(a + b), 1/a[. Біля нуля f велика — обмеження зверху на p; на нескінченності мала — обмеження знизу. Графік — ln Nₚ(f) як функція ξ = 1/p для a = 0,3, b = 1 і a = 0,2, b = 0,6: опуклі криві (наслідок 4), що прямують до +∞ на кінцях інтервалу; Nₚ обчислено точно через бета-функцію.",
)
def task_lp_range(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8.5, 5))
    _spines(ax)
    for (a, b), c in (((0.3, 1.0), BLUE), ((0.2, 0.6), RUST)):
        lo, hi = a + 1e-3, min(a + b, 1.0) - 1e-3  # ξ = 1/p ∈ ]a, a+b[ ∩ ]0, 1]
        xis = np.linspace(lo, hi, 300)
        y = L.log_norm_curve(lambda p, a=a, b=b: L.power_tail_norm_p(a, b, p) ** (1 / p), xis)
        ax.plot(xis, y, color=c, lw=2, label=rf"$a$ = {a}, $b$ = {b}")
        ax.axvline(a, color=c, ls=":", lw=1)
        if a + b < 1:
            ax.axvline(a + b, color=c, ls=":", lw=1)
    ax.axvline(1.0, color=GREY, ls="--", lw=1)
    ax.text(1.0, 3.5, r"$p=1$", color=INK, fontsize=10, ha="right")
    ax.set_xlabel(r"$\xi=1/p$")
    ax.set_ylabel(r"$\ln N_{1/\xi}(f)$")
    ax.set_ylim(-0.5, 4)
    ax.legend(frameon=False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-student",
    node=NODE,
    caption="Задача 9: розподіл Стьюдента з ν ступенями свободи має «важкі хвости» ~ |t|^(−ν−1), тому T ∈ 𝓛ᵖ(P) ⇔ p < ν: множина p — інтервал [1, ν[, відкритий справа. Криві — Nₚ(T) = (E|T|ᵖ)^(1/p) для ν = 3, 5, 10 і гауссіана (ν = ∞) пунктиром: Nₚ неспадна по p (ймовірнісна міра, наслідок 3) і прямує до ∞ при p → ν.",
)
def task_student(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8.5, 5))
    _spines(ax)
    for nu, c in ((3.0, RUST), (5.0, GREEN), (10.0, BLUE)):
        ps = np.linspace(1, nu - 0.02, 300)
        ax.plot(ps, [L.student_lp_norm(nu, p) for p in ps], color=c, lw=2, label=rf"$\nu$ = {nu:g}")
        ax.axvline(nu, color=c, ls=":", lw=1)
    ps = np.linspace(1, 10, 200)
    gauss = [(2 ** (p / 2) * math.gamma((p + 1) / 2) / math.sqrt(math.pi)) ** (1 / p) for p in ps]
    ax.plot(ps, gauss, color=INK, ls="--", lw=1.4, label="гауссіана")
    ax.set_ylim(0, 6)
    ax.set_xlabel("p")
    ax.set_ylabel(r"$N_p(T)=(E|T|^p)^{1/p}$")
    ax.legend(frameon=False)
    fig.tight_layout()
    return fig
