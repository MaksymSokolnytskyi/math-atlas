"""Гл. IV §3 Шварца, частина 1 — міра множин: зовнішня міра відкритої множини (sup зсередини)
і внутрішня міра компакта (inf ззовні), підадитивність через розбиття одиниці (анімація),
покриття раціональних чисел, псевдовимірність (O ⊃ A ⊃ K), неперервність міри та її межі,
орбіти ірраціонального повороту (Віталі), ієрархія класів множин, σ-алгебра як булева решітка;
задачі: функція розподілу з атомами, фільтрація, вікна детектора."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import FancyBboxPatch

from mathkit.core import measure_sets as M
from mathkit.core import radon as R
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.04.03"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _stems(ax, xs, hs, color, lw=1.8, ms=5):
    for x, h in zip(xs, hs, strict=True):
        ax.plot([x, x], [0, h], color=color, lw=lw)
    ax.scatter(xs, hs, color=color, s=ms**2, zorder=4)


def _p(x):
    return 0.6 + 0.4 * np.sin(3 * np.asarray(x))


@figure(
    f"{NODE}-outer-inner",
    node=NODE,
    caption="Означення на с. 490 і 492 для μ = p dx + δ₀ + δ₁ (атоми — стовпчики). Зліва μ*(]0, 1[) = sup μ(φ) по 0 ≤ φ ≤ 1 з носієм у ]0, 1[: плато розширюються зсередини, μ(φ) зростає до ∫₀¹ p, але атоми на кінцях не потрапляють ніколи, бо φ(0) = φ(1) = 0. Справа μ_*([0, 1]) = inf μ(φ) по φ ≥ 1 в околі [0, 1]: плато стискаються ззовні, μ(φ) спадає до ∫₀¹ p + 2. Кінці відкритої множини «не її», кінці компакта — «його».",
)
def outer_inner(rng: np.random.Generator) -> plt.Figure:
    mu = R.lebesgue(_p) + R.dirac(0.0) + R.dirac(1.0)
    deltas = [0.12, 0.06, 0.025, 0.008]
    x = np.linspace(-0.45, 1.45, 1500)
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.6), sharey=True)
    shades = [GREY, "#8fb0cf", "#4f81b0", BLUE]
    out = M.outer_open(mu, [(0, 1)])
    inn = M.inner_compact(mu, [(0, 1)])
    for ax, make, approx, target, title in (
        (axes[0], M.inside_plateau, M.outer_open_approx, out, r"$\mu^*(]0,1[)$"),
        (axes[1], M.outside_plateau, M.inner_compact_approx, inn, r"$\mu_*([0,1])$"),
    ):
        vals = approx(mu, 0.0, 1.0, deltas)
        ax.fill_between(x, _p(x) * ((x >= 0) & (x <= 1)), color=GOLD, alpha=0.18, lw=0)
        ax.plot(x, _p(x), color=GOLD, lw=1, alpha=0.7, label=r"густина $p$")
        for d, v, c in zip(deltas, vals, shades, strict=True):
            phi = make(0.0, 1.0, d)
            ax.plot(x, phi(x), color=c, lw=1.8, label=rf"$\delta={d}$: $\mu(\varphi)={v:.3f}$")
        _stems(ax, [0.0, 1.0], [1.25, 1.25], RUST)
        ax.set_title(rf"{title} $={target:.3f}$", fontsize=13)
        ax.legend(frameon=False, fontsize=8.5, loc="lower center")
        ax.set_ylim(-0.05, 1.4)
        ax.set_xticks([0, 1])
        _spines(ax)
    axes[0].text(0.5, 1.3, "атоми на кінцях не видно", ha="center", color=RUST, fontsize=10)
    axes[1].text(0.5, 1.3, "атоми на кінцях враховано", ha="center", color=RUST, fontsize=10)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-subadditivity",
    node=NODE,
    kind="webp",
    fps=1,
    caption="Доведення (IV, 3; 2)–(IV, 3; 3). Кадр 1: φ (сіра) з компактним носієм K ⊂ O = ∪ Oᵢ; три відкриті проміжки Oᵢ покривають K. Кадр 2: розбиття одиниці αᵢ на K, підпорядковане покриттю (носій αᵢ — в Oᵢ). Кадр 3: φ = Σ αᵢφ — шматки складено «стосом». Кадр 4: кожен шматок αᵢφ — допустима функція для μ*(Oᵢ), тож μ(αᵢφ) ≤ μ*(Oᵢ). Звідси μ(φ) ≤ Σ μ*(Oᵢ), а sup по φ дає μ*(O) ≤ Σ μ*(Oₙ).",
)
def subadditivity(rng: np.random.Generator) -> FuncAnimation:
    x = np.linspace(-0.3, 1.3, 1600)
    phi = R.plateau(0.0, 1.0, 0.25)
    cover = [(-0.12, 0.45), (0.3, 0.78), (0.62, 1.12)]
    cols = [BLUE, GREEN, PURPLE]
    parts = M.subadditivity_split(phi, cover, x)
    alphas = M.subadditivity_split(lambda t: np.ones_like(t), cover, x)
    mu = R.lebesgue(_p)
    fig, ax = plt.subplots(figsize=(9.5, 4.4))

    def draw(k):
        ax.clear()
        ax.fill_between(x, phi(x), color=GREY, alpha=0.35, lw=0, label=r"$\varphi$")
        for i, ((a, b), c) in enumerate(zip(cover, cols, strict=True)):
            ax.plot([a, b], [-0.08 - 0.06 * i] * 2, color=c, lw=4, solid_capstyle="butt")
            ax.text(b + 0.01, -0.08 - 0.06 * i, rf"$O_{i + 1}$", color=c, va="center", fontsize=10)
        if k == 1:
            for al, c in zip(alphas, cols, strict=True):
                ax.plot(x, al, color=c, lw=2)
            ax.set_title(r"розбиття одиниці $\alpha_i$, $\mathrm{supp}\,\alpha_i\subset O_i$")
        elif k >= 2:
            base = np.zeros_like(x)
            for i, (pt, c) in enumerate(zip(parts, cols, strict=True)):
                ax.fill_between(x, base, base + pt, color=c, alpha=0.55, lw=0)
                if k == 3:
                    val = float(np.trapezoid(_p(x) * pt, x))
                    bound = M.outer_open(mu, [cover[i]])
                    ax.text(
                        0.98,
                        0.97 - 0.09 * i,
                        rf"$\mu(\alpha_{i + 1}\varphi)={val:.3f}\leq\mu^*(O_{i + 1})={bound:.3f}$",
                        color=c,
                        fontsize=10,
                        ha="right",
                        va="top",
                        transform=ax.transAxes,
                    )
                base = base + pt
            ax.set_title(
                r"$\varphi=\sum\alpha_i\varphi$" if k == 2 else r"$\mu(\varphi)\leq\sum\mu^*(O_i)$"
            )
        else:
            ax.set_title(
                r"$\varphi\in\mathscr{C}(X)$, $0\leq\varphi\leq1$, $K=\mathrm{supp}\,\varphi\subset\bigcup O_i$"
            )
        ax.set_ylim(-0.3, 1.3)
        ax.set_xlim(-0.3, 1.3)
        _spines(ax)

    return FuncAnimation(fig, draw, frames=4)


@figure(
    f"{NODE}-rational-cover",
    node=NODE,
    caption="Зовнішня міра зліченної множини — нуль (IV, 3; 6). Згори: перші 40 раціональних чисел з [0, 1] накрито інтервалами довжини ε/2ⁿ⁺¹ (ε = 0,2); інтервали швидко стають невидимими. Сума довжин < ε, хоча раціональні числа щільні. Знизу: довжина покриття для N чисел (синя) лишається нижче ε. Жорданів «зовнішній об'єм» — частка клітинок сітки, що мають спільну точку з множиною (руда), — прямує до 1. Покриття скінченним числом проміжків не бачить різниці між ℚ ∩ [0, 1] і [0, 1]; зліченне покриття бачить.",
)
def rational_cover(rng: np.random.Generator) -> plt.Figure:
    eps = 0.2
    qs = M.rationals(40)
    cover = M.countable_cover(qs, eps)
    fig, (ax0, ax1) = plt.subplots(2, 1, figsize=(11, 6.6), height_ratios=[1, 1.3])
    for n, ((a, b), q) in enumerate(zip(cover, qs, strict=True)):
        ax0.plot([a, b], [n % 8, n % 8], color=BLUE, lw=5, solid_capstyle="butt", alpha=0.75)
        ax0.plot([float(q)] * 2, [-1.2, -0.6], color=INK, lw=0.8)
    ax0.set_xlim(-0.08, 1.08)
    ax0.set_ylim(-1.5, 8)
    ax0.set_yticks([])
    ax0.set_title(
        rf"$\mathbb{{Q}}\cap[0,1]$: 40 точок, сума довжин $=\varepsilon(1-2^{{-40}})<\varepsilon={eps}$",
        fontsize=12,
    )
    _spines(ax0)
    ns = [5, 10, 20, 40, 80, 160, 320, 640]
    big = M.rationals(ns[-1])
    lens = [M.union_length(M.countable_cover(big[:n], eps)) for n in ns]
    jor = [M.jordan_outer(big[:n], 64) for n in ns]
    ax1.semilogx(ns, lens, "o-", color=BLUE, lw=2, label="лебегове покриття (зліченне)")
    ax1.semilogx(ns, jor, "s-", color=RUST, lw=2, label="жорданів об'єм на сітці 1/64")
    ax1.axhline(eps, color=BLUE, ls="--", lw=1)
    ax1.text(ns[0], eps + 0.03, r"$\varepsilon$", color=BLUE)
    ax1.set_xlabel("кількість раціональних чисел $N$")
    ax1.legend(frameon=False, loc="center right")
    ax1.set_ylim(0, 1.1)
    _spines(ax1)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-squeeze",
    node=NODE,
    caption="Псевдовимірність як «затискання»: K ⊂ A ⊂ O, де K — компакт (сині відрізки), O — відкрита множина (світла смуга), A — множина (точки). A псевдовимірна, якщо μ(O) − μ(K) = μ(O − K) можна зробити меншим за будь-яке ε. Так доведено п. 5°: для A = A₁ ∪ A₂ беремо Oₙ ⊃ Aₙ і Kₙ ⊂ Aₙ, тоді O − K ⊂ (O₁ − K₁) ∪ (O₂ − K₂), і зазор не більший за суму зазорів.",
)
def squeeze(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(3, 1, figsize=(10.5, 4.8), sharex=True)
    rows = [
        ("$A_1$", [(0.05, 0.42)], [(0.02, 0.45)], [(0.07, 0.4)]),
        ("$A_2$", [(0.3, 0.75)], [(0.27, 0.79)], [(0.32, 0.73)]),
        (r"$A=A_1\cup A_2$", [(0.05, 0.75)], [(0.02, 0.79)], [(0.07, 0.4), (0.32, 0.73)]),
    ]
    for ax, (name, a, o, k) in zip(axes, rows, strict=True):
        for lo, hi in o:
            ax.axvspan(lo, hi, color=GOLD, alpha=0.25, lw=0)
        for lo, hi in a:
            pts = rng.uniform(lo, hi, 80)
            ax.scatter(pts, np.full_like(pts, 0.5), s=6, color=INK)
        for lo, hi in k:
            ax.plot([lo, hi], [0.2, 0.2], color=BLUE, lw=5, solid_capstyle="butt")
        gap = M.union_length(o) - M.union_length(k)
        ax.text(0.82, 0.45, rf"{name}: $\mu(O)-\mu(K)={gap:.2f}$", fontsize=11)
        ax.set_ylim(0, 1)
        ax.set_yticks([])
        ax.spines[["top", "right", "left"]].set_visible(False)
    axes[0].set_title(r"$K\subset A\subset O$: світла смуга — $O$, сині — $K$", fontsize=12)
    axes[-1].set_xlim(0, 1.25)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-continuity",
    node=NODE,
    caption="Теорема 19, 4°–5°. Зліва: спадні ]−1/n, 1/n[ скінченної міри; μ = dx-міра прямує до μ({0}) = 0 — формула (IV, 3; 9) працює. Справа: Bₙ = {|x| ≥ n} (смуги) теж спадають і мають порожній перетин, але кожна має нескінченну міру. Границя μ(Bₙ) = +∞ ≠ 0 = μ(∅). Умова «μ(Aₙ) скінченні» в 5° суттєва.",
)
def continuity(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 4.2))
    ns = [1, 2, 3, 5, 8]
    cols = plt.cm.Blues(np.linspace(0.35, 0.95, len(ns)))
    for i, (n, c) in enumerate(zip(ns, cols, strict=True)):
        ax0.plot([-1 / n, 1 / n], [i, i], color=c, lw=6, solid_capstyle="butt")
        ax0.text(1.1, i, rf"$\mu={2 / n:.2f}$", va="center", fontsize=10)
    ax0.set_title(r"$A_n=]-1/n,\,1/n[$: $\mu(A_n)\to\mu(\{0\})=0$", fontsize=12)
    ax0.set_xlim(-1.2, 1.5)
    ax0.set_yticks([])
    for i, (n, c) in enumerate(zip(ns, cols, strict=True)):
        ax1.plot([-10, -n], [i, i], color=c, lw=6, solid_capstyle="butt")
        ax1.plot([n, 10], [i, i], color=c, lw=6, solid_capstyle="butt")
        ax1.text(10.4, i, r"$\mu=+\infty$", va="center", fontsize=10)
    ax1.annotate(
        "", xy=(-10.5, -0.8), xytext=(-9.5, -0.8), arrowprops={"arrowstyle": "->", "color": INK}
    )
    ax1.annotate(
        "", xy=(10.5, -0.8), xytext=(9.5, -0.8), arrowprops={"arrowstyle": "->", "color": INK}
    )
    ax1.set_title(
        r"$B_n=\{|x|\geq n\}$: $\bigcap B_n=\varnothing$, але $\mu(B_n)=+\infty$", fontsize=12
    )
    ax1.set_xlim(-11, 13)
    ax1.set_yticks([])
    for ax in (ax0, ax1):
        ax.spines[["top", "right", "left"]].set_visible(False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-vitali",
    node=NODE,
    kind="webp",
    fps=3,
    caption="До прикладу 2° на с. 503–505. Поворот кола на кут α = 1 рад (несумірний з π): дві орбіти (на двох концентричних колах для наочності) — множини x₀ + nα, n ∈ ℤ. Вона нескінченна й щільна; найбільша дуга між сусідніми точками прямує до 0. Множина Віталі A бере по одній точці з кожної такої орбіти. Її повороти A_{nα} не перетинаються, покривають коло і мають однакову зовнішню й внутрішню міри. Якби A була вимірна, 2π = Σ μ(A) — нуль або нескінченність. Вибрати по точці з континууму орбіт явним правилом не можна — потрібна аксіома вибору.",
)
def vitali(rng: np.random.Generator) -> FuncAnimation:
    ns = [2, 4, 8, 16, 32, 64, 128, 256, 512]
    t = np.linspace(0, 2 * np.pi, 400)
    fig, ax = plt.subplots(figsize=(5.8, 6.2))

    def draw(k):
        ax.clear()
        n = ns[k]
        for x0, c, rad in ((0.0, BLUE, 1.0), (0.3, RUST, 0.82)):
            pts = M.rotation_orbit(x0, 1.0, n)
            ax.plot(rad * np.cos(t), rad * np.sin(t), color=GREY, lw=0.6)
            ax.scatter(
                rad * np.cos(pts), rad * np.sin(pts), s=max(4, 60 / np.sqrt(n)), color=c, zorder=3
            )
            ax.scatter(
                [rad * np.cos(x0)], [rad * np.sin(x0)], s=90, facecolor="none", edgecolor=c, lw=1.5
            )
        gap = M.min_gap(M.rotation_orbit(0.0, 1.0, n))
        ax.set_title(rf"$|n|\leq{n}$: дві орбіти, найбільша дуга ${gap:.3f}$", fontsize=12)
        ax.set_aspect("equal")
        ax.set_xlim(-1.25, 1.25)
        ax.set_ylim(-1.25, 1.25)
        ax.axis("off")

    return FuncAnimation(fig, draw, frames=len(ns))


@figure(
    f"{NODE}-hierarchy",
    node=NODE,
    caption="Класи множин на прямій для міри dx. Борелівські ⊂ вимірні ⊂ псевдовимірні ⊂ усі частини. Приклади: відкриті, замкнені, G_δ і F_σ — борелівські; підмножини канторової множини нульової міри — вимірні, але серед них є неборелівські. D ∪ ∁[a, b] з неізмірною D ⊂ [a, b] — псевдовимірна (міра +∞), але не вимірна. Множина Віталі не псевдовимірна. Для атомарної міри всі чотири класи збігаються (IV, 3; 10).",
)
def hierarchy(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(11, 6.2))
    boxes = [
        (0.02, 0.02, 0.96, 0.92, GREY, "усі частини $X$"),
        (0.05, 0.06, 0.66, 0.78, GOLD, "псевдовимірні: $\\mu^*(A)=\\mu_*(A)$"),
        (0.08, 0.1, 0.46, 0.64, GREEN, "вимірні: $A\\cap K$ псевдовимірні"),
        (0.11, 0.14, 0.26, 0.5, BLUE, "борелівські"),
    ]
    for x, y, w, h, c, name in boxes:
        ax.add_patch(
            FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.01", fc=c, ec=c, alpha=0.13, lw=1.5)
        )
        ax.text(x + 0.015, y + h - 0.045, name, color=c if c != GREY else INK, fontsize=12)
    items = [
        (0.13, 0.52, "відкриті, замкнені"),
        (0.13, 0.42, r"$G_\delta$, $F_\sigma$, $\mathbb{Q}$"),
        (0.13, 0.32, "$[a,b]$, $]a,b]$"),
        (0.39, 0.44, "підмножини\nканторової\nмножини"),
        (0.39, 0.22, "нуль-множини"),
        (0.56, 0.44, "$D\\cup\\complement[a,b]$\n(міра $+\\infty$)"),
        (0.75, 0.44, "множина\nВіталі"),
    ]
    for x, y, s in items:
        ax.text(x, y, s, fontsize=10.5, va="center")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-sigma-lattice",
    node=NODE,
    caption="σ-алгебра, породжена множинами {0, 1} і {1, 2, 3} на X = {0, …, 5} (с. 505). Її атоми — {0}, {1}, {2, 3}, {4, 5}, тобто непорожні перетини породжувальних множин і їхніх доповнень. Кожен елемент — об'єднання атомів, тож їх 2⁴ = 16; на діаграмі Гассе вони стоять за рівнями 1, 4, 6, 4, 1 (числом атомів). Жирні вершини — породжувальні множини.",
)
def sigma_lattice(rng: np.random.Generator) -> plt.Figure:
    s = M.sigma_algebra(range(6), [{0, 1}, {1, 2, 3}])
    at = M.atoms(s)
    names = ["{0}", "{1}", "{2,3}", "{4,5}"]
    gens = {frozenset({0, 1}), frozenset({1, 2, 3})}
    pos = {}
    for r in range(5):
        combos = list(itertools.combinations(range(4), r))
        for j, cmb in enumerate(combos):
            key = frozenset().union(*(at[i] for i in cmb)) if cmb else frozenset()
            pos[key] = ((j - (len(combos) - 1) / 2) * 2.3, r * 1.6)
    fig, ax = plt.subplots(figsize=(12, 6.4))
    for a, b in itertools.combinations(s, 2):
        lo, hi = (a, b) if len(a) < len(b) else (b, a)
        if lo < hi and sum(1 for t in at if t <= hi) - sum(1 for t in at if t <= lo) == 1:
            (x0, y0), (x1, y1) = pos[lo], pos[hi]
            ax.plot([x0, x1], [y0, y1], color=GREY, lw=0.8, zorder=1)
    for key, (x, y) in pos.items():
        label = (
            r"$\varnothing$"
            if not key
            else "+".join(n for n, t in zip(names, at, strict=True) if t <= key)
        )
        bold = key in gens
        ax.text(
            x,
            y,
            label if key != frozenset(range(6)) else "X",
            ha="center",
            va="center",
            fontsize=9.5,
            fontweight="bold" if bold else "normal",
            bbox={
                "boxstyle": "round,pad=0.3",
                "fc": "#fff6dd" if bold else "white",
                "ec": RUST if bold else GREY,
                "lw": 1.6 if bold else 0.8,
            },
            zorder=3,
        )
    ax.set_title(r"$\sigma(\{0,1\},\{1,2,3\})$: 4 атоми, $2^4=16$ множин", fontsize=13)
    ax.set_xlim(-8.5, 8.5)
    ax.set_ylim(-0.7, 7.1)
    ax.axis("off")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-cdf",
    node=NODE,
    caption="Задача 1. Розподіл X: з імовірністю ½ рівномірний на [0, 1], з імовірністю ¼ — рівно 0,5, з імовірністю ¼ — рівно 1. F(x) = μ(]−∞, x]) неперервна справа (спадні ]−∞, x + 1/n] — теорема 19, 5°). Ліва границя F(x−) = μ(]−∞, x[) — неперервність знизу (4°). Стрибки — атоми. P(0,5 < X < 1) = F(1−) − F(0,5) = 0,25, а P(0,5 ≤ X ≤ 1) = F(1) − F(0,5−) = 0,75.",
)
def task_cdf(rng: np.random.Generator) -> plt.Figure:
    mu = R.lebesgue(lambda x: 0.5 if 0 <= x <= 1 else 0.0, kinks=(0, 1)) + R.atomic(
        [0.5, 1.0], [0.25, 0.25]
    )
    xs = np.linspace(-0.3, 1.3, 700)
    fig, ax = plt.subplots(figsize=(9, 4.6))
    for lo, hi in ((-0.3, 0.5), (0.5, 1.0), (1.0, 1.3)):
        seg = xs[(xs >= lo) & (xs < hi)]
        ax.plot(seg, [M.cdf_from_measure(mu, x, -0.3) for x in seg], color=BLUE, lw=2.2)
    for a in (0.5, 1.0):
        lo, hi = M.cdf_left(mu, a, -0.3), M.cdf_from_measure(mu, a, -0.3)
        ax.plot([a, a], [lo, hi], color=RUST, lw=1.2, ls=":")
        ax.scatter([a], [hi], color=BLUE, s=40, zorder=4)
        ax.scatter([a], [lo], facecolor="white", edgecolor=BLUE, s=40, zorder=4)
        ax.text(
            a + 0.02,
            (lo + hi) / 2,
            rf"стрибок ${hi - lo:.2f}=\mu(\{{{a}\}})$",
            color=RUST,
            fontsize=10,
        )
    ax.set_title(r"$F(x)=\mu(]-\infty,x]),\ F(x-)=\mu(]-\infty,x[)$", fontsize=13)
    ax.set_ylim(-0.05, 1.1)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-filtration",
    node=NODE,
    caption="Задача 2. Три підкидання монети, Ω = {0, 1}³ (8 вершин). σ-алгебра 𝓕ₖ породжена подіями «k-те підкидання — герб». Її атоми — групи результатів, що збігаються в перших k підкиданнях (кольорові рамки). 𝓕₀ ⊂ 𝓕₁ ⊂ 𝓕₂ ⊂ 𝓕₃ мають 2, 4, 16 і 256 подій. Подія «гербів ≥ 2» (жирні) належить лише 𝓕₃. Але після двох підкидань вона вже відома для 0 0 · і 1 1 ·: ці атоми 𝓕₂ цілком у ній або поза нею.",
)
def task_filtration(rng: np.random.Generator) -> plt.Figure:
    omega = list(itertools.product((0, 1), repeat=3))
    fig, axes = plt.subplots(1, 4, figsize=(13, 3.6))
    event = {w for w in omega if sum(w) >= 2}
    for k, ax in enumerate(axes):
        fam = [{w for w in omega if w[i] == 1} for i in range(k)]
        sig = M.sigma_algebra(omega, fam)
        ats = M.atoms(sig)
        for j, w in enumerate(omega):
            ax.text(
                j,
                0,
                "".join(map(str, w)),
                ha="center",
                va="center",
                fontsize=10,
                fontweight="bold" if w in event else "normal",
                rotation=90,
            )
        for i, at in enumerate(sorted(ats, key=lambda a: min(omega.index(w) for w in a))):
            idx = sorted(omega.index(w) for w in at)
            ax.add_patch(
                FancyBboxPatch(
                    (idx[0] - 0.42, -0.45),
                    idx[-1] - idx[0] + 0.84,
                    0.9,
                    boxstyle="round,pad=0.02",
                    fc=PALETTE[i % 5],
                    ec=PALETTE[i % 5],
                    alpha=0.18,
                )
            )
        ax.set_title(
            rf"$\mathscr{{F}}_{k}$: {len(ats)} атом(и), $|\mathscr{{F}}_{k}|={len(sig)}$",
            fontsize=11,
        )
        ax.set_xlim(-0.7, 7.7)
        ax.set_ylim(-0.7, 0.7)
        ax.axis("off")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-windows",
    node=NODE,
    caption="Задача 3. Детектор спрацьовує в моменти tᵢ, кожне спрацювання «закриває» вікно ]tᵢ − r, tᵢ + r[. Інтенсивність потоку подій p(t) (жовта) задає міру μ = p dt. Очікувана кількість подій, що потрапили у вікна, дорівнює μ*(∪ вікон) (синя площа). Сума Σ μ*(вікно) (IV, 3; 2) рахує перекриття щонайменше двічі (рудий штрих) і тому завищує відповідь.",
)
def task_windows(rng: np.random.Generator) -> plt.Figure:
    ts = np.array([0.8, 1.1, 1.25, 2.4, 3.3, 3.45, 3.6])
    r = 0.25
    p = R.lebesgue(lambda t: 1.0 + 0.8 * np.sin(np.asarray(t)), kinks=())
    wins = [(t - r, t + r) for t in ts]
    union = M.outer_open(p, wins)
    total = sum(M.outer_open(p, [w]) for w in wins)
    x = np.linspace(0, 4.2, 1200)
    fig, ax = plt.subplots(figsize=(11, 4.4))
    dens = 1.0 + 0.8 * np.sin(x)
    ax.plot(x, dens, color=GOLD, lw=1.5)
    mask = np.zeros_like(x, dtype=bool)
    for a, b in wins:
        mask |= (x > a) & (x < b)
    ax.fill_between(x, dens, where=mask, color=BLUE, alpha=0.35, lw=0)
    cover = np.zeros_like(x)
    for a, b in wins:
        cover += ((x > a) & (x < b)).astype(float)
    ax.fill_between(x, dens, where=cover > 1, color=RUST, alpha=0.35, hatch="///", lw=0)
    for i, (a, b) in enumerate(wins):
        ax.plot([a, b], [-0.12 - 0.07 * (i % 3)] * 2, color=BLUE, lw=3)
    ax.scatter(ts, np.zeros_like(ts), color=INK, s=18, zorder=4)
    ax.set_title(rf"$\mu^*(\bigcup O_i)={union:.3f}$, а $\sum\mu^*(O_i)={total:.3f}$", fontsize=13)
    ax.set_ylim(-0.35, 2.0)
    _spines(ax)
    fig.tight_layout()
    return fig
