"""Вінберг, гл. 5 §4 — білінійні й квадратичні функції: криві q = ±1 для нормальних видів і приклад 5,
ортогональність щодо форми Мінковського (пропозиція 2), Грам — Шмідт (рис. 6) і закон інерції (обертові
3D), метод Якобі, симплектична форма як орієнтована площа; задачі — Сильвестр із параметром, tr XY,
«кола» над 𝔽ₚ."""

from __future__ import annotations

from fractions import Fraction

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import bilinear as B
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.05.04"
GREY = "#bbbbbb"


def _plain(ax, lim=2.2):
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.axis("off")


def _axes(ax, lim=2.2):
    ax.plot([-lim, lim], [0, 0], color=GREY, lw=0.8)
    ax.plot([0, 0], [-lim, lim], color=GREY, lw=0.8)


def _arrow(ax, v, c, lab=None, off=(0.06, 0.06), lw=2.2, start=(0, 0)):
    end = (start[0] + v[0], start[1] + v[1])
    ax.annotate("", end, start, arrowprops={"arrowstyle": "-|>", "color": c, "lw": lw})
    if lab:
        ax.text(end[0] + off[0], end[1] + off[1], lab, color=c, fontsize=13)


def _level(ax, a, c, levels=(1,), lim=2.2, ls="-", lw=1.8):
    g = np.linspace(-lim, lim, 500)
    x, y = np.meshgrid(g, g)
    a = np.asarray(a, dtype=float)
    q = a[0, 0] * x**2 + 2 * a[0, 1] * x * y + a[1, 1] * y**2
    ax.contour(x, y, q, levels=sorted(levels), colors=[c], linewidths=lw, linestyles=ls)


@figure(
    f"{NODE}-conics",
    node=NODE,
    caption="Нормальний вигляд квадратичної функції на ℝ² і криві q = 1 (суцільна) та q = −1 (пунктир). Сигнатура (2, 0) — еліпс, q = −1 порожня; (1, 1) — дві спряжені гіперболи, між ними ізотропні прямі q = 0; (1, 0) — пара прямих (вироджена: ядро — вісь x₂). Праворуч — приклад 5: q = x₁x₂ у нових координатах x₁ = x₁′ + x₂′, x₂ = x₁′ − x₂′ стає x₁′² − x₂′²; нові осі (руді) — діагоналі, сигнатура (1, 1).",
)
def conics(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(15, 4.2))
    cases = (
        ([[1, 0], [0, 0.45]], "(2, 0)"),
        ([[1, 0], [0, -1]], "(1, 1)"),
        ([[1, 0], [0, 0]], "(1, 0)"),
        ([[0, 0.5], [0.5, 0]], r"$q=x_1x_2$"),
    )
    for ax, (a, title) in zip(axs, cases, strict=True):
        _plain(ax)
        _axes(ax)
        _level(ax, a, BLUE, (1,))
        _level(ax, a, GREEN, (-1,), ls="--")
        if np.linalg.det(np.asarray(a)) < 0:
            _level(ax, a, GREY, (0,), lw=1.0)
        ax.set_title(title, fontsize=13)
    _arrow(axs[3], (1, 1), RUST, r"$e_1'$")
    _arrow(axs[3], (1, -1), RUST, r"$e_2'$", off=(0.06, -0.3))
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-minkowski-orth",
    node=NODE,
    caption="Ортогональність щодо форми Мінковського α(x, y) = x₁y₁ − x₂y₂. Прямі U і U^⊥ (однаковий колір) симетричні відносно ізотропних прямих x₂ = ±x₁ (сірі): для U = ⟨(1, t)⟩ маємо U^⊥ = ⟨(t, 1)⟩. Тому V = U ⊕ U^⊥, поки U невироджена (пропозиція 2). Чим ближче U до ізотропної прямої, тим ближче до неї й U^⊥, і в границі U^⊥ = U (руда пунктирна): ізотропна пряма вироджена, і розкладу немає.",
)
def minkowski_orth(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.4, 6.4))
    _plain(ax, 2.1)
    _axes(ax, 2.1)
    s = np.linspace(-2.1, 2.1, 2)
    ax.plot(s, s, color=GREY, lw=2.5)
    ax.plot(s, -s, color=GREY, lw=2.5)
    for t, c in ((0.0, BLUE), (0.35, GREEN), (-0.6, PURPLE), (0.8, GOLD)):
        u = np.array([1.0, t])
        w = np.array([t, 1.0])
        for v, ls in ((u, "-"), (w, "--")):
            v = v / np.abs(v).max() * 2.1
            ax.plot([-v[0], v[0]], [-v[1], v[1]], color=c, lw=1.8, ls=ls)
        assert B.value([[1, 0], [0, -1]], [1, Fraction(t)], [Fraction(t), 1]) == 0
    ax.plot([-2.1, 2.1], [-2.1, 2.1], color=RUST, lw=1.6, ls=(0, (4, 4)))
    ax.text(1.25, 1.65, r"$U=U^\perp$", color=RUST, fontsize=12)
    ax.text(1.5, 0.12, r"$U$", color=BLUE, fontsize=12)
    ax.text(0.1, 1.85, r"$U^\perp$", color=BLUE, fontsize=12)
    ax.set_title(r"$\alpha(x,y)=x_1y_1-x_2y_2$", fontsize=13)
    fig.tight_layout()
    return fig


