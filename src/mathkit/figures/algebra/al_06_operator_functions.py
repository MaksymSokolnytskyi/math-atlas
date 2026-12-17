"""Вінберг, гл. 6 §5 — функції від лінійного оператора: обертова webp з орбітами e^{tA}x у ℝ³,
інтерполяція з кратним вузлом (приклад 3/9), одиничні кулі норм і норма оператора (пропозиція 2,
задача 2), зауваження 2 (нескінченна вимірність), збіжність ряду для e^A («горб»), фазові портрети
e^{tA} для класів 2 × 2, некомутативність (теорема 4) і розщеплення Лі — Троттера/Странга; задачі —
ряд Неймана і модель Леонтьєва, розв'язок прикладу 9."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from scipy.integrate import solve_ivp
from scipy.linalg import expm

from mathkit.core import matrix_functions as M
from mathkit.core.operators import matrix_norm
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.06.05"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


@figure(
    f"{NODE}-exp-orbits",
    node=NODE,
    caption="Однопараметрична група 𝒢(t) = e^{tA} у ℝ³ (теорема 5, (36)): A = [[−0.15, −1, 0], [1, −0.15, 0], [0, 0, 0.12]]. Розв'язки x′ = Ax — орбіти t ↦ e^{tA}x₀: у площині xy поворот із загасанням (комплексні власні значення −0.15 ± i, приклад 8 з множником e^{−0.15t}), уздовж осі z — повільне зростання e^{0.12t}. Орбіти — спіралі, що намотуються на вісь z; кольорові точки — значення в моменти t = 0, 2, 4, …",
    kind="webp",
    fps=12,
)
def exp_orbits(rng: np.random.Generator) -> FuncAnimation:
    a = np.array([[-0.15, -1.0, 0.0], [1.0, -0.15, 0.0], [0.0, 0.0, 0.12]])
    ts = np.linspace(0, 14, 400)
    starts = [np.array([1.4, 0.0, 0.15]), np.array([0.0, 1.2, 0.3]), np.array([-1.0, -0.8, 0.5])]
    orbits = [np.array([expm(t * a) @ x0 for t in ts]) for x0 in starts]
    cols = (BLUE, RUST, GREEN)
    fig = plt.figure(figsize=(6.6, 6.4))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 1)

    def update(fr):
        ax.clear()
        ax.plot([0, 0], [0, 0], [0, 3.0], color=INK, lw=1.2, ls="--")
        for orb, c in zip(orbits, cols, strict=True):
            ax.plot(*orb.T, color=c, lw=1.6)
            ax.scatter(*orb[::57].T, color=c, s=14)
        ax.set(xlim=(-1.5, 1.5), ylim=(-1.5, 1.5), zlim=(0, 3.0))
        ax.set_box_aspect((1, 1, 1.1))
        ax.set_axis_off()
        ax.view_init(elev=22, azim=-60 + 6 * fr)
        ax.set_title(r"orbits $t\mapsto e^{tA}x_0$", fontsize=12)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-interpolation",
    node=NODE,
    caption="Теорема 3 на прикладі 9: f(u) = e^{tu} (t = 0.6), корені f_𝒜 — 1 (простий) і 2 (подвійний). Інтерполяційний многочлен p(u) = au² + bu + c задовольняє p(1) = f(1), p(2) = f(2), p′(2) = f′(2): у вузлі 2 він дотикається до f. Значення f поза спектром не важливі — e^{tA} = p(A). Праворуч — коефіцієнти a(t), b(t), c(t) з прикладу 9 як функції t.",
)
def interpolation(rng: np.random.Generator) -> plt.Figure:
    t = 0.6
    p = M.hermite_interpolation(
        [(1, 1), (2, 2)], [math.exp(t), math.exp(2 * t), t * math.exp(2 * t)], exact=False
    )
    p = np.real(np.array(p))
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.4))
    for ax in (ax1, ax2):
        _spines(ax)
    u = np.linspace(-0.5, 3.2, 400)
    ax1.plot(u, np.exp(t * u), color=INK, lw=2, label=r"$f(u)=e^{tu}$")
    ax1.plot(u, np.polyval(p, u), color=RUST, lw=1.6, ls="--", label=r"$p(u)$")
    ax1.plot([1, 2], [math.exp(t), math.exp(2 * t)], "o", color=BLUE, ms=8)
    uu = np.linspace(1.6, 2.4, 10)
    ax1.plot(
        uu,
        math.exp(2 * t) + t * math.exp(2 * t) * (uu - 2),
        color=GREEN,
        lw=3,
        alpha=0.6,
        label="common tangent at 2",
    )
    ax1.annotate(
        "simple root 1", xy=(1, math.exp(t)), xytext=(-0.3, 3.0), arrowprops={"arrowstyle": "->"}
    )
    ax1.annotate(
        "double root 2", xy=(2, math.exp(2 * t)), xytext=(2.3, 2.0), arrowprops={"arrowstyle": "->"}
    )
    ax1.legend(loc="upper left", fontsize=9)
    ax1.set_xlabel("u")
    ts = np.linspace(0, 1.5, 200)
    e1, e2 = np.exp(ts), np.exp(2 * ts)
    ax2.plot(ts, (ts - 1) * e2 + e1, color=BLUE, label=r"$a(t)=(t-1)e^{2t}+e^t$")
    ax2.plot(ts, -(3 * ts - 4) * e2 - 4 * e1, color=RUST, label=r"$b(t)=-(3t-4)e^{2t}-4e^t$")
    ax2.plot(ts, (2 * ts - 3) * e2 + 4 * e1, color=GREEN, label=r"$c(t)=(2t-3)e^{2t}+4e^t$")
    ax2.axhline(0, color=GREY, lw=0.8)
    ax2.legend(loc="lower left", fontsize=9)
    ax2.set_xlabel("t")
    ax2.set_title(r"$e^{tA}=a(t)A^2+b(t)A+c(t)E$")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-norms",
    node=NODE,
    caption="Пропозиція 2 і задача 2 у ℝ². Ліворуч: одиничні кулі ℓ¹ (ромб), ℓ² (коло), ℓ^∞ (квадрат) — вкладені, тож ‖x‖_∞ ≤ ‖x‖₂ ≤ ‖x‖₁ ≤ √2‖x‖₂ ≤ 2‖x‖_∞: усі норми еквівалентні з константами, що залежать від n. Праворуч: образ одиничної кулі під A = [[1, −2], [3, 4]] у кожній нормі; найдальша від нуля (у тій самій нормі) точка образу дає ‖A‖: для ℓ^∞ — найбільша сума модулів у рядку (7), для ℓ¹ — у стовпці (6), для ℓ² — σ_max.",
)
def norms(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(12.5, 5.6), gridspec_kw={"width_ratios": [1, 1.2]}
    )
    th = np.linspace(0, 2 * math.pi, 801)
    circ = np.stack([np.cos(th), np.sin(th)], axis=1)
    shapes = {}
    for p, c in ((1, BLUE), (2, GREEN), (np.inf, RUST)):
        pts = circ / np.linalg.norm(circ, ord=p, axis=1)[:, None]
        shapes[p] = (pts, c)
        lab = {1: r"$\ell^1$", 2: r"$\ell^2$", np.inf: r"$\ell^\infty$"}[p]
        ax1.plot(*pts.T, color=c, lw=2, label=lab)
    ax1.set_aspect("equal")
    ax1.legend(loc="center")
    ax1.set_title("unit balls")
    for ax in (ax1, ax2):
        _spines(ax)
    a = np.array([[1.0, -2.0], [3.0, 4.0]])
    for p, (pts, c) in shapes.items():
        img = pts @ a.T
        ax2.plot(*img.T, color=c, lw=1.6)
        k = np.argmax(np.linalg.norm(img, ord=p, axis=1))
        ax2.plot(*img[k], "o", color=c, ms=7)
        ax2.annotate(
            rf"$\|A\|={matrix_norm(a, p):.2f}$",
            xy=img[k],
            xytext=img[k] * 1.08 + np.array([0.3, 0]),
            color=c,
            fontsize=10,
        )
    ax2.set_aspect("equal")
    ax2.set_xlim(-4.5, 6.0)
    ax2.set_title("images A(ball), A = [[1, −2], [3, 4]]", pad=14)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-infinite-dim",
    node=NODE,
    caption="Зауваження 2: у нескінченновимірному просторі норми можуть бути нееквівалентні. У C[0, 1] «зубці» f_k(x) = max(0, 1 − kx) мають ‖f_k‖₁ = 1/(2k) → 0, але ‖f_k‖_∞ = 1. Отже f_k → 0 в нормі ∫|f|, але не рівномірно: відношення ‖f‖_∞/‖f‖₁ = 2k необмежене, і константи b з пропозиції 2 не існує.",
)
def infinite_dim(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.0))
    for ax in (ax1, ax2):
        _spines(ax)
    x = np.linspace(0, 1, 1000)
    for k, c in ((1, GREY), (3, BLUE), (10, GREEN), (40, RUST)):
        ax1.plot(x, np.maximum(0, 1 - k * x), color=c, lw=1.6, label=f"k = {k}")
    ax1.legend(loc="upper right")
    ax1.set_title(r"$f_k(x)=\max(0,1-kx)$")
    ks = np.arange(1, 60)
    ax2.semilogy(ks, [M.tent_norms(k)[0] for k in ks], color=BLUE, lw=2, label=r"$\|f_k\|_1$")
    ax2.semilogy(ks, [M.tent_norms(k)[1] for k in ks], color=RUST, lw=2, label=r"$\|f_k\|_\infty$")
    ax2.set_xlabel("k")
    ax2.legend(loc="center right")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-exp-series",
    node=NODE,
    caption="Ряд (29) для e^A збігається для будь-якого A (R = ∞ у теоремі 2), але не одразу. A = s·B, де B ≈ −E (поворот на малий кут, стиснення, ‖B‖ = 1), s = 1, 5, 15: сама e^A ≈ e^{−s} мала, а доданки ‖A‖ᵐ/m! ростуть, поки m < ‖A‖. Часткові суми проходять через «горб» висотою ~e^{‖A‖}, і великі доданки протилежних знаків знищуються — похибка заокруглення виходить на плато ε·e^{‖A‖} (для s = 15 — близько 10⁻¹⁰ замість 10⁻¹⁶). Пунктир — оцінка хвоста Σ_{k>m} ‖A‖ᵏ/k!. Тому e^A рахують масштабуванням і квадратуванням: e^A = (e^{A/2^s})^{2^s}.",
)
def exp_series(rng: np.random.Generator) -> plt.Figure:
    b = np.array([[-1.0, 0.3], [-0.3, -1.0]])
    b /= matrix_norm(b, 2)
    fig, ax = plt.subplots(figsize=(8.6, 4.6))
    _spines(ax)
    for s, c in ((1.0, BLUE), (5.0, GREEN), (15.0, RUST)):
        a = s * b
        ref = expm(a)
        sums = M.exp_partial_sums(a, 70)
        err = [np.linalg.norm(x - ref, 2) for x in sums]
        tail = [sum(s**k / math.factorial(k) for k in range(m + 1, 140)) for m in range(70)]
        ax.semilogy(range(70), np.maximum(err, 1e-17), color=c, lw=1.8, label=rf"$\|A\|={s:g}$")
        ax.semilogy(range(70), np.maximum(tail, 1e-17), color=c, lw=1, ls=":")
    ax.set_ylim(1e-17, 1e8)
    ax.set_xlabel("m (terms)")
    ax.set_ylabel(r"$\|e^A-S_m\|$")
    ax.legend(loc="upper right")
    return fig


@figure(
    f"{NODE}-phase-portraits",
    node=NODE,
    caption="Розв'язки x(t) = e^{tA}x₀ (36) для шести класів дійсних 2 × 2 (за жордановою формою): вузол (λ₁ < λ₂ < 0), сідло (λ₁ < 0 < λ₂), фокус (−a ± ib), центр (±ib — приклад 8, поворот), вироджений вузол (J(−1)₂, множник te^{−t}) і зсув (J(0)₂: x₁ + tx₂ — лінійне зростання без власних значень ≠ 0). Однаковий спектр, різна форма — різна динаміка; жорданова форма визначає e^{tA} повністю.",
)
def phase_portraits(rng: np.random.Generator) -> plt.Figure:
    mats = [
        ("node", np.array([[-1.0, 0.0], [0.0, -0.3]])),
        ("saddle", np.array([[-1.0, 0.0], [0.0, 0.6]])),
        ("focus", np.array([[-0.25, -1.0], [1.0, -0.25]])),
        ("center", M.ROT_GEN),
        (r"degenerate node $J(-1)$", np.array([[-1.0, 1.0], [0.0, -1.0]])),
        (r"shear $J(0)$", np.array([[0.0, 1.0], [0.0, 0.0]])),
    ]
    fig, axs = plt.subplots(2, 3, figsize=(12.0, 8.0))
    ts = np.linspace(0, 6, 200)
    starts = [
        (math.cos(a_), math.sin(a_)) for a_ in np.linspace(0, 2 * math.pi, 12, endpoint=False)
    ]
    for ax, (title, a) in zip(axs.flat, mats, strict=True):
        _spines(ax)
        for x0 in starts:
            pts = np.array([expm(t * a) @ np.array(x0) for t in ts])
            ax.plot(pts[:, 0], pts[:, 1], color=BLUE, lw=1)
            ax.plot(*x0, "o", color=RUST, ms=3)
        ax.set_xlim(-1.6, 1.6)
        ax.set_ylim(-1.6, 1.6)
        ax.set_aspect("equal")
        ax.set_title(title)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-noncommuting",
    node=NODE,
    caption="Теорема 4 вимагає 𝒜ℬ = ℬ𝒜. Для A = E₁₂, B = E₂₁ ([A, B] = diag(1, −1)) ліворуч: ‖e^{t(A+B)} − e^{tA}e^{tB}‖ ≈ t²‖[A, B]‖/2 — нахил 2 на log-log (формула Бейкера — Кемпбелла — Гаусдорфа). Праворуч — задача 8: розщеплення (e^{tA/n}e^{tB/n})ⁿ (Лі — Троттер) збігається до e^{t(A+B)} з похибкою O(1/n), симетричне (Странг) — O(1/n²). На цьому стоять чисельні схеми розщеплення для ОДР і квантового моделювання.",
)
def noncommuting(rng: np.random.Generator) -> plt.Figure:
    a = np.array([[0.0, 1.0], [0.0, 0.0]])
    b = np.array([[0.0, 0.0], [1.0, 0.0]])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    for ax in (ax1, ax2):
        _spines(ax)
    ts = np.logspace(-3, 0, 30)
    c = np.linalg.norm(M.commutator(a, b), 2)
    ax1.loglog(ts, [M.exp_defect(a, b, t) for t in ts], "o-", color=RUST, ms=3, label="defect")
    ax1.loglog(ts, c * ts**2 / 2, color=GREY, ls=":", label=r"$t^2\|[A,B]\|/2$")
    ax1.set_xlabel("t")
    ax1.set_title(r"$\|e^{t(A+B)}-e^{tA}e^{tB}\|$")
    ax1.legend(loc="upper left")
    a2 = M.ROT_GEN
    b2 = np.array([[-0.5, 0.0], [0.0, 0.2]])
    ref = expm(a2 + b2)
    ns = np.array([2, 4, 8, 16, 32, 64, 128, 256, 512])
    ax2.loglog(
        ns,
        [np.linalg.norm(M.lie_trotter(a2, b2, 1.0, int(n)) - ref, 2) for n in ns],
        "o-",
        color=BLUE,
        ms=3,
        label="Lie–Trotter",
    )
    ax2.loglog(
        ns,
        [np.linalg.norm(M.strang(a2, b2, 1.0, int(n)) - ref, 2) for n in ns],
        "s-",
        color=GREEN,
        ms=3,
        label="Strang",
    )
    ax2.loglog(ns, 0.3 / ns, color=GREY, ls=":", label=r"$1/n$")
    ax2.loglog(ns, 0.05 / ns**2, color=GREY, ls="--", label=r"$1/n^2$")
    ax2.set_xlabel("n")
    ax2.legend(loc="lower left", fontsize=9)
    ax2.set_title("splitting error")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-neumann",
    node=NODE,
    caption="Задача 7: ряд Неймана Σ Aᵐ = (E − A)⁻¹ (теорема 2 з f(t) = 1/(1 − t), R = 1). Ліворуч: для ‖A‖ = 0.9 похибка ≤ 0.9ᵐ/0.1 (пунктир). Умова ‖A‖ < R — достатня, але не необхідна: нільпотентна A з ‖A‖ = 10 дає ряд E + A, що обривається; вирішує спектральний радіус ρ(A) (ряд розбігається при ρ = 1.1). Праворуч — модель Леонтьєва: випуск x = (E − A)⁻¹d як сума «раундів» проміжного споживання Aᵐd.",
)
def task_neumann(rng: np.random.Generator) -> plt.Figure:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    for ax in (ax1, ax2):
        _spines(ax)
    a = np.random.default_rng(5).standard_normal((4, 4))
    a *= 0.9 / matrix_norm(a, 2)
    inv = np.linalg.inv(np.eye(4) - a)
    ms = np.arange(1, 120)
    ax1.semilogy(
        ms,
        [np.linalg.norm(M.neumann_partial(a, m) - inv, 2) for m in ms],
        color=BLUE,
        lw=2,
        label=r"$\|A\|=0.9$",
    )
    ax1.semilogy(ms, 0.9**ms / 0.1, color=GREY, ls=":", label=r"$0.9^m/0.1$")
    nil = np.array([[0.0, 10.0], [0.0, 0.0]])
    inv2 = np.linalg.inv(np.eye(2) - nil)
    ax1.semilogy(
        ms,
        [max(np.linalg.norm(M.neumann_partial(nil, m) - inv2, 2), 1e-16) for m in ms],
        color=GREEN,
        lw=2,
        label=r"nilpotent, $\|A\|=10$",
    )
    bad = np.array([[1.1, 0.0], [0.0, 0.5]])
    ax1.semilogy(
        ms,
        [np.linalg.norm(M.neumann_partial(bad, m), 2) for m in ms],
        color=RUST,
        lw=2,
        label=r"$\rho(A)=1.1$: diverges",
    )
    ax1.set_xlabel("m")
    ax1.legend(loc="upper right", bbox_to_anchor=(1.0, 0.75), fontsize=9)
    ax1.set_ylim(1e-17, 1e6)
    la = np.array([[0.2, 0.3, 0.1], [0.1, 0.1, 0.3], [0.3, 0.2, 0.2]])
    d = np.array([10.0, 5.0, 8.0])
    rounds = [np.linalg.matrix_power(la, m) @ d for m in range(8)]
    bottom = np.zeros(3)
    cmap = plt.get_cmap("Blues")
    for m, r in enumerate(rounds):
        ax2.bar(
            ["sector 1", "sector 2", "sector 3"],
            r,
            bottom=bottom,
            color=cmap(0.9 - 0.1 * m),
            edgecolor="white",
            label=rf"$A^{m}d$" if m < 4 else None,
        )
        bottom += r
    x = np.linalg.solve(np.eye(3) - la, d)
    ax2.scatter(
        ["sector 1", "sector 2", "sector 3"], x, color=RUST, zorder=5, label=r"$(E-A)^{-1}d$"
    )
    ax2.set_ylim(0, 28)
    ax2.legend(loc="upper center", ncol=5, fontsize=8)
    ax2.set_title("Leontief: output = demand + rounds")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-example9",
    node=NODE,
    caption="Приклад 9: розв'язок x′ = Ax, x(0) = (1, 1, 0) з матрицею прикладу 3 — x₁ = (3 − 3t)e^{2t} − 2e^t, x₂ = (2 − 3t)e^{2t} − e^t, x₃ = te^{2t}. Лінії — формула через e^{tA} = p(A), точки — чисельний розв'язок (Рунге — Кутта). Множник t при e^{2t} — від жорданової клітини J(2)₂ (подвійний корінь 2 з одним власним вектором).",
)
def task_example9(rng: np.random.Generator) -> plt.Figure:
    a = np.array(M.EXAMPLE3, dtype=float)
    ts = np.linspace(0, 1.2, 200)
    xs = np.array([M.example9_solution(t) for t in ts])
    sol = solve_ivp(
        lambda t, x: a @ x,
        (0, 1.2),
        [1.0, 1.0, 0.0],
        t_eval=np.linspace(0, 1.2, 13),
        rtol=1e-10,
        atol=1e-12,
    )
    fig, ax = plt.subplots(figsize=(8.4, 4.6))
    _spines(ax)
    for i, c in enumerate((BLUE, RUST, GREEN)):
        ax.plot(ts, xs[:, i], color=c, lw=2, label=rf"$x_{i + 1}(t)$")
        ax.plot(sol.t, sol.y[i], "o", color=c, ms=5)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set_xlabel("t")
    ax.legend(loc="lower left")
    ax.set_title(r"$x(t)=e^{tA}x_0$")
    return fig
