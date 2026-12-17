"""Гл. IV §4 Шварца, частина 2 — характеристика інтегровних функцій і напівнеперервні знизу функції:
зрізки H_n з доведення теореми 39, середнє в опуклій множині (наслідок 4) і Єнсен, побудова
теореми 39₂ (сходинки й неперервна міноранта), теорема 39₃ (відкриті розширення сходинок, χ_ℚ),
напрямлені сім'ї (теорема 39₄); задача: портманто для δ_(1/n) → δ₀."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from mathkit.core import measurable as F
from mathkit.core import measure_sets as M
from mathkit.core import semicontinuous as S
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.04"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


@figure(
    f"{NODE}-thm39-truncation",
    node=NODE,
    caption="Доведення теореми 39, 2°. Вимірна f з ∫*|f| < ∞ (тут f = |x|^(−1/2)·sin(1/x) на [−1, 1]: необмежена і нескінченно коливна біля 0). fₙ = f на Hₙ = {x ∈ Kₙ : |f(x)| ≤ n}, 0 поза Hₙ. Кожна fₙ обмежена з компактним носієм і вимірна, отже інтегровна (1°). |fₙ| ≤ |f|, fₙ → f, і |f| інтегровна за наслідком 1 теореми Фату. Тому працює теорема Лебега.",
)
def thm39_truncation(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-1, 1, 40001)
    x = x[x != 0]
    f = np.abs(x) ** -0.5 * np.sin(1 / x)
    fig, axes = plt.subplots(1, 3, figsize=(14, 4), sharey=True)
    for ax, n in zip(axes, (2, 4, 8), strict=True):
        _spines(ax)
        h = np.abs(f) <= n
        ax.plot(x, f, color=GREY, lw=0.5)
        ax.plot(x, np.where(h, f, np.nan), color=BLUE, lw=0.8)
        ax.axhspan(-n, n, color=GOLD, alpha=0.12, lw=0)
        ax.set_ylim(-9, 9)
        ax.set_xlim(-1, 1)
        miss = (~h).mean() * 2
        ax.set_title(
            rf"$f_{{{n}}}=f\cdot\chi_{{H_{{{n}}}}}$:  $\mu(K-H_{{{n}}})\approx${miss:.3f}",
            fontsize=11,
        )
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-mean-convex",
    node=NODE,
    caption="Наслідок 4: якщо f(A) ⊂ C, C — опукла замкнена, то середнє (1/μ(A))∫_A f лежить у C. Ліворуч — f(x) = (cos 2πx, sin 2πx) на A = [0, a]: середні (точки) лежать в опуклій оболонці дуги, строго всередині диска. Праворуч — нерівність Єнсена як окремий випадок: точки (f(x), φ(f(x))) лежать на графіку опуклої φ, їх середнє — у надграфіку, тож φ(середнє f) ≤ середнє φ(f).",
)
def mean_convex(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12, 5.2))
    th = np.linspace(0, 2 * np.pi, 300)
    ax0.plot(np.cos(th), np.sin(th), color=GREY, lw=0.8)
    f = lambda x: np.c_[np.cos(2 * np.pi * x), np.sin(2 * np.pi * x)]  # noqa: E731
    for a, c in ((0.8, RUST), (0.5, GREEN), (0.25, BLUE)):
        arc = f(np.linspace(0, a, 200))
        ax0.fill(arc[:, 0], arc[:, 1], color=c, alpha=0.12)
        ax0.plot(arc[:, 0], arc[:, 1], color=c, lw=2.2)
        m = S.mean_value(f, 0, a)
        ax0.plot(*m, "o", color=c, ms=8)
        ax0.text(m[0] + 0.04, m[1] + 0.04, f"a = {a}", color=c, fontsize=10)
    ax0.set_aspect("equal")
    ax0.axis("off")
    ax0.set_title(r"середнє $\frac{1}{\mu(A)}\int_A f$ — в опуклій оболонці $f(A)$", fontsize=11)
    _spines(ax1)
    v = np.linspace(-2, 2, 400)
    phi = np.exp
    ax1.fill_between(v, phi(v), 8, color=GOLD, alpha=0.15, lw=0)
    ax1.plot(v, phi(v), color=INK, lw=1.5, label=r"$\varphi=e^v$, надграфік — опуклий")
    x = np.linspace(0, 1, 400)
    vals = 1.4 * np.sin(5 * x) + 0.2
    ax1.plot(vals, phi(vals), ".", color=BLUE, ms=2, alpha=0.5)
    mv, mphi = vals.mean(), phi(vals).mean()
    ax1.plot(mv, mphi, "o", color=RUST, ms=8, label=r"$(\overline{f},\ \overline{\varphi(f)})$")
    ax1.plot(mv, phi(mv), "s", color=GREEN, ms=7, label=r"$(\overline{f},\ \varphi(\overline{f}))$")
    ax1.plot([mv, mv], [phi(mv), mphi], color=RUST, lw=1, ls=":")
    ax1.set_ylim(0, 6)
    ax1.legend(frameon=False, fontsize=9, loc="upper left")
    ax1.set_title("Єнсен", fontsize=11)
    fig.tight_layout()
    return fig


def _g(x):
    base = np.clip(1 - np.abs(x - 1), 0, None)
    return np.minimum(1.5, base + 0.7 * S.indicator_open([(0.5, 0.9)], x))


@figure(
    f"{NODE}-thm39-2",
    node=NODE,
    caption="Теорема 39₂: верхній інтеграл н. н. знизу g ≥ 0 — супремум μ(φ) по неперервних 0 ≤ φ ≤ g. Побудова Шварца: сходинки gₙ = Σ (M/n)χ{g > kM/n} (жовті) відстають від g не більше ніж на M/n. Множини {g > kM/n} відкриті, бо g н. н. знизу, тож у кожну вписуємо неперервну «трапецію» φ_k з μ(φ_k) ≥ μ(O_k) − δ/M. Сума φ = Σ (M/n)φ_k (синя) — неперервна міноранта з μ(φ) > A. Для χ_(ℝ∖ℚ) це хибно: кожна неперервна φ ≤ χ дорівнює 0.",
)
def thm39_2(rng: np.random.Generator) -> plt.Figure:
    x = np.linspace(-0.2, 2.2, 6001)
    g = _g(x)
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.4), sharey=True)
    for ax, (n, eta) in zip(axes, ((6, 0.03), (24, 0.008)), strict=True):
        _spines(ax)
        gn = S.staircase(g, 1.5, n)
        phi = S.continuous_minorant(g, x, 1.5, n, eta)
        ax.plot(x, g, color=INK, lw=1.6, label="$g$ (н. н. знизу)")
        ax.fill_between(x, 0, gn, color=GOLD, alpha=0.35, lw=0, label=f"$g_n$, n = {n}")
        ax.plot(x, phi, color=BLUE, lw=1.6, label=r"неперервна $\varphi\leq g_n$")
        dx = x[1] - x[0]
        ax.set_title(
            rf"$\int g$ = {g.sum() * dx:.3f},  $\int g_n$ = {gn.sum() * dx:.3f},  $\mu(\varphi)$ = {phi.sum() * dx:.3f}",
            fontsize=10,
        )
        ax.legend(frameon=False, fontsize=9, loc="upper right")
        ax.set_ylim(0, 1.9)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-thm39-3",
    node=NODE,
    caption="Теорема 39₃: верхній інтеграл будь-якої f ≥ 0 — інфімум інтегралів н. н. знизу мажорант. Ліворуч — побудова: етажну мажоранту g = Σ gᵢχ_(Aᵢ) (сіра) замінюємо на h = Σ gᵢχ_(Oᵢ) з відкритими Oᵢ ⊃ Aᵢ трохи більшої міри (синя) — h н. н. знизу. Праворуч — чому неперервних мажорант мало: для χ_ℚ н. н. знизу мажоранта χ_O (O — відкрите покриття раціональних, рудувате) має інтеграл ≤ ε, а будь-яка неперервна мажоранта ≥ 1 скрізь.",
)
def thm39_3(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.2))
    for ax in (ax0, ax1):
        _spines(ax)
    steps = [(0.1, 0.5, 1.0), (0.5, 0.8, 1.6), (1.1, 1.6, 0.7), (1.6, 1.9, 1.2)]
    h = S.lsc_majorant_of_step(steps, 0.4)
    x = np.linspace(0, 2, 4001)
    ax0.fill_between(
        x, 0, S.step_values(steps, x, closed=True), color=GREY, alpha=0.5, lw=0, label="етажна $g$"
    )
    ax0.plot(
        x, S.step_values(h, x, closed=False), color=BLUE, lw=1.6, label="н. н. знизу $h\\geq g$"
    )
    ax0.set_title(
        rf"$\int h-\int g$ = {S.step_integral(h) - S.step_integral(steps):.3f} $\leq\varepsilon/2$",
        fontsize=11,
    )
    ax0.legend(frameon=False, fontsize=9)
    qs = [float(q) for q in M.rationals(25)]
    cover = F.dense_null_cover(qs, [2.0 ** -(k + 1) for k in range(len(qs))], 0.05)
    for a, b in cover:
        ax1.axvspan(a, b, color=RUST, alpha=0.35, lw=0)
    ax1.plot(qs, np.ones(len(qs)), "|", color=RUST, ms=12)
    ax1.axhline(1, color=PURPLE, lw=2, label="неперервна мажоранта: $\\geq1$ скрізь")
    ax1.set_xlim(0, 1)
    ax1.set_ylim(0, 1.3)
    ax1.legend(frameon=False, fontsize=9, loc="lower right")
    ax1.set_title(
        rf"$\chi_{{\mathbb{{Q}}}}\leq\chi_O$, $\mu(O)\leq${S.union_measure(cover):.3f}", fontsize=11
    )
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-thm39-4",
    node=NODE,
    caption="Теорема 39₄: для напрямленої (тут — зростаючої) сім'ї н. н. знизу fᵢ ≥ 0 ∫* sup fᵢ = sup ∫* fᵢ — навіть для незліченних сімей. Ліворуч — fᵢ = χ об'єднання відкритих околів перших точок: площа росте до площі об'єднання. Праворуч — без напівнеперервності хибно: χ скінченних множин F ⊂ [0, 10] мають інтеграл 0, але їх супремум — χ_[0,10] з інтегралом 10.",
)
def thm39_4(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.2))
    for ax in (ax0, ax1):
        _spines(ax)
    pts = list(rng.random(30) * 2)
    fam = S.directed_open_family(pts, 0.04)
    x = np.linspace(-0.1, 2.1, 4001)
    for k, c in ((3, GREEN), (10, BLUE), (30, PURPLE)):
        ax0.fill_between(
            x,
            0,
            S.indicator_open(fam[k - 1], x) * (1 - 0.2 * (k > 3) - 0.2 * (k > 10)),
            color=c,
            alpha=0.35,
            lw=0,
            label=rf"$f_{{{k}}}$: $\int$ = {S.union_measure(fam[k - 1]):.2f}",
        )
    ax0.legend(frameon=False, fontsize=9, loc="upper center", ncol=3)
    ax0.set_ylim(0, 1.45)
    ax0.set_title("напрямлена сім'я н. н. знизу", fontsize=11)
    for k, c in ((5, GREEN), (40, BLUE), (400, PURPLE)):
        p = np.linspace(0, 10, k)
        ax1.vlines(
            p,
            0,
            1 - 0.2 * (k > 5) - 0.2 * (k > 40),
            color=c,
            lw=0.6,
            label=f"|F| = {k}: $\\int$ = 0",
        )
    ax1.axhline(1, color=RUST, lw=1.5, ls="--", label=r"$\sup_F\chi_F=\chi_{[0,10]}$: $\int$ = 10")
    ax1.set_ylim(0, 1.75)
    ax1.legend(frameon=False, fontsize=9, loc="upper center", ncol=2)
    ax1.set_title("скінченні множини — не н. н. знизу", fontsize=11)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-portmanteau",
    node=NODE,
    caption="Задача: δ_(1/n) → δ₀ на неперервних функціях (∫φ dδ_(1/n) = φ(1/n) → φ(0)). Для н. н. знизу f = χ_]0,1[ (відкрита множина) liminf ∫f dδ_(1/n) = 1 ≥ f(0) = 0 — нерівність, і вона строга. Для н. н. зверху g = χ_[−1,0] (замкнена) limsup ∫g dδ_(1/n) = 0 ≤ g(0) = 1. Це теорема портманто; вона випливає з теореми 39₂: н. н. знизу f — супремум неперервних мінорант.",
)
def task_portmanteau(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 4))
    for ax in (ax0, ax1):
        _spines(ax)
    x = np.linspace(-1.2, 1.2, 2401)
    f = S.indicator_open([(0.0, 1.0)], x)
    g = S.indicator_closed([(-1.0, 0.0)], x)
    ax0.plot(x, f, color=BLUE, lw=1.6, label=r"$f=\chi_{]0,1[}$ (н. н. знизу)")
    ax0.plot(x, g - 0.02, color=GREEN, lw=1.6, label=r"$g=\chi_{[-1,0]}$ (н. н. зверху)")
    ax0.plot([0], [0], "o", color=BLUE, mfc="white", ms=7)
    ax0.plot([0], [1 - 0.02], "o", color=GREEN, ms=7)
    for n in (2, 3, 5, 10, 20):
        ax0.axvline(1 / n, color=RUST, lw=0.8, alpha=0.6)
    ax0.text(0.55, 1.12, r"$\delta_{1/n}$", color=RUST, fontsize=12)
    ax0.set_ylim(-0.1, 1.6)
    ax0.legend(frameon=False, fontsize=9, loc="upper left", ncol=2)
    ns = np.arange(2, 40)
    ax1.plot(
        ns,
        S.dirac_integrals(lambda t: S.indicator_open([(0.0, 1.0)], t), 1 / ns),
        "o-",
        color=BLUE,
        ms=3,
        label=r"$\int f\,d\delta_{1/n}=1$",
    )
    ax1.plot(
        ns,
        S.dirac_integrals(lambda t: S.indicator_closed([(-1.0, 0.0)], t), 1 / ns) + 0.02,
        "s-",
        color=GREEN,
        ms=3,
        label=r"$\int g\,d\delta_{1/n}=0$",
    )
    ax1.axhline(0, color=BLUE, ls=":", lw=1.2)
    ax1.axhline(1, color=GREEN, ls=":", lw=1.2)
    ax1.text(30, 0.06, r"$f(0)=0$", color=BLUE)
    ax1.text(30, 0.9, r"$g(0)=1$", color=GREEN)
    ax1.set_xlabel("n")
    ax1.legend(frameon=False, fontsize=9, loc="center right")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-arc-mean",
    node=NODE,
    caption="Задача 7: середнє рівномірного руху по колу за час a — точка m(a) = (sin 2πa, 1 − cos 2πa)/(2πa) всередині диска, |m(a)| = |sin πa|/(πa). Ліворуч — траєкторія m(a), a ∈ (0, 3]: спіраль, що закручується до центру. Праворуч — |m(a)|: нулі в цілих a (повні оберти), строго менше 1 скрізь — наслідок 4 зі строгою опуклістю диска.",
)
def task_arc_mean(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12, 5))
    th = np.linspace(0, 2 * np.pi, 300)
    ax0.plot(np.cos(th), np.sin(th), color=GREY, lw=0.8)
    a = np.linspace(0.005, 3, 1500)
    m = np.array([S.arc_mean_exact(t) for t in a])
    ax0.scatter(m[:, 0], m[:, 1], c=a, cmap="viridis", s=2)
    for t in (0.25, 0.5, 1.0, 1.5):
        p = S.arc_mean_exact(t)
        ax0.plot(*p, "o", color=RUST, ms=5)
        ax0.text(p[0] + 0.03, p[1] + 0.03, f"a = {t}", fontsize=9, color=RUST)
    ax0.set_aspect("equal")
    ax0.axis("off")
    ax0.set_title("траєкторія середнього $m(a)$", fontsize=11)
    _spines(ax1)
    ax1.plot(
        a, np.linalg.norm(m, axis=1), color=BLUE, lw=1.6, label=r"$|m(a)|=|\sin\pi a|/(\pi a)$"
    )
    ax1.axhline(1, color=GREY, ls="--", lw=1)
    ax1.set_xlabel("a")
    ax1.set_ylim(0, 1.1)
    ax1.legend(frameon=False, fontsize=10)
    fig.tight_layout()
    return fig
