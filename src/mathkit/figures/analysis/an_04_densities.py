"""Гл. IV §5 Шварца — множення міри на функцію: pμ і xδ = 0, побудова щільності
Лебега — Нікодима через множини Гана (сходинки pₙ, анімація), розклад Лебега ν = ν₁ + ν₂ і формула
ν₁ = sup inf(ν, nμ), конус K(a, ε) з пункту C, векторна щільність і найменша абсолютна мажоранта,
ε–δ (наслідки 3–4); задачі — max(U, c) у двох базах і відношення правдоподібності двох гауссіан.
Частина 2: два представлення векторної міри (54₂), щільності відносно μ + ν (54₃), ∮ x ∧ dℓ,
двоїстість Lᵖ–L^{p′} (54₄): кулі ℓᵖ і екстремальна функція, зрізки h_M, L¹ ⊊ (L^∞)′; задача про x^{−α}."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Polygon

from mathkit.core import cardinality
from mathkit.core import densities as D
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.05"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _atom(ax, x, h, c, lab=None, base=0.0):
    ax.annotate(
        "",
        xy=(x, base + h),
        xytext=(x, base),
        arrowprops={"arrowstyle": "-|>", "color": c, "lw": 2.2, "mutation_scale": 14},
    )
    if lab:
        ax.text(x, base + h + 0.08 * np.sign(h or 1), lab, color=c, ha="center", fontsize=11)


def _g_demo(x):
    x = np.asarray(x, dtype=float)
    return 1.1 + 0.7 * np.sin(2 * np.pi * x) + 0.9 * np.exp(-(((x - 0.72) / 0.06) ** 2))


@figure(
    f"{NODE}-product-measure",
    node=NODE,
    caption="Добуток pμ неперервної функції на міру (IV, 5; 1): (pμ)(φ) = μ(pφ). Зверху μ = (1 + x²/4) dx + 2δ₋₁ + δ₀ + 1,5δ₁,₅; знизу xμ: густина множиться на x, атом c·δ_a стає c·a·δ_a (IV, 5; 4). Атом у нулі зникає: xδ = 0, тож носій добутку може бути строго меншим за перетин носіїв p і μ (тут перетин — уся пряма, а точка 0 з носія випадає).",
)
def product_measure(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(2, 1, figsize=(11, 6.4), sharex=True)
    x = np.linspace(-2, 2.5, 800)
    dens = 1 + x * x / 4
    atoms = [(-1.0, 2.0), (0.0, 1.0), (1.5, 1.5)]
    for ax in (ax0, ax1):
        _spines(ax)
        ax.axhline(0, color=INK, lw=0.8)
    ax0.fill_between(x, 0, dens, color=BLUE, alpha=0.15)
    ax0.plot(x, dens, color=BLUE, lw=2, label=r"density $1+x^2/4$")
    for a, c in atoms:
        _atom(ax0, a, c, RUST, rf"${c:g}\delta_{{{a:g}}}$")
    ax0.set_ylim(-0.2, 2.8)
    ax0.legend(frameon=False, loc="upper left")
    ax0.set_title(r"$\mu$", fontsize=13)
    ax1.fill_between(x, 0, x * dens, color=GREEN, alpha=0.15)
    ax1.plot(x, x * dens, color=GREEN, lw=2, label=r"density $x(1+x^2/4)$")
    for a, c in atoms:
        if a * c:
            _atom(ax1, a, a * c, RUST, rf"${a * c:g}\delta_{{{a:g}}}$")
    ax1.scatter([0], [0], s=90, facecolor="white", edgecolor=RUST, zorder=5)
    ax1.text(0.05, 0.25, r"$x\,\delta_0=0$", color=RUST, fontsize=12)
    ax1.set_ylim(-2.6, 3.4)
    ax1.legend(frameon=False, loc="upper left")
    ax1.set_title(r"$x\mu$: $(x\mu)(\varphi)=\mu(x\varphi)$", fontsize=13)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-dyadic-density",
    node=NODE,
    caption="Побудова щільності в теоремі Лебега — Нікодима (с. 596–598) для ν = g dx + 0,4δ₀,₃ відносно μ = dx. Ліворуч — додатні множини Гана X⁺_{k,n} міри ν − (k/2ⁿ)μ при n = 2: це {g ≥ k/4} разом з атомом 0,3 (він лежить в усіх X⁺_{k,n} — множина Mₙ, μ-нульова). Праворуч — сходинки pₙ = k/2ⁿ на A_{k,n} = X⁺_{k,n} ∩ X⁻_{k+1,n}: pₙ ≤ g ≤ pₙ + 2⁻ⁿ, pₙ зростають до g. Атом у щільність не потрапляє — у нього інша, сингулярна доля (наслідок 1).",
)
def dyadic_density(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 5.2))
    for ax in (ax0, ax1):
        _spines(ax)
    x = np.linspace(0, 1, 2001)
    g = _g_demo(x)
    n = 2
    kmax = int(np.ceil(g.max() * 2**n))
    ax0.plot(x, g, color=BLUE, lw=2, label=r"$g$")
    cols = plt.get_cmap("viridis")(np.linspace(0.1, 0.9, kmax + 1))
    for k in range(1, kmax + 1):
        lev = k / 2**n
        ax0.axhline(lev, color=cols[k], lw=0.8, ls=":")
        mask = g >= lev
        y = -0.18 * k
        xs = np.where(mask, x, np.nan)
        ax0.plot(xs, np.full_like(x, y), color=cols[k], lw=5, solid_capstyle="butt")
        ax0.scatter([0.3], [y], color=RUST, s=22, zorder=5)
        ax0.text(1.01, y, rf"$X^+_{{{k},2}}$", va="center", fontsize=9, color=cols[k])
    _atom(ax0, 0.3, 0.6, RUST, r"$0.4\,\delta_{0.3}$", base=0)
    ax0.set_ylim(-0.18 * kmax - 0.25, 2.3)
    ax0.set_title(r"Hahn sets of $\nu-(k/4)\,dx$: $\{g\geq k/4\}\cup\{0.3\}$", fontsize=12)
    ax0.legend(frameon=False, loc="upper left")
    ax1.plot(x, g, color=BLUE, lw=2.4, label=r"$g=d\nu_1/dx$")
    for c, m in zip((GOLD, GREEN, PURPLE, RUST), (1, 2, 3, 5), strict=True):
        ax1.plot(x, D.dyadic_staircase(_g_demo, m)(x), color=c, lw=1.4, label=rf"$p_{m}$")
    ax1.set_ylim(0, 2.3)
    ax1.legend(frameon=False, loc="upper right", ncol=2)
    ax1.set_title(r"$p_n\leq g\leq p_n+2^{-n}$, $p_n\uparrow g$", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-dyadic-anim",
    node=NODE,
    kind="webp",
    fps=5,
    caption="Анімація побудови Шварца: на кроці n ділимо вісь значень на рівні k/2ⁿ, беремо множини Гана X⁺_{k,n} = {g ≥ k/2ⁿ} і кладемо pₙ = k/2ⁿ на смузі A_{k,n}. Жовта область — похибка g − pₙ < 2⁻ⁿ; при переході n → n + 1 кожна смуга ділиться навпіл (X^±_{2k,n+1} = X^±_{k,n}), тож pₙ ≤ pₙ₊₁ ≤ pₙ + 2⁻ⁿ⁻¹.",
)
def dyadic_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(8.4, 5.2))
    x = np.linspace(0, 1, 2001)
    g = _g_demo(x)
    levels = [n for n in range(1, 7) for _ in range(5)]

    def update(fr):
        ax.clear()
        _spines(ax)
        n = levels[fr]
        pn = D.dyadic_staircase(_g_demo, n)(x)
        for k in range(int(np.ceil(g.max() * 2**n)) + 1):
            ax.axhline(k / 2**n, color=GREY, lw=0.5)
        ax.fill_between(x, pn, g, color=GOLD, alpha=0.6, lw=0)
        ax.plot(x, g, color=BLUE, lw=2.2, label=r"$g$")
        ax.plot(x, pn, color=RUST, lw=1.6, label=rf"$p_{n}$")
        ax.set_ylim(0, 2.2)
        ax.set_xlim(0, 1)
        ax.legend(frameon=False, loc="upper left")
        err = float(np.max(g - pn))
        ax.set_title(
            rf"$n={n}$: $\max(g-p_n)$ = {err:.4f} $\leq2^{{-n}}$ = {2.0**-n:.4f}", fontsize=13
        )

    return FuncAnimation(fig, update, frames=len(levels))


@figure(
    f"{NODE}-lebesgue-decomposition",
    node=NODE,
    caption="Розклад Лебега (наслідок 1) відносно dx на функціях розподілу F(x) = ν([0, x]) для ν = 0,5·dx|[0,1] + 0,2·δ₀,₂₅ + 0,3·(міра Кантора). ν₁ = 0,5 dx — частина з базою dx (неперервна, з похідною); ν₂ = 0,2δ₀,₂₅ + 0,3·Кантор — dx-сингулярна: зосереджена на {0,25} ∪ C, множині нульової довжини. Сингулярна частина буває неперервною (канторова драбина без стрибків) — тому «без атомів» не означає «з густиною».",
)
def lebesgue_decomposition(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.9))
    for ax in (ax0, ax1):
        _spines(ax)
    x = np.linspace(0, 1, 3001)
    ac = 0.5 * x
    jump = 0.2 * (x >= 0.25)
    cant = 0.3 * np.array([cardinality.cantor_function(float(t)) for t in x])
    ax0.plot(x, ac + jump + cant, color=INK, lw=2.4, label=r"$F_\nu$")
    ax0.plot(x, ac, color=BLUE, lw=1.8, label=r"$\nu_1=0.5\,dx$ (base $dx$)")
    ax0.plot(x, jump + cant, color=RUST, lw=1.8, label=r"$\nu_2$ ($dx$-singular)")
    ax0.legend(frameon=False, loc="upper left")
    ax0.set_title(r"$\nu=\nu_1+\nu_2$, $\nu_1=\sup_n\inf(\nu,n\,dx)$", fontsize=12)
    ax1.plot(x, jump, color=PURPLE, lw=1.8, label=r"atom $0.2\,\delta_{0.25}$")
    ax1.plot(x, cant, color=GOLD, lw=1.8, label=r"$0.3\cdot$Cantor (no atoms, no density)")
    for lo, hi in cardinality.cantor_intervals(4):
        ax1.plot([float(lo), float(hi)], [-0.03, -0.03], color=GOLD, lw=4, solid_capstyle="butt")
    ax1.text(0.5, -0.075, r"$C_4\supset C$, $|C|=0$", ha="center", fontsize=10)
    ax1.set_ylim(-0.1, 0.36)
    ax1.legend(frameon=False, loc="upper left")
    ax1.set_title(r"singular part: concentrated on $\{0.25\}\cup C$", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-sup-inf-n",
    node=NODE,
    caption="Формула (IV, 5; 9₄) ν₁ = sup_n inf(ν, nμ) для ν = dx/(2√x) + 0,5δ₀,₆ на [0, 1] і μ = dx. Ліворуч: inf(ν, n dx) = min(g, n) dx — «зрізані» густини зростають до g; атом 0,5δ₀,₆ не потрапляє в жоден inf(ν, n dx), бо inf(δ₀,₆, n dx) = 0 (міри диз'юнктні). Праворуч: ∫ min(g, n) = 1 − 1/(4n) ↑ 1 = ν₁([0, 1]), а ν([0, 1]) = 1,5 — різниця 0,5 і є сингулярною частиною.",
)
def sup_inf_n(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.9))
    for ax in (ax0, ax1):
        _spines(ax)
    x = np.linspace(1e-5, 1, 4001)
    g = 1 / (2 * np.sqrt(x))
    ax0.plot(x, g, color=BLUE, lw=2.2, label=r"$g=1/(2\sqrt{x})$")
    for c, n in zip((GOLD, GREEN, PURPLE), (1, 2, 4), strict=True):
        ax0.fill_between(x, 0, np.minimum(g, n), color=c, alpha=0.18, lw=0)
        ax0.plot(x, np.minimum(g, n), color=c, lw=1.6, label=rf"$\min(g,{n})$")
    _atom(ax0, 0.6, 2.5, RUST, r"$0.5\,\delta_{0.6}$")
    ax0.set_ylim(0, 4.6)
    ax0.legend(frameon=False, loc="upper right")
    ax0.set_title(r"$\inf(\nu,n\,dx)=\min(g,n)\,dx$", fontsize=12)
    ns = np.arange(1, 41)
    ax1.plot(ns, 1 - 1 / (4 * ns), "o-", color=GREEN, ms=3, lw=1.4, label=r"$\int\min(g,n)\,dx$")
    ax1.axhline(1.0, color=BLUE, ls="--", lw=1.2, label=r"$\nu_1([0,1])=1$")
    ax1.axhline(1.5, color=RUST, ls="--", lw=1.2, label=r"$\nu([0,1])=1.5$")
    ax1.set_ylim(0.6, 1.6)
    ax1.set_xlabel("$n$")
    ax1.legend(frameon=False, loc="lower right")
    ax1.set_title(r"$\sup_n$ reaches $\nu_1$, never $\nu$", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-cone",
    node=NODE,
    caption="Пункт C доведення: K(a, ε) — об'єднання гомотетій kB(a, ε), k ≥ 1, кулі радіуса ε з центром на одиничній сфері. Множина опукла й замкнена (с. 600), а всі її точки мають норму ≥ 1 − ε. Якщо p(x) ∈ (1 + 2ε)K(a, ε) на множині K₁ додатної міри, то середнє (1/μ(K₁))∫_{K₁}p dμ лежить у тій самій опуклій множині і має норму ≥ (1 + 2ε)(1 − ε) > 1 при ε < 1/2 — тоді pμ не мажорується мірою μ. Зелені точки — значення p, чорна — їхнє середнє, поза одиничним колом.",
)
def cone(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.4, 6.6))
    _spines(ax)
    eps = 0.3
    a = np.array([math.cos(0.5), math.sin(0.5)])
    perp = np.array([-a[1], a[0]])
    s = eps  # кут півконуса: sin β = ε
    beta = math.asin(s)
    rot = lambda v, t: np.array(  # noqa: E731
        [v[0] * math.cos(t) - v[1] * math.sin(t), v[0] * math.sin(t) + v[1] * math.cos(t)]
    )
    far = 3.2
    for scale, col, lab in ((1.0, BLUE, r"$K(a,\varepsilon)$"), (1 + 2 * eps, GREEN, None)):
        # межа: дуга кулі з центром scale·a, дотичні з 0
        tang = math.cos(beta) * scale
        t1, t2 = rot(a, beta), rot(a, -beta)
        ang0 = math.atan2(a[1], a[0])
        arc = [
            scale * a + scale * eps * np.array([math.cos(t), math.sin(t)])
            for t in np.linspace(ang0 + math.pi / 2 + beta, ang0 + 3 * math.pi / 2 - beta, 40)
        ]
        poly = [tang * t1, far * t1, far * t2, tang * t2, *arc[::-1]]
        ax.add_patch(Polygon(poly, closed=True, color=col, alpha=0.13, lw=0, label=lab))
        ax.add_patch(Circle(scale * a, scale * eps, fill=False, color=col, lw=1.4))
    ax.add_patch(Circle((0, 0), 1, fill=False, color=INK, lw=1.0, ls="--"))
    ax.scatter(*a, color=BLUE, s=25)
    ax.text(*(a + 0.05 * perp), r"$a$", fontsize=13, color=BLUE)
    pts = [
        (1 + 2 * eps) * k * (a + eps * u * perp)
        for k, u in zip(rng.uniform(1, 1.9, 7), rng.uniform(-0.95, 0.95, 7), strict=True)
    ]
    pts = np.array(pts)
    ax.scatter(pts[:, 0], pts[:, 1], color=GREEN, s=22, zorder=5)
    m = pts.mean(axis=0)
    ax.scatter(*m, color=INK, s=50, zorder=6)
    ax.text(m[0] + 0.07, m[1] - 0.05, rf"mean, $\|\cdot\|$ = {np.linalg.norm(m):.2f}", fontsize=11)
    ax.text(1.15, -0.25, r"$\|x\|\geq1-\varepsilon$ on $K(a,\varepsilon)$", fontsize=11)
    ax.set_xlim(-0.3, 3.0)
    ax.set_ylim(-0.4, 2.4)
    ax.set_aspect("equal")
    ax.legend(frameon=False, loc="upper left")
    ax.set_title(
        rf"$\varepsilon={eps}$: $(1+2\varepsilon)(1-\varepsilon)$ = {(1 + 2 * eps) * (1 - eps):.2f} $>1$",
        fontsize=12,
    )
    return fig


@figure(
    f"{NODE}-vector-density",
    node=NODE,
    caption="Векторна щільність p⃗(x) = (cos 2πx, sin 2πx) відносно dx на [0, 1]. Ліворуч — значення p⃗ (одиничні вектори, що обертаються). Праворуч три числа: ‖ν([0, 1])‖ = 0; норма ν як функціонала ‖p⃗ dx‖ = sup_u ∫|⟨p⃗, u⟩| = 2/π (IV, 5; 7₂ строга при dim ≥ 2); найменша абсолютна мажоранта |ν| = ‖p⃗‖ dx = dx, і |ν|([0, 1]) = 1 — границя сум Σ‖ν(Iᵢ)‖ = n·sin(π/n)/π по розбиттях (пункт E).",
)
def vector_density(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 5.4), width_ratios=(1, 1.4))
    for ax in (ax0, ax1):
        _spines(ax)
    xs = np.linspace(0, 1, 24, endpoint=False)
    cols = plt.get_cmap("viridis")(xs)
    for x, c in zip(xs, cols, strict=True):
        v = np.array([math.cos(2 * math.pi * x), math.sin(2 * math.pi * x)])
        ax0.annotate(
            "", xy=tuple(v), xytext=(0, 0), arrowprops={"arrowstyle": "-|>", "color": c, "lw": 1.6}
        )
        ax0.text(*(1.13 * v), f"{x:.2f}", fontsize=7, ha="center", va="center", color=c)
    ax0.scatter([0], [0], color=RUST, s=40, zorder=5)
    ax0.text(-1.25, -1.25, r"$\nu([0,1])=\int\vec p\,dx=0$", color=RUST, fontsize=11)
    ax0.set_xlim(-1.3, 1.3)
    ax0.set_ylim(-1.3, 1.3)
    ax0.set_aspect("equal")
    ax0.set_title(r"values $\vec p(x)=(\cos2\pi x,\sin2\pi x)$, labels $x$", fontsize=12)
    ns = np.arange(1, 41)
    ax1.plot(
        ns,
        [D.rotating_partition_exact(1, int(n)) for n in ns],
        "o-",
        color=GREEN,
        ms=3,
        lw=1.4,
        label=r"$\sum_i\|\nu(I_i)\|=\frac{n}{\pi}\sin\frac{\pi}{n}$",
    )
    ax1.axhline(1.0, color=BLUE, ls="--", lw=1.2, label=r"$|\nu|([0,1])=\int\|\vec p\|=1$")
    ax1.axhline(2 / math.pi, color=PURPLE, ls="--", lw=1.2, label=r"$\|\vec p\,dx\|=2/\pi$")
    ax1.axhline(0.0, color=RUST, ls="--", lw=1.2, label=r"$\|\nu([0,1])\|=0$")
    ax1.set_xlabel("number of cells $n$")
    ax1.set_ylim(-0.05, 1.12)
    ax1.legend(frameon=False, loc=(0.45, 0.2), fontsize=10)
    ax1.set_title(r"smallest absolute majorant $|\vec p\mu|=\|\vec p\|\mu$", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-eps-delta",
    node=NODE,
    caption="Наслідок 3 для ν = dx/(2√x) на [0, 1]. Ліворуч: доведення ділить g на зрізану частину min(g, M) (маса на множині A ≤ M·|A|) і хвіст (g − M)⁺ з інтегралом 1/(4M) ≤ ε/2; δ = ε/(2M). Найгірша множина міри δ — [0, δ], її ν-маса √δ. Праворуч: δ(ε) = ε² з доведення збігається з точним sup{δ : |A| ≤ δ ⇒ ν(A) ≤ ε} — оцінка Шварца тут точна. Пунктир — виноска до наслідку 4: без умови φ ≤ 1 «високі» φ = H на [0, η/H] мають μ(φ) = η, але ν(φ) = √(Hη) → ∞.",
)
def eps_delta(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1, ax2) = plt.subplots(1, 3, figsize=(15, 4.7))
    for ax in (ax0, ax1, ax2):
        _spines(ax)
    eps = 0.4
    m, delta = 1 / (2 * eps), eps * eps
    x = np.linspace(1e-5, 1, 4001)
    g = 1 / (2 * np.sqrt(x))
    ax0.plot(x, g, color=BLUE, lw=2.2, label=r"$g=1/(2\sqrt{x})$")
    ax0.fill_between(
        x,
        m,
        g,
        where=g > m,
        color=GOLD,
        alpha=0.6,
        lw=0,
        label=rf"tail $(g-M)^+$, $\int=1/(4M)$ = {1 / (4 * m):.2f}",
    )
    ax0.axhline(m, color=GREEN, lw=1.4, ls="--", label=rf"$M=1/(2\varepsilon)$ = {m:.2f}")
    xs = x[x <= delta]
    ax0.fill_between(
        xs,
        0,
        np.minimum(1 / (2 * np.sqrt(xs)), m),
        color=RUST,
        alpha=0.3,
        lw=0,
        label=rf"$A=[0,\delta]$, $\delta=\varepsilon^2$ = {delta:.2f}",
    )
    ax0.set_xlim(0, 0.6)
    ax0.set_ylim(0, 4)
    ax0.legend(frameon=False, loc="upper right", fontsize=10)
    ax0.set_title(
        rf"$\varepsilon={eps}$: $\nu([0,\delta])=\sqrt{{\delta}}=\varepsilon$", fontsize=12
    )
    es = np.linspace(0.01, 1, 200)
    ax1.plot(es, es**2, color=BLUE, lw=2, label=r"$\delta(\varepsilon)=\varepsilon^2$")
    ax1.scatter([eps], [delta], color=RUST, zorder=5)
    ax1.set_xlabel(r"$\varepsilon$")
    ax1.set_ylabel(r"$\delta$")
    ax1.legend(frameon=False, loc="upper left")
    ax1.set_title(r"sharp: $\sup_{|A|\leq\delta}\nu(A)=\sqrt{\delta}$", fontsize=12)
    hs = np.logspace(0, 6, 100)
    eta = 1e-3
    ax2.loglog(
        hs,
        np.sqrt(hs * eta),
        color=RUST,
        lw=1.8,
        label=r"$\nu(\varphi)=\sqrt{H\eta}$, $\mu(\varphi)=\eta$",
    )
    ax2.axhline(eps, color=GREEN, ls="--", lw=1.2, label=rf"$\varepsilon$ = {eps}")
    ax2.set_xlabel(r"$H$, $\varphi=H\chi_{[0,\eta/H]}$, $\eta=10^{-3}$")
    ax2.legend(frameon=False, loc="upper left")
    ax2.set_title(r"Cor. 4 without $\varphi\leq1$ fails", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-max",
    node=NODE,
    caption="Задача 2: закон X = max(U, c), U рівномірна на [0, 1], c = 0,4. Відносно dx: ν₁ = χ_]c,1] dx (маса 0,6), ν₂ = 0,4δ_c — сингулярна частина. Відносно μ = dx + δ_c та сама ν уже має базу μ: щільність p = 0 на [0, c[, p(c) = c = 0,4 (атом ν поділений на атом μ), p = 1 на ]c, 1]. Розклад Лебега залежить від вибору базисної міри.",
)
def task_max(rng: np.random.Generator) -> plt.Figure:
    c = 0.4
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.6))
    for ax in (ax0, ax1):
        _spines(ax)
    x = np.linspace(0, 1, 1001)
    ax0.plot(x, np.where(x < c, 0, x), color=INK, lw=2.2, label=r"$F_X$")
    ax0.plot(x, np.where(x < c, 0, x - c), color=BLUE, lw=1.6, label=r"$\nu_1=\chi_{]c,1]}dx$")
    ax0.plot(x, np.where(x < c, 0, c), color=RUST, lw=1.6, label=r"$\nu_2=c\,\delta_c$")
    ax0.legend(frameon=False, loc="upper left")
    ax0.set_title(r"w.r.t. $dx$: $\nu=\nu_1+\nu_2$", fontsize=12)
    ax1.plot(x[x < c], 0 * x[x < c], color=GREEN, lw=2.2)
    ax1.plot(x[x > c], 1 + 0 * x[x > c], color=GREEN, lw=2.2, label=r"$p=d\nu/d\mu$")
    ax1.scatter([c], [c], color=RUST, s=50, zorder=5)
    ax1.scatter([c, c], [0, 1], facecolor="white", edgecolor=GREEN, s=40, zorder=5)
    ax1.text(c + 0.02, c, r"$p(c)=\nu(\{c\})/\mu(\{c\})=c$", color=RUST, fontsize=11)
    ax1.set_ylim(-0.1, 1.25)
    ax1.legend(frameon=False, loc="upper left")
    ax1.set_title(r"w.r.t. $\mu=dx+\delta_c$: $\nu=p\mu$, no singular part", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-gauss-rn",
    node=NODE,
    caption="Задача 3: щільність Радона — Нікодима N(m, 1) відносно N(0, 1) — відношення правдоподібності p(x) = exp(mx − m²/2) (права вісь, логарифмічна). Теорема 51 дає ∫f dN(m, 1) = ∫ f·p dN(0, 1) — це вибірка за значущістю: середнє x·p(x) по вибірці з N(0, 1) оцінює m. KL(N(m,1) ‖ N(0,1)) = ∫ p log p dμ = m²/2.",
)
def task_gauss_rn(rng: np.random.Generator) -> plt.Figure:
    m = 1.5
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.6))
    for ax in (ax0, ax1):
        _spines(ax)
    x = np.linspace(-4, 6, 1001)
    ax0.plot(x, D.gauss_pdf(x), color=BLUE, lw=2, label=r"$\mu=N(0,1)$")
    ax0.plot(x, D.gauss_pdf(x, m), color=RUST, lw=2, label=rf"$\nu=N({m},1)$")
    ax0b = ax0.twinx()
    ax0b.semilogy(x, D.likelihood_ratio(m)(x), color=GREEN, lw=1.6, ls="--")
    ax0b.set_ylabel(r"$p=d\nu/d\mu=e^{mx-m^2/2}$", color=GREEN)
    ax0b.spines[["top"]].set_visible(False)
    ax0.legend(frameon=False, loc="upper left")
    ax0.set_title(rf"KL$(\nu\|\mu)=m^2/2$ = {D.kl_gauss(m):.3f}", fontsize=12)
    xs = rng.standard_normal(20000)
    w = xs * D.likelihood_ratio(m)(xs)
    run = np.cumsum(w) / np.arange(1, len(w) + 1)
    ax1.semilogx(
        np.arange(1, len(w) + 1),
        run,
        color=GREEN,
        lw=1.2,
        label=r"$\frac{1}{N}\sum x_i\,p(x_i)$, $x_i\sim\mu$",
    )
    ax1.axhline(m, color=RUST, ls="--", lw=1.2, label=rf"$\int x\,d\nu={m}$")
    ax1.set_xlabel("$N$")
    ax1.legend(frameon=False, loc="lower right")
    ax1.set_title(r"importance sampling: $\int f\,d\nu=\int f\,p\,d\mu$", fontsize=12)
    fig.tight_layout()
    return fig


# ── частина 2 (с. 610–617) ─────────────────────────────────────────────────


@figure(
    f"{NODE}-two-representations",
    node=NODE,
    caption="Теорема 54₂: одна векторна міра μ⃗ = p⃗₁μ₁ = p⃗₂μ₂ з двома різними базами. Ліворуч — бази μ₁, μ₂ і їхня сума θ (щільності відносно dx). Праворуч — компоненти щільностей p⃗₁, p⃗₂ (тонкі, дуже різні) і після переходу до спільної бази θ: p⃗₁g₁ і p⃗₂g₂ (товсті) збігаються θ-м. с. — тому інтеграл ∫B(dμ⃗, f⃗) за (IV, 5; 13) не залежить від представлення.",
)
def two_representations(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(0.001, 1, 600)
    a = 1 + 0.8 * np.cos(3 * np.pi * x)  # dμ₁/dx
    b = 0.3 + 2.5 * x**2  # dμ₂/dx
    th = a + b
    m = np.stack([np.sin(2 * np.pi * x), 0.6 + 0.5 * x], axis=1)  # dμ⃗/dx
    p1, p2 = m / a[:, None], m / b[:, None]
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.6))
    for ax in (ax0, ax1):
        _spines(ax)
    ax0.plot(x, a, color=BLUE, lw=2, label=r"$d\mu_1/dx$")
    ax0.plot(x, b, color=RUST, lw=2, label=r"$d\mu_2/dx$")
    ax0.plot(x, th, color=INK, lw=1.4, ls="--", label=r"$d\theta/dx$, $\theta=\mu_1+\mu_2$")
    ax0.legend(frameon=False)
    ax0.set_title("two bases of the same vector measure", fontsize=12)
    for k, c in enumerate((GREEN, PURPLE)):
        ax1.plot(x, p1[:, k], color=c, lw=1, alpha=0.55, ls=":")
        ax1.plot(x, p2[:, k], color=c, lw=1, alpha=0.55, ls="-.")
        ax1.plot(x, p1[:, k] * (a / th), color=c, lw=4.5, alpha=0.35)
        ax1.plot(x, p2[:, k] * (b / th), color=c, lw=1.6, label=rf"component {k + 1}")
    ax1.set_ylim(-3, 3)
    ax1.legend(frameon=False, loc="lower left")
    ax1.set_title(
        r"thin: $\vec p_1$ (dotted), $\vec p_2$ (dash-dot); thick: $\vec p_1g_1=\vec p_2g_2$",
        fontsize=12,
    )
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-sum-of-measures",
    node=NODE,
    caption="Теорема 54₃ на прикладі μ = N(0, 1), ν = N(2, 1) + 0,15·δ₋₁. Ліворуч — μ, ν і μ + ν. Праворуч — щільності p = dμ/d(μ + ν), q = dν/d(μ + ν): вони між 0 і 1 і в сумі дають 1 (μ + ν)-м. с.; в атомі x = −1 вся маса належить ν, тож p(−1) = 0. Для двох гауссіан p — логістична сигмоїда (задача 5).",
)
def sum_of_measures(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-4, 6, 800)
    mu, nu = D.gauss_pdf(x), D.gauss_pdf(x, 2.0)
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.6))
    for ax in (ax0, ax1):
        _spines(ax)
    ax0.plot(x, mu, color=BLUE, lw=2, label=r"$\mu$")
    ax0.plot(x, nu, color=RUST, lw=2, label=r"$\nu$ (+ atom $0.15\,\delta_{-1}$)")
    ax0.plot(x, mu + nu, color=INK, lw=1.2, ls="--", label=r"$\mu+\nu$")
    _atom(ax0, -1.0, 0.15, RUST)
    ax0.legend(frameon=False)
    p = D.posterior_split(x, 2.0)
    ax1.fill_between(x, 0, p, color=BLUE, alpha=0.3, label=r"$p=d\mu/d(\mu+\nu)$")
    ax1.fill_between(x, p, 1, color=RUST, alpha=0.3, label=r"$q=d\nu/d(\mu+\nu)$")
    ax1.plot([-1, -1], [0, 1], color=RUST, lw=3)
    ax1.plot([-1], [0], "o", color=BLUE, ms=6, mfc="white")
    ax1.annotate(
        r"atom: $p(-1)=0,\ q(-1)=1$",
        xy=(-1, 0.6),
        xytext=(-3.9, 0.75),
        arrowprops={"arrowstyle": "->", "color": INK},
    )
    ax1.set_ylim(0, 1.05)
    ax1.legend(frameon=False, loc="center right")
    ax1.set_title(r"$p+q=1$ $(\mu+\nu)$-a.e.", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-wedge",
    node=NODE,
    caption="Приклад с. 613–614: векторна міра dℓ⃗ = t⃗ ds на кривій (база — довжина ds, щільність — одинична дотична t⃗) і білінійне B(X, Y) = X ∧ Y. Інтеграл ∫ x⃗ ∧ dℓ⃗ по замкненій кривій = 2·площа·e_z (тут — кардіоїда, площа 3πa²/2); при B(X, Y) = Y ∧ X виходить протилежний вектор. Праворуч — внесок кожного елемента: x⃗ ∧ t⃗ ds — подвоєна площа трикутника з вершиною в нулі.",
)
def wedge(rng: np.random.Generator) -> plt.Figure:
    a = 1.0
    t = np.linspace(0, 2 * np.pi, 1201)
    r = a * (1 + np.cos(t))
    xs, ys = r * np.cos(t), r * np.sin(t)
    dx, dy = np.gradient(xs, t), np.gradient(ys, t)
    integrand = xs * dy - ys * dx
    total = float(np.sum((integrand[:-1] + integrand[1:]) / 2 * np.diff(t)))
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 5.2))
    ax0.plot(xs, ys, color=INK, lw=1.6)
    ax0.fill(xs, ys, color=BLUE, alpha=0.08)
    for k in range(40, 1200, 150):
        ax0.plot([0, xs[k]], [0, ys[k]], color=GREY, lw=0.8)
        ax0.add_patch(
            Polygon(
                [[0, 0], [xs[k], ys[k]], [xs[k + 40], ys[k + 40]]], color=GOLD, alpha=0.45, lw=0
            )
        )
        sp = math.hypot(dx[k], dy[k])
        ax0.annotate(
            "",
            xy=(xs[k] + 0.35 * dx[k] / sp, ys[k] + 0.35 * dy[k] / sp),
            xytext=(xs[k], ys[k]),
            arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 1.6},
        )
    ax0.plot([0], [0], "o", color=INK, ms=4)
    ax0.set_aspect("equal")
    ax0.axis("off")
    ax0.set_title(
        rf"$\oint \vec x\wedge d\vec\ell={total:.4f}\,e_z$, $3\pi a^2={3 * math.pi * a * a:.4f}$",
        fontsize=12,
    )
    _spines(ax1)
    ax1.plot(t, integrand, color=PURPLE, lw=2)
    ax1.fill_between(t, 0, integrand, color=PURPLE, alpha=0.15)
    ax1.set_xlabel(r"parameter $t$")
    ax1.set_ylabel(r"$(\vec x\wedge \dot{\vec x})_z$")
    ax1.set_title(
        r"$\int B(d\vec\mu,\vec f)=\int B(\vec p,\vec f)\,d\mu_0$ (IV, 5; 13)", fontsize=12
    )
    fig.tight_layout()
    return fig


def _unit_sphere_lp(p, n=400):
    th = np.linspace(0, 2 * np.pi, n)
    c, s = np.cos(th), np.sin(th)
    if math.isinf(p):
        k = np.maximum(np.abs(c), np.abs(s))
    else:
        k = (np.abs(c) ** p + np.abs(s) ** p) ** (1 / p)
    return c / k, s / k


@figure(
    f"{NODE}-holder-duality",
    node=NODE,
    caption="Теорема 54₄ у двовимірному ℓᵖ (міра — два одиничні атоми). Одинична куля Lᵖ і вектор h ∈ L^{p′}: максимум ⟨u_h, f⟩ = Σ hᵢfᵢ на кулі — дотична пряма ⟨h, f⟩ = N_{p′}(h); точка дотику — екстремальна функція f = |h|^{p′−2}h / N_{p′}(h)^{p′−1} зі с. 616 (при p = ∞ — sign h, с. 615). Тому ‖u_h‖ = N_{p′}(h): двоїста норма — це «опорна функція» кулі.",
)
def holder_duality(rng: np.random.Generator) -> plt.Figure:
    h = np.array([0.8, 0.45])
    fig, axes = plt.subplots(1, 4, figsize=(15, 4.3))
    for ax, p, c in zip(axes, (1.0, 1.5, 2.0, math.inf), (RUST, GOLD, GREEN, BLUE), strict=True):
        bx, by = _unit_sphere_lp(p)
        ax.fill(bx, by, color=c, alpha=0.15)
        ax.plot(bx, by, color=c, lw=2)
        pp = D.conjugate_exponent(p)
        norm = D.lp_norm_discrete(h, np.ones(2), pp)
        f = D.norming_function(h, p).real
        f = f / D.lp_norm_discrete(f, np.ones(2), p)
        d = np.array([-h[1], h[0]]) / np.hypot(*h)
        base = h * norm / (h @ h)
        line = base[None, :] + np.linspace(-2.2, 2.2, 2)[:, None] * d[None, :]
        ax.plot(line[:, 0], line[:, 1], color=INK, lw=1, ls="--")
        ax.annotate(
            "", xy=h, xytext=(0, 0), arrowprops={"arrowstyle": "-|>", "color": PURPLE, "lw": 2}
        )
        ax.text(h[0] + 0.05, h[1] + 0.1, "$h$", color=PURPLE, fontsize=12)
        ax.plot(*f, "o", color=INK, ms=7)
        ax.text(f[0] + 0.07, f[1] - 0.22, r"$f^*$", fontsize=12)
        lab = r"\infty" if math.isinf(p) else f"{p:g}"
        labp = r"\infty" if math.isinf(pp) else f"{pp:g}"
        ax.set_title(
            rf"$p={lab}$, $p'={labp}$: $\langle h,f^*\rangle={h @ f:.3f}=N_{{p'}}(h)$",
            fontsize=10.5,
        )
        ax.set_xlim(-1.5, 1.7)
        ax.set_ylim(-1.5, 1.7)
        ax.set_aspect("equal")
        ax.axhline(0, color=GREY, lw=0.6)
        ax.axvline(0, color=GREY, lw=0.6)
        ax.set_xticks([])
        ax.set_yticks([])
        for s in ax.spines.values():
            s.set_visible(False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-truncation",
    node=NODE,
    caption="Доведення сюр'єктивності в теоремі 54₄, (IV, 5; 23)–(24): щільність h форми u може бути необмеженою (тут h = x^{−1/4} на ]0, 1], p = p′ = 2), тому Шварц тестує u на зрізках h_{M,K} = h·χ{|h| ≤ M}: вони обмежені, отже лежать у Γ(X) ⊂ ℒᵖ, і ‖u‖ ≥ N_{p′}(h_{M,K}). Праворуч — N_{p′}(h_M) = √(2 − 2M⁻²) зростає до N_{p′}(h) = √2 ≤ ‖u‖, звідки h ∈ ℒ^{p′}.",
)
def truncation(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(1e-5, 1, 2000)
    h = x**-0.25
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.6))
    for ax in (ax0, ax1):
        _spines(ax)
    ax0.plot(x, h, color=INK, lw=1.4, label=r"$h=x^{-1/4}$")
    for m, c in zip((1.3, 2.0, 3.0), (BLUE, GREEN, RUST), strict=True):
        hm = np.where(h <= m, h, 0.0)
        ax0.fill_between(x, 0, hm, color=c, alpha=0.18, step="mid")
        ax0.plot(x, hm, color=c, lw=1.6, label=rf"$h_M$, $M={m:g}$")
    ax0.set_xscale("log")
    ax0.set_ylim(0, 3.6)
    ax0.legend(frameon=False, loc="upper right")
    ax0.set_title(r"bounded truncations $h_M=h\,\chi_{\{|h|\leq M\}}\in\Gamma(X)$", fontsize=12)
    ms = np.geomspace(1, 30, 30)
    vals = D.truncated_dual_norms(
        lambda s: s**-0.25 if s > 0 else 0.0, 2.0, ms, 0, 1, cut=lambda m: [m**-4]
    )
    ax1.semilogx(ms, vals, "o-", color=PURPLE, ms=4, lw=1.4, label=r"$N_{p'}(h_M)\leq\|u\|$")
    ax1.axhline(math.sqrt(2), color=RUST, ls="--", lw=1.2, label=r"$N_{p'}(h)=\sqrt{2}$")
    ax1.set_xlabel("$M$")
    ax1.legend(frameon=False, loc="lower right")
    ax1.set_title(r"(IV, 5; 24): $\sup_M N_{p'}(h_M)=N_{p'}(h)\leq\|u\|$", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-linf-dual",
    node=NODE,
    caption="Негативна частина теореми 54₄: L¹ ⊊ (L^∞)′. Функції hₙ = n·χ[0, 1/n] мають N₁(hₙ) = 1 і ∫hₙf → f(0) для неперервних f, але «границя» — міра Дірака δ₀, якої немає в L¹: для будь-якої інтегровної h маса ∫₀^ε |h| → 0 (праворуч). Форма «значення в нулі», продовжена з C на L^∞ за Ганом — Банахом, — неперервна лінійна форма на L^∞, яку не задає жодна h ∈ L¹.",
)
def linf_dual(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.6))
    for ax in (ax0, ax1):
        _spines(ax)
    for n, c in zip((2, 4, 8, 16), (BLUE, GREEN, GOLD, RUST), strict=True):
        ax0.plot([0, 0, 1 / n, 1 / n, 1], [0, n, n, 0, 0], color=c, lw=1.8, label=rf"$h_{{{n}}}$")
    xs = np.linspace(0, 1, 400)
    f = np.cos(3 * xs) + 0.5 * xs
    ax0b = ax0.twinx()
    ax0b.plot(xs, f, color=INK, lw=1, ls=":")
    ax0b.set_ylabel(r"$f$ (dotted), $f(0)=1$")
    ax0b.spines[["top"]].set_visible(False)
    ax0.set_xlim(-0.02, 1)
    ax0.legend(frameon=False)
    ax0.set_title(r"$N_1(h_n)=1$, $\int h_n f\to f(0)$: limit $\delta_0\notin L^1$", fontsize=12)
    eps = np.geomspace(1e-8, 1, 200)
    for lab, mass, c in (
        (r"$h=1$", eps, BLUE),
        (r"$h=1/(2\sqrt{x})$", np.sqrt(eps), GREEN),
        (r"$h=50e^{-50x}$", 1 - np.exp(-50 * eps), RUST),
        (r"$h_n$ (n = 1e4)", np.minimum(1e4 * eps, 1), GOLD),
    ):
        ax1.loglog(eps, mass, color=c, lw=1.8, label=lab)
    ax1.axhline(1, color=INK, ls="--", lw=1, label=r"$\delta_0([0,\varepsilon])=1$")
    ax1.set_xlabel(r"$\varepsilon$")
    ax1.set_ylabel(r"$\int_0^\varepsilon |h|$")
    ax1.legend(frameon=False, loc="lower right", fontsize=9)
    ax1.set_title(r"every $h\in L^1$: $\int_0^\varepsilon|h|\to0$", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-power",
    node=NODE,
    caption="Задача 4: форма u(f) = ∫₀¹ x^{−α} f(x) dx неперервна на Lᵖ(]0, 1[) ⇔ x^{−α} ∈ L^{p′} ⇔ α < 1/p′ = 1 − 1/p, і тоді ‖u‖ = (1 − αp′)^{−1/p′} (теорема 54₄). Тепло-карта — ‖u‖ на площині (1/p, α); над діагоналлю α = 1 − 1/p форма розривна (норма нескінченна). Кривa — розріз α = 1/3: норма вибухає при p ↓ 3/2.",
)
def task_power(rng: np.random.Generator) -> plt.Figure:
    inv_p = np.linspace(0.01, 0.99, 240)
    al = np.linspace(0, 0.99, 240)
    z = np.array([[D.power_functional_norm(a, 1 / ip) for ip in inv_p] for a in al])
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.8))
    im = ax0.pcolormesh(
        inv_p,
        al,
        np.log10(np.where(np.isfinite(z), z, np.nan)),
        cmap="viridis",
        vmax=1.0,
        rasterized=True,
    )
    ax0.plot(inv_p, 1 - inv_p, color=RUST, lw=2, label=r"$\alpha=1-1/p$")
    ax0.fill_between(inv_p, 1 - inv_p, 1, color=GREY, alpha=0.6, label=r"$\|u\|=\infty$")
    ax0.set_xlabel("$1/p$")
    ax0.set_ylabel(r"$\alpha$")
    ax0.set_ylim(0, 0.99)
    ax0.legend(frameon=False, loc="upper right")
    fig.colorbar(im, ax=ax0, label=r"$\log_{10}\|u\|$")
    _spines(ax1)
    ps = np.linspace(1.52, 8, 300)
    ax1.plot(ps, [D.power_functional_norm(1 / 3, p) for p in ps], color=PURPLE, lw=2)
    ax1.axvline(1.5, color=RUST, ls="--", lw=1.2, label=r"$p=3/2$: $\alpha p'=1$")
    ax1.axhline(1.5, color=GREY, lw=0.8)
    ax1.set_xlabel("$p$")
    ax1.set_ylabel(r"$\|u\|$, $\alpha=1/3$")
    ax1.set_ylim(0, 8)
    ax1.legend(frameon=False)
    ax1.set_title(r"$\|u\|=N_{p'}(x^{-1/3})\to\infty$ as $p\downarrow 3/2$", fontsize=12)
    fig.tight_layout()
    return fig