E3 = np.array([[1.0, 0.0, 0.0], [0.55, 1.0, 0.0], [-0.5, 0.45, 1.0]])  # e₁, e₂, e₃ (рядки)


@figure(
    f"{NODE}-gram-schmidt-3d",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Рис. 6 Вінберга в русі: ортогоналізація Грама — Шмідта для скалярного добутку в E³. f₁ = e₁; f₂ — єдиний вектор площини e₂ + V₁ (V₁ = ⟨e₁⟩), ортогональний до V₁; f₃ — єдиний вектор площини e₃ + V₂, ортогональний до V₂ = ⟨e₁, e₂⟩. Матриця переходу від {eₖ} до {fₖ} — верхньотрикутна з одиницями, тож кутові мінори не змінюються: δₖ = q(f₁)⋯q(fₖ), звідки q(fₖ) = δₖ/δₖ₋₁ (теорема 2).",
)
def gram_schmidt_3d(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(6.6, 6.2))
    ax = fig.add_subplot(projection="3d")
    fig.subplots_adjust(0, 0, 1, 1)
    gram = B.gram(lambda u, v: Fraction(float(np.dot(u, v))).limit_denominator(10**6), E3.tolist())
    f = np.array(B.jacobi_basis(gram), dtype=float) @ E3  # fₖ у стандартних координатах
    assert np.allclose(f @ f.T, np.diag(np.diag(f @ f.T)), atol=1e-6)
    s = np.linspace(-1.3, 1.3, 2)
    S, T = np.meshgrid(s, s)

    def plane(origin, u, v, c, alpha):
        P = origin + S[..., None] * u + T[..., None] * v
        ax.plot_surface(P[..., 0], P[..., 1], P[..., 2], color=c, alpha=alpha, edgecolor="none")

    def arrow(v, c, lab, start=np.zeros(3), ls="-"):
        ax.plot(*np.c_[start, start + v], color=c, lw=2.6, ls=ls)
        ax.scatter(*(start + v), color=c, s=18)
        ax.text(*(start + v * 1.08), lab, color=c, fontsize=13)

    def update(fr):
        ax.clear()
        plane(np.zeros(3), E3[0], E3[1], BLUE, 0.13)  # V₂
        plane(E3[2], E3[0], E3[1], GREEN, 0.10)  # e₃ + V₂
        ax.plot(*np.c_[-1.4 * E3[0], 1.4 * E3[0]], color=GREY, lw=1.2)
        ax.plot(*np.c_[E3[1] - 1.4 * E3[0], E3[1] + 1.4 * E3[0]], color=GREY, lw=1.2, ls="--")
        arrow(E3[0], INK, r"$e_1=f_1$")
        arrow(E3[1], INK, r"$e_2$", ls=":")
        arrow(E3[2], INK, r"$e_3$", ls=":")
        arrow(f[1], RUST, r"$f_2$")
        arrow(f[2], PURPLE, r"$f_3$")
        ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), zlim=(-0.4, 1.3))
        ax.set_box_aspect((1, 1, 0.75))
        ax.set_axis_off()
        ax.view_init(elev=22, azim=-70 + 6 * fr)
        ax.set_title(r"$f_k\in e_k+V_{k-1}$, $f_k\perp V_{k-1}$", fontsize=13)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-inertia-3d",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Теорема 3 і закон інерції для q = x₁² + x₂² − x₃², сигнатура (2, 1). Сірий — ізотропний конус q = 0. Синя площина x₃ = 0 перетинає конус лише в нулі: на ній q додатно визначена, і її розмірність 2 = k — максимальна. Руда площина, нахилена сильніше за конус, перетинає його по двох прямих: на ній q набуває обох знаків. Площини розмірності 3 > k, на якій q > 0, бути не може: вона перетнула б від'ємну вісь x₃ ненульовим вектором.",
)
def inertia_3d(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(6.6, 6.2))
    ax = fig.add_subplot(projection="3d")
    fig.subplots_adjust(0, 0, 1, 1)
    th = np.linspace(0, 2 * np.pi, 60)
    r = np.linspace(-1.2, 1.2, 25)
    TH, R = np.meshgrid(th, r)
    s = np.linspace(-1.2, 1.2, 2)
    S, T = np.meshgrid(s, s)

    def update(fr):
        ax.clear()
        ax.plot_surface(R * np.cos(TH), R * np.sin(TH), R, color=GREY, alpha=0.25, edgecolor="none")
        ax.plot_surface(S, T, 0 * S, color=BLUE, alpha=0.3, edgecolor="none")
        u, v = np.array([0.0, 1.0, 0.0]), np.array([1.0, 0.0, 1.6]) / np.linalg.norm([1, 0, 1.6])
        P = S[..., None] * u + T[..., None] * v * 1.3
        ax.plot_surface(P[..., 0], P[..., 1], P[..., 2], color=RUST, alpha=0.3, edgecolor="none")
        for sgn in (1, -1):  # прямі перетину рудої площини з конусом: x₂² = x₃² − x₁²
            a = np.sqrt(1.6**2 - 1)
            d = np.array([1.0, sgn * a, 1.6]) / np.linalg.norm([1, a, 1.6])
            ax.plot(*np.c_[-1.4 * d, 1.4 * d], color=RUST, lw=2.2)
        ax.plot([0, 0], [0, 0], [-1.3, 1.3], color=GREEN, lw=2.4)
        ax.text(0.05, 0, 1.35, r"$x_3$: $q<0$", color=GREEN, fontsize=12)
        ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), zlim=(-1.2, 1.2))
        ax.set_box_aspect((1, 1, 1))
        ax.set_axis_off()
        ax.view_init(elev=14, azim=-60 + 6 * fr)
        ax.set_title(r"$q=x_1^2+x_2^2-x_3^2$: $k=2$", fontsize=13)

    return FuncAnimation(fig, update, frames=60)


