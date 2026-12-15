"""Гл. II §11 — повні метричні простори: послідовності Коші, неповні простори, продовження
рівномірно неперервних відображень, теорема Рісса; застосування й задачі."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Ellipse, Rectangle

from mathkit.core import compactness as CP
from mathkit.core import completeness as K
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.11"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


@figure(
    f"{NODE}-cauchy",
    node=NODE,
    caption="Послідовність Коші (II, 11; 1): для кожного ε знайдеться p, після якого всі члени лежать у смузі ширини ε, хоча її положення наперед невідоме. Тут x_n — часткові суми ряду Лейбніца 1 − 1/3 + 1/5 − … Праворуч — «діаметр хвоста» D_p = sup_{m,n≥p} |x_m − x_n|: він спадає до 0, а D_p ≤ ε дає номер p(ε). Границя (π/4) в означенні не потрібна — у цьому вся сила критерію.",
)
def cauchy(rng: np.random.Generator) -> plt.Figure:
    xs = np.cumsum([(-1) ** j / (2 * j + 1) for j in range(60)])
    diam = K.tail_diameters(list(xs))
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.3))
    ax = axs[0]
    ax.plot(range(60), xs, "o", color=BLUE, ms=3.5)
    eps = 0.04
    p = int(np.nonzero(diam <= eps)[0][0])
    ax.axvspan(p, 60, color=GOLD, alpha=0.12)
    ax.axhspan(xs[p:].min(), xs[p:].max(), xmin=p / 60, color=RUST, alpha=0.2)
    ax.axhline(math.pi / 4, color=FAINT, ls=":", lw=1)
    ax.text(p + 1, 0.9, f"$n \\geq p = {p}$: всі в смузі ширини $\\leq {eps}$", fontsize=9)
    ax.set(xlabel="$n$", ylabel="$x_n$", ylim=(0.6, 1.02))
    _spines(ax)
    ax = axs[1]
    ax.semilogy(range(59), diam[:59], color=RUST, lw=2)
    ax.axhline(eps, color=FAINT, ls="--", lw=1)
    ax.plot(p, diam[p], "o", color=RUST)
    ax.set(xlabel="$p$", ylabel="$D_p$", title="діаметр хвоста")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-landscape",
    node=NODE,
    caption="Повнота, локальна компактність і компактність (теорема 41 і зауваження 1°–4°). Компактні простори й скінченновимірні нормовані повні: в них замкнені кулі компактні. Але повнота — метрична властивість, а локальна компактність — топологічна. ]0, 1[ і ℝ з метрикою |arctg x − arctg y| гомеоморфні ℝ, локально компактні, але не повні. ℓ² і C[0, 1] повні, але не локально компактні (теорема Рісса). ℚ — ні те, ні те.",
)
def landscape(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10, 5.6))
    ax.add_patch(Ellipse((-1.1, 0), 4.6, 3.6, fc=BLUE, alpha=0.10, ec=BLUE, lw=1.5))
    ax.add_patch(Ellipse((1.1, 0), 4.6, 3.6, fc=RUST, alpha=0.10, ec=RUST, lw=1.5))
    ax.add_patch(Circle((0, -0.55), 0.62, fc=GREEN, alpha=0.18, ec=GREEN, lw=1.5))
    ax.text(-2.7, 1.45, "повні", color=BLUE, fontsize=13)
    ax.text(1.4, 1.45, "локально компактні", color=RUST, fontsize=13)
    ax.text(-0.35, -0.2, "компактні", color=GREEN, fontsize=10)
    ax.text(-0.42, -0.75, "$[0,1]$, $\\overline{\\mathbb{R}}$, $S^n$", fontsize=10)
    ax.text(-0.45, 0.55, "$\\mathbb{R}^n$, $\\mathbb{C}$", fontsize=11)
    ax.text(-0.5, 0.95, "(кулі компактні)", fontsize=8, color=INK)
    ax.text(-2.9, 0.2, "$\\ell^2$, $C[0,1]$, $L^p$", fontsize=11)
    ax.text(-2.9, -0.25, "(теорема Рісса)", fontsize=8)
    ax.text(-2.6, -0.8, "$\\mathbb{R} \\setminus \\mathbb{Q}$ з метрикою", fontsize=8)
    ax.text(-2.6, -1.05, "неперервних дробів", fontsize=8)
    ax.text(1.75, 0.35, "$]0,1[$", fontsize=11)
    ax.text(
        1.45, -0.15, "$(\\mathbb{R}, |\\mathrm{arctg}\\,x - \\mathrm{arctg}\\,y|)$", fontsize=10
    )
    ax.text(1.75, -0.65, "$\\mathbb{R}^2 \\setminus \\{0\\}$", fontsize=11)
    ax.text(3.6, -1.6, "$\\mathbb{Q}$, $C[0,1]$ з $\\|\\cdot\\|_1$", fontsize=11)
    ax.set(xlim=(-3.6, 5.2), ylim=(-2.0, 2.0), aspect="equal")
    ax.axis("off")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-extension",
    node=NODE,
    caption="Теорема 45 і дві її умови. Ліворуч: x ↦ 2^x на раціональних точках [0, 2] рівномірно неперервна (ліпшицева), F = ℝ повний — і продовження на ℝ існує й єдине. Саме так означують степінь з ірраціональним показником. У центрі: sin(1/x) на ]0, 1] неперервна, але не рівномірно — коливання біля 0 не мають границі, продовження в 0 немає (зауваження 2°). Праворуч: тотожне ℝ → ℝ, де область — ℝ з метрикою arctg (щільна в ℝ̄). Воно неперервне, але не рівномірно, і n → +∞ в ℝ̄, а f(n) = n не збігається в ℝ.",
)
def extension(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.2))
    ax = axs[0]
    x = np.linspace(0, 2, 400)
    ax.plot(x, 2**x, color=FAINT, lw=1.2)
    q = [float(t) for t in K.dyadics(4)]
    ax.plot(
        q, [2**t for t in q], "o", color=BLUE, ms=3.5, label="значення на $\\mathbb{Q}$ (діадичні)"
    )
    ax.plot(
        math.sqrt(2), 2 ** math.sqrt(2), "*", color=RUST, ms=12, label="$2^{\\sqrt{2}}$ — границя"
    )
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    ax.set(title="рівномірно неперервна: продовжується")
    _spines(ax)
    ax = axs[1]
    x = np.linspace(0.004, 1, 6000)
    ax.plot(x, np.sin(1 / x), color=BLUE, lw=0.7)
    ax.axvline(0, color=RUST, lw=2)
    ax.text(0.03, -1.35, "значення в 0 — ?", color=RUST)
    ax.set(ylim=(-1.5, 1.3), title="$\\sin(1/x)$: лише неперервна")
    _spines(ax)
    ax = axs[2]
    th = np.linspace(-1.5, 1.5, 400)
    ax.plot(th, np.tan(th), color=BLUE, lw=2)
    ns = np.arange(1, 12)
    ax.plot(np.arctan(ns), ns, "o", color=RUST, ms=4)
    ax.axvline(math.pi / 2, color=FAINT, ls=":")
    ax.text(math.pi / 2 - 0.5, -12, "$+\\infty \\in \\overline{\\mathbb{R}}$", fontsize=9)
    ax.set(
        xlabel="$\\mathrm{arctg}\\,x$ (координата в $\\overline{\\mathbb{R}}$)",
        ylabel="$f(x) = x$",
        ylim=(-14, 14),
        title="$\\overline{\\mathbb{R}} \\to \\mathbb{R}$: продовження немає",
    )
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-extension-anim",
    node=NODE,
    kind="webp",
    fps=2,
    caption="Продовження за неперервністю (теорема 45) крок за кроком. Функцію 2^x спершу знаємо лише в діадичних точках k/2^ℓ (корені з 2 і степені). Ці точки щільні в [0, 2], функція на них рівномірно неперервна, тож значення в будь-якій точці — границя значень у діадичних точках, що до неї прямують. Із ростом ℓ графік «заповнюється», і продовження єдине.",
)
def extension_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(7, 4.2))
    pts = ax.plot([], [], "o", color=BLUE, ms=3)[0]
    star = ax.plot([], [], "*", color=RUST, ms=12)[0]
    txt = ax.text(0.05, 3.6, "")
    ax.set(xlim=(-0.05, 2.05), ylim=(0.8, 4.2), xlabel="$x$", ylabel="$2^x$")
    _spines(ax)
    levels = list(range(0, 9))

    def update(i):
        q = [float(t) for t in K.dyadics(levels[i])]
        pts.set_data(q, [2**t for t in q])
        pts.set_markersize(max(1.0, 5 - 0.5 * levels[i]))
        best = min(q, key=lambda t: abs(t - math.sqrt(2)))
        star.set_data([best], [2**best])
        txt.set_text(
            f"$\\ell = {levels[i]}$: {len(q)} точок, найближча до $\\sqrt{{2}}$: {best:.5f}"
        )
        return pts, star, txt

    return FuncAnimation(fig, update, frames=len(levels), blit=False)


@figure(
    f"{NODE}-riesz",
    node=NODE,
    caption="Теорема Рісса (45₂): нормований простір локально компактний ⇔ скінченновимірний. Ліворуч: одиничну кулю ℝ² (тут у нормі ‖·‖₂) покриває скінченна кількість куль радіуса 1/2 — жадібна ε-сітка з §02.07. Праворуч: у C[0, 1] з нормою sup «шатра» φ_k з неперетинними носіями мають норму 1 і ‖φ_j − φ_k‖ = 1. Це нескінченна множина в одиничній кулі без жодної збіжної підпослідовності, тож куля некомпактна.",
)
def riesz(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.6))
    ax = axs[0]
    cloud = rng.uniform(-1, 1, size=(4000, 2))
    cloud = cloud[np.linalg.norm(cloud, axis=1) <= 1]
    net = CP.greedy_net(cloud, 0.5)
    ax.add_patch(Circle((0, 0), 1, fc=BLUE, alpha=0.08, ec=BLUE, lw=1.5))
    for c in net:
        ax.add_patch(Circle(c, 0.5, fc="none", ec=RUST, lw=0.8, alpha=0.7))
    ax.plot(net[:, 0], net[:, 1], "o", color=RUST, ms=3)
    ax.set(
        xlim=(-1.6, 1.6),
        ylim=(-1.6, 1.6),
        aspect="equal",
        title=f"$\\mathbb{{R}}^2$: {len(net)} куль радіуса $1/2$",
    )
    _spines(ax)
    ax = axs[1]
    x = np.linspace(0, 1, 4000)
    for k, col in zip(range(6), (BLUE, RUST, GREEN, PURPLE, GOLD, BLUE), strict=True):
        ax.plot(x, K.tent(k, x), color=col, lw=1.6)
        ax.text(0.75 * 2.0**-k, 1.04, f"$\\varphi_{k}$", color=col, fontsize=9, ha="center")
    ax.set(
        xlabel="$x$",
        ylim=(-0.05, 1.15),
        title="$C[0,1]$: $\\|\\varphi_j - \\varphi_k\\|_\\infty = 1$",
    )
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-heron",
    node=NODE,
    caption="Задача 1: метод Герона x_{n+1} = (x_n + 2/x_n)/2 з x₀ = 2 дає раціональні 3/2, 17/12, 577/408, … Вони задовольняють p² − 2q² = 1, тож x_n − √2 < 1/(2√2 q²). Ліворуч: члени на прямій — послідовність Коші в ℚ, що «прямує» в дірку √2 ∉ ℚ. Праворуч: похибка падає квадратично, кількість правильних знаків подвоюється на кожному кроці.",
)
def heron(rng: np.random.Generator) -> plt.Figure:
    xs = K.heron(5)
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    ax = axs[0]
    ax.axhline(math.sqrt(2), color=RUST, ls="--", lw=1)
    ax.text(3.3, math.sqrt(2) - 0.07, "$\\sqrt{2} \\notin \\mathbb{Q}$", color=RUST)
    for k, x in enumerate(xs[:5]):
        ax.plot(k, float(x), "o", color=BLUE, ms=6)
        ax.text(
            k + 0.08, float(x) + 0.03, f"${x.numerator}/{x.denominator}$", fontsize=9, color=BLUE
        )
    ax.set(xlabel="$n$", ylabel="$x_n$", xlim=(-0.3, 5.2), ylim=(1.3, 2.1), xticks=range(5))
    _spines(ax)
    ax = axs[1]
    # точна похибка з тотожності Пелля: x − √2 = (x² − 2)/(x + √2) = 1/(q²(x + √2))
    errs = [float(xs[0]) - math.sqrt(2)] + [
        1 / (x.denominator**2 * (float(x) + math.sqrt(2))) for x in xs[1:]
    ]
    qs = [x.denominator for x in xs]
    ax.semilogy(range(len(xs)), errs, "o-", color=BLUE, label="$x_n - \\sqrt{2}$")
    ax.semilogy(
        range(1, len(xs)),
        [1 / (2 * math.sqrt(2) * q * q) for q in qs[1:]],
        "s--",
        color=RUST,
        ms=4,
        label="$1/(2\\sqrt{2}\\,q_n^2)$",
    )
    ax.set(xlabel="$n$", title="квадратична збіжність")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-ramps",
    node=NODE,
    caption="Задача 2: (C[0, 1], ‖·‖₁) неповний. Рампи f_n (від 0 до 1 на відрізку довжини 1/n навколо 1/2) утворюють послідовність Коші в L¹: ‖f_n − f_m‖₁ = |1/(4n) − 1/(4m)|. Але в L¹ вони прямують до сходинки — розривної функції, якої в C[0, 1] немає. У sup-нормі та сама послідовність не Коші (‖f_n − f_{2n}‖_∞ = 1/4), і це узгоджується з повнотою (C[0, 1], ‖·‖_∞). Поповнення (C[0, 1], ‖·‖₁) — це L¹[0, 1].",
)
def ramps(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    ax = axs[0]
    x = np.linspace(0, 1, 2000)
    for n, col in zip((1, 2, 4, 16), (FAINT, BLUE, GREEN, RUST), strict=True):
        ax.plot(x, K.ramp(n, x), color=col, lw=1.8, label=f"$f_{{{n}}}$")
    ax.plot([0, 0.5], [0, 0], color=INK, lw=1, ls=":")
    ax.plot([0.5, 1], [1, 1], color=INK, lw=1, ls=":", label="сходинка (границя в $L^1$)")
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    _spines(ax)
    ax = axs[1]
    ns = np.arange(1, 60)
    ax.semilogy(
        ns,
        [K.ramp_l1(n, 2 * n) for n in ns],
        color=BLUE,
        lw=2,
        label="$\\|f_n - f_{2n}\\|_1 = 1/(8n)$",
    )
    ax.semilogy(
        ns,
        [K.ramp_sup(n, 2 * n) for n in ns],
        color=RUST,
        lw=2,
        label="$\\|f_n - f_{2n}\\|_\\infty = 1/4$",
    )
    ax.set(xlabel="$n$")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-arctan-metric",
    node=NODE,
    caption="Задача 3: ℝ з метрикою d(x, y) = |arctg x − arctg y| (теорема 38). Ліворуч: цілі числа n переходять у точки arctg n, що накопичуються біля π/2. Це послідовність Коші (d(m, n) ≤ ε при m, n ≥ ⌈ctg ε⌉), але в ℝ границі немає — вона «пішла» в +∞ ∈ ℝ̄. Праворуч — зауваження 1° до теореми 41: замкнена куля B(10; 0,2) в цій метриці — промінь [3,24; +∞[, некомпактний, а при ρ ≥ π/2 куля навколо 0 — уся ℝ.",
)
def arctan_metric(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    ax = axs[0]
    ns = np.arange(0, 40)
    ax.plot(ns, np.arctan(ns), "o", color=BLUE, ms=3.5)
    ax.axhline(math.pi / 2, color=RUST, ls="--", lw=1)
    ax.text(
        25,
        math.pi / 2 + 0.04,
        "$\\pi/2$ — образ $+\\infty$, не точка $\\mathbb{R}$",
        color=RUST,
        fontsize=9,
    )
    ax.set(xlabel="$n$", ylabel="$\\mathrm{arctg}\\,n$", ylim=(0, 1.8))
    _spines(ax)
    ax = axs[1]
    lo, _hi = K.arctan_ball(10, 0.2)
    xs = np.linspace(-20, 60, 2000)
    ax.plot(xs, np.arctan(xs), color=FAINT, lw=1.5)
    ax.add_patch(Rectangle((lo, -1.7), 60 - lo, 3.4, fc=GOLD, alpha=0.18))
    ax.axhspan(math.atan(10) - 0.2, math.pi / 2, color=RUST, alpha=0.12)
    ax.plot(10, math.atan(10), "o", color=RUST)
    ax.text(lo + 1, -1.2, f"$B(10;\\,0.2) = [{lo:.2f}; +\\infty[$", fontsize=10)
    ax.set(xlim=(-20, 60), ylim=(-1.7, 1.7), xlabel="$x$", ylabel="$\\mathrm{arctg}\\,x$")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-power-extension",
    node=NODE,
    caption="Задача 4: 2^{√2} як границя 2^{p/q} по підхідних дробах √2 (1, 3/2, 7/5, 17/12, …). На [1, 2] функція x ↦ 2^x ліпшицева зі сталою L = 4 ln 2 ≈ 2,77, тож |2^{p/q} − 2^{√2}| ≤ L·|p/q − √2|. Праворуч — фактична похибка (сині) під цією оцінкою (руді). Підхідні дроби дають |p/q − √2| < 1/q², тож похибка спадає як 1/q².",
)
def power_extension(rng: np.random.Generator) -> plt.Figure:
    conv = K.sqrt2_convergents(10)
    vals = [K.power_on_rationals(q) for q in conv]
    target = 2 ** math.sqrt(2)
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    ax = axs[0]
    x = np.linspace(0.9, 1.6, 300)
    ax.plot(x, 2**x, color=FAINT, lw=1.2)
    ax.plot([float(q) for q in conv[:6]], vals[:6], "o", color=BLUE)
    for q, v in list(zip(conv, vals, strict=True))[:4]:
        ax.text(
            float(q) + 0.01, v - 0.1, f"${q.numerator}/{q.denominator}$", fontsize=9, color=BLUE
        )
    ax.plot(math.sqrt(2), target, "*", color=RUST, ms=13)
    ax.set(xlabel="$x$", ylabel="$2^x$")
    _spines(ax)
    ax = axs[1]
    lip = K.power_lipschitz(1, 2)
    k = np.arange(len(conv))
    ax.semilogy(
        k, [abs(v - target) for v in vals], "o-", color=BLUE, label="$|2^{p/q} - 2^{\\sqrt{2}}|$"
    )
    ax.semilogy(
        k,
        [lip * abs(float(q) - math.sqrt(2)) for q in conv],
        "s--",
        color=RUST,
        ms=4,
        label="$L\\,|p/q - \\sqrt{2}|$",
    )
    ax.set(xlabel="номер підхідного дробу")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-lp-basis",
    node=NODE,
    caption="Задача 5: у ℓ^p вектори e_n = (0, …, 0, 1, 0, …) лежать на одиничній сфері й попарно віддалені на 2^{1/p} (ліворуч: від 2 при p = 1 до 1 при p = ∞). Нескінченна 1-розріджена множина в кулі — отже, жодна підпослідовність не Коші, і куля некомпактна. Праворуч: у ℝⁿ з нормою ‖·‖_∞ таких ε-розріджених точок у кулі скінченно багато, (⌊2/ε⌋ + 1)ⁿ, але це число росте експоненційно з n — «прокляття вимірності».",
)
def lp_basis(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    ax = axs[0]
    ps = np.linspace(1, 12, 300)
    ax.plot(ps, [K.lp_basis_distance(p) for p in ps], color=BLUE, lw=2)
    ax.axhline(1, color=FAINT, ls=":")
    for p in (1, 2, 4):
        ax.plot(p, K.lp_basis_distance(p), "o", color=RUST)
        ax.text(
            p + 0.2,
            K.lp_basis_distance(p) + 0.03,
            f"$p = {p}$: ${K.lp_basis_distance(p):.3f}$",
            fontsize=9,
        )
    ax.set(xlabel="$p$", ylabel="$\\|e_n - e_m\\|_p$", ylim=(0.9, 2.1))
    _spines(ax)
    ax = axs[1]
    dims = np.arange(1, 21)
    for eps, col in ((1.0, BLUE), (0.5, GREEN), (0.25, RUST)):
        ax.semilogy(
            dims,
            [K.separated_in_cube(int(n), eps) for n in dims],
            "o-",
            color=col,
            ms=3,
            label=f"$\\varepsilon = {eps}$",
        )
    ax.set(xlabel="вимірність $n$", ylabel="кількість точок")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig
