"""Гл. IV §6 Шварца — образ міри при відображенні: перенесення мас Дірака (21) зі злиттям і
скороченням, густина образу через гілки (17₃) і рівність Hμ(B) = μ(H⁻¹(B)), власні й невласні
відображення (теореми 55–56), зсув і гомотетія (24), (28), скорочення знакозмінних мас (виноска
с. 626), стягування в точку (приклад 1°, анімація); задачі — χ²₁, монотонний транспорт (анімація),
GROUP BY, Бокс — Мюллер."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle
from scipy.special import ndtri

from mathkit.core import image_measure as I
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.06"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


@figure(
    f"{NODE}-transport-atoms",
    node=NODE,
    caption="Перенесення мас (IV, 6; 21): Hμ = Σ cᵥ δ_(H(aᵥ)) для H(x) = x² − 1. Маси на осі x (знизу) піднімаються до графіка і переносяться на вісь y (ліворуч). Точки ±a мають спільний образ, тож маси в ньому додаються: 1 + 2 = 3 в y = 0. Знакозмінна пара 1,5δ₋₂ − 1,5δ₂ (іржаві) скорочується повністю — образ нульовий, і ‖Hμ‖ = 4,5 < ‖μ‖ = 7,5, а носій образу строго менший за H(supp μ) (теорема 58).",
)
def transport_atoms(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8.6, 6.4))
    _spines(ax)

    def h(x):
        return x * x - 1

    atoms = {-1: 1.0, 1: 2.0, 0.5: 1.5, -2: 1.5, 2: -1.5}
    x = np.linspace(-2.4, 2.4, 400)
    ax.plot(x, h(x), color=INK, lw=1.4, label=r"$H(x)=x^2-1$")
    for a, c in atoms.items():
        col = RUST if a in (-2, 2) else BLUE
        ax.plot([a, a], [-1.6, -1.6 + 0.35 * c], color=col, lw=3)
        ax.plot([a, a], [-1.6 + max(0.35 * c, 0), h(a)], color=col, lw=0.7, ls=":")
        ax.plot([a, -2.6], [h(a), h(a)], color=col, lw=0.7, ls=":")
        ax.text(a, -1.6 + 0.35 * c + (0.08 if c > 0 else -0.25), f"{c:+g}", ha="center", color=col)
    img = I.image_atomic(atoms, h)
    for y, c in img.items():
        ax.plot([-2.6, -2.6 + 0.35 * c], [y, y], color=GREEN, lw=4)
        ax.text(-2.6 + 0.35 * c + 0.07, y + 0.07, f"{c:g}", color=GREEN, fontsize=12)
    ax.text(-2.55, 3.15, "0 (cancelled)", color=RUST, fontsize=11)
    ax.axhline(-1.6, color=GREY, lw=0.8)
    ax.axvline(-2.6, color=GREY, lw=0.8)
    ax.set_xlim(-2.8, 2.6)
    ax.set_ylim(-2.4, 3.6)
    ax.set_xlabel(r"$X=\mathbb{R}$: masses $c_\nu\delta_{(a_\nu)}$")
    ax.set_ylabel(r"$Y=\mathbb{R}$: image $H\mu$")
    ax.set_title(
        r"$H\mu=\sum c_\nu\,\delta_{(H(a_\nu))}$:  $\|H\mu\|$"
        + f" = {I.norm_atomic(img):g} < "
        + r"$\|\mu\|$"
        + f" = {I.norm_atomic(atoms):g}",
        fontsize=13,
    )
    ax.legend(loc="upper center", frameon=False)
    return fig


@figure(
    f"{NODE}-density-image",
    node=NODE,
    caption="Образ гауссової міри μ = p dx (знизу) при H(x) = x²: густина Hμ (ліворуч) — χ²₁, q(y) = Σ p(Gᵢ(y))·|Gᵢ′(y)| за двома гілками Gᵢ(y) = ±√y (IV, 6; 17₃). Зелена смуга B = [y₀, y₀ + Δ] на осі y і її прообраз H⁻¹(B) — дві смуги біля ±√y₀ — мають однакову масу: Hμ(B) = μ(H⁻¹(B)) (наслідок 1 теореми 60). Біля нуля смуги прообразу широкі (H′ мале), тому q(y) → ∞ при y → 0, хоча міра образу скінченна.",
)
def density_image(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(10, 7.2))
    gs = fig.add_gridspec(2, 2, width_ratios=[1, 3], height_ratios=[3, 1], wspace=0.05, hspace=0.05)
    ax = fig.add_subplot(gs[0, 1])
    axl = fig.add_subplot(gs[0, 0], sharey=ax)
    axb = fig.add_subplot(gs[1, 1], sharex=ax)
    for a in (ax, axl, axb):
        _spines(a)
    x = np.linspace(-3, 3, 600)
    ax.plot(x, x * x, color=INK, lw=1.5)
    y0, dy = 2.0, 0.6
    ax.axhspan(y0, y0 + dy, color=GREEN, alpha=0.15)
    for s in (1, -1):
        lo, hi = sorted((s * math.sqrt(y0), s * math.sqrt(y0 + dy)))
        ax.axvspan(lo, hi, color=GREEN, alpha=0.15)
        axb.axvspan(lo, hi, color=GREEN, alpha=0.35)
    axb.plot(x, I.gauss_pdf(x), color=BLUE)
    axb.fill_between(x, I.gauss_pdf(x), color=BLUE, alpha=0.12)
    axb.set_ylabel(r"$p$")
    axb.set_xlabel(r"$x$")
    y = np.linspace(0.02, 9, 600)
    q = I.image_density(I.gauss_pdf, I.square_branches())(y)
    axl.plot(q, y, color=RUST)
    axl.fill_betweenx(y, q, color=RUST, alpha=0.12)
    sel = (y >= y0) & (y <= y0 + dy)
    axl.fill_betweenx(y[sel], q[sel], color=GREEN, alpha=0.45)
    axl.set_xlim(1.2, 0)
    axl.set_xticks([1.0, 0.5])
    axl.set_xlabel(r"$q=$ density of $H\mu$")
    ax.set_ylim(0, 9)
    plt.setp(ax.get_yticklabels(), visible=False)
    plt.setp(ax.get_xticklabels(), visible=False)
    from scipy.special import ndtr

    mass_pre = 2 * (ndtr(math.sqrt(y0 + dy)) - ndtr(math.sqrt(y0)))
    ax.set_title(
        r"$H(x)=x^2$:  $H\mu(B)=\mu(H^{-1}(B))$" + f" = {mass_pre:.4f}",
        fontsize=13,
    )
    return fig


@figure(
    f"{NODE}-proper-maps",
    node=NODE,
    caption="Власні й невласні відображення ℝ → ℝ (с. 618–620, теореми 55–56). Зелена смуга — компакт [−R, R] на осі y, синє — його прообраз. Ліворуч x³ − 3x: прообраз обмежений (власне; |H(x)| → ∞ при |x| → ∞ — «неперервність на нескінченності»). Посередині arctan: прообраз [−2, 2] — уся пряма. Праворуч exp: прообраз [0, 1] — промінь ]−∞, 0], а образ замкненої ℝ — незамкнений ]0, ∞[: точки exp(−n) → 0 ∉ exp(ℝ) — без власності теорема 56 не працює.",
)
def proper_maps(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.6))
    cases = [
        (lambda x: x**3 - 3 * x, r"$x^3-3x$: proper", 2.0, (-4, 4)),
        (np.arctan, r"$\arctan x$: not proper", 2.0, (-2.5, 2.5)),
        (np.exp, r"$e^x$: not proper, image not closed", 1.0, (-0.5, 3)),
    ]
    x = np.linspace(-6, 6, 4001)
    for ax, (h, ttl, r, yl) in zip(axs, cases, strict=True):
        _spines(ax)
        lo = 0 if h is np.exp else -r
        ax.axhspan(lo, r, color=GREEN, alpha=0.15)
        v = h(x)
        inside = (v >= lo) & (v <= r)
        ax.fill_between(
            x, yl[0], yl[0] + 0.15 * (yl[1] - yl[0]), where=inside, color=BLUE, alpha=0.5
        )
        ax.plot(x, v, color=INK, lw=1.4)
        ax.set_ylim(*yl)
        ax.set_xlim(-6, 6)
        ax.set_title(ttl, fontsize=13)
    n = np.arange(0, 6)
    axs[2].plot(-n, np.exp(-n), "o", color=RUST, ms=4)
    axs[2].plot([0], [0], "o", mfc="white", color=RUST)
    return fig


@figure(
    f"{NODE}-translate-dilate",
    node=NODE,
    caption="Зсув і гомотетія (приклади 3°–4°). Ліворуч: τ_h(p dx) = p(x − h) dx (IV, 6; 24₄) — графік зсувається на h, як на рис. 17 Шварца, і d(x − h) = dx. Праворуч: образ p dx при x ↦ kx має густину p(x/k)/|k| (IV, 6; 28): при |k| > 1 розтягується і нижчає, при |k| < 1 стискається і росте, при k < 0 ще й відбивається; площа (повна маса) всюди та сама — наслідок 2 теореми 60.",
)
def translate_dilate(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.6))
    for ax in (ax0, ax1):
        _spines(ax)
    x = np.linspace(-6, 6, 1200)

    def p(t):
        return I.gauss_pdf(t, 0.8, 0.6) * 0.7 + I.gauss_pdf(t, -0.6, 0.35) * 0.3

    ax0.plot(x, p(x), color=BLUE, label=r"$p(x)$")
    for h, col, lab in ((2.5, RUST, r"$p(x-2.5)$, $h=2.5$"), (-3.0, GREEN, r"$p(x+3)$, $h=-3$")):
        ax0.plot(x, I.translate_density(p, h)(x), color=col, label=lab)
    ax0.annotate("", xy=(3.3, 0.5), xytext=(0.8, 0.5), arrowprops=dict(arrowstyle="->", color=RUST))
    ax0.legend(frameon=False)
    ax0.set_title(r"translation $\tau_h$: $d\mu(x-h)=p(x-h)\,dx$", fontsize=13)
    ax1.plot(x, p(x), color=BLUE, label=r"$k=1$")
    for k, col in ((2.0, RUST), (0.5, GREEN), (-1.5, PURPLE)):
        q = I.dilate_density(p, k)
        mass = I.apply_density(q, lambda t: 1.0, -20, 20)
        ax1.plot(x, q(x), color=col, label=rf"$k={k:g}$: mass {mass:.3f}")
    ax1.legend(frameon=False)
    ax1.set_title(r"homothety $x\mapsto kx$: $p(x/k)\,dx/|k|$", fontsize=13)
    return fig


@figure(
    f"{NODE}-cancellation",
    node=NODE,
    caption="Виноска с. 626: H(x) = x², μ = x dx. Ліворуч — μ: додатна частина на x > 0, від'ємна на x < 0. Праворуч — образи цих частин окремо: обидві мають густину 1/2 на ]0, ∞[ (x ↦ x² склеює x і −x), тож Hμ = ½dy − ½dy = 0. Відображення H власне, а сума K(Hμ) = 0 «забуває» про μ — тому для μ не ≥ 0 носій образу і норма можуть різко зменшитися, і умова теореми 61 (власність K∘H на носії μ) не випливає з власності H і K окремо.",
)
def cancellation(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 4.4))
    for ax in (ax0, ax1):
        _spines(ax)
    x = np.linspace(-2.2, 2.2, 600)
    ax0.fill_between(x, x, where=x > 0, color=BLUE, alpha=0.4, label=r"$\mu^+$")
    ax0.fill_between(x, x, where=x < 0, color=RUST, alpha=0.4, label=r"$\mu^-$ (negative)")
    ax0.plot(x, x, color=INK, lw=1)
    ax0.axhline(0, color=GREY, lw=0.8)
    ax0.legend(frameon=False)
    ax0.set_title(r"$\mu=x\,dx$ on $X$", fontsize=13)
    y = np.linspace(0.001, 4.5, 400)
    branches = I.square_branches()
    qp = I.image_density(lambda t: np.where(t > 0, t, 0.0), branches[:1])(y)
    qm = I.image_density(lambda t: np.where(t < 0, -t, 0.0), branches[1:])(y)
    ax1.plot(y, qp, color=BLUE, lw=3, label=r"$H\mu^+$: density $1/2$")
    ax1.plot(y, -qm, color=RUST, lw=3, label=r"$-H\mu^-$: density $-1/2$")
    ax1.plot(y, qp - qm, color=GREEN, lw=2, label=r"$H\mu=0$")
    ax1.set_ylim(-0.8, 1.1)
    ax1.set_yticks([-0.5, 0, 0.5])
    ax1.legend(frameon=False, loc="upper center", ncol=3, fontsize=10)
    ax1.set_title(r"$H(x)=x^2$: the two halves cancel", fontsize=13)
    return fig


@figure(
    f"{NODE}-collapse-anim",
    node=NODE,
    kind="webp",
    fps=6,
    caption="Стягування в точку (приклад 1°): Hₜ(x) = (1 − t)x + tb. Кожне Hₜ при t < 1 — гомотетія із зсувом, тож за (24₄) і (28) густина образу p((y − tb)/(1 − t))/(1 − t): стискається до b, зберігаючи масу 1. При t = 1 відображення стале, і образ — точкова маса (∫ dμ)·δ_(b) (IV, 6; 20). Для μ = dx на ℝ (нескінченна маса) так зробити не можна: стале H не μ-власне, і в точці b мала б опинитися маса +∞.",
)
def collapse_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(8.4, 5.0))
    b = 2.0
    x = np.linspace(-4, 5, 1500)
    ts = np.concatenate([np.linspace(0, 0.95, 26), [0.97, 0.985, 1.0, 1.0]])

    def p(t):
        return I.gauss_pdf(t, -1.0, 0.9)

    def update(fr):
        ax.clear()
        _spines(ax)
        t = ts[fr]
        ax.plot(x, p(x), color=GREY, lw=1, ls="--")
        if t < 1:
            q = I.translate_density(I.dilate_density(p, 1 - t), t * b)
            ax.plot(x, q(x), color=BLUE)
            ax.fill_between(x, q(x), color=BLUE, alpha=0.2)
        else:
            ax.annotate(
                "", xy=(b, 4.0), xytext=(b, 0), arrowprops=dict(arrowstyle="-|>", color=RUST, lw=3)
            )
            ax.text(b + 0.15, 3.6, r"$(\int d\mu)\,\delta_{(b)}$", color=RUST, fontsize=14)
        ax.axvline(b, color=RUST, lw=0.6, ls=":")
        ax.set_ylim(0, 4.3)
        ax.set_xlim(-4, 5)
        ax.set_title(rf"$H_t(x)=(1-t)x+tb$,  $t$ = {t:.3f}", fontsize=13)

    return FuncAnimation(fig, update, frames=len(ts))


@figure(
    f"{NODE}-task-chi2",
    node=NODE,
    caption="Задача 1: квадрат гауссової величини. Гістограма X² для 100 000 точок X ~ N(0, 1) і густина образу χ²₁ = e^{−y/2}/√(2πy), складена з двох гілок ±√y (пунктир — внесок однієї гілки, половина). Праворуч — перевірка означення: Hμ(φ) = ∫ φ(x²) p(x) dx для шапочок φ з центрами c збігається з ∫ φ(y) q(y) dy.",
)
def task_chi2(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.6))
    for ax in (ax0, ax1):
        _spines(ax)
    s = rng.standard_normal(100_000) ** 2
    ax0.hist(
        s, bins=np.linspace(0, 6, 61), density=True, color=BLUE, alpha=0.35, label="sample of $X^2$"
    )
    y = np.linspace(0.02, 6, 500)
    ax0.plot(y, I.chi2_1_pdf(y), color=RUST, label=r"$e^{-y/2}/\sqrt{2\pi y}$")
    ax0.plot(y, I.chi2_1_pdf(y) / 2, color=RUST, ls="--", lw=1, label="one branch")
    ax0.set_ylim(0, 1.6)
    ax0.legend(frameon=False)
    ax0.set_title(r"$H(x)=x^2$, $\mu=N(0,1)$", fontsize=13)
    cs = np.linspace(0.3, 5, 14)
    lhs = [
        I.image_apply_density(I.gauss_pdf, lambda t: t * t, I.bump(c, 0.4), -10, 10, [0])
        for c in cs
    ]
    rhs = [I.apply_density(I.chi2_1_pdf, I.bump(c, 0.4), 0, 10, [0]) for c in cs]
    ax1.plot(cs, lhs, "o", color=BLUE, label=r"$\int\varphi(x^2)\,p(x)\,dx$")
    ax1.plot(cs, rhs, "-", color=RUST, label=r"$\int\varphi(y)\,q(y)\,dy$")
    ax1.set_xlabel(r"centre $c$ of the bump $\varphi$")
    ax1.legend(frameon=False)
    ax1.set_title(r"$H\mu(\varphi)=\mu(H^*\varphi)$", fontsize=13)
    return fig


@figure(
    f"{NODE}-task-transport",
    node=NODE,
    kind="webp",
    fps=6,
    caption="Задача 3: монотонне перенесення T = F_ν⁻¹ ∘ F_μ з μ = N(0, 1) у ν = Exp(1) і проміжні образи Tₜμ, Tₜ = (1 − t)·id + t·T (зміщувальна інтерполяція Мак-Канна). Частинки (квантилі μ) рухаються по прямих, не перетинаючись — T неспадне; гістограма — образ μ при Tₜ, і на t = 1 вона збігається з густиною e^{−y}. Це одновимірний оптимальний транспорт: T мінімізує ∫|T(x) − x|² dμ серед усіх T з Tμ = ν.",
)
def task_transport(rng: np.random.Generator) -> FuncAnimation:
    fig, (ax0, ax1) = plt.subplots(2, 1, figsize=(8.4, 6.6), height_ratios=[2, 1], sharex=True)
    n = 20_000
    x = ndtri((np.arange(n) + 0.5) / n)
    t_map = I.monotone_transport(I.normal_cdf, I.exp_quantile)
    tx = t_map(x)
    ts = np.linspace(0, 1, 30)
    marks = ndtri(np.linspace(0.04, 0.96, 24))
    tmarks = t_map(marks)
    grid = np.linspace(-4, 6, 600)

    def update(fr):
        t = ts[fr]
        for ax in (ax0, ax1):
            ax.clear()
            _spines(ax)
        pos = (1 - t) * x + t * tx
        ax0.hist(pos, bins=np.linspace(-4, 6, 101), density=True, color=BLUE, alpha=0.35)
        ax0.plot(grid, I.gauss_pdf(grid), color=GREY, ls="--", lw=1)
        ax0.plot(grid, np.where(grid >= 0, np.exp(-grid), 0.0), color=RUST, lw=1)
        ax0.set_ylim(0, 1.1)
        ax0.set_title(rf"$T_t\mu$, $T_t=(1-t)\,\mathrm{{id}}+t\,T$,  $t$ = {t:.2f}", fontsize=13)
        for a, b in zip(marks, tmarks, strict=True):
            ax1.plot([a, b], [0, 1], color=GREY, lw=0.6)
            ax1.plot((1 - t) * a + t * b, t, "o", color=PURPLE, ms=4)
        ax1.set_ylim(-0.05, 1.05)
        ax1.set_ylabel("$t$")
        ax1.set_xlim(-4, 6)

    return FuncAnimation(fig, update, frames=len(ts))


@figure(
    f"{NODE}-task-groupby",
    node=NODE,
    caption="Задача 4: GROUP BY як образ міри. Рядки таблиці продажів — точки rᵢ з масами wᵢ (повернення — від'ємні); відображення r ↦ місто(r) переносить маси, і SUM по групі — маса образу в точці: Hμ({k}) = μ(H⁻¹({k})) (наслідок 1). Повернення скорочуються з продажами, тож ‖Hμ‖ = 180 < ‖μ‖ = 220 — як у теоремі 58 для знакозмінних мір.",
)
def task_groupby(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.axis("off")
    rows = [("Kyiv", "#1", 120), ("Kyiv", "#2", -20), ("Lviv", "#3", 50), ("Lviv", "#4", 30)]
    for i, (city, rid, w) in enumerate(rows):
        yy = 3.2 - i
        col = RUST if w < 0 else BLUE
        ax.add_patch(Rectangle((0, yy - 0.3), 2.6, 0.6, fc=col, alpha=0.15, ec=col))
        ax.text(0.1, yy, f"row {rid}  {city}  w = {w:+d}", va="center", fontsize=12)
        ty = 2.7 if city == "Kyiv" else 0.7
        ax.annotate("", xy=(5.0, ty), xytext=(2.7, yy), arrowprops=dict(arrowstyle="->", color=col))
    totals = I.group_by_sum([((c, r), w) for c, r, w in rows], key=lambda r: r[0])
    for city, ty in (("Kyiv", 2.7), ("Lviv", 0.7)):
        ax.add_patch(Rectangle((5.05, ty - 0.35), 2.6, 0.7, fc=GREEN, alpha=0.2, ec=GREEN))
        ax.text(5.2, ty, f"{city}: SUM = {totals[city]:g}", va="center", fontsize=13)
    ax.text(2.7, 3.9, r"$H:\ r\mapsto\mathrm{city}(r)$", fontsize=14, ha="center")
    ax.set_xlim(-0.2, 8)
    ax.set_ylim(-0.4, 4.2)
    return fig


@figure(
    f"{NODE}-task-box-muller",
    node=NODE,
    caption="Задача 5: метод Бокса — Мюллера як образ міри. Рівномірна міра на ]0, 1[² (ліворуч, колір — u₂) переноситься відображенням (u₁, u₂) ↦ √(−2 ln u₁)·(cos 2πu₂, sin 2πu₂) у стандартну гауссову міру на ℝ² (посередині): u₂ стає кутом, а u₁ через обернену функцію розподілу — радіусом. Праворуч — образ гауссіани при x ↦ |x|: густина Релея r e^{−r²/2}.",
)
def task_box_muller(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.6))
    u1, u2 = rng.random(6000), rng.random(6000)
    x, y = I.box_muller(u1, u2)
    axs[0].scatter(u1, u2, c=u2, cmap="twilight", s=3, rasterized=True)
    axs[0].set_aspect("equal")
    axs[0].set_title(r"uniform on $]0,1[^2$", fontsize=13)
    axs[1].scatter(x, y, c=u2, cmap="twilight", s=3, rasterized=True)
    axs[1].set_aspect("equal")
    axs[1].set_xlim(-4, 4)
    axs[1].set_ylim(-4, 4)
    axs[1].set_title(r"image: $N(0,I_2)$", fontsize=13)
    r = np.hypot(*I.box_muller(rng.random(100_000), rng.random(100_000)))
    axs[2].hist(r, bins=60, density=True, color=BLUE, alpha=0.35, rasterized=True)
    rr = np.linspace(0, 4.5, 300)
    axs[2].plot(rr, I.rayleigh_pdf(rr), color=RUST, label=r"$r\,e^{-r^2/2}$")
    axs[2].legend(frameon=False)
    axs[2].set_title(r"image under $x\mapsto|x|$", fontsize=13)
    for ax in axs:
        _spines(ax)
    return fig
