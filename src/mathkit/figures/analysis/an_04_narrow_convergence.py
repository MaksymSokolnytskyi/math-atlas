"""Гл. IV §7 Шварца (с. 630–657) — широка збіжність мір Радона: Дірак за нормою і широко, суми
Рімана (анімація), верхній інтеграл Рімана відносно μ = dx + δ₀, коливання і критерій Лебега
(теорема 63), множини з нульовою межею (наслідок 2), лема Бера, Банах — Штейнгауз (наслідок 1)
і рівномірність на компактах; частина 2 — частинні відображення (теорема 66), ядра, що
збігаються до δ (приклад 2, теорема 67), многочлени Ландау (теорема 68), маса, що тікає на
нескінченність (анімація, теорема 71), характеристичні функції (теорема 72); задачі — емпірична
міра і W₁, теорема Пойа, згладжувальне ядро (анімація), ядро Пуассона, Вейєрштрасс через Ландау."""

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


# ── Частина 2 (с. 645–657) ───────────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-partial-maps",
    node=NODE,
    caption="Теорема 66 для f(x, y) = sin(xy). Ліворуч: A = [0, 1] компактна — частинні функції f_y (y = 1.3, 1.1, 1.03) рівномірно наближаються до f_b (b = 1, чорна), і sup_A |f_y − f_b| ≤ |y − b| (вставка). Праворуч: A = [0, ∞) не компактна — при будь-якому y ≠ b частинні функції розходяться по фазі, і на досить далеких x відстань сягає 2: рівномірної збіжності немає, хоча поточкова є.",
)
def partial_maps(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.4))
    for ax in (ax1, ax2):
        _spines(ax)
    xs = np.linspace(0, 1, 300)
    cols = (BLUE, GREEN, PURPLE)
    for y, c in zip((1.3, 1.1, 1.03), cols, strict=True):
        ax1.plot(xs, np.sin(xs * y), color=c, lw=1.4, label=f"y = {y}")
    ax1.plot(xs, np.sin(xs), color=INK, lw=2, label="b = 1")
    ax1.legend(loc="upper left", fontsize=9)
    ax1.set_title(r"$A=[0,1]$: $f_y\to f_b$ uniformly")
    ins = ax1.inset_axes((0.62, 0.1, 0.34, 0.34))
    hs = np.logspace(-3, 0, 30)
    ins.loglog(
        hs,
        [N.partial_sup_distance(lambda x, y: np.sin(x * y), 1 + h, 1, xs) for h in hs],
        color=RUST,
    )
    ins.loglog(hs, hs, color=GREY, ls=":")
    ins.set_xlabel(r"$|y-b|$", fontsize=8)
    ins.tick_params(labelsize=7)
    xl = np.linspace(0, 60, 3000)
    ax2.plot(xl, np.sin(1.1 * xl), color=GREEN, lw=1.1, label="y = 1.1")
    ax2.plot(xl, np.sin(xl), color=INK, lw=1.1, label="b = 1")
    ax2.fill_between(xl, np.sin(xl), np.sin(1.1 * xl), color=RUST, alpha=0.15)
    gap = np.abs(np.sin(xl) - np.sin(1.1 * xl))
    x0 = float(xl[np.argmax(gap)])
    ax2.annotate(
        "gap = 2",
        xy=(x0, np.sin(x0)),
        xytext=(x0 + 8, 1.35),
        color=RUST,
        arrowprops={"arrowstyle": "->", "color": RUST},
    )
    ax2.plot([x0, x0], [np.sin(x0), np.sin(1.1 * x0)], color=RUST, lw=2)
    ax2.set_ylim(-1.3, 1.6)
    ax2.legend(loc="upper left", fontsize=9, ncol=2)
    ax2.set_title(r"$A=[0,\infty)$: no uniform convergence")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-delta-kernels",
    node=NODE,
    caption="Приклад 2 (пор. рис. 18 Шварца): гомотетії |k| f(kx) щільності з ∫f = 1 широко збігаються до δ. Гаусове ядро (IV, 7; 27), ядро Коші (IV, 7; 30) і «сходинка» pₖ = k·χ_(0,1/k] (приклад 1₂). Праворуч — μₖ(φ) → φ(0) = 1 для φ(x) = cos x·e^{−x²}: найповільніше в Коші, бо його хвости важкі (∫|ξ|f(ξ)dξ = ∞, похибка порядку 1/k замість 1/k²: для гладкої парної φ перший член — φ″(0)/2 · ∫ξ²f/k², а в Коші другий момент нескінченний).",
)
def delta_kernels(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(
        1, 4, figsize=(15.0, 3.9), gridspec_kw={"width_ratios": [1, 1, 1, 1.15]}
    )
    xs = np.linspace(-2, 2, 2001)
    for ax, f, title in zip(
        axs[:3],
        (N.gauss_density, N.cauchy_density, N.box_density),
        ("Gauss", "Cauchy", r"box $p_k$"),
        strict=True,
    ):
        _spines(ax)
        for k, c in ((1, GREY), (3, BLUE), (10, RUST)):
            ax.plot(xs, k * f(k * xs), color=c, lw=1.5, label=f"k = {k}")
        ax.set_ylim(0, 4.2)
        ax.set_title(title)
        ax.legend(loc="upper right", fontsize=8)
    ax = axs[3]
    _spines(ax)

    def phi(x):
        return math.cos(x) * math.exp(-x * x)

    ks = np.logspace(0, 3, 16)
    for f, c, lab, sup in (
        (N.gauss_density, BLUE, "Gauss", None),
        (N.cauchy_density, RUST, "Cauchy", None),
        (N.box_density, GREEN, "box", (0.0, 1.0)),
    ):
        ax.loglog(
            ks,
            [abs(N.dilation_apply(f, k, phi, sup) - 1) for k in ks],
            "o-",
            color=c,
            ms=3,
            label=lab,
        )
    ax.set_xlabel("k")
    ax.set_title(r"$|\mu_k(\varphi)-\varphi(0)|$")
    ax.legend(loc="lower left", fontsize=8)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-thm67-terms",
    node=NODE,
    caption="Доведення теореми 67: різниця ∫φ dμₙ − φ(a) розкладається на три доданки (IV, 7; 21). Окіл 𝒱 точки a вибрано так, що на ньому |φ − φ(a)| ≤ ε/4 (смуга). 1° — маса μₙ поза 𝒱 на компакті K ∩ ∁𝒱 (зелене) → 0; 2° — внесок усередині 𝒱 не більший за ε/4 · μₙ(𝒱); 3° — φ(a)(μₙ(𝒱) − 1) → 0. Додатність μₙ потрібна в 1° і 2°: без неї μₙ = n(δ_(1/n) − δ₀) + δ₀ має μₙ(𝒱) = 1, але μₙ(φ) → φ(0) + φ′(0).",
)
def thm67_terms(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(9.6, 4.6))
    _spines(ax)
    xs = np.linspace(-3, 3, 1200)
    phi = 0.8 + 0.5 * np.sin(1.3 * xs + 0.4) * np.exp(-0.1 * xs**2)
    a, r = 0.0, 0.45
    pa = 0.8 + 0.5 * math.sin(0.4)
    dens = 1.2 * np.exp(-((xs - 0.05) ** 2) / (2 * 0.25**2)) + 0.25 * np.exp(
        -((xs - 1.8) ** 2) / 0.08
    )
    inside = np.abs(xs - a) <= r
    ax.fill_between(
        xs,
        0,
        dens,
        where=inside,
        color=BLUE,
        alpha=0.3,
        label=r"$\mu_n$ on $\mathscr{V}$ (terms 2°, 3°)",
    )
    ax.fill_between(
        xs,
        0,
        dens,
        where=~inside,
        color=GREEN,
        alpha=0.35,
        label=r"$\mu_n$ on $K\cap\complement\mathscr{V}$ (term 1°)",
    )
    ax.plot(xs, phi, color=INK, lw=2, label=r"$\varphi$")
    ax.axhspan(
        pa - 0.12, pa + 0.12, xmin=(a - r + 3) / 6, xmax=(a + r + 3) / 6, color=RUST, alpha=0.25
    )
    ax.text(
        a + r + 0.05, pa + 0.15, r"$|\varphi-\varphi(a)|\leq\varepsilon/4$", color=RUST, fontsize=10
    )
    for x in (a - r, a + r):
        ax.axvline(x, color=RUST, ls="--", lw=1)
    ax.text(a, -0.13, r"$\mathscr{V}$", ha="center", color=RUST, fontsize=12)
    ax.plot(a, pa, "o", color=RUST)
    ax.set_xlim(-3, 3)
    ax.set_ylim(-0.2, 1.75)
    ax.legend(loc="upper left", fontsize=9)
    return fig


