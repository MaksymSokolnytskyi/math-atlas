"""Гл. IV §2 Шварца, частина 3 — носій міри Радона, продовження на функції з некомпактним
носієм, склеювання мір: найбільша відкрита множина, де μ = 0; атомарна міра з носієм-відрізком
(анімація наближення); доведення теореми 13₂; продовження (33); склеювання (теорема 17)."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import radon as R
from mathkit.core.partition_unity import Partition
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.02"
GREY = "#bbbbbb"
GOLDEN = (math.sqrt(5) - 1) / 2


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _stems(ax, xs, hs, color, lw=1.6, ms=4):
    for x, h in zip(xs, hs, strict=True):
        ax.plot([x, x], [0, h], color=color, lw=lw)
    ax.scatter(xs, hs, color=color, s=ms**2, zorder=4)


@figure(
    f"{NODE}-support",
    node=NODE,
    caption="Носій міри μ = 0,8δ₋₂ + 0,5δ₋₁,₂ + p dx, p = неперервна густина на [0,5; 2,5] (і нуль поза ним). Відкриті множини, де μ = 0 (зелені смуги внизу), — ті, на яких μ(φ) = 0 для кожної φ з носієм усередині. За теоремою 13 їхнє об'єднання теж така множина — найбільша. Носій (руде) — її доповнення: {−2, −1,2} ∪ [0,5; 2,5]. Пробна шапочка φ₁ «чує» атом, φ₂ лежить у множині, де μ = 0.",
)
def support(rng: np.random.Generator) -> plt.Figure:
    def p(x):
        x = np.asarray(x, dtype=float)
        return np.where((x > 0.5) & (x < 2.5), np.sin(np.pi * (x - 0.5) / 2) * 0.9, 0.0)

    x = np.linspace(-3, 3.5, 1500)
    fig, ax = plt.subplots(figsize=(11, 4))
    _stems(ax, [-2.0, -1.2], [0.8, 0.5], BLUE)
    ax.fill_between(x, p(x), color=BLUE, alpha=0.25, lw=0)
    ax.plot(x, p(x), color=BLUE, lw=1.6)
    # носій
    for a in (-2.0, -1.2):
        ax.plot([a], [-0.12], marker="o", color=RUST, ms=7)
    ax.plot([0.5, 2.5], [-0.12, -0.12], color=RUST, lw=6, solid_capstyle="butt")
    ax.text(3.0, -0.12, "supp μ", color=RUST, va="center", fontsize=10)
    # відкрита множина, де μ = 0
    for lo, hi in ((-3.0, -2.0), (-2.0, -1.2), (-1.2, 0.5), (2.5, 3.5)):
        ax.plot(
            [lo + 0.02, hi - 0.02],
            [-0.25, -0.25],
            color=GREEN,
            lw=6,
            alpha=0.6,
            solid_capstyle="butt",
        )
    ax.text(3.0, -0.25, "μ = 0", color=GREEN, va="center", fontsize=10)
    # пробні функції
    ph1 = R.tent(-1.2, 0.35, 0.6)
    ph2 = R.tent(-0.35, 0.5, 0.6)
    ax.plot(x, ph1(x), color=PURPLE, lw=1.4, ls="--")
    ax.plot(x, ph2(x), color=GOLD, lw=1.4, ls="--")
    ax.text(
        -1.2, 0.65, r"$\varphi_1$: $\mu(\varphi_1)\neq0$", color=PURPLE, ha="center", fontsize=10
    )
    ax.text(-0.35, 0.65, r"$\varphi_2$: $\mu(\varphi_2)=0$", color=GOLD, ha="center", fontsize=10)
    ax.set_ylim(-0.35, 1.0)
    ax.set_yticks([])
    _spines(ax)
    return fig


@figure(
    f"{NODE}-dense-atoms",
    node=NODE,
    kind="webp",
    fps=6,
    caption="Атомарна міра μ = Σ 2^{−ν}δ_{aᵥ}, aᵥ = {νθ}, θ = (√5 − 1)/2: атоми щільні в [0, 1], тому носій — увесь відрізок (приклад 1: носій — замикання множини атомів). Анімація наближається до точки 0,5: на кожному масштабі видно нові атоми, і біля 0,5 завжди знаходиться φ (рудий намет) з μ(φ) ≥ ½cⱼ — свідок (29) з доведення Шварца. Висота стовпчика пропорційна 400 + log₂ cᵥ, щоб бачити дрібні атоми; свідок будується для найважчого атома у вікні.",
)
def dense_atoms(rng: np.random.Generator) -> FuncAnimation:
    atoms = [((nu * GOLDEN) % 1.0, 2.0**-nu) for nu in range(1, 400)]
    mu = R.atomic([a for a, _ in atoms], [c for _, c in atoms])
    widths = np.geomspace(0.5, 0.004, 14)
    fig, ax = plt.subplots(figsize=(8, 3.6))

    def draw(k):
        ax.clear()
        w = widths[k]
        lo, hi = 0.5 - w, 0.5 + w
        vis = [(a, c) for a, c in atoms if lo <= a <= hi]
        if vis:
            xs, cs = zip(*vis, strict=True)
            _stems(ax, xs, [60 * (1 + math.log2(c) / 400) for c in cs], BLUE, lw=1.0, ms=3)
        j = min(
            range(len(atoms)),
            key=lambda i: i if abs(atoms[i][0] - 0.5) < w / 2 else 10**6 + i,
        )
        phi, bound = R.atom_witness(atoms, j, w / 2)
        xx = np.linspace(lo, hi, 600)
        ax.plot(xx, 60 * phi(xx), color=RUST, lw=1.8)
        ax.axvline(0.5, color=GREY, ls=":", lw=1)
        ax.set_xlim(lo, hi)
        ax.set_ylim(0, 62)
        ax.set_yticks([])
        ax.set_title(
            rf"вікно $\pm{w:.3g}$ навколо 0,5:  $\mu(\varphi)={mu(phi):.3g}\geq\frac{{1}}{{2}}c_j={bound:.3g}$",
            fontsize=10,
        )
        _spines(ax)

    return FuncAnimation(fig, draw, frames=len(widths))


@figure(
    f"{NODE}-thm13-2",
    node=NODE,
    caption="Доведення теореми 13₂: φ (синя) дорівнює нулю на носії F міри (сіре), але не в околі F. Оскільки φ неперервна, |φ| ≤ η в околі 𝒰 множини F (жовта смуга). Беремо α (зелена): 1 біля K ∩ F, носій у 𝒰. Тоді (α − 1)φ має носій поза F — там μ = 0, отже μ(φ) = μ(αφ). А |αφ| ≤ η, тому |μ(φ)| ≤ ε. Оскільки ε довільне, μ(φ) = 0.",
)
def thm13_2(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-1, 4, 2000)
    F = (0.0, 2.0)

    def phi(t):
        t = np.asarray(t, dtype=float)
        right = np.where((t > 2) & (t < 3.9), 1.2 * np.sin(np.pi * (t - 2) / 1.9) ** 1.5, 0.0)
        left = np.where((t > -1) & (t < 0), -0.6 * np.sin(-np.pi * t) ** 1.5, 0.0)
        return right + left

    eta = 0.25
    near = np.abs(phi(x)) <= eta
    u_lo, u_hi = -0.08, 2.15
    alpha = R.cutoff(F[0], F[1], 0.06)
    fig, axes = plt.subplots(2, 1, figsize=(10, 5.6), sharex=True)
    ax = axes[0]
    ax.axvspan(*F, color=GREY, alpha=0.35, lw=0)
    ax.text(1.0, 1.05, "supp μ = F", ha="center", fontsize=10)
    ax.axvspan(u_lo, F[0], color=GOLD, alpha=0.3, lw=0)
    ax.axvspan(F[1], u_hi, color=GOLD, alpha=0.3, lw=0)
    ax.plot(x, phi(x), color=BLUE, lw=2, label=r"$\varphi$ ($=0$ на $F$)")
    ax.plot(x, alpha(x), color=GREEN, lw=1.6, label=r"$\alpha$")
    ax.axhline(eta, color=GOLD, ls=":", lw=1)
    ax.axhline(-eta, color=GOLD, ls=":", lw=1)
    ax.legend(frameon=False, loc="upper right", fontsize=9)
    ax.set_ylim(-1.0, 1.2)
    _spines(ax)
    ax = axes[1]
    ax.axvspan(*F, color=GREY, alpha=0.35, lw=0)
    ax.plot(
        x,
        alpha(x) * phi(x),
        color=PURPLE,
        lw=2,
        label=r"$\alpha\varphi$: $|\alpha\varphi|\leq\eta$",
    )
    ax.plot(
        x, (alpha(x) - 1) * phi(x), color=RUST, lw=1.6, label=r"$(\alpha-1)\varphi$: носій поза $F$"
    )
    ax.legend(frameon=False, loc="upper right", fontsize=9)
    ax.set_ylim(-1.0, 1.2)
    _spines(ax)
    _ = near
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-extension",
    node=NODE,
    caption="Продовження (33): μ = dx на A = [0, ∞[ (сіре), φ(x) = eˣ(1 − x)₊ з некомпактним носієм B = ]−∞, 1]. Перетин K = A ∩ B = [0, 1] компактний. Для будь-якої α ∈ 𝒞(ℝ), рівної 1 біля K (три варіанти зліва), μ(αφ) однакове: = e − 2 (теорема 16). Справа — контрприклад: A ∩ B = [0, ∞[ некомпактне, φ ≡ 1, і μ(α_Lφ) = L + const росте разом із шириною α.",
)
def extension(rng: np.random.Generator) -> plt.Figure:
    mu = R.lebesgue(lambda t: (np.asarray(t) >= 0) * 1.0, kinks=(0.0,))

    def phi(t):
        t = np.asarray(t, dtype=float)
        return np.exp(t) * np.maximum(0.0, 1 - t)

    x = np.linspace(-3, 3, 1500)
    fig, axes = plt.subplots(1, 2, figsize=(13, 4))
    ax = axes[0]
    ax.axvspan(0, 3, color=GREY, alpha=0.25, lw=0)
    ax.plot(x, phi(x), color=BLUE, lw=2.4, label=r"$\varphi$")
    for d, col in zip((0.1, 0.5, 1.5), (GREEN, PURPLE, GOLD), strict=True):
        al = R.cutoff(0.0, 1.0, d)
        v = R.extend_apply(mu, phi, (0.0, 1.0), d, (0.0, 1.0))
        ax.plot(x, al(x), color=col, lw=1.2, ls="--")
        ax.plot(
            x,
            al(x) * phi(x),
            color=col,
            lw=1.4,
            label=rf"$\alpha$, $\delta={d}$: $\mu(\alpha\varphi)={v:.4f}$",
        )
    ax.set_title(r"$K=A\cap B=[0,1]$ компактний; $e-2\approx0.7183$", fontsize=11)
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    _spines(ax)
    ax = axes[1]
    ax.axvspan(0, 30, color=GREY, alpha=0.25, lw=0)
    xs = np.linspace(-2, 30, 1500)
    for L, col in zip((2, 8, 20), (GREEN, PURPLE, GOLD), strict=True):
        al = R.cutoff(0.0, L, 0.8)
        v = R.extend_apply(
            mu, lambda t: np.ones_like(np.asarray(t, dtype=float)), (0.0, L), 0.8, (0.0,)
        )
        ax.plot(xs, al(xs), color=col, lw=1.6, label=rf"$\mu(\alpha_L\cdot1)={v:.2f}$")
    ax.set_title(r"$A\cap B=[0,\infty[$: значення залежить від $\alpha$", fontsize=11)
    ax.legend(frameon=False, fontsize=9, loc="center right")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-gluing-measures",
    node=NODE,
    caption="Теорема 17: μ₁ = dx + δ₀ задана на Ω₁ = ]−∞, 1[, μ₂ = dx + δ₂ — на Ω₂ = ]0, ∞[. На перетині ]0, 1[ вони рівні (там лише dx). Розбиття одиниці α₁, α₂ (знизу) ріже φ на α₁φ і α₂φ, і μ(φ) = μ₁(α₁φ) + μ₂(α₂φ) (33₃) — це міра dx + δ₀ + δ₂ на всій прямій. Відповідь не залежить від вибору розбиття.",
)
def gluing_measures(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-3, 4.9, 1500)
    part = Partition(((-5.0, 1.0), (0.0, 5.0)))
    al = part.alphas(x)
    phi = np.maximum(0.0, 1 - (x - 1) ** 2 / 9)
    fig, axes = plt.subplots(
        2, 1, figsize=(10, 5.8), sharex=True, gridspec_kw={"height_ratios": [2, 1]}
    )
    ax = axes[0]
    ax.plot(x, phi, color=INK, lw=2, label=r"$\varphi$")
    ax.fill_between(
        x, al[0] * phi, color=BLUE, alpha=0.3, lw=0, label=r"$\alpha_1\varphi$ $\to$ $\mu_1$"
    )
    ax.fill_between(
        x, al[1] * phi, color=RUST, alpha=0.3, lw=0, label=r"$\alpha_2\varphi$ $\to$ $\mu_2$"
    )
    _stems(ax, [0.0], [1.15], BLUE)
    _stems(ax, [2.0], [1.15], RUST)
    ax.text(0.0, 1.22, r"$\delta_0\in\mu_1$", ha="center", color=BLUE)
    ax.text(2.0, 1.22, r"$\delta_2\in\mu_2$", ha="center", color=RUST)
    glued = R.glue_measures(
        [((-5.0, 1.0), R.lebesgue() + R.dirac(0.0)), ((0.0, 5.0), R.lebesgue() + R.dirac(2.0))],
        lambda t: np.maximum(0.0, 1 - (np.asarray(t) - 1) ** 2 / 9),
        -2.0,
        4.0,
    )
    ax.set_title(
        rf"$\mu(\varphi)=\mu_1(\alpha_1\varphi)+\mu_2(\alpha_2\varphi)={glued:.4f}=4+\frac{{16}}{{9}}$",
        fontsize=11,
    )
    ax.set_ylim(0, 1.4)
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    _spines(ax)
    ax = axes[1]
    ax.plot(x, al[0], color=BLUE, lw=1.6, label=r"$\alpha_1$")
    ax.plot(x, al[1], color=RUST, lw=1.6, label=r"$\alpha_2$")
    ax.axvspan(0, 1, color=GREY, alpha=0.25, lw=0)
    ax.text(0.5, 0.5, r"$\Omega_1\cap\Omega_2$", ha="center", fontsize=9)
    ax.legend(frameon=False, fontsize=9, loc="center left")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-density-support",
    node=NODE,
    caption="Приклад 2 і зауваження. Зліва: неперервна густина p(x) = max(0, sin x) — носій міри p dx збігається з носієм p: це ∪[2kπ, (2k+1)π] (рудим). Біля точки a з p(a) ≠ 0 густина ≥ ½p(a) на ω, і ∫pφ ≥ ½p(a)∫φ > 0 (32). Справа: p = 1 лише в точці a — supp p = {a}, але міра p dx нульова, її носій порожній. Для розривних p носій міри може бути строго меншим.",
)
def density_support(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-1, 4 * np.pi + 1, 2000)
    fig, axes = plt.subplots(1, 2, figsize=(13, 3.6), gridspec_kw={"width_ratios": [2.2, 1]})
    ax = axes[0]
    p = np.maximum(0, np.sin(x))
    ax.fill_between(x, p, color=BLUE, alpha=0.3, lw=0)
    ax.plot(x, p, color=BLUE, lw=1.6)
    for k in range(2):
        ax.plot(
            [2 * k * np.pi, (2 * k + 1) * np.pi],
            [-0.08, -0.08],
            color=RUST,
            lw=6,
            solid_capstyle="butt",
        )
    a = 1.0
    w = 0.35
    ax.axvspan(a - w, a + w, color=GOLD, alpha=0.3, lw=0)
    ax.axhline(np.sin(a) / 2, xmin=0, xmax=1, color=GOLD, ls=":", lw=1)
    ax.text(a, 1.05, r"$\omega$: $p\geq\frac{1}{2}p(a)$", ha="center", fontsize=9)
    ax.set_ylim(-0.15, 1.2)
    ax.set_title(r"$p$ неперервна: $\mathrm{supp}(p\,dx)=\mathrm{supp}\,p$", fontsize=11)
    _spines(ax)
    ax = axes[1]
    ax.scatter([0.37], [1.0], color=BLUE, s=40, zorder=4)
    ax.plot([-1, 1.5], [0, 0], color=BLUE, lw=1.6)
    ax.plot([0.37], [-0.08], marker="o", color=GREY)
    ax.text(
        0.37,
        -0.2,
        r"$\mathrm{supp}\,p=\{a\}$, $\mathrm{supp}(p\,dx)=\varnothing$",
        ha="center",
        fontsize=9,
    )
    ax.set_ylim(-0.3, 1.2)
    ax.set_title("розривна p: носії різні", fontsize=11)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-shards",
    node=NODE,
    caption="Задача 7: події (час, сума) зберігаються у двох шардах S₁ = ]−∞, 6[ і S₂ = ]4, ∞[ з реплікацією на перетині ]4, 6[ (три події там є в обох). Наївна сума агрегатів шардів рахує репліки двічі (12 зайвих). Склеювання за теоремою 17 — кожен шард рахує свої події з вагою αᵢ(t) (знизу), і Σᵢ μᵢ(αᵢ) дає точну суму 31 для будь-якого розбиття одиниці.",
)
def task_shards(rng: np.random.Generator) -> plt.Figure:
    events = [(0.5, 10.0), (2.0, 3.0), (4.5, 7.0), (5.2, 1.0), (5.9, 4.0), (8.0, 6.0)]
    x = np.linspace(-1, 10, 1500)
    part = Partition(((-20.0, 6.0), (4.0, 20.0)))
    al = part.alphas(x)
    fig, axes = plt.subplots(
        2, 1, figsize=(10, 5.4), sharex=True, gridspec_kw={"height_ratios": [2, 1]}
    )
    ax = axes[0]
    for t, v in events:
        col = GREY if 4 < t < 6 else (BLUE if t < 6 else RUST)
        _stems(ax, [t], [v], col)
        if 4 < t < 6:
            a1 = float(part.alphas(np.array([t]))[0, 0])
            ax.text(t, v + 0.4, f"{a1:.2f}·S₁ + {1 - a1:.2f}·S₂", ha="center", fontsize=8)
    ax.axvspan(4, 6, color=GREY, alpha=0.2, lw=0)
    ax.text(1.5, 11, "S₁", color=BLUE, fontsize=12)
    ax.text(8.5, 11, "S₂", color=RUST, fontsize=12)
    ax.set_ylim(0, 12.5)
    ax.set_title("наївно: 31 + 12 = 43;  склеєно: 31", fontsize=11)
    _spines(ax)
    ax = axes[1]
    ax.plot(x, al[0], color=BLUE, lw=1.6, label=r"$\alpha_1$")
    ax.plot(x, al[1], color=RUST, lw=1.6, label=r"$\alpha_2$")
    ax.legend(frameon=False, fontsize=9, loc="center left")
    _spines(ax)
    fig.tight_layout()
    return fig