JACOBI_A = [[2, 1, 0, 1], [1, -1, 2, 0], [0, 2, 1, 1], [1, 0, 1, -2]]


@figure(
    f"{NODE}-jacobi",
    node=NODE,
    caption="Метод Якобі (теорема 4) для симетричної матриці 4 × 4. Ліворуч — кутові мінори 1, δ₁, …, δ₄; кожна зміна знака між сусідніми стовпцями (тут дві: δ₁ → δ₂ і δ₃ → δ₄) дає один від'ємний квадрат. Посередині — q(fₖ) = δₖ/δₖ₋₁ (18): діагональ у базисі Грама — Шмідта. Праворуч — власні числа матриці: знаки інші за величиною, але кількість від'ємних та сама (закон інерції).",
)
def jacobi(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.2))
    d = [float(x) for x in B.corner_minors(JACOBI_A)]
    qf = [d[k + 1] / d[k] for k in range(4)]
    ev = np.linalg.eigvalsh(np.array(JACOBI_A, dtype=float))
    k, l_ = B.jacobi_inertia(JACOBI_A)
    for ax, vals, labels, title in (
        (axs[0], d, ["1"] + [rf"$\delta_{i}$" for i in range(1, 5)], "кутові мінори"),
        (axs[1], qf, [rf"$q(f_{i})$" for i in range(1, 5)], r"$\delta_k/\delta_{k-1}$"),
        (axs[2], list(ev), [rf"$\lambda_{i}$" for i in range(1, 5)], "власні числа"),
    ):
        cols = [BLUE if v > 0 else RUST for v in vals]
        ax.bar(range(len(vals)), vals, color=cols)
        ax.axhline(0, color=INK, lw=0.8)
        ax.set_xticks(range(len(vals)), labels)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_title(title, fontsize=12)
    fig.suptitle(f"сигнатура ({k}, {l_})", fontsize=13)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-symplectic",
    node=NODE,
    caption="Кососиметрична функція — орієнтована площа. Ліворуч — α(x, y) = det(x, y) на ℝ² (приклад 4): площа паралелограма зі знаком; α(y, x) = −α(x, y), і α(x, x) = 0 — кожен вектор ортогональний сам собі. Праворуч — симплектичний базис (теорема 6): будь-яку пару з α(e₁, e₂) ≠ 0 можна нормувати до α = 1; e₂ можна зсунути вздовж e₁ (e₂ + te₁) — площа не зміниться, тому симплектичний базис далеко не єдиний.",
)
def symplectic(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12, 5.4))
    for ax in (ax0, ax1):
        _plain(ax, 2.3)
        _axes(ax, 2.3)
    x, y = np.array([1.6, 0.4]), np.array([0.5, 1.3])
    ax0.fill([0, x[0], x[0] + y[0], y[0]], [0, x[1], x[1] + y[1], y[1]], color=BLUE, alpha=0.25)
    _arrow(ax0, x, BLUE, r"$x$")
    _arrow(ax0, y, GREEN, r"$y$")
    val = B.value(
        B.DET2,
        [Fraction(1.6).limit_denominator(), Fraction(0.4).limit_denominator()],
        [Fraction(0.5), Fraction(1.3).limit_denominator()],
    )
    ax0.text(0.7, 0.75, rf"$\alpha(x,y)$ = {float(val):.2f}", fontsize=12, color=INK)
    ax0.set_title(r"$\alpha(x,y)=\det(x,y)$", fontsize=13)
    e1 = np.array([1.2, 0.3])
    e2 = np.array([-0.2, 1 / 1.2 + 0.05])
    e2 = e2 / (e1[0] * e2[1] - e1[1] * e2[0])
    for t, c in ((0.0, GREEN), (0.8, PURPLE), (-0.7, GOLD)):
        v = e2 + t * e1
        ax1.fill(
            [0, e1[0], e1[0] + v[0], v[0]], [0, e1[1], e1[1] + v[1], v[1]], color=c, alpha=0.18
        )
        _arrow(ax1, v, c, rf"$e_2{'+' if t > 0 else '-'}{abs(t)}e_1$" if t else r"$e_2$")
    _arrow(ax1, e1, BLUE, r"$e_1$")
    ax1.set_title(r"$\alpha(e_1,e_2+te_1)=1$", fontsize=13)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-sylvester",
    node=NODE,
    caption="Задача 1: q = 5x₁² + x₂² + λx₃² + 4x₁x₂ − 2x₁x₃ − 2x₂x₃. Кутові мінори δ₁ = 5, δ₂ = 1, δ₃ = λ − 2 (зелена пряма). За Сильвестром q > 0 ⇔ λ > 2, за Якобі при λ < 2 одна зміна знака в 1, 5, 1, λ − 2, тож сигнатура (2, 1). Криві — власні числа матриці як функції λ: рівно одне перетинає нуль, і саме в λ = 2 (рангу 2, сигнатура (2, 0)).",
)
def task_sylvester(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8.5, 5))
    ax.spines[["top", "right"]].set_visible(False)
    lam = np.linspace(-2, 6, 400)
    evs = np.array([np.linalg.eigvalsh([[5, 2, -1], [2, 1, -1], [-1, -1, t]]) for t in lam])
    for i, c in enumerate((RUST, PURPLE, BLUE)):
        ax.plot(lam, evs[:, i], color=c, lw=1.8, label=rf"$\lambda_{i + 1}(A)$")
    ax.plot(lam, lam - 2, color=GREEN, lw=1.6, ls="--", label=r"$\delta_3=\lambda-2$")
    ax.axhline(0, color=INK, lw=0.8)
    ax.axvline(2, color=GREY, lw=1, ls=":")
    ax.axvspan(2, 6, color=BLUE, alpha=0.07)
    ax.text(3.6, 6.3, "(3, 0): q > 0", color=BLUE, fontsize=12)
    ax.text(-1.7, 6.3, "(2, 1)", color=RUST, fontsize=12)
    ax.set_xlabel(r"$\lambda$")
    ax.set_ylim(-4, 7.5)
    ax.legend(frameon=False, loc="lower right")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-trace-form",
    node=NODE,
    caption="Задача 2: α(X, Y) = tr XY на L₃(ℝ). Ліворуч — матриця α у базисі матричних одиниць E₁₁, E₁₂, …, E₃₃: tr E_ij E_kl = 1 лише при k = j, l = i, тож діагональні E_ii дають одиниці на діагоналі, а пари E_ij, E_ji (i ≠ j) — блоки (0 1; 1 0). Праворуч — розклад L₃ = Sym ⊕ Skew, ортогональний щодо α: на симетричних tr S² = Σs²ᵢⱼ > 0 (dim 6), на кососиметричних tr K² = −Σk²ᵢⱼ < 0 (dim 3). Сигнатура (n(n+1)/2, n(n−1)/2) = (6, 3).",
)
def task_trace_form(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12, 5))
    t = np.array(B.trace_form(3), dtype=float)
    ax0.imshow(t, cmap="Blues", vmin=0, vmax=1.4)
    labels = [f"{i + 1}{j + 1}" for i in range(3) for j in range(3)]
    ax0.set_xticks(range(9), labels, fontsize=9)
    ax0.set_yticks(range(9), labels, fontsize=9)
    ax0.set_title(r"$\mathrm{tr}\,E_{ij}E_{kl}$", fontsize=12)
    ev = np.sort(np.linalg.eigvalsh(t))[::-1]
    ax1.bar(range(9), ev, color=[BLUE if v > 0 else RUST for v in ev])
    ax1.axhline(0, color=INK, lw=0.8)
    ax1.spines[["top", "right"]].set_visible(False)
    ax1.set_xticks([])
    ax1.text(1.5, 1.08, "Sym: 6", color=BLUE, fontsize=12)
    ax1.text(6.3, -1.18, "Skew: 3", color=RUST, fontsize=12)
    ax1.set_ylim(-1.35, 1.3)
    ax1.set_title("власні числа: сигнатура (6, 3)", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-zp-circles",
    node=NODE,
    caption="Задача 3 і лема 1: «кола» q(x) = 1 у площині 𝔽ₚ². Синє — x² + y², руде — x² + xy + y². Невироджена бінарна форма над 𝔽ₚ завжди представляє 1 (лема 1), і розв'язків рівно p − (−det/p): p − 1 або p + 1 залежно від того, чи −det — квадрат. Для x² + xy + y² det = 3/4: при p = 7, 13 (p ≡ 1 mod 3) — p − 1 точок, при p = 11 — p + 1. Над 𝔽₁₃ і 𝔽₁₁ ця форма еквівалентна x² + y², бо 3 — квадрат (p ≡ ±1 mod 12); над 𝔽₇ — x² + εy².",
)
def task_zp_circles(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.9))
    for ax, p in zip(axs, (7, 11, 13), strict=True):
        a1 = [[1, 0], [0, 1]]
        a2 = B.matrix_of_quadratic({(0, 0): 1, (0, 1): 1, (1, 1): 1}, 2, p)
        g = np.arange(p)
        X, Y = np.meshgrid(g, g)
        ax.scatter(X, Y, s=4, color=GREY)
        c1 = np.array(B.conic_points(a1, p))
        c2 = np.array(B.conic_points(a2, p))
        ax.scatter(
            c1[:, 0],
            c1[:, 1],
            s=70,
            facecolors="none",
            edgecolors=BLUE,
            lw=1.6,
            label=f"x²+y²: {len(c1)}",
        )
        ax.scatter(c2[:, 0], c2[:, 1], s=26, color=RUST, label=f"x²+xy+y²: {len(c2)}")
        ax.set_aspect("equal")
        ax.set_xticks([0, p - 1])
        ax.set_yticks([0, p - 1])
        ax.spines[["top", "right"]].set_visible(False)
        cls = B.discriminant_class(a2, p)
        ax.set_title(
            rf"$\mathbb{{F}}_{{{p}}}$: 3 — {'квадрат' if cls == 'square' else 'невичет'}",
            fontsize=12,
        )
        ax.legend(
            frameon=False, fontsize=9, loc="upper center", bbox_to_anchor=(0.5, -0.06), ncol=2
        )
    fig.tight_layout()
    return fig