@figure(
    f"{NODE}-landau",
    node=NODE,
    caption="Теорема 68: невід'ємні многочлени Pₙ(x) = eₙ/√(2π) · (1 − eₙ²x²/(2n))ⁿ (парне n) широко збігаються до δ, якщо eₙ → ∞ і eₙ/√n → 0. Ліворуч — eₙ = n^{1/4}: на [−1, 1] Pₙ — дедалі вужчий «дзвін», близький до гаусового √(2π)⁻¹eₙe^{−eₙ²x²/2} (пунктир), бо (1 − u/n)ⁿ ≤ e^{−u}. Праворуч — порушення умови, eₙ = 2√n: многочлен вибухає як 7ⁿ при |x| = 2, і ∫Pₙφ → ∞ для φ з носієм біля x = 1.8 (логарифмічна шкала).",
)
def landau(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.4))
    for ax in (ax1, ax2):
        _spines(ax)
    xs = np.linspace(-1, 1, 1001)
    for n, c in ((4, GREY), (16, BLUE), (64, GREEN), (256, RUST)):
        e = n**0.25
        ax1.plot(xs, N.landau_poly(xs, n, e), color=c, lw=1.6, label=f"n = {n}")
        ax1.plot(
            xs, e * np.exp(-(e**2) * xs**2 / 2) / math.sqrt(2 * math.pi), color=c, lw=0.9, ls=":"
        )
    ax1.legend(loc="upper right", fontsize=9)
    ax1.set_title(r"$e_n=n^{1/4}$: $P_n\,dx\to\delta$")
    xb = np.linspace(-2, 2, 801)
    for n, c in ((4, BLUE), (10, GREEN), (20, RUST)):
        ax2.semilogy(
            xb,
            np.abs(N.landau_poly(xb, n, 2 * math.sqrt(n))) + 1e-12,
            color=c,
            lw=1.4,
            label=f"n = {n}",
        )
    ax2.axvspan(1.6, 2.0, color=GOLD, alpha=0.2, label=r"supp $\varphi$")
    ax2.set_ylim(1e-6, 1e20)
    ax2.legend(loc="upper center", fontsize=9)
    ax2.set_title(r"$e_n=2\sqrt{n}$: $|P_n|$ explodes")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-escaping-mass",
    node=NODE,
    caption="Широка й вузька збіжність (теорема 71). μₙ = ½δ₀ + ½δₙ: друга половина маси тікає на нескінченність. Будь-яка φ з компактним носієм (жовта) з якогось n бачить лише ½δ₀ — широко μₙ → ½δ₀. Але φ ≡ 1 дає ∫dμₙ = 1 ≠ ½ = ‖½δ₀‖: вузької збіжності немає, маса «загубилася». Теорема 71: для мір ≥ 0 вузька збіжність = широка + збіжність повних мас — тобто жодна маса не тікає (у теорії ймовірностей — щільність, tightness).",
    kind="webp",
    fps=10,
)
def escaping_mass(rng: np.random.Generator) -> FuncAnimation:
    fig, (ax, axn) = plt.subplots(2, 1, figsize=(9.0, 5.6), gridspec_kw={"height_ratios": [2, 1]})
    ns = np.linspace(1, 14, 40)

    def update(fr):
        ax.clear()
        axn.clear()
        for a_ in (ax, axn):
            _spines(a_)
        n = ns[fr]
        xs = np.linspace(-2, 15, 600)
        ax.fill_between(
            xs,
            0,
            0.9 * np.clip(1 - np.abs(xs) / 3, 0, 1),
            color=GOLD,
            alpha=0.35,
            label=r"$\varphi\in\mathscr{C}_K$",
        )
        _atoms(ax, N.escaping_mass(n), BLUE, scale=1.0, lw=3)
        ax.annotate(
            "", xy=(n + 0.8, 0.5), xytext=(n, 0.5), arrowprops={"arrowstyle": "->", "color": RUST}
        )
        ax.set_xlim(-2, 15)
        ax.set_ylim(0, 1.0)
        ax.legend(loc="upper right", fontsize=9)
        ax.set_title(rf"$\mu_n=\frac{{1}}{{2}}\delta_0+\frac{{1}}{{2}}\delta_n$, $n={n:.1f}$")
        done = ns[: fr + 1]
        wide = [N.apply_atomic(N.escaping_mass(m), N.bump(0.0, 3.0)) for m in done]
        total = [N.apply_bounded_atomic(N.escaping_mass(m), lambda x: 1.0) for m in done]
        axn.plot(done, wide, color=GOLD, lw=2, label=r"$\mu_n(\varphi)$, $\varphi\in\mathscr{C}_K$")
        axn.plot(done, total, color=BLUE, lw=2, label=r"$\mu_n(1)=\|\mu_n\|$")
        axn.axhline(0.5, color=RUST, ls="--", lw=1, label=r"$\|\frac{1}{2}\delta_0\|=\frac{1}{2}$")
        axn.set_xlim(1, 14)
        axn.set_ylim(0, 1.15)
        axn.set_xlabel("n")
        axn.legend(loc="lower right", fontsize=8, ncol=3)

    return FuncAnimation(fig, update, frames=len(ns))


