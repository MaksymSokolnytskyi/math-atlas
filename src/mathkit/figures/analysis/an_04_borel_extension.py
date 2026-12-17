"""Гл. IV §4 Шварца, частина 5 — продовження мір без додатності: L-збіжність і умова 3°,
лема 1 (монотонний клас), «тотожна міра» без борелівського продовження, μ⁺(A) = sup μ(B),
розклад Гана (теорема 50₅) і його побудова, диз'юнктні міри; задача — розклад Гана для
cos x dx − δ₀ + 2δ_π."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap

from mathkit.core import measure_sets as ms
from mathkit.core import radon
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.04"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


@figure(
    f"{NODE}-l-convergence",
    node=NODE,
    caption="L-збіжність у Γ(X) — поточкова, рівномірно обмежена, з носіями в одному компакті. Ліворуч — шапочки φₙ (висота 1 у точці 1/(2n), носій [0, 1/n]) L-збігаються до 0, але sup φₙ = 1. Для «тотожної міри» μ(φ) = φ ∈ 𝒞([0, 1]) маємо ‖μ(φₙ)‖ = 1 ↛ 0, тож вона не має борелівського продовження. Праворуч — умова 3°: для відкритої O з компактним замиканням є компакт K ⊂ O такий, що кожна неперервна φ між χ_K і χ_O (рівна 1 біля K, носій в O) дає |∫χ_O dμ − ∫φ dμ| ≤ ε. Для dx це площа жовтих смужок.",
)
def l_convergence(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.8))
    for ax in (ax0, ax1):
        _spines(ax)
    x = np.linspace(0, 1, 4001)
    cols = [BLUE, GREEN, PURPLE, GOLD, RUST]
    for c, n in zip(cols, (1, 2, 4, 8, 16), strict=True):
        phi = radon.tent(1 / (2 * n), 1 / (2 * n))
        ax0.plot(x, phi(x), color=c, lw=1.8, label=rf"$\varphi_{{{n}}}$")
    ax0.axhline(0, color=INK, lw=1.0)
    ax0.set_ylim(-0.05, 1.15)
    ax0.legend(frameon=False, loc="upper right")
    ax0.set_title(r"$\varphi_n\to0$ pointwise, $\sup\varphi_n=1$, supports in $[0,1]$", fontsize=12)

    a, b, d = 0.2, 0.8, 0.07
    phi = radon.plateau(a + 0.02, b - 0.02, d - 0.01)
    ax1.fill_between(x, 0, ((x > a) & (x < b)).astype(float), color=BLUE, alpha=0.12)
    ax1.plot(
        x, ((x > a) & (x < b)).astype(float), color=BLUE, lw=1.6, label=r"$\chi_O$, $O=]0.2,0.8[$"
    )
    ax1.plot(x, phi(x), color=RUST, lw=1.8, label=r"$\varphi$: $=1$ near $K$, supp $\subset O$")
    ax1.fill_between(x, phi(x), ((x > a) & (x < b)).astype(float), color=GOLD, alpha=0.5)
    ax1.plot([a + 0.1, b - 0.1], [-0.04, -0.04], color=INK, lw=4, solid_capstyle="butt")
    ax1.text(0.5, -0.12, r"compact $K$", ha="center", fontsize=11)
    gap = 1 - float(np.trapezoid(phi(x), x)) / (b - a)
    ax1.set_ylim(-0.2, 1.25)
    ax1.legend(frameon=False, loc="upper right", fontsize=10)
    ax1.set_title(
        rf"condition 3°: $\int\chi_O\,dx-\int\varphi\,dx$ = {(b - a) * gap:.3f}", fontsize=12
    )
    return fig


@figure(
    f"{NODE}-monotone-class",
    node=NODE,
    caption="Лема 1 на чотирьох точках. Кожен рядок — множина, кольорові клітинки — її точки. Ліворуч — топологія, породжена {1}, {1, 2}, {3}: сині рядки — відкриті множини, зелені — отримані різницями вкладених. Замикання — вся борелівська σ-алгебра (16 множин), бо відкриті множини стійкі відносно ∩. Праворуч — сім'я {X, {1, 2}, {2, 3}} без перетину {2}: різниці дають лише 6 множин (кольорові), а 10 множин σ-алгебри (сірі) не досяжні. Саме тут у доведенні леми потрібна стійкість відносно ∩.",
)
def monotone_class(rng: np.random.Generator) -> plt.Figure:
    pts = [1, 2, 3, 4]
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(11, 6.2))
    opens = ms.finite_topology(pts, [{1}, {1, 2}, {3}])
    closure = ms.monotone_closure(pts, opens)
    fam = [set(pts), {1, 2}, {2, 3}]
    closure2 = ms.monotone_closure(pts, fam)
    sigma2 = ms.sigma_algebra(pts, fam)

    def order(sets):
        return sorted(sets, key=lambda s: (len(s), sorted(s)))

    def draw(ax, rows, colour_of, title):
        mat = np.zeros((len(rows), len(pts)))
        for i, s in enumerate(rows):
            for j, p in enumerate(pts):
                mat[i, j] = colour_of(s) if p in s else 0
        cmap = ListedColormap(["#f4f4f4", BLUE, GREEN, GREY])
        ax.imshow(mat, cmap=cmap, vmin=0, vmax=3, aspect="auto")
        ax.set_xticks(range(len(pts)), [str(p) for p in pts])
        ax.set_yticks(
            range(len(rows)),
            ["{" + ",".join(map(str, sorted(s))) + "}" if s else r"$\emptyset$" for s in rows],
        )
        ax.set_xticks(np.arange(-0.5, len(pts)), minor=True)
        ax.set_yticks(np.arange(-0.5, len(rows)), minor=True)
        ax.grid(which="minor", color="white", lw=2)
        ax.tick_params(which="both", length=0)
        ax.set_title(title, fontsize=12)

    draw(
        ax0,
        order(closure),
        lambda s: 1 if s in opens else 2,
        f"opens ({len(opens)}), closure = Borel ({len(closure)} sets)",
    )
    draw(
        ax1,
        order(sigma2),
        lambda s: (1 if s in {frozenset(f) for f in fam} else 2) if s in closure2 else 3,
        rf"no $\cap$: closure {len(closure2)} of {len(sigma2)}",
    )
    return fig


def _hahn_measure():
    f = lambda x: np.sin(x) + 0.5 * np.sin(3 * x)  # noqa: E731
    atoms = {1.2: -0.6, 4.0: 0.8, 5.6: -0.4}
    return f, atoms


@figure(
    f"{NODE}-hahn",
    node=NODE,
    caption="Розклад Гана (теорема 50₅) для μ = (sin x + ½ sin 3x) dx − 0,6δ(1,2) + 0,8δ(4) − 0,4δ(5,6) на [0, 2π]. Зелене — X⁺, де μ вполне додатна (кожна борелівська B ⊂ X⁺ має μ(B) ≥ 0), руде — X⁻. Атоми розподіляються за знаком. Праворуч — (IV, 4; 64): μ⁺(A) = sup μ(B) по B ⊂ A; найкраще B — це A ∩ X⁺. Нулі густини можна віднести до будь-якої частини: розклад визначений з точністю до вполне нульових множин.",
)
def hahn(rng: np.random.Generator) -> plt.Figure:
    f, atoms = _hahn_measure()
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [2.2, 1]})
    for ax in (ax0, ax1):
        _spines(ax)
    x, mask = ms.density_hahn_set(f, 0, 2 * np.pi, 4001)
    y = f(x)
    ax0.plot(x, y, color=INK, lw=1.6)
    ax0.fill_between(x, 0, y, where=mask, color=GREEN, alpha=0.35, label=r"$X^+$")
    ax0.fill_between(x, 0, y, where=~mask, color=RUST, alpha=0.35, label=r"$X^-$")
    for a, c in atoms.items():
        col = GREEN if c >= 0 else RUST
        ax0.plot([a, a], [0, c], color=col, lw=3)
        ax0.plot([a], [c], "o", color=col, ms=7)
    ax0.axhline(0, color=INK, lw=0.8)
    ax0.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi], ["0", "π/2", "π", "3π/2", "2π"])
    ax0.legend(frameon=False, loc="lower left")
    ax0.set_title("density and atoms of μ, split by sign", fontsize=12)

    dp, dm = ms.density_parts(f, 0, 2 * np.pi)
    mp = dp + ms.positive_part(atoms, atoms)
    mm = dm + ms.negative_part(atoms, atoms)
    vals = [mp, mm, mp - mm, ms.best_interval_union(f, 0, 2 * np.pi, 300) + 0.8]
    labels = [r"$\mu^+(A)$", r"$\mu^-(A)$", r"$\mu(A)$", r"$\sup\mu(B)$"]
    cols = [GREEN, RUST, BLUE, GOLD]
    ax1.bar(range(4), vals, color=cols, alpha=0.8)
    for i, v in enumerate(vals):
        ax1.text(i, v + (0.05 if v >= 0 else -0.25), f"{v:.3f}", ha="center", fontsize=10)
    ax1.set_xticks(range(4), labels)
    ax1.set_title(r"$A=[0,2\pi]$", fontsize=12)
    return fig


@figure(
    f"{NODE}-hahn-construction",
    node=NODE,
    caption="Доведення теореми 50₅ на атомарній мірі (12 атомів, ваги ±2⁻ᵏ). Рядки Aₙ — множини з μ(Aₙ) ≥ μ⁺(K) − 2⁻ⁿ: до X⁺ додано кілька від'ємних атомів і викинуто кілька додатних, у межах бюджету 2⁻ⁿ. Bₙ = ∪_{p≥n} A_p спадають, μ⁻(Bₙ) ≤ 2^(1−n) (IV, 4; 65), а K⁺ = ∩Bₙ — це точно X⁺. Зелене — додатні атоми, руде — від'ємні; висота стовпчика зверху — |вага| у логарифмічній шкалі.",
)
def hahn_construction(rng: np.random.Generator) -> plt.Figure:
    r = np.random.default_rng(3)
    w = {k: float(c) for k, c in enumerate(r.choice([-1, 1], 12) * 2.0 ** -r.integers(0, 7, 12))}
    sets, tails, k_plus = ms.hahn_construction(w, 9, r)
    fig, (axw, ax) = plt.subplots(
        2, 1, figsize=(10, 8.2), gridspec_kw={"height_ratios": [1, 4]}, sharex=True
    )
    keys = list(w)
    cols = [GREEN if w[k] >= 0 else RUST for k in keys]
    axw.bar(range(len(keys)), [np.log2(abs(w[k])) + 7 for k in keys], color=cols, alpha=0.8)
    axw.set_yticks([1, 4, 7], [r"$2^{-6}$", r"$2^{-3}$", "1"])
    _spines(axw)
    rows = [*sets, *tails, k_plus]
    names = [rf"$A_{{{n}}}$" for n in range(len(sets))]
    names += [rf"$B_{{{n}}}$" for n in range(len(tails))] + [r"$K^+$"]
    mat = np.zeros((len(rows), len(keys)))
    for i, s in enumerate(rows):
        for j, k in enumerate(keys):
            if k in s:
                mat[i, j] = 1 if w[k] >= 0 else 2
    ax.imshow(mat, cmap=ListedColormap(["#f4f4f4", GREEN, RUST]), vmin=0, vmax=2, aspect="auto")
    ax.set_yticks(range(len(rows)), names)
    ax.set_xticks(range(len(keys)), [str(k) for k in keys])
    ax.set_xticks(np.arange(-0.5, len(keys)), minor=True)
    ax.set_yticks(np.arange(-0.5, len(rows)), minor=True)
    ax.grid(which="minor", color="white", lw=1.5)
    ax.tick_params(which="both", length=0)
    for y0 in (len(sets) - 0.5, len(sets) + len(tails) - 0.5):
        ax.axhline(y0, color=INK, lw=1.5)
    for i, b in enumerate(tails):
        ax.text(
            len(keys) - 0.3,
            len(sets) + i,
            rf"$\mu^-$ = {ms.negative_part(w, b):.3f}",
            fontsize=9,
            va="center",
        )
    ax.set_xlabel("atoms")
    return fig


@figure(
    f"{NODE}-disjoint",
    node=NODE,
    caption="Диз'юнктні міри (наслідок теореми 50₅). Ліворуч — атомарна μ = Σ 2⁻ᵠ δ(p/q) по нескоротних дробах p/q ∈ ]0, 1[, q ≤ 40, і дифузна ν = dx. μ зосереджена на ℚ, ν — на ірраціональних, тож μ ⊥ ν, хоча носій обох — увесь відрізок. Праворуч — дві міри з густинами: inf(μ, ν) = min(f, g) dx (жовте). Якщо жовта площа нульова, X розбивається на X_μ ⊔ X_ν з ν(X_μ) = μ(X_ν) = 0.",
)
def disjoint(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.8))
    for ax in (ax0, ax1):
        _spines(ax)
    pts, wts = [], []
    for q in range(2, 41):
        for p in range(1, q):
            if np.gcd(p, q) == 1:
                pts.append(p / q)
                wts.append(2.0**-q)
    ax0.vlines(pts, 0, np.log2(np.array(wts)) + 41, color=RUST, lw=0.9)
    ax0.fill_between([0, 1], 0, 2, color=BLUE, alpha=0.3, label=r"$\nu=dx$: no atoms")
    ax0.set_yticks(
        [41 - 2, 41 - 10, 41 - 20, 41 - 40], [r"$2^{-2}$", r"$2^{-10}$", r"$2^{-20}$", r"$2^{-40}$"]
    )
    ax0.set_ylabel(r"weight $2^{-q}$ of the atom at $p/q$")
    ax0.legend(frameon=False, loc="upper right")
    ax0.set_title(r"$\mu$ on $\mathbb{Q}$, $\nu$ on irrationals: $\mu\perp\nu$", fontsize=12)

    x = np.linspace(0, 1, 2001)
    f = np.exp(-((x - 0.3) ** 2) / 0.01)
    g1 = np.exp(-((x - 0.55) ** 2) / 0.008)
    ax1.plot(x, f, color=GREEN, lw=1.8, label=r"$f$ ($\mu=f\,dx$)")
    ax1.plot(x, g1, color=PURPLE, lw=1.8, label=r"$g$ ($\nu=g\,dx$)")
    ax1.fill_between(x, 0, np.minimum(f, g1), color=GOLD, alpha=0.7, label=r"$\inf(\mu,\nu)$")
    ax1.legend(frameon=False, loc="upper right")
    ax1.set_title(
        rf"$\inf(\mu,\nu)(X)$ = {float(np.trapezoid(np.minimum(f, g1), x)):.3f} > 0: not disjoint",
        fontsize=12,
    )
    return fig


@figure(
    f"{NODE}-task-hahn-cos",
    node=NODE,
    caption="Задача 12: μ = cos x dx − δ₀ + 2δ_π на [−π, π]. Густина додатна на ]−π/2, π/2[, але атом у 0 від'ємний, тож X⁺ = [−π/2, π/2]∖{0} ∪ {π}, X⁻ — решта (з точністю до вполне нульових множин: кінці ±π/2 і точку −π можна віднести куди завгодно). μ⁺ = 2 + 2 = 4, μ⁻ = 2 + 1 = 3, μ([−π, π]) = 1.",
)
def task_hahn_cos(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10, 4.6))
    _spines(ax)
    x, mask = ms.density_hahn_set(np.cos, -np.pi, np.pi, 4001)
    y = np.cos(x)
    ax.plot(x, y, color=INK, lw=1.6)
    ax.fill_between(x, 0, y, where=mask, color=GREEN, alpha=0.35, label=r"$X^+$ (density)")
    ax.fill_between(x, 0, y, where=~mask, color=RUST, alpha=0.35, label=r"$X^-$ (density)")
    ax.plot([0, 0], [0, -1], color=RUST, lw=3)
    ax.plot([0], [-1], "o", color=RUST, ms=8)
    ax.plot([np.pi, np.pi], [0, 2], color=GREEN, lw=3)
    ax.plot([np.pi], [2], "o", color=GREEN, ms=8)
    ax.text(0.08, -1.0, r"$-\delta_0$: $0\in X^-$", fontsize=11, va="center")
    ax.text(np.pi - 0.1, 2.0, r"$2\delta_\pi$: $\pi\in X^+$", fontsize=11, ha="right", va="center")
    ax.axhline(0, color=INK, lw=0.8)
    ax.set_xticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi], ["−π", "−π/2", "0", "π/2", "π"])
    ax.legend(frameon=False, loc="upper left")
    ax.set_title(r"$\mu^+=4$, $\mu^-=3$, $\mu([-\pi,\pi])=1$", fontsize=12)
    return fig
