"""Гл. IV §7 Шварца (с. 630–645) — широка збіжність мір Радона: Дірак за нормою і широко, суми
Рімана (анімація), верхній інтеграл Рімана відносно μ = dx + δ₀, коливання і критерій Лебега
(теорема 63), множини з нульовою межею (наслідок 2), лема Бера, Банах — Штейнгауз (наслідок 1)
і рівномірність на компактах; задачі — емпірична міра і W₁, теорема Пойа, згладжувальне ядро
(анімація)."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle

from mathkit.core import narrow_convergence as N
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.07"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _atoms(ax, atoms: dict, color, scale=1.0, base=0.0, lw=2.5):
    for a, c in atoms.items():
        ax.plot([a, a], [base, base + scale * c], color=color, lw=lw)
        ax.plot(a, base + scale * c, "o", color=color, ms=4)


@figure(
    f"{NODE}-dirac-norm-vs-narrow",
    node=NODE,
    caption="δ_(1/n) → δ₀: широко — так, за нормою — ні. Ліворуч: для неперервної φ значення φ(1/n) прямують до φ(0) (точки — 1/n для n = 1, 2, 4, …). Праворуч: |δ_(1/n)(φ) − δ₀(φ)| спадає для кожної фіксованої φ (швидкість залежить від φ), а ‖δ_(1/n) − δ₀‖ = 2 при кожному n — збіжність за нормою вимагала б рівномірності по всій одиничній кулі.",
)
def dirac_norm_vs_narrow(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6))
    for ax in (ax1, ax2):
        _spines(ax)
    x = np.linspace(-0.3, 1.2, 600)

    def phi(t):
        return np.cos(3 * np.asarray(t)) * N.bump(0.3, 1.0)(t) + 0.3

    ax1.plot(x, phi(x), color=INK, lw=1.4, label=r"$\varphi$")
    ns = [1, 2, 4, 8, 16, 32]
    for k, n in enumerate(ns):
        a = 1 / n
        col = plt.cm.viridis(k / len(ns))
        ax1.plot([a, a], [0, phi(a)], color=col, lw=1.0, ls=":")
        ax1.plot(a, phi(a), "o", color=col, ms=6)
        if n <= 8:
            ax1.text(a, -0.08, f"1/{n}", ha="center", fontsize=9, color=col)
    ax1.plot(0, phi(0), "*", color=RUST, ms=14, label=r"$\varphi(0)=\delta_0(\varphi)$")
    ax1.set_ylim(-0.15, 1.5)
    ax1.legend(loc="upper right")
    ax1.set_title(r"$\delta_{1/n}(\varphi)=\varphi(1/n)\to\varphi(0)$")

    n = np.arange(1, 400)
    for name, f, col in (
        (r"$\varphi$ smooth", phi, BLUE),
        (r"$\varphi=\sqrt{|x|}$", N.sqrt_bump, GREEN),
        (r"$\varphi$ narrow bump at $0.02$", N.bump(0.02, 0.01), PURPLE),
    ):
        gap = np.abs(np.array([float(f(1 / k)) for k in n]) - float(f(0.0)))
        ax2.loglog(n, np.maximum(gap, 1e-4), color=col, lw=1.6, label=name)
    ax2.axhline(2.0, color=RUST, lw=2, label=r"$\|\delta_{1/n}-\delta_0\|=2$")
    ax2.set_xlabel("n")
    ax2.set_ylim(1e-4, 8)
    ax2.legend(loc="lower left", fontsize=9)
    ax2.set_title(r"$|\delta_{1/n}(\varphi)-\delta_0(\varphi)|$ vs the norm")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-riemann-sums-anim",
    node=NODE,
    caption="Приклад 4° (IV, 7; 3): μₙ = (1/(n+1)) Σ δ_(a+k(b−a)/n) → dx/(b − a) широко. Стовпчики — маси n + 1 атомів (висота ∝ (b − a)/(n + 1), щоб порівнювати з густиною 1); μₙ(φ) — це сума Рімана для φ, і вона прямує до середнього значення ∫φ dx/(b − a). Збіжність — для кожної неперервної φ, але не за нормою: ‖μₙ − dx/(b − a)‖ = 2 (атомарна і дифузна міри взаємно сингулярні).",
    kind="webp",
    fps=6,
)
def riemann_sums_anim(rng: np.random.Generator):
    a, b = 0.0, 3.0

    def phi(x):
        x = np.asarray(x, dtype=float)
        return 0.6 + 0.4 * np.sin(2.2 * x) + 0.3 * N.bump(2.2, 0.5)(x)

    exact = N.mean_value(phi, a, b, (1.7, 2.2, 2.7))
    ns = [2, 3, 4, 5, 6, 8, 10, 12, 15, 18, 22, 27, 33, 40, 50, 60, 80, 100]
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.4), gridspec_kw={"width_ratios": [1.6, 1]})
    xs = np.linspace(a, b, 500)
    hist: list[tuple[int, float]] = []

    def update(fr):
        n = ns[fr]
        ax.clear()
        ax2.clear()
        for z in (ax, ax2):
            _spines(z)
        atoms = N.riemann_atoms(a, b, n)
        ax.fill_between(xs, 0, 1, color=GREY, alpha=0.25, label=r"$dx/(b-a)$ (scaled)")
        lw = max(0.6, 6.0 - n / 8)
        for x0 in atoms:
            ax.plot([x0, x0], [0, 1.0], color=BLUE, lw=lw, alpha=0.55)
            ax.plot(x0, phi(x0), "o", color=RUST, ms=max(2.0, 7 - n / 12))
        ax.plot(xs, phi(xs), color=INK, lw=1.4, label=r"$\varphi$")
        ax.set_ylim(0, 1.5)
        ax.set_xlim(a - 0.15, b + 0.15)
        ax.set_title(f"n = {n}: atoms of mass 1/(n+1)")
        ax.legend(loc="upper left", fontsize=9)
        val = N.apply_atomic(atoms, phi)
        if not hist or hist[-1][0] != n:
            if hist and n < hist[-1][0]:
                hist.clear()
            hist.append((n, float(val)))
        hs = np.array(hist)
        ax2.semilogx(hs[:, 0], hs[:, 1], "o-", color=BLUE, ms=4, label=r"$\mu_n(\varphi)$")
        ax2.axhline(exact, color=RUST, lw=1.5, label=r"$\int\varphi\,dx/(b-a)$")
        ax2.set_xlim(1.5, 130)
        ax2.set_ylim(exact - 0.25, exact + 0.25)
        ax2.set_xlabel("n")
        ax2.legend(loc="upper right", fontsize=9)
        ax2.set_title(f"error {abs(val - exact):.4f}")
        fig.tight_layout()

    return FuncAnimation(fig, update, frames=len(ns))


@figure(
    f"{NODE}-upper-riemann",
    node=NODE,
    caption="Приклад с. 636: μ = dx + δ₀, f = χ_(]0,1]). Ліворуч: ступінчаста мажоранта — сама f; вона не «бачить» атома в 0, і ступінчастий верхній інтеграл дорівнює 1 (як інтеграл Лебега). Праворуч: будь-яка неперервна мажоранта φ ≥ f має φ(0) ≥ 1, тож μ(φ) ≥ 1 + 1; мажоранти φ_ε дають 2 + ε → 2. Верхній інтеграл Рімана через 𝒞(X) дорівнює 2, нижній — 1: f не інтегровна за Ріманом відносно μ, бо її розрив у 0 має μ-міру 1 (теорема 63).",
)
def upper_riemann(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), sharey=True)
    x = np.linspace(-0.6, 1.6, 1200)
    f = ((x > 0) & (x <= 1)).astype(float)
    for ax in (ax1, ax2):
        _spines(ax)
        ax.plot(
            x, np.where(np.abs(x) < 1e-3, np.nan, f), color=INK, lw=2, label=r"$f=\chi_{(0,1]}$"
        )
        ax.plot(0, 0, "o", color=INK, ms=6, mfc="white")
        ax.annotate(
            "",
            xy=(0, 1.55),
            xytext=(0, 0),
            arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2},
        )
        ax.text(0.04, 1.45, r"$\delta_0$", color=RUST, fontsize=14)
        ax.set_xlim(-0.6, 1.6)
        ax.set_ylim(-0.1, 1.75)
    ax1.fill_between(x, 0, f, color=BLUE, alpha=0.25, step="mid")
    ax1.set_title(r"step majorant $g=f$: $\mu(g)=1+0=1$")
    for eps, col in ((0.4, GREEN), (0.15, PURPLE), (0.04, GOLD)):
        ph = N.majorant_family(eps)(x)
        ax2.plot(
            x,
            ph,
            color=col,
            lw=1.4,
            label=rf"$\varphi_\varepsilon$, $\varepsilon={eps}$: $\mu(\varphi_\varepsilon)={2 + eps:.2f}$",
        )
        ax2.plot(0, 1, "o", color=col, ms=5)
    ax2.set_title(r"continuous majorants: $\varphi(0)\geq1$, $\mu(\varphi)\geq2$")
    ax1.legend(loc="upper right")
    ax2.legend(loc="upper right", fontsize=9)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-oscillation",
    node=NODE,
    caption="Теорема 63 (критерій Лебега відносно μ). Зверху — обмежена f зі стрибками в −1, 0,4 і 1,3 і коливанням sin(1/x)-типу біля 2 (там розрив другого роду, коливання 2). Знизу — коливання на околах радіуса r: зі зменшенням r воно зникає скрізь, крім точок розриву; множина A_α = {ω(f; x) ≥ α} складається з точок розриву. f інтегровна за Ріманом відносно μ = dx + Σ cᵥδ_(aᵥ) тоді й лише тоді, коли жоден атом не сидить на розриві: зелені атоми — дозволено, іржавий атом у 0,4 — ні.",
)
def oscillation(rng: np.random.Generator) -> plt.Figure:
    def f(x):
        if x < -1:
            return 0.2
        if x < 0.4:
            return 0.6 + 0.2 * math.sin(2 * x)
        if x < 1.3:
            return -0.3 + 0.3 * x
        d = x - 2.0
        return 0.5 + (0.5 * math.sin(1 / d) if abs(d) > 1e-9 else 0.0)

    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(10.0, 6.4), sharex=True, gridspec_kw={"height_ratios": [1.3, 1]}
    )
    for ax in (ax1, ax2):
        _spines(ax)
    xs = np.linspace(-2, 2.8, 6000)
    ys = np.array([f(t) for t in xs])
    jumps = np.abs(np.diff(ys)) > 0.15
    ys_plot = ys.copy()
    ys_plot[1:][jumps & (xs[1:] < 1.5)] = np.nan
    ax1.plot(xs, ys_plot, color=INK, lw=1.0)
    for a, col in ((-1.6, GREEN), (0.0, GREEN), (0.4, RUST), (1.0, GREEN)):
        ax1.annotate(
            "",
            xy=(a, -0.55),
            xytext=(a, -0.95),
            arrowprops={"arrowstyle": "-|>", "color": col, "lw": 2},
        )
    ax1.set_ylim(-1.0, 1.15)
    ax1.set_title(r"$f$ and atoms of $\mu$ (green: allowed, rust: on a jump)")
    grid = np.linspace(-2, 2.8, 700)
    for r, col in ((0.3, GREY), (0.08, BLUE), (0.015, PURPLE)):
        om = [N.oscillation(f, t, r, k=161) for t in grid]
        ax2.plot(grid, om, color=col, lw=1.3, label=f"r = {r}")
    ax2.axhline(0.25, color=RUST, lw=0.8, ls="--")
    ax2.text(-1.95, 0.3, r"$\alpha$", color=RUST)
    ax2.set_ylabel(r"$\omega(f;[x-r,x+r])$")
    ax2.legend(loc="upper left", fontsize=9)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-boundary",
    node=NODE,
    caption="Наслідок 2 теореми 63: μₙ → μ широко і μ(∂A) = 0 ⇒ μₙ(A) → μ(A). Ліворуч — умова порушена: δ_(1/n) → δ₀, A = ]0, 1], μₙ(A) = 1 при всіх n, а δ₀(A) = 0; уся маса граничної міри сидить на межі 0 ∈ ∂A. Праворуч — умова виконана: стандартизовані біноміальні розподіли Bin(n; 0,3) (атоми) → N(0, 1) широко (Муавр — Лаплас), межі інтервалу ]a, b] мають гауссову міру 0, і μₙ(]a, b]) → Φ(b) − Φ(a).",
)
def boundary(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    for ax in (ax1, ax2):
        _spines(ax)
    ax1.axvspan(0, 1, color=BLUE, alpha=0.12, label=r"$A=(0,1]$")
    for k, n in enumerate((1, 2, 4, 8, 16)):
        ax1.annotate(
            "",
            xy=(1 / n, 1),
            xytext=(1 / n, 0),
            arrowprops={"arrowstyle": "-|>", "color": plt.cm.viridis(k / 5), "lw": 1.6},
        )
        if n <= 4:
            ax1.text(1 / n, 1.04, f"1/{n}", ha="center", fontsize=9)
    ax1.annotate(
        "", xy=(0, 1), xytext=(0, 0), arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2.4}
    )
    ax1.text(-0.04, 1.12, r"$\delta_0$, $0\in\partial A$", color=RUST, ha="center")
    ax1.set_xlim(-0.3, 1.25)
    ax1.set_ylim(0, 1.3)
    ax1.set_title(r"$\delta_{1/n}(A)=1\not\to0=\delta_0(A)$")
    ax1.legend(loc="center right")
    n, p = 150, 0.3
    m, s = n * p, math.sqrt(n * p * (1 - p))
    k = np.arange(0, n + 1)
    z = (k - m) / s
    from scipy.stats import binom

    pmf = binom.pmf(k, n, p)
    a, b = -0.8, 1.1
    inside = (z > a) & (z <= b)
    ax2.vlines(z, 0, pmf * s, color=np.where(inside, BLUE, GREY), lw=1.6)
    zz = np.linspace(-3.5, 3.5, 400)
    ax2.plot(zz, np.exp(-zz * zz / 2) / math.sqrt(2 * math.pi), color=RUST, lw=1.6, label="N(0, 1)")
    ax2.axvspan(a, b, color=GOLD, alpha=0.15)
    ax2.set_xlim(-3.5, 3.5)
    ax2.set_title(
        rf"$n={n}$: $\mu_n((a,b])={N.binomial_interval(n, p, a, b):.3f}$, "
        rf"$\Phi(b)-\Phi(a)={N.normal_interval(a, b):.3f}$",
        fontsize=11,
    )
    ax2.legend(loc="upper right")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-baire",
    node=NODE,
    caption="Лема Бера (доведення). 𝒪ₙ — доповнення до скінченного набору прямих (прямі множини 𝒪ₙ і куля Bₙ — одного кольору): відкриті й щільні в ℝ². У відкритій Ω будуємо вкладені замкнені кулі Bₙ ⊂ B̊ₙ₋₁ ∩ 𝒪ₙ радіуса δₙ ≤ 1/n (кожна наступна уникає нових прямих). Центри — послідовність Коші; її границя лежить у всіх Bₙ, отже в Ω ∩ ⋂𝒪ₙ. Повнота потрібна саме тут: у ℚ центри могли б «збігатися до дірки».",
)
def baire(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.0, 6.4))
    ax.set_aspect("equal")
    ax.axis("off")
    line_sets = []
    for k in range(1, 6):
        ang = rng.uniform(0, math.pi, size=k + 1)
        off = rng.uniform(-1.0, 1.0, size=k + 1)
        line_sets.append(list(zip(ang, off, strict=True)))
    ts = np.linspace(-3, 3, 2)
    for k, lines in enumerate(line_sets):
        for ang, off in lines:
            d = np.array([math.cos(ang), math.sin(ang)])
            nrm = np.array([-d[1], d[0]])
            pts = off * nrm[:, None] + d[:, None] * ts
            ax.plot(*pts, color=[BLUE, GREEN, PURPLE, RUST, GOLD][k], lw=0.8, alpha=0.75)
    center, rad = np.array([0.0, 0.0]), 1.4
    cols = [BLUE, GREEN, PURPLE, RUST, GOLD]
    ax.add_patch(Circle(center, rad, fill=False, ls="--", color=INK, lw=1))
    ax.text(center[0] - rad * 0.95, center[1] + rad * 0.9, r"$\Omega$", fontsize=14)
    for k, lines in enumerate(line_sets):

        def dist(p, lines=lines):
            out = []
            for ang, off in lines:
                nrm = np.array([-math.sin(ang), math.cos(ang)])
                out.append(abs(p @ nrm - off))
            return min(out)

        best, bestr = center, 0.0
        for _ in range(4000):
            p = center + rad * 0.85 * rng.uniform(-1, 1, size=2)
            if np.linalg.norm(p - center) > rad * 0.85:
                continue
            r = min(dist(p), rad - np.linalg.norm(p - center)) * 0.9
            if r > bestr:
                best, bestr = p, r
        center, rad = best, min(bestr, 1.0 / (k + 1))
        ax.add_patch(Circle(center, rad, fill=True, alpha=0.18, color=cols[k]))
        ax.add_patch(Circle(center, rad, fill=False, color=cols[k], lw=1.6))
        ax.plot(*center, "o", color=cols[k], ms=3)
        ax.text(
            center[0] + rad * 0.7, center[1] + rad * 0.75, rf"$B_{k}$", color=cols[k], fontsize=12
        )
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-1.8, 1.8)
    ax.set_title(r"nested balls avoiding the lines: $\Omega\cap\bigcap_n O_n\neq\emptyset$")
    return fig


@figure(
    f"{NODE}-banach-steinhaus",
    node=NODE,
    caption="Наслідок 1 теореми 65 у контрапозиції: μₙ = n(δ_(1/n) − δ₀) має ‖μₙ‖ = 2n → ∞, отже широкої границі немає. На гладких φ μₙ(φ) — різницеве відношення — прямує до φ′(0) (синя крива), але на неперервній √|x| значення √n → ∞ (зелена). Банах — Штейнгауз гарантує, що така «погана» φ ∈ 𝒞_K(X) існує, щойно норми необмежені: поточкова збіжність на щільній множині гладких функцій не рятує.",
)
def banach_steinhaus(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    for ax in (ax1, ax2):
        _spines(ax)
    x = np.linspace(-0.25, 1.0, 600)
    ax1.plot(x, N.sqrt_bump(x), color=GREEN, lw=1.6, label=r"$\sqrt{|x|}$")
    ax1.plot(x, np.sin(x), color=BLUE, lw=1.6, label=r"$\sin x$")
    for n, col in ((2, GREY), (8, PURPLE)):
        h = 1 / n
        ax1.plot([0, h], [0, math.sqrt(h)], color=col, lw=1.2, ls="--")
        ax1.text(
            h, math.sqrt(h) + 0.05, f"slope √{n}" if n != 8 else "slope √8", color=col, fontsize=9
        )
    ax1.legend(loc="lower right")
    ax1.set_title(r"$\mu_n(\varphi)=\frac{\varphi(1/n)-\varphi(0)}{1/n}$")
    n = np.unique(np.logspace(0, 4, 60).astype(int))
    ax2.loglog(
        n,
        [N.apply_atomic(N.difference_quotient(k), N.sqrt_bump) for k in n],
        color=GREEN,
        lw=1.8,
        label=r"$\mu_n(\sqrt{|x|})=\sqrt{n}$",
    )
    ax2.loglog(
        n,
        [abs(N.apply_atomic(N.difference_quotient(k), math.sin)) for k in n],
        color=BLUE,
        lw=1.8,
        label=r"$\mu_n(\sin)\to\cos 0=1$",
    )
    ax2.loglog(n, 2 * n, color=RUST, lw=1.8, label=r"$\|\mu_n\|=2n$")
    ax2.set_xlabel("n")
    ax2.legend(loc="upper left")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-uniform-compact",
    node=NODE,
    caption="Наслідок 1 теореми 65: широка збіжність рівномірна на компактах 𝒞_K(X), але не на одиничній кулі. Для δ_(1/n) → δ₀: ліворуч — функція з одиничної кулі (дві вузькі шапочки протилежного знака в 0 і 1/n) дає |δ_(1/n)(φ) − δ₀(φ)| = 2 при будь-якому n; праворуч — на множині 1-ліпшицевих φ з |φ| ≤ 1 і носієм у [−1, 1] (компактна за Арцела — Асколі) супремум дорівнює 1/n → 0.",
)
def uniform_compact(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.2))
    for ax in (ax1, ax2):
        _spines(ax)
    n = 6
    x = np.linspace(-0.4, 0.6, 1200)
    up, dn = N.bump(1 / n, 0.5 / n), N.bump(0.0, 0.5 / n)
    ax1.plot(x, up(x) - dn(x), color=PURPLE, lw=1.6, label=r"$\varphi$, $\|\varphi\|=1$")
    ax1.plot([0, 1 / n], [-1, 1], "o", color=RUST)
    ax1.text(1 / n + 0.02, 0.95, r"$\varphi(1/n)=1$", color=RUST)
    ax1.text(0.02, -1.02, r"$\varphi(0)=-1$", color=RUST)
    ax1.set_title(f"unit ball, n = {n}: gap = 2")
    ax1.legend(loc="upper right")
    ns = np.arange(1, 60)
    ax2.plot(
        ns, [N.unit_ball_gap(k) for k in ns], color=PURPLE, lw=2, label=r"$\sup_{\|\varphi\|\leq1}$"
    )
    ax2.plot(
        ns,
        [N.lipschitz_gap(k) for k in ns],
        color=GREEN,
        lw=2,
        label=r"$\sup$ over 1-Lipschitz (compact)",
    )
    ax2.set_xlabel("n")
    ax2.set_ylim(0, 2.3)
    ax2.legend(loc="center right")
    ax2.set_title(r"$\sup_\varphi|\delta_{1/n}(\varphi)-\delta_0(\varphi)|$")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-empirical",
    node=NODE,
    caption="Задача 1: емпірична міра μₙ = (1/n) Σ δ_(Xᵢ) рівномірної вибірки → dx на [0, 1] широко (майже напевно). Ліворуч — емпірична функція розподілу Fₙ і площа між нею й діагоналлю: це W₁(μₙ, dx) = sup по 1-ліпшицевих φ |μₙ(φ) − ∫φ dx| — рівномірна похибка на компакті тестових функцій (наслідок 1 теореми 65). Праворуч — W₁ для 40 вибірок кожного розміру: спадає як n^(−1/2).",
)
def task_empirical(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    for ax in (ax1, ax2):
        _spines(ax)
    for n, col in ((15, RUST), (200, BLUE)):
        s = np.sort(rng.random(n))
        xs = np.concatenate([[0.0], np.repeat(s, 2), [1.0]])
        ys = np.concatenate([[0.0, 0.0], np.repeat(np.arange(1, n) / n, 2), [1.0, 1.0]])
        ax1.plot(xs, ys, color=col, lw=1.3, label=f"n = {n}: W₁ = {N.w1_to_uniform(s):.4f}")
        ax1.fill_between(xs, ys, xs, color=col, alpha=0.15)
    ax1.plot([0, 1], [0, 1], color=INK, lw=1)
    ax1.legend(loc="upper left", fontsize=9)
    ax1.set_title(r"$F_n$ vs $F(x)=x$")
    ns = np.unique(np.logspace(1, 4, 13).astype(int))
    for n in ns:
        w = [N.w1_to_uniform(rng.random(n)) for _ in range(40)]
        ax2.loglog([n] * 40, w, ".", color=BLUE, alpha=0.3, ms=4)
        ax2.loglog(n, np.mean(w), "o", color=RUST, ms=5)
    ax2.loglog(ns, 0.33 / np.sqrt(ns), color=INK, lw=1, ls="--", label=r"$0.33/\sqrt{n}$")
    ax2.set_xlabel("n")
    ax2.set_ylabel(r"$W_1(\mu_n,dx)$")
    ax2.legend(loc="upper right")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-polya",
    node=NODE,
    caption="Задача 2 (теорема Пойа як Банах — Штейнгауз). Квадратура — атомарна міра Qₙ = Σ wₖδ_(xₖ); Qₙ(f) → ∫f для всіх неперервних f ⇔ Qₙ(p) → ∫p на многочленах і sup Σ|wₖ| < ∞. Ліворуч — ваги Ньютона — Котеса для n = 16 (знакозмінні, Σ|w| ≈ 117) і Гаусса (усі додатні, Σ = 2). Праворуч — Σ|w| і похибка на функції Рунге 1/(1 + 25x²): у Ньютона — Котеса обидві ростуть експоненційно, у Гаусса Σ|w| = 2 і похибка → 0.",
)
def task_polya(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    for ax in (ax1, ax2):
        _spines(ax)
    nc = N.newton_cotes_atoms(16)
    g = N.gauss_atoms(17)
    ax1.vlines(list(nc), 0, list(nc.values()), color=RUST, lw=2.4, label="Newton–Cotes, n = 16")
    ax1.vlines(list(g), 0, list(g.values()), color=BLUE, lw=2.4, label="Gauss, 17 nodes")
    ax1.axhline(0, color=GREY, lw=0.8)
    ax1.set_yscale("symlog", linthresh=0.1)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=2, fontsize=9)
    ax1.set_title(r"weights $w_k$ (symlog)")
    ns = list(range(2, 31, 2))
    ax2.semilogy(
        ns,
        [N.norm_atomic(N.newton_cotes_atoms(n)) for n in ns],
        "o-",
        color=RUST,
        ms=4,
        label=r"NC: $\sum|w_k|$",
    )
    ax2.semilogy(
        ns,
        [abs(N.apply_atomic(N.newton_cotes_atoms(n), N.runge) - N.RUNGE_INTEGRAL) for n in ns],
        "s--",
        color=RUST,
        ms=4,
        alpha=0.7,
        label="NC: Runge error",
    )
    ax2.semilogy(
        ns,
        [N.norm_atomic(N.gauss_atoms(n + 1)) for n in ns],
        "o-",
        color=BLUE,
        ms=4,
        label=r"Gauss: $\sum|w_k|=2$",
    )
    ax2.semilogy(
        ns,
        [
            max(abs(N.apply_atomic(N.gauss_atoms(n + 1), N.runge) - N.RUNGE_INTEGRAL), 1e-16)
            for n in ns
        ],
        "s--",
        color=BLUE,
        ms=4,
        alpha=0.7,
        label="Gauss: Runge error",
    )
    ax2.set_xlabel("n (nodes − 1)")
    ax2.legend(loc="upper left", fontsize=9)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-mollifier",
    node=NODE,
    caption="Задача 4: трикутні ядра ρ_ε dx → δ₀ широко (апроксимація одиниці). Ліворуч — ядро стискається, і ∫φρ_ε dx → φ(0) для φ = √|x|. Праворуч — похибка: для 1-ліпшицевої φ вона ≤ ε/3, і для φ = |x| досягає цієї межі; для √|x| — точно (8/15)√ε — швидкість визначає модуль неперервності φ, а не сама широка збіжність.",
    kind="webp",
    fps=8,
)
def task_mollifier(rng: np.random.Generator):
    eps_list = np.geomspace(0.8, 0.01, 30)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.3))
    x = np.linspace(-1, 1, 1600)

    def lip(t):
        return abs(t)

    errs_l = [abs(N.mollifier_apply(lip, e) - lip(0.0)) for e in eps_list]
    errs_s = [N.mollifier_apply(N.sqrt_bump, e) for e in eps_list]

    def update(fr):
        e = eps_list[fr]
        ax1.clear()
        ax2.clear()
        for z in (ax1, ax2):
            _spines(z)
        rho = np.maximum(0, 1 - np.abs(x) / e) / e
        ax1.fill_between(
            x,
            0,
            rho / max(rho.max(), 1) * 1.2,
            color=GOLD,
            alpha=0.35,
            label=r"$\rho_\varepsilon$ (scaled)",
        )
        ax1.plot(x, N.sqrt_bump(x), color=GREEN, lw=1.6, label=r"$\varphi=\sqrt{|x|}$")
        ax1.set_ylim(0, 1.3)
        ax1.set_title(
            rf"$\varepsilon={e:.3f}$: $\int\varphi\rho_\varepsilon={errs_s[fr]:.3f}\to\varphi(0)=0$"
        )
        ax1.legend(loc="upper right", fontsize=9)
        ax2.loglog(eps_list, errs_l, color=BLUE, lw=1.4, label=r"$|x|$ (1-Lipschitz)")
        ax2.loglog(eps_list, eps_list / 3, color=GOLD, lw=2.5, ls=":", label=r"$\varepsilon/3$")
        ax2.loglog(eps_list, errs_s, color=GREEN, lw=1.4, label=r"$\sqrt{|x|}$")
        ax2.loglog(
            eps_list,
            (8 / 15) * np.sqrt(eps_list),
            color=GREEN,
            lw=0.8,
            ls="--",
            label=r"$\frac{8}{15}\sqrt{\varepsilon}$",
        )
        ax2.plot(e, errs_l[fr], "o", color=BLUE)
        ax2.plot(e, errs_s[fr], "o", color=GREEN)
        ax2.invert_xaxis()
        ax2.set_xlabel(r"$\varepsilon$")
        ax2.legend(loc="lower left", fontsize=9)
        fig.tight_layout()

    return FuncAnimation(fig, update, frames=len(eps_list))