@figure(
    f"{NODE}-thm71-cutoff",
    node=NODE,
    caption="Доведення теореми 71 через «зрізку» α ∈ 𝒞_K, 0 ≤ α ≤ 1 (IV, 7; 36). Ліворуч: для стандартизованого біноміального μₙ (≥ 0, маса 1) і граничної N(0, 1) маса поза α мала рівномірно по n — тоді μₙ(φ) − μ(φ) = [μₙ(αφ) − μ(αφ)] + [μₙ((1 − α)φ) − μ((1 − α)φ)], перша дужка → 0 широко, друга ≤ M·μₙ(1 − α) + M·μ(1 − α). Праворуч: μₙ(1 − α) як функція n — для біноміальних прямує до μ(1 − α) ≈ 0.016, для μₙ = ½δ₀ + ½δₙ застрягає на ½.",
)
def thm71_cutoff(rng: np.random.Generator) -> plt.Figure:
    from scipy.stats import binom

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.3))
    for ax in (ax1, ax2):
        _spines(ax)
    alpha = N.thm71_cutoff(2.0, 3.0)
    xs = np.linspace(-5, 5, 801)
    ax1.plot(xs, alpha(xs), color=RUST, lw=2, label=r"$\alpha$")
    n, p = 40, 0.5
    s = math.sqrt(n * p * (1 - p))
    k = np.arange(n + 1)
    z = (k - n * p) / s
    ax1.vlines(z, 0, binom.pmf(k, n, p) * s, color=BLUE, lw=2, label=r"$\mu_{40}$ (scaled)")
    ax1.plot(xs, np.exp(-(xs**2) / 2) / math.sqrt(2 * math.pi), color=INK, lw=1.2, label="N(0,1)")
    ax1.legend(loc="upper left", fontsize=9)
    ax1.set_title(r"cut-off $\alpha$: $1$ on $[-2,2]$, $0$ off $[-3,3]$")
    nn = np.arange(4, 200, 4)
    out = []
    for m in nn:
        sm = math.sqrt(m * p * (1 - p))
        km = np.arange(m + 1)
        out.append(float(np.sum(binom.pmf(km, m, p) * (1 - alpha((km - m * p) / sm)))))
    lim = float(np.trapezoid((1 - alpha(xs)) * np.exp(-(xs**2) / 2), xs) / math.sqrt(2 * math.pi))
    ax2.plot(nn, out, "o-", color=BLUE, ms=3, label="binomial")
    ax2.axhline(lim, color=INK, ls=":", lw=1, label=rf"$\mu(1-\alpha)\approx{lim:.3f}$")
    ax2.plot(
        nn, [0.5] * len(nn), color=RUST, lw=2, label=r"$\frac{1}{2}\delta_0+\frac{1}{2}\delta_n$"
    )
    ax2.set_xlabel("n")
    ax2.set_title(r"$\mu_n(1-\alpha)$: mass outside the cut-off")
    ax2.legend(loc="center right", fontsize=9)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-char-functions",
    node=NODE,
    caption="Теорема 72 з φ(x, t) = e^{itx}: якщо μₙ → μ вузько, то характеристичні функції ∫e^{itx}dμₙ збігаються до ∫e^{itx}dμ рівномірно по t на компакті T. Стандартизований біноміальний (p = ½): Re φₙ(t) → e^{−t²/2} рівномірно на [−3, 3]. Але T = ℝ не компакт: φₙ періодична з періодом 2πσₙ (σₙ = √n/2), і біля t = 2πσₙ знову дорівнює ±1 — рівномірності на всій прямій немає. Праворуч — sup по |t| ≤ 3 спадає як 1/n.",
)
def char_functions(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(12.0, 4.3), gridspec_kw={"width_ratios": [1.7, 1]}
    )
    for ax in (ax1, ax2):
        _spines(ax)
    t = np.linspace(-4, 2 * math.pi * 2 + 2, 2400)
    for n, c in ((4, GREEN), (16, BLUE)):
        ax1.plot(t, N.binomial_char(t, n).real, color=c, lw=1.3, label=f"n = {n}")
        ax1.axvline(2 * math.pi * math.sqrt(n) / 2, color=c, ls=":", lw=1)
    ax1.plot(t, np.exp(-(t**2) / 2), color=INK, lw=2, label=r"$e^{-t^2/2}$")
    ax1.axvspan(-3, 3, color=GOLD, alpha=0.15, label="T = [−3, 3]")
    ax1.set_xlabel("t")
    ax1.legend(loc="upper center", bbox_to_anchor=(0.66, 1.0), fontsize=9)
    ax1.set_title(r"Re $\varphi_n(t)$")
    nn = np.array([4, 8, 16, 32, 64, 128, 256, 512, 1024])
    ax2.loglog(nn, [N.char_sup_error(int(n), 3.0) for n in nn], "o-", color=RUST, ms=4)
    ax2.loglog(nn, 0.2 / nn, color=GREY, ls=":", label=r"$\sim 1/n$")
    ax2.set_xlabel("n")
    ax2.set_title(r"$\sup_{|t|\leq 3}|\varphi_n(t)-e^{-t^2/2}|$")
    ax2.legend(loc="upper right", fontsize=9)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-poisson",
    node=NODE,
    caption="Задача 5: ядро Коші — це ядро Пуассона. u(x, y) = ∫φ(x − yξ)f(ξ)dξ — гармонічна функція у верхній півплощині (Δu = 0), а при y → 0 міри f(ξ/y)dξ/y → δ широко, тож u(·, y) → φ у точках неперервності (ліворуч — φ = χ_(0,∞), лінії рівня u — промені з початку координат: u = 1 − θ/π). Праворуч — перерізи u(·, y) при y = 1, 0.3, 0.1, 0.01: у точці розриву x = 0 значення завжди ½.",
)
def task_poisson(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.4))
    xg = np.linspace(-2, 2, 161)
    yg = np.linspace(0.01, 1.5, 120)
    xx, yy = np.meshgrid(xg, yg)
    u = 0.5 + np.arctan(xx / yy) / math.pi
    cs = ax1.contourf(xx, yy, u, levels=np.linspace(0, 1, 11), cmap="Blues")
    ax1.contour(xx, yy, u, levels=np.linspace(0.1, 0.9, 9), colors=INK, linewidths=0.6)
    fig.colorbar(cs, ax=ax1, shrink=0.85)
    ax1.set_xlabel("x")
    ax1.set_ylabel("y")
    ax1.set_title(r"$u(x,y)$ for $\varphi=\chi_{(0,\infty)}$")
    _spines(ax2)

    def step(t):
        return 1.0 if t > 0 else 0.0

    xs = np.linspace(-2, 2, 81)
    for y, c in ((1.0, GREY), (0.3, BLUE), (0.1, GREEN), (0.01, RUST)):
        ax2.plot(
            xs, [N.poisson_extension(step, x, y) for x in xs], color=c, lw=1.5, label=f"y = {y}"
        )
    ax2.step(xs, (xs > 0).astype(float), where="post", color=INK, lw=1, ls="--", label=r"$\varphi$")
    ax2.legend(loc="upper left", fontsize=9)
    ax2.set_title(r"$u(\cdot,y)\to\varphi$ as $y\to0$")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-landau-weierstrass",
    node=NODE,
    caption="Задача 6: Вейєрштрасс через Ландау. Згортка (Pₙ ∗ φ)(x) = ∫Pₙ(x − y)φ(y)dy — многочлен від x степеня ≤ 2n (Pₙ(x − y) — многочлен від x з коефіцієнтами, що залежать від y), а Pₙ dx → δ дає Pₙ ∗ φ → φ рівномірно на [−½, ½]. Для φ з куточком (|x| біля нуля, неперервна функція з носієм у [−1, 1]) похибка найбільша в куточках (x = 0 і x = ±½) і спадає повільно — як 1/eₙ (ліворуч n = 20, 200, eₙ = n^{0.4}; праворуч — sup-похибка).",
)
def task_landau_weierstrass(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.3))
    for ax in (ax1, ax2):
        _spines(ax)

    def phi(y):
        return abs(y) if abs(y) <= 0.5 else max(0.0, 1.0 - abs(y))

    xs = np.linspace(-0.5, 0.5, 61)
    ax1.plot(xs, [phi(x) for x in xs], color=INK, lw=2, label=r"$\varphi$")
    for n, c in ((20, BLUE), (200, RUST)):
        ax1.plot(
            xs,
            N.landau_convolve(phi, n, n**0.4, xs, 1.0),
            color=c,
            lw=1.4,
            label=rf"$P_{{{n}}}*\varphi$",
        )
    ax1.legend(loc="upper center", fontsize=9)
    ax1.set_title(r"polynomial approximations on $[-\frac{1}{2},\frac{1}{2}]$")
    nn = np.array([10, 20, 50, 100, 200, 500])
    xe = np.linspace(-0.5, 0.5, 21)
    errs = [
        float(
            np.max(
                np.abs(
                    N.landau_convolve(phi, int(n), n**0.4, xe, 1.0) - np.array([phi(x) for x in xe])
                )
            )
        )
        for n in nn
    ]
    ax2.loglog(nn, errs, "o-", color=RUST, ms=4, label="sup error")
    ax2.loglog(nn, 0.5 * nn**-0.4, color=GREY, ls=":", label=r"$\sim 1/e_n$")
    ax2.set_xlabel("n")
    ax2.legend(loc="upper right", fontsize=9)
    fig.tight_layout()
    return fig
