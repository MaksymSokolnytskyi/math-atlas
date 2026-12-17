"""Гл. IV §2 Шварца, частина 4 — комплексні, дійсні й додатні міри та решітка мір:
спряжена міра (дзеркальна симетрія значень), розклад Жордана μ = μ⁺ − μ⁻, свідки формули (41)
(анімація), повнота решітки мір проти неповноти 𝒞(ℝ), sup мір ≠ поточковий max, міра без
абсолютної мажоранти, задачі про заряди й TV-відстань."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from scipy.stats import norm

from mathkit.core import radon as R
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.02"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _stems(ax, xs, hs, color, lw=1.8, ms=5):
    for x, h in zip(xs, hs, strict=True):
        ax.plot([x, x], [0, h], color=color, lw=lw)
    ax.scatter(xs, hs, color=color, s=ms**2, zorder=4)


def _charges():
    return R.atomic([0.2, 0.7], [3.0, -2.0]) + R.lebesgue(
        lambda x: np.sin(2 * np.pi * np.asarray(x)) * ((np.asarray(x) >= 0) & (np.asarray(x) <= 1)),
        kinks=(0.0, 0.5, 1.0),
    )


@figure(
    f"{NODE}-conjugate",
    node=NODE,
    caption="Формули (34)–(35): точки μ(φₖ) (кружки) і μ(φ̄ₖ) (хрестики) для 12 випадкових комплексних φₖ. Зліва дійсна міра μ = 2δ₀,₁ + cos x dx: значення на спряжених функціях спряжені — картинка дзеркально симетрична відносно дійсної осі. Справа комплексна міра (1 + 2i)δ₀,₂ − 0,5iδ₀,₇ + e^{3ix} dx: симетрії немає, бо μ(φ̄) = conj μ̄(φ), і μ̄ ≠ μ.",
)
def conjugate(rng: np.random.Generator) -> plt.Figure:
    real_mu = R.atomic([0.1], [2.0]) + R.lebesgue(np.cos)
    cplx_mu = R.atomic([0.2, 0.7], [1 + 2j, -0.5j]) + R.lebesgue(
        lambda x: np.exp(3j * np.asarray(x))
    )
    xs = tuple(np.linspace(0, 1, 6))
    phis = []
    for _ in range(12):
        v = rng.normal(size=4) + 1j * rng.normal(size=4)
        phis.append(R.TestFn(xs, (0j, *v, 0j)))
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.4))
    for ax, mu, title in zip(
        axes,
        (real_mu, cplx_mu),
        ("дійсна міра: симетрія", "комплексна міра: симетрії немає"),
        strict=True,
    ):
        for k, phi in enumerate(phis):
            phib = R.TestFn(phi.xs, tuple(np.conj(phi.vals)))
            a, b = complex(mu(phi)), complex(mu(phib))
            col = PALETTE[k % 5]
            ax.scatter([a.real], [a.imag], color=col, s=40)
            ax.scatter([b.real], [b.imag], color=col, s=50, marker="x")
            ax.plot([a.real, b.real], [a.imag, b.imag], color=col, lw=0.6, alpha=0.6)
        ax.axhline(0, color=GREY, lw=1)
        ax.axvline(0, color=GREY, lw=1)
        ax.set_aspect("equal", adjustable="datalim")
        ax.set_title(title + r": $\circ=\mu(\varphi)$, $\times=\mu(\bar\varphi)$", fontsize=11)
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-jordan",
    node=NODE,
    caption="Теорема 18 на прикладі задачі 8 (атоми — фіолетові стовпчики, висота пропорційна коефіцієнту): дійсна міра μ = 3δ₀,₂ − 2δ₀,₇ + sin(2πx)·1_[0,1] dx (зверху) і її розклад μ = μ⁺ − μ⁻ (посередині й знизу): μ⁺ = 3δ₀,₂ + (sin 2πx)⁺dx, μ⁻ = 2δ₀,₇ + (sin 2πx)⁻dx. μ⁺ і μ⁻ «диз'юнктні» — живуть на різних частинах [0, 1]. |μ| = μ⁺ + μ⁻ має ту саму норму, що й μ: ‖μ‖ = ‖μ⁺‖ + ‖μ⁻‖ = 5 + 2/π (41₂).",
)
def jordan(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-0.1, 1.1, 1200)
    p = np.sin(2 * np.pi * x) * ((x >= 0) & (x <= 1))
    fig, axes = plt.subplots(3, 1, figsize=(9, 7), sharex=True)
    rows = [
        (r"$\mu$", p, [(0.2, 3.0), (0.7, -2.0)], INK),
        (r"$\mu^+$", np.maximum(p, 0), [(0.2, 3.0)], BLUE),
        (r"$\mu^-$", np.maximum(-p, 0), [(0.7, 2.0)], RUST),
    ]
    for ax, (lab, dens, atoms, col) in zip(axes, rows, strict=True):
        ax.fill_between(x, dens, color=col, alpha=0.25, lw=0)
        ax.plot(x, dens, color=col, lw=1.6)
        xs, hs = zip(*atoms, strict=True)
        _stems(ax, list(xs), [h / 2.5 for h in hs], PURPLE, lw=2.4)
        for a, h in atoms:
            ax.text(a + 0.015, h / 2.5, f"{h:+g}δ", color=PURPLE, fontsize=10, va="center")
        ax.axhline(0, color=GREY, lw=0.8)
        ax.set_ylabel(lab, rotation=0, labelpad=16, fontsize=12)
        ax.set_ylim(-1.1, 1.45)
        _spines(ax)
    axes[0].set_title(
        r"$\|\mu\|=\|\mu^+\|+\|\mu^-\|=(3+\frac{1}{\pi})+(2+\frac{1}{\pi})$, $\mu(1)=1$",
        fontsize=11,
    )
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-plus-witness",
    node=NODE,
    kind="webp",
    fps=2,
    caption="Формула (41): μ⁺(φ) = sup μ(ψ) по неперервних 0 ≤ ψ ≤ φ. Міра μ — з рисунка вище, φ — плато (сіре). Свідок ψₙ (синій) дорівнює φ там, де густина додатна, і біля додатного атома, а біля від'ємного атома й там, де p < 0, — нулю. Перехід зроблено неперервним: множник clip(n·p, 0, 1). Зі зростанням n і звуженням наметів μ(ψₙ) зростає до μ⁺(φ). Супремум не досягається: індикатор {p > 0} розривний.",
)
def plus_witness(rng: np.random.Generator) -> FuncAnimation:
    mu = _charges()
    phi = R.plateau(-0.15, 1.15, 0.1)
    target = R.jordan(mu)[0](phi)
    x = np.linspace(-0.2, 1.2, 1500)
    p = np.sin(2 * np.pi * x) * ((x >= 0) & (x <= 1))
    params = [
        (2, 0.12),
        (5, 0.08),
        (12, 0.05),
        (30, 0.03),
        (80, 0.015),
        (300, 0.006),
        (2000, 0.002),
    ]
    fig, ax = plt.subplots(figsize=(9, 4.2))

    def draw(k):
        ax.clear()
        n, r = params[k]
        psi = R.plus_witness(mu, phi, n, r)
        val = R.apply_fn(mu, psi, -0.2, 1.2, (0.0, 0.5, 1.0, 0.2, 0.7))
        ax.fill_between(x, phi(x), color=GREY, alpha=0.3, lw=0, label=r"$\varphi$")
        ax.plot(x, p, color=INK, lw=1, alpha=0.6, label=r"густина $p$")
        ax.plot(x, psi(x), color=BLUE, lw=2, label=r"$\psi_n$")
        _stems(ax, [0.2], [1.1], BLUE)
        _stems(ax, [0.7], [-0.75], RUST)
        ax.axhline(0, color=GREY, lw=0.8)
        ax.set_ylim(-1.1, 1.3)
        ax.legend(frameon=False, loc="lower left", fontsize=9)
        ax.set_title(
            rf"$n={n}$: $\mu(\psi_n)={val:.4f}$ $\to$ $\mu^+(\varphi)={target:.4f}$", fontsize=12
        )
        _spines(ax)

    return FuncAnimation(fig, draw, frames=len(params))


@figure(
    f"{NODE}-complete-lattice",
    node=NODE,
    caption="Решітка мір повна, а 𝒞(ℝ) — ні (с. 482, 486). Зліва: трапеції fₙ ↑ χ_[−1,1]. Їхня точна верхня грань серед усіх функцій — розривна χ_[−1,1], тому серед неперервних супремуму немає. Посередині: міри fₙ dx мажоровані dx, і їхній супремум існує — міра χ_[−1,1] dx (μ₀(φ) = sup μ_J(φ), (41₆)). Справа: sup мір — не поточковий максимум значень. Для μ = δ₀ − δ₁ і φ ≡ 1 біля обох точок μ⁺(φ) = 1, а max(μ(φ), 0) = 0.",
)
def complete_lattice(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-2, 2, 1200)
    fig, axes = plt.subplots(1, 3, figsize=(15, 3.9))
    ax = axes[0]
    for k, n in enumerate((1, 2, 4, 10, 40)):
        ax.plot(
            x,
            np.clip(n * (1 - np.abs(x)), 0, 1),
            color=PALETTE[k % 5],
            lw=1.5,
            label=rf"$f_{{{n}}}$",
        )
    ax.plot([-1, 1], [1.08, 1.08], color=INK, lw=1)
    ax.text(0, 1.12, r"$\chi_{[-1,1]}\notin\mathscr{C}(\mathbb{R})$", ha="center", fontsize=10)
    ax.set_ylim(-0.05, 1.3)
    ax.legend(frameon=False, fontsize=8, loc="center left")
    ax.set_title("у функціях: супремуму немає", fontsize=11)
    _spines(ax)
    ax = axes[1]
    phi = R.TestFn((-2.0, 0.0, 2.0), (0.0, 1.0, 0.0))
    ns = [1, 2, 4, 8, 16, 32, 64, 128]
    vals = [
        R.lebesgue(
            lambda t, n=n: np.clip(n * (1 - np.abs(np.asarray(t))), 0.0, 1.0),
            kinks=(-1.0, -1 + 1 / n, 1 - 1 / n, 1.0),
        )(phi)
        for n in ns
    ]
    ax.plot(ns, vals, "o-", color=BLUE, lw=1.6, label=r"$\mu_{f_n}(\varphi)$")
    ax.axhline(1.5, color=RUST, ls="--", lw=1.4, label=r"$\chi_{[-1,1]}dx\,(\varphi)=1{,}5$")
    ax.set_xscale("log", base=2)
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    ax.set_title(r"у мірах: $\sup_n f_n\,dx=\chi_{[-1,1]}\,dx$", fontsize=11)
    _spines(ax)
    ax = axes[2]
    _stems(ax, [0.0], [1.0], BLUE)
    _stems(ax, [1.0], [-1.0], RUST)
    xx = np.linspace(-0.6, 1.6, 400)
    ax.fill_between(xx, R.plateau(-0.5, 1.5, 0.2)(xx), color=GREY, alpha=0.3, lw=0)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.text(
        0.5,
        -0.55,
        r"$\mu^+(\varphi)=1$" + "\n" + r"$\max(\mu(\varphi),0)=0$",
        ha="center",
        fontsize=11,
    )
    ax.set_title(r"$\mu=\delta_0-\delta_1$, $\varphi\equiv1$ на $[0,1]$", fontsize=11)
    ax.set_ylim(-1.2, 1.3)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-no-majorant",
    node=NODE,
    caption="Міра без абсолютної мажоранти (с. 489): X = [0, 1], μ⃗(φ) = φ зі значеннями в банаховому просторі 𝒞([0, 1]). Мажоранта λ ≥ 0 мусила б дати λ(αᵢ) ≥ ‖μ⃗(αᵢ)‖ = |||αᵢ||| = 1 для кожного з n неперетинних наметів висоти 1. Тоді n ≤ Σλ(αᵢ) = λ(Σαᵢ) ≤ λ(1) для всіх n, а λ(1) скінченне. Тут n = 12, кандидат λ = 5·dx дає λ(αᵢ) = 5/24 < 1.",
)
def no_majorant(rng: np.random.Generator) -> plt.Figure:
    n = 12
    x = np.linspace(0, 1, 2000)
    fig, ax = plt.subplots(figsize=(10, 3.6))
    total = np.zeros_like(x)
    for i in range(n):
        c = (i + 0.5) / n
        a = np.maximum(0, 1 - np.abs(x - c) * 2 * n)
        total += a
        ax.fill_between(x, a, color=PALETTE[i % 5], alpha=0.35, lw=0)
    ax.plot(x, total, color=INK, lw=1.2, label=r"$\sum\alpha_i\leq1$")
    ax.axhline(5 / 24, color=RUST, ls="--", lw=1.2)
    ax.text(
        1.0,
        5 / 24 + 0.04,
        r"$\lambda(\alpha_i)=5\cdot\frac{1}{24}$",
        color=RUST,
        ha="right",
        fontsize=10,
    )
    ax.set_title(
        r"$\|\vec\mu(\alpha_i)\|=1$, але $\sum_i\lambda(\alpha_i)\leq\lambda(1)$ — неможливо для всіх $n$",
        fontsize=11,
    )
    ax.legend(frameon=False, loc="upper right", fontsize=9)
    ax.set_ylim(0, 1.25)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-task-tv",
    node=NODE,
    caption="Задача 9: різниця двох розподілів P = N(0, 1) і Q = N(1, 1) — дійсна міра (p − q)dx. Її розклад Жордана: (P − Q)⁺ (синє, x < ½) і (P − Q)⁻ (руде, x > ½). Повна варіація TV(P, Q) = (P − Q)⁺(1) = (P − Q)⁻(1) = ½‖P − Q‖ = 2Φ(½) − 1 ≈ 0,383. Множина {p > q} = ]−∞, ½[ — «множина Хана»: на ній P найбільше переважає Q.",
)
def task_tv(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-4, 5, 1500)
    p, q = norm.pdf(x), norm.pdf(x - 1)
    fig, axes = plt.subplots(2, 1, figsize=(9, 5.6), sharex=True)
    ax = axes[0]
    ax.plot(x, p, color=BLUE, lw=2, label="P = N(0, 1)")
    ax.plot(x, q, color=RUST, lw=2, label="Q = N(1, 1)")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    ax = axes[1]
    d = p - q
    ax.fill_between(x, np.maximum(d, 0), color=BLUE, alpha=0.4, lw=0, label=r"$(P-Q)^+$")
    ax.fill_between(x, -np.maximum(-d, 0), color=RUST, alpha=0.4, lw=0, label=r"$-(P-Q)^-$")
    ax.plot(x, d, color=INK, lw=1.2)
    ax.axvline(0.5, color=GREY, ls=":", lw=1)
    tv = 2 * norm.cdf(0.5) - 1
    ax.set_title(rf"$TV=(P-Q)^+(1)={tv:.4f}=2\Phi(\frac{{1}}{{2}})-1$", fontsize=11)
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    fig.tight_layout()
    return fig
