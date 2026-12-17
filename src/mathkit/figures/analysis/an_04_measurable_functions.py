"""Гл. IV §3 Шварца, частина 2 — нуль-множини, «майже всюди», вимірні й етажні функції:
«чортові сходи» (функція розподілу сингулярної міри), щільна
відкрита множина малої міри (анімація), Томе проти Діріхле, сендвіч (IV, 3; 13), побудова
теореми 23₂ (анімація); задачі: квантування, канторів розподіл, ReLU′(0)."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import cardinality as C
from mathkit.core import logic as L
from mathkit.core import measurable as F
from mathkit.core import measure_sets as M
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.03"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


@figure(
    f"{NODE}-devil-staircase",
    node=NODE,
    caption="Канторова міра — рівномірний розподіл на адресах (кожен біт 0/2 з імовірністю ½). Її функція розподілу — «чортові сходи» Кантора (синя). Вона неперервна (атомів немає), стала на кожному викинутому інтервалі (густини немає: похідна 0 майже всюди), але зростає від 0 до 1. Така міра сингулярна: зосереджена на нуль-множині E. Гістограма вибірки (сіра) показує, що маса живе лише на E.",
)
def devil_staircase(rng: np.random.Generator) -> plt.Figure:
    xs = np.linspace(0, 1, 3000)
    c = [C.cantor_function(x) for x in xs]
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 4.6))
    ax0.plot(xs, c, color=BLUE, lw=1.8)
    for a, b in [(1 / 3, 2 / 3), (1 / 9, 2 / 9), (7 / 9, 8 / 9)]:
        ax0.axvspan(a, b, color=GOLD, alpha=0.15, lw=0)
    ax0.set_title("функція Кантора: неперервна, $F'=0$ м.в., $F(1)-F(0)=1$", fontsize=11)
    _spines(ax0)
    sample = F.cantor_sample(rng, 60_000)
    ax1.hist(sample, bins=729, color=GREY, lw=0)
    ax1.set_title("гістограма вибірки з канторової міри (729 кошиків)", fontsize=11)
    ax1.set_yticks([])
    _spines(ax1)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-dense-null",
    node=NODE,
    kind="webp",
    fps=2,
    caption="Приклад на с. 508. Навколо кожного раціонального aₙ (перші 120) — інтервал радіуса εcₙ, cₙ = 2⁻ⁿ/⁴. Об'єднання E_ε відкрите й щільне, а його міра не перевищує 2εΣcₙ. При ε → 0 міра прямує до нуля. Перетин E = ∩ E_ε — нуль-множина, яка містить усі раціональні числа. Шварц пропонує читачеві довести, що вона має потужність континууму (вправа 3).",
)
def dense_null(rng: np.random.Generator) -> FuncAnimation:
    qs = [float(q) for q in M.rationals(120)]
    cs = [2.0 ** (-n / 4) for n in range(120)]
    epss = [0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.002]
    fig, ax = plt.subplots(figsize=(10, 3.4))

    def draw(k):
        ax.clear()
        eps = epss[k]
        cover = M.merge_intervals(F.dense_null_cover(qs, cs, eps))
        for a, b in cover:
            ax.axvspan(max(a, 0), min(b, 1), color=BLUE, alpha=0.55, lw=0)
        ax.scatter(qs, np.zeros(len(qs)), s=6, color=INK, zorder=3)
        meas = sum(min(b, 1) - max(a, 0) for a, b in cover if b > 0 and a < 1)
        ax.set_title(
            rf"$\varepsilon={eps}$: $\mu(E_\varepsilon\cap[0,1])={meas:.3f}$, межа $2\varepsilon\sum c_n={2 * eps * sum(cs):.3f}$",
            fontsize=12,
        )
        ax.set_xlim(0, 1)
        ax.set_ylim(-0.5, 0.5)
        ax.set_yticks([])
        ax.spines[["top", "right", "left"]].set_visible(False)

    return FuncAnimation(fig, draw, frames=len(epss))


@figure(
    f"{NODE}-thomae-dirichlet",
    node=NODE,
    caption="Дві функції, рівні нулю майже всюди. Зліва функція Томе: 1/q у p/q, 0 в ірраціональних. Вона розривна в кожній раціональній точці й неперервна в кожній ірраціональній: множина розривів — нуль-множина, тож функція «майже всюди неперервна» (с. 509) і інтегровна за Ріманом. Справа функція Діріхле 1_ℚ: теж 0 майже всюди, але розривна в усіх точках. «Майже всюди дорівнює неперервній» не те саме, що «майже всюди неперервна».",
)
def thomae_dirichlet(rng: np.random.Generator) -> plt.Figure:
    pts = L.thomae_bad_points(1 / 41)
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 4.4))
    ax0.scatter([float(p) for p in pts], [float(L.thomae(p)) for p in pts], s=8, color=BLUE)
    ax0.axhline(0, color=RUST, lw=2)
    ax0.set_title(r"Томе: розриви — лише $\mathbb{Q}$ (міра 0)", fontsize=12)
    ax0.set_ylim(-0.05, 1.05)
    _spines(ax0)
    qs = [float(q) for q in M.rationals(400)]
    ax1.scatter(qs, np.ones(len(qs)), s=4, color=BLUE)
    ax1.axhline(0, color=RUST, lw=2)
    ax1.set_title(r"Діріхле $\mathbf{1}_{\mathbb{Q}}$: розриви — усюди", fontsize=12)
    ax1.set_ylim(-0.05, 1.15)
    _spines(ax1)
    for ax in (ax0, ax1):
        ax.text(
            0.5,
            0.75,
            "руда лінія: значення 0 в ірраціональних (повна міра)",
            color=RUST,
            ha="center",
            fontsize=9.5,
        )
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-sandwich",
    node=NODE,
    caption="Формула (IV, 3; 13): fₙ(x) = x + 1/n → f(x) = x, B = ]0, 1[. Смуги — множини 𝒜ₘ = ∩_{n≥m} fₙ⁻¹(B) = [0, 1 − 1/m[ для m = 1, 2, 4, 8, 32. Вони зростають до 𝒜 = [0, 1[. Маємо f⁻¹(B) = ]0, 1[ ⊂ 𝒜 ⊂ [0, 1] = f⁻¹(B̄), обидва включення строгі. Вимірна 𝒜 затиснута між прообразами відкритої множини та її замикання — так і доводять, що границя вимірних функцій вимірна.",
)
def sandwich(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10.5, 4.4))
    ms = [1, 2, 4, 8, 32]
    cols = plt.cm.Blues(np.linspace(0.35, 0.95, len(ms)))
    for i, (m, c) in enumerate(zip(ms, cols, strict=True)):
        ax.plot([0, 1 - 1 / m], [i, i], color=c, lw=7, solid_capstyle="butt")
        ax.scatter([0], [i], color=c, s=40, zorder=3)
        ax.scatter([1 - 1 / m], [i], facecolor="white", edgecolor=c, s=40, zorder=3)
        ax.text(1.08, i, rf"$\mathscr{{A}}_{{{m}}}=[0,{1 - 1 / m:.3g}[$", va="center", fontsize=10)
    y = len(ms) + 0.3
    ax.plot([0, 1], [y, y], color=GREEN, lw=4)
    ax.scatter([0, 1], [y, y], facecolor="white", edgecolor=GREEN, s=40, zorder=3)
    ax.text(1.08, y, r"$f^{-1}(B)=]0,1[$", va="center", color=GREEN, fontsize=10)
    ax.plot([0, 1], [-1, -1], color=RUST, lw=4)
    ax.scatter([0, 1], [-1, -1], color=RUST, s=40, zorder=3)
    ax.text(1.08, -1, r"$f^{-1}(\bar B)=[0,1]$", va="center", color=RUST, fontsize=10)
    ax.set_xlim(-0.1, 1.45)
    ax.set_yticks([])
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.set_title(
        r"$f^{-1}(B)\subset\mathscr{A}=\bigcup_m\mathscr{A}_m\subset f^{-1}(\bar B)$", fontsize=13
    )
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-step-approx",
    node=NODE,
    kind="webp",
    fps=1,
    caption="Побудова з теореми 23₂ для f(x) = (sin x + 1)/2. Щільна послідовність a₀, a₁, … (точки ван дер Корпута) задає кулі B(a_k, ε). Їх «диз'юнктизовано»: C_{k,ε} = B(a_k, ε) мінус попередні кулі. Етажна функція fₙ дорівнює a_k на D_{k,ε} = f⁻¹(C_{k,ε}). Справа — горизонтальні смуги C_{k,ε} на осі значень, зліва — fₙ (руда) поверх f (синя). При ε = 2⁻ⁿ → 0 маємо |f − fₙ| < ε: етажні функції збігаються до f.",
)
def step_approx(rng: np.random.Generator) -> FuncAnimation:
    centres = F.van_der_corput(64)
    xs = np.linspace(0, 2 * np.pi, 700)
    f = lambda x: (np.sin(x) + 1) / 2  # noqa: E731
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12, 4.4), width_ratios=[3, 1], sharey=True)

    def draw(k):
        ax0.clear()
        ax1.clear()
        eps = 2.0 ** -(k + 1)
        g = F.step_approx(f, centres, eps, 63, default=0.0)
        ax0.plot(xs, f(xs), color=BLUE, lw=2)
        ax0.plot(xs, g(xs), color=RUST, lw=1.5, drawstyle="steps-mid")
        ax0.set_title(
            rf"$\varepsilon=2^{{-{k + 1}}}$: $\max|f-f_n|={np.abs(g(xs) - f(xs)).max():.3f}$",
            fontsize=12,
        )
        used = sorted({F.ball_index(float(v), centres, eps) for v in f(xs)})
        for i, idx in enumerate(used):
            a = centres[idx]
            ys = np.linspace(0, 1, 801)
            band = [y for y in ys if F.ball_index(y, centres, eps) == idx]
            if band:
                ax1.axhspan(min(band), max(band), color=PALETTE[i % 5], alpha=0.35, lw=0)
            ax1.scatter([0.5], [a], color=INK, s=10)
        ax1.set_title(r"смуги $C_{k,\varepsilon}$ і центри $a_k$", fontsize=11)
        ax1.set_xticks([])
        ax0.set_ylim(-0.05, 1.05)
        _spines(ax0)
        _spines(ax1)

    return FuncAnimation(fig, draw, frames=6)


@figure(
    f"{NODE}-task-quantize",
    node=NODE,
    caption="Задача 1. Квантування сигналу — етажна функція. Згори: сигнал s(t) (синій) і його 3-бітне рівномірне квантування (руде, 8 рівнів, крок Δ = 1/8 на [−½, ½]). Знизу: похибка лежить у [−Δ/2, Δ/2]. Квантована функція має скінченну кількість значень на вимірних множинах {t : Q(s(t)) = qₖ} — це μ-етажна функція. При збільшенні числа бітів вона збігається до s рівномірно (зауваження 4°: значення в компакті).",
)
def task_quantize(rng: np.random.Generator) -> plt.Figure:
    t = np.linspace(0, 1, 2000)
    s = 0.35 * np.sin(2 * np.pi * 3 * t) + 0.12 * np.sin(2 * np.pi * 11 * t)
    delta = 1 / 8
    q = (np.floor(s / delta) + 0.5) * delta
    fig, (ax0, ax1) = plt.subplots(2, 1, figsize=(11, 5.4), sharex=True, height_ratios=[2, 1])
    ax0.plot(t, s, color=BLUE, lw=1.6)
    ax0.plot(t, q, color=RUST, lw=1.4, drawstyle="steps-post")
    for lev in np.arange(-0.5, 0.5 + 1e-9, delta):
        ax0.axhline(lev, color=GREY, lw=0.5)
    ax0.set_title(
        r"3 біти: $Q(s)=(\lfloor s/\Delta\rfloor+1/2)\,\Delta$, $\Delta=1/8$", fontsize=12
    )
    ax1.plot(t, s - q, color=PURPLE, lw=1)
    ax1.axhline(delta / 2, color=GREY, ls="--")
    ax1.axhline(-delta / 2, color=GREY, ls="--")
    ax1.set_title(r"похибка $s-Q(s)\in[-\Delta/2,\Delta/2]$", fontsize=11)
    for ax in (ax0, ax1):
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-relu",
    node=NODE,
    caption="Задача 3. Похідна ReLU у нулі не визначена, і autodiff бере конвенцію ReLU′(0) = c (часто c = 0). Зліва вхід X ~ N(0, 1): {X = 0} — нуль-множина, тож E[ReLU′(X)] = ½ при будь-якому c (стовпчики однакові). Справа вхід — вихід попереднього ReLU із dropout, і P(X = 0) = 0,6: атом у нулі. Тоді E[ReLU′(X)] = 0,4 + 0,6c залежить від конвенції. «Майже всюди» залежить від міри.",
)
def task_relu(rng: np.random.Generator) -> plt.Figure:
    cs = [0.0, 0.5, 1.0]
    x1 = rng.normal(size=200_000)
    x2 = np.where(rng.random(200_000) < 0.6, 0.0, np.abs(rng.normal(size=200_000)))
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
    for ax, x, title in ((axes[0], x1, r"$X\sim N(0,1)$"), (axes[1], x2, r"$P(X=0)=0{,}6$")):
        vals = [np.mean(np.where(x > 0, 1.0, np.where(x < 0, 0.0, c))) for c in cs]
        ax.bar([str(c) for c in cs], vals, color=[BLUE, GREEN, RUST])
        for i, v in enumerate(vals):
            ax.text(i, v + 0.02, f"{v:.3f}", ha="center", fontsize=11)
        ax.set_xlabel(r"конвенція $c=\mathrm{ReLU}'(0)$")
        ax.set_title(title + r": $E[\mathrm{ReLU}'(X)]$", fontsize=12)
        ax.set_ylim(0, 1.1)
        _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-cantor-moments",
    node=NODE,
    caption="Задача 2. Самоподібність канторової міри: X = Y/3 або 2/3 + Y/3 з імовірністю ½, де Y має той самий розподіл. Звідси E X = ½ і Var X = 1/8. Криві — вибіркові середнє й дисперсія за N точками (log-шкала): вони прямують до ½ (синя пунктирна) і 1/8 (руда пунктирна). Похибка ~ N^{-1/2}, як для будь-якого розподілу зі скінченною дисперсією, хоча густини немає.",
)
def task_cantor_moments(rng: np.random.Generator) -> plt.Figure:
    x = F.cantor_sample(rng, 100_000)
    ns = np.unique(np.logspace(1, 5, 60).astype(int))
    means = [x[:n].mean() for n in ns]
    vars_ = [x[:n].var() for n in ns]
    fig, ax = plt.subplots(figsize=(10, 4.2))
    ax.semilogx(ns, means, color=BLUE, lw=1.8, label="вибіркове середнє")
    ax.semilogx(ns, vars_, color=RUST, lw=1.8, label="вибіркова дисперсія")
    ax.axhline(0.5, color=BLUE, ls="--", lw=1)
    ax.axhline(1 / 8, color=RUST, ls="--", lw=1)
    ax.set_xlabel("$N$")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig
