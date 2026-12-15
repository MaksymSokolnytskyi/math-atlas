"""Гл. II §16 — нескінченні добутки: збіжність добутків (теореми 68–70), добутки функцій (синус),
добуток Ейлера і ζ (теореми 71–72), продовження ζ через ζ_a; застосування (виживання, ResNet,
розподіл простих) і задачі."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import infinite_products as P
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.16"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


@figure(
    f"{NODE}-convergence",
    node=NODE,
    caption="Теорема 70 і приклад (II, 16; 2): добутки Π(1 + 1/k^α) і Π(1 − 1/k^α) збіжні тоді й лише тоді, коли збіжний Σ 1/k^α, тобто при α > 1. При α = 1 часткові добутки легко обчислити, (II, 16; 3): (1 + 1)(1 + 1/2)⋯(1 + 1/n) = n + 1 → ∞ і (1 − 1/2)⋯(1 − 1/n) = 1/n → 0. Обидва розбіжні: границя 0 у Шварца теж означає розбіжність. При α = 2 границі sinh π/π ≈ 3.676 і 1/2.",
)
def convergence(rng: np.random.Generator) -> plt.Figure:
    n = np.unique(np.geomspace(2, 10**5, 80).astype(int))
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    for ax, sign, title in [
        (axs[0], 1, "$\\prod(1 + k^{-\\alpha})$"),
        (axs[1], -1, "$\\prod(1 - k^{-\\alpha})$"),
    ]:
        for alpha, c in [(1.0, RUST), (1.2, PURPLE), (1.5, GREEN), (2.0, BLUE)]:
            ax.loglog(n, [P.p_series_product(alpha, int(m), sign) for m in n], color=c,
                      label=f"$\\alpha = {alpha}$")  # fmt: skip
        ax.set(xlabel="$n$", title=title)
        ax.legend(frameon=False, fontsize=9)
        _spines(ax)
    axs[0].axhline(math.sinh(math.pi) / math.pi, color=BLUE, ls=":", lw=1)
    axs[1].axhline(0.5, color=BLUE, ls=":", lw=1)
    return fig


@figure(
    f"{NODE}-log-series",
    node=NODE,
    caption="Теорема 69: добуток комплексних множників з Re u_n > 0 збігається тоді й лише тоді, коли збігається ряд головних логарифмів. Тут u_n = 1 + e^{in}/n^{1.3}. Ліворуч: часткові добутки Π_n на комплексній площині закручуються до границі Π ≠ 0. Праворуч: часткові суми S_n = Σ ln u_k збігаються до S, і Π = e^S. Зверніть увагу: ln Π_n і S_n можуть різнитися на 2kπi (у доведенні — числа k_n), але після деякого номера k_n стабілізується.",
)
def log_series(rng: np.random.Generator) -> plt.Figure:
    n = np.arange(1, 400)
    u = 1 + np.exp(1j * n) / n**1.3
    pp, s = P.partial_products(u), P.log_partial_sums(u)
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.4))
    ax = axs[0]
    ax.plot(pp.real, pp.imag, "-", color=BLUE, lw=0.8)
    ax.plot(pp.real[:15], pp.imag[:15], "o", color=BLUE, ms=3)
    ax.plot([pp[-1].real], [pp[-1].imag], "*", color=RUST, ms=14, label="$\\Pi$")
    ax.plot([0], [0], "+", color=INK, ms=10)
    ax.set(aspect="equal", xlabel="Re", ylabel="Im", title="$\\Pi_n$")
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    ax.plot(s.real, s.imag, "-", color=GREEN, lw=0.8)
    ax.plot(s.real[:15], s.imag[:15], "o", color=GREEN, ms=3)
    ax.plot([s[-1].real], [s[-1].imag], "*", color=RUST, ms=14, label="$S$, $e^S = \\Pi$")
    ax.set(aspect="equal", xlabel="Re", ylabel="Im", title="$S_n = \\sum \\ln u_k$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-sine-anim",
    node=NODE,
    kind="webp",
    fps=5,
    caption="Нескінченний добуток функцій: sin πx = πx Π(1 − x²/k²). Добуток уже має всі нулі синуса в цілих точках |x| ≤ n. На кожному обмеженому відрізку збіжність рівномірна, тож границя неперервна (теорема 65). На всьому ℝ рівномірної збіжності немає: за межами |x| ≤ n частковий добуток — многочлен, що росте як |x|^{2n+1}. Знаючи нулі, функцію можна «зібрати» з них, як многочлен (Вейєрштрасс, Адамар).",
)
def sine_anim(rng: np.random.Generator) -> FuncAnimation:
    x = np.linspace(-4.5, 4.5, 2000)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.plot(x, np.sin(np.pi * x), color=INK, lw=2, ls="--")
    (line,) = ax.plot([], [], color=BLUE, lw=1.6)
    zeros = ax.scatter([], [], color=RUST, s=25, zorder=3)
    txt = ax.text(-4.3, 1.6, "")
    ax.set(xlim=(-4.5, 4.5), ylim=(-2, 2), xlabel="$x$")
    ax.axhline(0, color=FAINT, lw=0.8)
    _spines(ax)
    frames = [0, 1, 2, 3, 4, 6, 10, 20, 50, 200]

    def update(n):
        line.set_data(x, P.sine_product(x, n))
        z = np.arange(-n, n + 1)
        zeros.set_offsets(np.column_stack([z, np.zeros_like(z)]))
        txt.set_text(f"$\\pi x \\prod_{{k\\leq {n}}}(1 - x^2/k^2)$")
        return line, zeros, txt

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-euler",
    node=NODE,
    caption="Теорема 71: при σ > 1 ζ(s) = Σ 1/n^s = Π_p 1/(1 − p^{−s}). Розкриття кожного множника в геометричний ряд (II, 16; 7) і перемноження (теорема 61) дають суму 1/ν^s по всіх ν, чиї прості дільники ≤ p_m, (II, 16; 9). За основною теоремою арифметики кожне n з'являється рівно один раз. Ліворуч: збіжність часткових сум і часткових добутків до ζ(2) = π²/6. Праворуч: при s = 1 (теорема 72) G_m(1) ≥ 1 + 1/2 + … + 1/m → ∞, і точно росте як e^γ ln p_m (Мертенс).",
)
def euler(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    pr = P.primes_up_to(2000)
    ax = axs[0]
    n = np.arange(1, 2001)
    ax.loglog(
        n,
        np.pi**2 / 6 - np.cumsum(1 / n**2),
        color=BLUE,
        label="$\\zeta(2) - \\sum_{k\\leq n} k^{-2}$",
    )
    gm = np.cumprod(1 / (1 - pr.astype(float) ** -2))
    ax.loglog(
        pr, np.pi**2 / 6 - gm, "o", color=RUST, ms=2, label="$\\zeta(2) - G_m(2)$, $p_m \\leq n$"
    )
    ax.set(xlabel="$n$ (або $p_m$)")
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    g1 = np.cumprod(1 / (1 - 1 / pr.astype(float)))
    ax.semilogx(pr, g1, color=RUST, label="$G_m(1) = \\prod_{p\\leq p_m}(1-1/p)^{-1}$")
    ax.semilogx(
        pr,
        np.exp(0.5772156649) * np.log(pr),
        color=INK,
        ls="--",
        lw=1,
        label="$e^\\gamma \\ln p_m$",
    )
    ax.semilogx(pr, [np.sum(1 / np.arange(1, i + 2)) for i in range(len(pr))], color=BLUE,
                label="$1 + \\frac{1}{2} + \\ldots + \\frac{1}{m}$")  # fmt: skip
    ax.set(xlabel="$p_m$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-zeta",
    node=NODE,
    caption="Зауваження до теореми 72: знакозмінний ряд ζ_a(s) = 1 − 2^{−s} + 3^{−s} − … збігається рівномірно на компактах півплощини σ > 0. Формула ζ(s) = ζ_a(s)/(1 − 2^{1−s}), (II, 16; 19), продовжує ζ на σ > 0. Ліворуч: ζ на дійсній осі з полюсом у s = 1, ζ(s) ≈ 1/(s − 1); ряд Σ 1/n^s при s ≤ 1 тут уже ні до чого. Праворуч: |ζ(1/2 + it)| на критичній прямій. Нулі при t ≈ 14.13, 21.02, 25.01, … за гіпотезою Рімана всі нетривіальні нулі лежать саме тут.",
)
def zeta(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    ax = axs[0]
    s = np.concatenate([np.linspace(0.05, 0.97, 60), np.linspace(1.03, 4, 80)])
    z = np.array([P.zeta_via_eta(t, 4000).real for t in s])
    ax.plot(s[s < 1], z[s < 1], color=BLUE)
    ax.plot(s[s > 1], z[s > 1], color=BLUE, label="$\\zeta(s)$")
    ss = np.linspace(1.05, 4, 100)
    ax.plot(ss, 1 / (ss - 1) + 0.5772, color=FAINT, ls="--", label="$1/(s-1) + \\gamma$")
    ax.axvline(1, color=RUST, ls=":")
    ax.axhline(0, color=FAINT, lw=0.8)
    ax.set(xlabel="$s$ (дійсне)", ylim=(-6, 8))
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    t = np.linspace(0.5, 40, 900)
    vals = np.array([abs(P.zeta_via_eta(0.5 + 1j * tt, 3000)) for tt in t])
    ax.plot(t, vals, color=PURPLE, lw=1)
    for z0 in (14.1347, 21.0220, 25.0109, 30.4249, 32.9351, 37.5862):
        ax.axvline(z0, color=RUST, ls=":", lw=0.8)
    ax.set(xlabel="$t$", title="$|\\zeta(1/2 + it)|$")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-survival",
    node=NODE,
    caption="Ймовірність і надійність (задача 1): об'єкт на кроці n «гине» з імовірністю p_n незалежно від минулого. Ймовірність вижити назавжди — Π(1 − p_n), і за теоремою 70 вона додатна ⟺ Σ p_n < ∞. При p_n = 1/(n + 1)² виживання 1/2 (телескопічний добуток). При p_n = 1/(n + 1) — 0, хоча ризик теж прямує до нуля. Це та сама межа, що в лемі Бореля–Кантеллі.",
)
def survival(rng: np.random.Generator) -> plt.Figure:
    n = np.arange(1, 10_001, dtype=float)
    fig, ax = plt.subplots(figsize=(8, 4))
    for p, c, lab in [(1 / (n + 1) ** 2, BLUE, "$p_n = 1/(n+1)^2$"), (1 / (n + 1) ** 1.5, GREEN, "$p_n = 1/(n+1)^{3/2}$"),
                      (1 / (n + 1), RUST, "$p_n = 1/(n+1)$")]:  # fmt: skip
        ax.semilogx(n, P.survival(p), color=c, label=lab)
    ax.axhline(0.5, color=BLUE, ls=":", lw=1)
    ax.set(xlabel="$n$", ylabel="$\\prod_{k\\leq n}(1 - p_k)$", ylim=(0, 1))
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-resnet",
    node=NODE,
    caption="Глибоке навчання: якобіан залишкової мережі — добуток Π(I + W_k) по шарах. Матричний аналог теореми 70: якщо Σ‖W_k‖ < ∞, добуток збігається до оборотної матриці, і ‖Π‖ ≤ e^{Σ‖W_k‖}. Тут W_k мають однаковий «напрямок» (розтяг в одних координатах, стиск в інших) з невеликим шумом і норму 0.5/k^α. При α = 2 добуток стабілізується. При α = 1 (Σ‖W_k‖ = ∞) норма росте, як n^{1/2}, а найменше сингулярне число падає, як n^{−1/2}: градієнти в одних напрямках вибухають, в інших згасають. При α = 1/2 обидва ефекти експоненційні.",
)
def resnet(rng: np.random.Generator) -> plt.Figure:
    d, layers = 8, 400
    base = np.diag(np.linspace(1, -1, d))  # «напрямок» залишкових шарів: розтяг і стиск
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    for alpha, c in [(2.0, BLUE), (1.0, GREEN), (0.5, RUST)]:
        m = np.eye(d)
        norms, smin = [], []
        for k in range(1, layers + 1):
            noise = rng.normal(size=(d, d))
            w = base + 0.3 * noise / np.linalg.norm(noise, 2)
            w *= 0.5 / k**alpha / np.linalg.norm(w, 2)
            m = (np.eye(d) + w) @ m
            sv = np.linalg.svd(m, compute_uv=False)
            norms.append(sv[0])
            smin.append(sv[-1])
        k = np.arange(1, layers + 1)
        axs[0].loglog(k, norms, color=c, label=f"$\\|W_k\\| = 0.5/k^{{{alpha}}}$")
        axs[1].loglog(k, smin, color=c)
    axs[0].set(xlabel="кількість шарів", title="$\\|\\prod(I + W_k)\\|_2$")
    axs[1].set(xlabel="кількість шарів", title="$\\sigma_{\\min}(\\prod(I + W_k))$")
    axs[0].legend(frameon=False)
    for ax in axs:
        _spines(ax)
    return fig


@figure(
    f"{NODE}-primes",
    node=NODE,
    caption="Розподіл простих чисел (кінець §16). Ліворуч: кількість простих π(N) ≤ N порівняно з N/ln N (теорема про розподіл простих, π(N) ~ N/ln N). Праворуч: Σ_{p≤N} 1/p (наслідок теореми 72: ряд розбіжний) росте, як ln ln N + M, де M ≈ 0.2615 — стала Мейсселя–Мертенса. Розбіжність настільки повільна, що для N = 10⁶ сума лише ≈ 2.887.",
)
def primes_fig(rng: np.random.Generator) -> plt.Figure:
    pr = P.primes_up_to(10**6)
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    ax = axs[0]
    nn = np.unique(np.geomspace(10, 10**6, 200).astype(int))
    pi = np.searchsorted(pr, nn, side="right")
    ax.loglog(nn, pi, color=BLUE, label="$\\pi(N)$")
    ax.loglog(nn, nn / np.log(nn), color=RUST, ls="--", label="$N/\\ln N$")
    ax.set(xlabel="$N$")
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    cs = np.cumsum(1 / pr.astype(float))
    ax.semilogx(pr, cs, color=BLUE, label="$\\sum_{p\\leq N} 1/p$")
    ax.semilogx(pr, np.log(np.log(pr.astype(float))) + P.MERTENS, color=RUST, ls="--",
                label="$\\ln\\ln N + M$")  # fmt: skip
    ax.set(xlabel="$N$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-eta",
    node=NODE,
    caption="Задача 5: оцінка (II, 16; 18) для залишку ζ_a(1/2) дає 1/√(m + 1). Щоб отримати ζ(1/2) ≈ −1.4604 з точністю 10^{−3}, потрібно m ≈ 5.8 млн членів. Фактична похибка часткових сум (сині точки) справді спадає повільно, ~ 1/(2√m). Середнє двох сусідніх часткових сум (руді) збігається на порядки швидше: досить ~100 членів. Так знакозмінні ряди прискорюють на практиці (Ейлер, Кохен–Вільєгас–Загір).",
)
def eta(rng: np.random.Generator) -> plt.Figure:
    exact = -1.4603545088 * (1 - 2**0.5)
    m = np.unique(np.geomspace(2, 5000, 60).astype(int))
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.loglog(m, [abs(P.eta_partial(0.5, int(k)) - exact) for k in m], "o", color=BLUE, ms=3,
              label="$|\\zeta_a - S_m|$")  # fmt: skip
    ax.loglog(m, [abs(P.eta_averaged(0.5, int(k)) - exact) for k in m], "o", color=RUST, ms=3,
              label="середнє $S_m, S_{m+1}$")  # fmt: skip
    ax.loglog(m, [P.eta_remainder_bound(0.5, int(k)) for k in m], color=INK, ls="--", lw=1,
              label="оцінка $1/\\sqrt{m+1}$")  # fmt: skip
    ax.axhline(1e-3 * (2**0.5 - 1), color=FAINT, ls=":")
    ax.set(xlabel="$m$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig
