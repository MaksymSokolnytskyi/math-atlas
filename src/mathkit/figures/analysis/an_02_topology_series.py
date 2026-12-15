"""Гл. II §14 — ряди в нормованих просторах: перестановки (Ріман, Шварц), безумовна збіжність в ℓ²,
блоки, добуток Коші, ряд Неймана й відкритість оборотних, ознака Абеля–Діріхле; застосування
(центральність Каца) і задачі (схеми перестановок, руїна гравця, радіус оборотності, sin n/n, e^A e^B)."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import series as S
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.14"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


@figure(
    f"{NODE}-riemann-anim",
    node=NODE,
    kind="webp",
    fps=6,
    caption="Теорема Рімана про перестановки (зауваження 1° до теореми 57). Ряд 1 − 1/2 + 1/3 − … збігається до ln 2 лише умовно. Його члени можна переставити так, щоб сума була будь-яким числом. Алгоритм жадібний: беремо додатні члени, поки часткова сума не перевищить ціль, потім від'ємні, поки не стане меншою. Коливання навколо цілі не перевищують останнього члена, а члени прямують до нуля. Цілі тут: −1, 0, ln 2 і π.",
)
def riemann_anim(rng: np.random.Generator) -> FuncAnimation:
    targets = [(-1.0, BLUE), (0.0, GREEN), (math.log(2), INK), (math.pi, RUST)]
    n_total = 400
    paths = [S.riemann_rearrangement(t, n_total)[1] for t, _ in targets]
    fig, ax = plt.subplots(figsize=(8, 4.4))
    lines = []
    for (t, c), _ in zip(targets, paths, strict=True):
        ax.axhline(t, color=c, ls=":", lw=0.8)
        lines.append(ax.plot([], [], color=c, lw=1.2)[0])
    ax.set(xlim=(0, n_total), ylim=(-1.6, 3.8), xlabel="кількість узятих членів",
           ylabel="часткова сума")  # fmt: skip
    _spines(ax)
    txt = ax.text(250, -1.4, "")
    frames = np.unique(np.geomspace(2, n_total, 40).astype(int))

    def update(n):
        for line, path in zip(lines, paths, strict=True):
            line.set_data(np.arange(n), path[:n])
        txt.set_text(f"$n = {n}$")
        return (*lines, txt)

    return FuncAnimation(fig, update, frames=frames, blit=False)


@figure(
    f"{NODE}-unconditional-l2",
    node=NODE,
    caption="Зауваження 3°: у нескінченновимірному просторі безумовна збіжність слабша за абсолютну. Ряд Σ e_k/k в ℓ² (e_k — базисні вектори). Ліворуч: п'ять випадкових перестановок ℕ (члени перемішано всередині блоків [2^j, 2^{j+1})) і природний порядок. Для всіх відстань ‖S − S_n‖₂ до суми прямує до нуля як ≈ 1/√n: доданки ортогональні, і хвіст має норму √(Σ 1/k²) незалежно від порядку. Праворуч: ряд норм Σ‖e_k/k‖ = Σ 1/k розбіжний (росте як ln n).",
)
def unconditional_l2(rng: np.random.Generator) -> plt.Figure:
    levels = 12
    n = 2**levels - 1
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    ax = axs[0]
    for i in range(5):
        ax.loglog(np.arange(1, n + 1), S.permuted_partial_norms(S.dyadic_shuffle(levels, rng)),
                  color=PALETTE[i], lw=0.8)  # fmt: skip
    ax.loglog(np.arange(1, n + 1), S.permuted_partial_norms(np.arange(1, n + 1)), color=INK,
              lw=1.8, label="природний порядок")  # fmt: skip
    ax.set(xlabel="$n$", ylabel="$\\|S - S_n\\|_2$")
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    k = np.arange(1, n + 1)
    ax.plot(k, np.cumsum(1 / k), color=RUST, label="$\\sum_{k\\leq n}\\|e_k/k\\|_2$")
    ax.plot(k, np.log(k) + 0.5772, color=FAINT, ls="--", label="$\\ln n + \\gamma$")
    ax.set(xlabel="$n$", xscale="log")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-blocks",
    node=NODE,
    caption="Зауваження 2° до теореми 59: збіжність за блоками не дає безумовної збіжності. Ряд Σ_{i∈ℤ} i з блоками {n, −n}: кожен блок дає 0, тож «ряд з блоків» збігається до 0. Але сам ряд не безумовно збіжний. Нумерація 0, 1, −1, 2, −2, … дає часткові суми 0, n, 0, n, … без границі, а нумерація «два додатні — один від'ємний» веде на +∞.",
)
def blocks(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 3.8))
    ax = axs[0]
    p = S.z_enumeration("pairs", 61)
    ax.plot(p, "o-", color=BLUE, ms=3, lw=0.8)
    ax.plot(np.arange(0, 61, 2), p[::2], "o", color=RUST, ms=4, label="після кожного блоку: 0")
    ax.set(xlabel="крок", title="$0, 1, -1, 2, -2, \\ldots$")
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    t = S.z_enumeration("two-one", 61)
    ax.plot(t, "o-", color=PURPLE, ms=3, lw=0.8)
    ax.set(xlabel="крок", title="$0, 1, 2, -1, 3, 4, -2, \\ldots$")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-cauchy-product",
    node=NODE,
    caption="Теорема 61 потребує абсолютної збіжності. Ліворуч: для абсолютно збіжних Σ(1/2)^k і Σ(−1/3)^k часткові суми добутку Коші прямують до (Σa)(Σb) = 2·3/4 = 1.5. Праворуч приклад Мертенса: ряд Σ(−1)^k/√(k+1) збігається (умовно), але члени його добутку Коші з самим собою мають |w_n| ≥ 1, тож добуток розбіжний.",
)
def cauchy_product(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 3.8))
    k = np.arange(30)
    a, b = 0.5**k, (-1 / 3) ** k
    ax = axs[0]
    ax.plot(np.cumsum(S.cauchy_product(a, b)), "o-", color=BLUE, ms=3)
    ax.axhline(1.5, color=INK, ls="--", lw=1)
    ax.set(xlabel="$n$", title="$\\sum w_n$, абсолютна збіжність")
    _spines(ax)
    ax = axs[1]
    w = S.mertens_counterexample(60)
    ax.plot(np.cumsum(w), "o-", color=RUST, ms=3, label="$\\sum_{k\\leq n} w_k$")
    ax.plot(w, ".", color=FAINT, label="$w_n$")
    ax.axhline(1, color=FAINT, ls=":")
    ax.axhline(-1, color=FAINT, ls=":")
    ax.set(xlabel="$n$", title="Мертенс: $a_k = (-1)^k/\\sqrt{k+1}$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-neumann",
    node=NODE,
    caption="Теорема 62. Ліворуч: похибка часткових сум ряду Неймана I − v + v² − … для (I + v)^{-1} і оцінка ‖v‖ⁿ/(1 − ‖v‖), для ‖v‖_∞ = 0.5 і 0.9. Праворуч: множина оборотних відкрита. Зріз простору діагональних матриць diag(2 + s, 1 + t): вироджені — дві прямі s = −2 і t = −1. Куля радіуса 1/‖u₀^{-1}‖ = 1 навколо u₀ = diag(2, 1) у нормі оператора (на діагональних матрицях це max(|s|, |t|)) лежить серед оборотних і торкається виродженої прямої, тож радіус точний.",
)
def neumann(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.4))
    ax = axs[0]
    base = np.array([[0.2, -0.3], [0.25, 0.1]])
    for scale, c in [(0.5, BLUE), (0.9, RUST)]:
        v = base / S.inf_norm(base) * scale
        exact = np.linalg.inv(np.eye(2) + v)
        terms = np.arange(1, 60)
        err = [S.inf_norm(exact - S.neumann_inverse(v, int(t))) for t in terms]
        ax.semilogy(terms, err, "o", color=c, ms=3, label=f"$\\|v\\| = {scale}$")
        ax.semilogy(terms, [S.neumann_tail_bound(scale, int(t)) for t in terms], "-", color=c,
                    lw=1, alpha=0.6)  # fmt: skip
    ax.set(xlabel="кількість членів", ylabel="похибка", ylim=(1e-16, 20))
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    ax.axvline(-2, color=RUST, lw=2, label="вироджені")
    ax.axhline(-1, color=RUST, lw=2)
    ax.add_patch(plt.Rectangle((-1, -1), 2, 2, fc=BLUE, alpha=0.15, ec=BLUE))
    ax.plot([0], [0], "o", color=INK)
    ax.text(0.05, 0.1, "$u_0$")
    ax.plot([0], [-1], "*", color=GOLD, ms=14, label="дотик: $\\mathrm{diag}(2, 0)$")
    ax.set(xlim=(-3, 2), ylim=(-2, 2), aspect="equal", xlabel="$s$", ylabel="$t$")
    ax.legend(frameon=False, loc="upper right")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-dirichlet",
    node=NODE,
    caption="Ознака Абеля–Діріхле (теорема 63) для Σ sin(kθ)/k. Ліворуч: часткові суми при θ = 0.3, 1, 2.5 прямують до (π − θ)/2. Залишок лежить у межах оцінки (II, 14; 41) ±1/((n+1)|sin(θ/2)|) (пунктир). Праворуч: сума як функція θ — пилка, а часткові суми мають викид Гіббса біля стрибка в θ = 0. Збіжність поточкова, але не рівномірна (§02.15).",
)
def dirichlet(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    ax = axs[0]
    n = np.arange(1, 201)
    for theta, c in [(0.3, BLUE), (1.0, GREEN), (2.5, RUST)]:
        s = S.dirichlet_partial_sums(theta, 200)
        lim = S.dirichlet_limit(theta)
        bound = np.array([S.dirichlet_remainder_bound(theta, int(m)) for m in n])
        ax.plot(n, s, color=c, lw=1.2, label=f"$\\theta = {theta}$")
        ax.plot(n, lim + bound, ":", color=c, lw=0.8)
        ax.plot(n, lim - bound, ":", color=c, lw=0.8)
    ax.set(xlabel="$n$", ylim=(-0.2, 1.8))
    ax.legend(frameon=False)
    _spines(ax)
    ax = axs[1]
    th = np.linspace(-np.pi, np.pi, 4001)
    k = np.arange(1, 41)
    ax.plot(th, (np.sin(np.outer(th, k)) / k).sum(1), color=BLUE, lw=1, label="$n = 40$")
    saw = np.where(th > 0, (np.pi - th) / 2, np.where(th < 0, (-np.pi - th) / 2, 0))
    ax.plot(th, saw, color=INK, ls="--", lw=1, label="$(\\pi - \\theta)/2$ (на $]0, 2\\pi[$)")
    ax.set(xlabel="$\\theta$")
    ax.legend(frameon=False, fontsize=9)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-katz",
    node=NODE,
    caption="Мережі: центральність Каца x = Σ_{k≥1} α^k A^k 1 зважує всі шляхи у графі з ваговим множником α^k за довжину k. Це ряд Неймана для (I − αA)^{-1} − I, і він збігається, коли α‖A‖ < 1 (точніше, α < 1/ρ(A)). Ліворуч: граф зі значеннями центральності при α = 0.2. Праворуч: норми часткових сум для α нижче й вище 1/ρ(A) ≈ 0.33: нижче вони стабілізуються, вище ростуть геометрично.",
)
def katz(rng: np.random.Generator) -> plt.Figure:
    edges = [(0, 1), (0, 2), (1, 2), (2, 3), (3, 4), (4, 5), (5, 3), (2, 5), (1, 6), (6, 0)]
    n = 7
    a = np.zeros((n, n))
    for i, j in edges:
        a[i, j] = a[j, i] = 1
    rho = max(abs(np.linalg.eigvals(a)))
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.4))
    ax = axs[0]
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False)
    pos = np.stack([np.cos(ang), np.sin(ang)], 1)
    alpha = 0.2
    x = np.linalg.solve(np.eye(n) - alpha * a, np.ones(n)) - 1
    for i, j in edges:
        ax.plot(*pos[[i, j]].T, color=FAINT, lw=1)
    ax.scatter(*pos.T, s=300 + 600 * x / x.max(), c=x, cmap="Blues", ec=INK, zorder=3)
    for i in range(n):
        ax.text(*pos[i] * 1.28, f"{x[i]:.2f}", ha="center", va="center", fontsize=9)
    ax.set(aspect="equal", xlim=(-1.5, 1.5), ylim=(-1.5, 1.5), title="$\\alpha = 0.2$")
    ax.axis("off")
    ax = axs[1]
    for al, c in [(0.2, BLUE), (0.3, GREEN), (0.36, RUST)]:
        partial, v, norms = np.zeros(n), np.ones(n), []
        for _ in range(60):
            v = al * a @ v
            partial = partial + v
            norms.append(np.abs(partial).max())
        ax.semilogy(norms, color=c, label=f"$\\alpha = {al}$")
    ax.set(xlabel="$k$", ylabel="$\\|\\sum_{j\\leq k}\\alpha^jA^j1\\|_\\infty$",
           title=f"$1/\\rho(A) = {1 / rho:.3f}$")  # fmt: skip
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-patterns",
    node=NODE,
    caption="Задача 1: перестановка «p додатних членів, потім q від'ємних» ряду 1 − 1/2 + 1/3 − … має суму ln 2 + ½ ln(p/q). Крива — формула, точки — числові суми після 20 000 блоків. Схема 2 : 1 дає (3/2) ln 2, а 1 : 4 дає рівно нуль.",
)
def patterns(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    r = np.geomspace(1 / 8, 8, 200)
    ax.semilogx(
        r,
        math.log(2) + 0.5 * np.log(r),
        color=INK,
        lw=1.2,
        label="$\\ln 2 + \\frac{1}{2}\\ln(p/q)$",
    )
    pts = [(1, 8), (1, 4), (1, 2), (1, 1), (2, 1), (3, 1), (4, 1), (8, 1), (3, 2), (2, 3)]
    for p, q in pts:
        ax.plot(p / q, S.pattern_rearrangement(p, q, 20_000), "o", color=RUST, ms=6)
        ax.annotate(f"{p}:{q}", (p / q, S.pattern_limit(p, q)), textcoords="offset points",
                    xytext=(5, -12), fontsize=8)  # fmt: skip
    ax.axhline(0, color=FAINT, ls=":")
    ticks = [1 / 8, 1 / 4, 1 / 2, 1, 2, 4, 8]
    ax.set_xticks(ticks, ["1/8", "1/4", "1/2", "1", "2", "4", "8"])
    ax.minorticks_off()
    ax.set(xlabel="$p/q$", ylabel="сума")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-markov",
    node=NODE,
    caption="Задача 2, руїна гравця на {0, …, 5}: очікувана тривалість гри з кожного стану — (I − Q)^{-1}1 = (4, 6, 6, 4). Ліворуч ці значення. Праворуч: похибка часткових сум ряду Неймана Σ Q^k 1 і гарантія 8·(3/4)^m (крок 2m), отримана з ‖Q²‖_∞ = 3/4. Сам Q стиском не є (‖Q‖_∞ = 1), стискає лише Q² — як у зауваженні 2° §02.12.",
)
def markov(rng: np.random.Generator) -> plt.Figure:
    q = S.gamblers_ruin_q(5)
    exact = np.linalg.solve(np.eye(4) - q, np.ones(4))
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    ax = axs[0]
    ax.bar(["1", "2", "3", "4"], exact, color=BLUE)
    for i, v in enumerate(exact):
        ax.text(i, v + 0.1, f"{v:.0f}", ha="center")
    ax.set(xlabel="стартовий капітал", ylabel="очікувана кількість ходів", ylim=(0, 7))
    _spines(ax)
    ax = axs[1]
    terms = np.arange(1, 130)
    err = [np.abs(S.expected_duration_series(q, int(t)) - exact).max() for t in terms]
    ax.semilogy(terms, err, color=RUST, label="фактична похибка")
    ax.semilogy(terms, 8 * 0.75 ** (terms // 2), color=INK, ls="--", lw=1, label="$8\\,(3/4)^{m}$")
    ax.axhline(1e-6, color=FAINT, ls=":")
    ax.axvline(112, color=FAINT, ls=":")
    ax.set(xlabel="кількість членів $2m$", ylim=(1e-12, 20))
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-inverse-radius",
    node=NODE,
    caption="Задача 3: для A = ((4, 1), (2, 3)) теорема 62 гарантує оборотність A + E при ‖E‖_∞ < 1/‖A^{-1}‖_∞ = 5/3. Уздовж «найгіршого» збурення E* з ‖E*‖_∞ = 5/3 (на графіку A + sE*) визначник обертається в нуль саме при s = 1, тож радіус точний. Норма ‖(A + sE*)^{-1}‖_∞ вибухає там само, а оцінка 1/(‖A^{-1}‖^{-1} − ‖sE*‖) лежить вище неї.",
)
def inverse_radius(rng: np.random.Generator) -> plt.Figure:
    a = np.array([[4.0, 1.0], [2.0, 3.0]])
    e = S.sharp_singular_perturbation(a)
    s = np.linspace(0, 0.98, 200)
    actual = [S.inf_norm(np.linalg.inv(a + t * e)) for t in s]
    bound = [S.inverse_perturbation_bound(0.6, t * 5 / 3) for t in s]
    fig, axs = plt.subplots(1, 2, figsize=(12, 4))
    ax = axs[0]
    ax.plot(s, [np.linalg.det(a + t * e) for t in s], color=BLUE)
    ax.axhline(0, color=FAINT, ls=":")
    ax.set(xlabel="$s$", title="$\\det(A + sE^*)$")
    _spines(ax)
    ax = axs[1]
    ax.semilogy(s, actual, color=BLUE, label="$\\|(A + sE^*)^{-1}\\|_\\infty$")
    ax.semilogy(s, bound, color=RUST, ls="--", label="оцінка теореми 62")
    ax.set(xlabel="$s$")
    ax.legend(frameon=False)
    _spines(ax)
    return fig


@figure(
    f"{NODE}-exp-noncommuting",
    node=NODE,
    caption="Задача 5: e^A e^B ≠ e^{A+B}, якщо AB ≠ BA. Для A = ((0, 1), (0, 0)) і B = ((0, 0), (1, 0)) показано образи одиничного квадрата під дією e^A e^B, e^B e^A і e^{A+B}. Це три різні паралелограми. Доведення e^A e^B = e^{A+B} через добуток Коші (теорема 61) використовує біном Ньютона для (A + B)ⁿ, а він вимагає комутативності.",
)
def exp_noncommuting(rng: np.random.Generator) -> plt.Figure:
    a = np.array([[0.0, 1.0], [0.0, 0.0]])
    b = np.array([[0.0, 0.0], [1.0, 0.0]])
    ea, eb, eab = S.expm_series(a), S.expm_series(b), S.expm_series(a + b)
    sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], float)
    fig, ax = plt.subplots(figsize=(6.5, 5))
    ax.fill(*sq.T, color=FAINT, alpha=0.3, label="квадрат")
    for m, c, lab in [(ea @ eb, BLUE, "$e^Ae^B$"), (eb @ ea, GREEN, "$e^Be^A$"),
                      (eab, RUST, "$e^{A+B}$")]:  # fmt: skip
        img = sq @ m.T
        ax.plot(*img.T, color=c, lw=2, label=lab)
    ax.set(aspect="equal", xlim=(-0.2, 3.3), ylim=(-0.2, 3.3))
    ax.legend(frameon=False, loc="upper left")
    _spines(ax)
    return fig
