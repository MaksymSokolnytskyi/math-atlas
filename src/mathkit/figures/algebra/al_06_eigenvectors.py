"""Вінберг, гл. 6 §2 — власні вектори: що оператор робить з колом і які прямі він зберігає (три
типи 2×2), характеристичний многочлен і його корені, комплексифікація — інваріантна площина й
спіраль для λ ± iμ (обертова webp), кратності (алгебраїчна vs геометрична, теорема 4), проектор
і відбиття для косого розкладу V = U ⊕ W; задачі — Фібоначчі через власні значення, вісь
повороту, стаціонарний розподіл ланцюга Маркова."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import linear_operators as L
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.06.02"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _arrow(ax, v, c, lab=None, start=(0, 0), lw=2.0, at=1.12):
    ax.annotate(
        "",
        xy=(start[0] + v[0], start[1] + v[1]),
        xytext=start,
        arrowprops={"arrowstyle": "-|>", "color": c, "lw": lw, "mutation_scale": 13},
    )
    if lab:
        ax.text(start[0] + at * v[0], start[1] + at * v[1], lab, color=c, fontsize=12)


MATS = [
    (np.array([[1.5, 0.5], [0.5, 1.0]]), "diagonalizable: two eigenlines"),
    (np.array([[1.0, 0.8], [0.0, 1.0]]), "shear: one eigenline, dim $V_1=1<2$"),
    (np.array([[0.8, -0.9], [0.9, 0.8]]), "rotation-scaling: no real eigenvectors"),
]


@figure(
    f"{NODE}-eigenlines",
    node=NODE,
    caption="Означення 1: власний вектор — той, що лише розтягується (пряма ⟨e⟩ інваріантна). Сірі стрілки — 16 векторів одиничного кола, кольорові — їхні образи. Ліворуч — симетрична матриця: дві власні прямі (пунктир), уздовж яких образ паралельний вектору. У центрі — зсув [[1, 0,8], [0, 1]]: корінь 1 подвійний, але власна пряма одна (dim V₁ = 1 < 2 — теорема 4 не виконана). Праворуч — поворот з розтягом: жодна пряма не зберігається, f(t) не має дійсних коренів.",
)
def eigenlines(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 3, figsize=(15, 5.2))
    th = np.linspace(0, 2 * np.pi, 16, endpoint=False)
    circ = np.linspace(0, 2 * np.pi, 300)
    for ax, (a, ttl) in zip(axes, MATS, strict=True):
        ax.plot(np.cos(circ), np.sin(circ), color=GREY, lw=0.8)
        img = a @ np.stack([np.cos(circ), np.sin(circ)])
        ax.plot(*img, color=BLUE, lw=1.2, alpha=0.6)
        for t in th:
            v = np.array([math.cos(t), math.sin(t)])
            ax.plot([0, v[0]], [0, v[1]], color=GREY, lw=0.6)
            w = a @ v
            ax.annotate(
                "",
                xy=w,
                xytext=v,
                arrowprops={"arrowstyle": "->", "color": GOLD, "lw": 0.9, "alpha": 0.8},
            )
        w, vecs = np.linalg.eig(a)
        seen = []
        for k in range(2):
            d = np.real(vecs[:, k])
            if abs(w[k].imag) < 1e-12 and all(abs(d[0] * e[1] - d[1] * e[0]) > 1e-6 for e in seen):
                seen.append(d)
                ax.plot(
                    [-2.2 * d[0], 2.2 * d[0]],
                    [-2.2 * d[1], 2.2 * d[1]],
                    color=RUST,
                    ls="--",
                    lw=1.4,
                )
                _arrow(ax, d, RUST)
                _arrow(ax, w[k].real * d, PURPLE, rf"$\lambda={w[k].real:.2f}$", lw=2.6)
        ax.set_xlim(-2.2, 2.2)
        ax.set_ylim(-2.2, 2.2)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(ttl, fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-char-poly",
    node=NODE,
    caption="Теорема 1: власні значення — корені f(t) = det(tE − A). Для трьох матриць з рисунка вище: дві різні дійсні точки перетину з віссю (діагоналізовна), дотик у t = 1 (подвійний корінь зсуву) і парабола над віссю (поворот з розтягом: корені 0,8 ± 0,9i — комплексні, власні вектори є лише в комплексифікації). Підписи — tr A і det A: f(t) = t² − tr A·t + det A.",
)
def char_poly(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10, 5))
    _spines(ax)
    t = np.linspace(-0.6, 2.6, 400)
    for (a, ttl), c in zip(MATS, (BLUE, GREEN, RUST), strict=True):
        f = np.poly(a)
        ax.plot(
            t,
            np.polyval(f, t),
            color=c,
            lw=2.2,
            label=f"{ttl}  (tr = {np.trace(a):.2f}, det = {np.linalg.det(a):.2f})",
        )
        for r in np.roots(f):
            if abs(r.imag) < 1e-9:
                ax.plot(r.real, 0, "o", color=c, ms=8)
    ax.axhline(0, color=INK, lw=0.8)
    ax.set_xlabel("$t$")
    ax.set_ylabel(r"$f_{\mathcal{A}}(t)=\det(tE-A)$")
    ax.set_ylim(-0.6, 2.2)
    ax.legend(frameon=False, loc="upper center", fontsize=10)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-complexification",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Пропозиція 1 і теорема 2: оператор у ℝ³ з власними значеннями 0,9 ± 0,35i і 1,02. Комплексному власному вектору x + iy відповідає інваріантна площина ⟨x, y⟩ (синя), на якій 𝒜 у базисі {x, y} має матрицю [[λ, μ], [−μ, λ]] — поворот з розтягом, тож орбіта точки площини — спіраль, що не виходить з площини. Дійсний власний вектор (червоний) — інваріантна пряма. Точка поза ними (зелена) рухається по спіралі, що повільно відходить від площини вздовж червоної прямої.",
)
def complexification(rng: np.random.Generator) -> FuncAnimation:
    c = np.array([[1.0, 0.3, 0.2], [0.0, 1.0, 0.4], [0.2, -0.3, 1.0]])
    lam, mu = 0.9, 0.35
    a = c @ L.block_diag(np.array([[lam, mu], [-mu, lam]]), np.array([[1.02]])) @ np.linalg.inv(c)
    basis, _ = L.real_invariant_plane(a)
    x, y = basis[:, 0], basis[:, 1]
    nrm = max(np.linalg.norm(x), np.linalg.norm(y))
    x, y = x / nrm, y / nrm
    z = c[:, 2] / np.linalg.norm(c[:, 2])
    p0 = 1.3 * x
    q0 = 1.2 * y + 0.25 * z
    orbit_p = [p0]
    orbit_q = [q0]
    for _ in range(40):
        orbit_p.append(a @ orbit_p[-1])
        orbit_q.append(a @ orbit_q[-1])
    orbit_p, orbit_q = np.array(orbit_p), np.array(orbit_q)
    s, t = np.meshgrid(np.linspace(-1.5, 1.5, 2), np.linspace(-1.5, 1.5, 2))
    fig = plt.figure(figsize=(6.6, 6.4))
    ax = fig.add_subplot(projection="3d")
    fig.subplots_adjust(0, 0, 1, 1)

    def update(fr):
        ax.clear()
        plane = s[..., None] * x + t[..., None] * y
        ax.plot_surface(plane[..., 0], plane[..., 1], plane[..., 2], color=BLUE, alpha=0.18)
        ax.plot(*np.array([-1.6 * z, 1.6 * z]).T, color=RUST, lw=2.2)
        ax.plot(*orbit_p.T, color=BLUE, lw=1.0, alpha=0.5)
        ax.scatter(*orbit_p.T, color=BLUE, s=10)
        ax.plot(*orbit_q.T, color=GREEN, lw=1.0, alpha=0.5)
        ax.scatter(*orbit_q.T, color=GREEN, s=10)
        ax.text(*(1.7 * z), "real eigenvector", color=RUST, fontsize=10)
        ax.set(xlim=(-1.5, 1.5), ylim=(-1.5, 1.5), zlim=(-1.5, 1.5))
        ax.set_box_aspect((1, 1, 1))
        ax.set_axis_off()
        ax.view_init(elev=48, azim=-60 + 3 * fr)
        ax.set_title(
            r"$\lambda\pm i\mu=0.9\pm0.35i$: invariant plane $\langle x,y\rangle$", fontsize=12
        )

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-multiplicities",
    node=NODE,
    caption="Наслідок пропозиції 2 і теорема 4: геометрична кратність dim V_λ (суцільні стовпці) не перевищує алгебраїчної (контур). Базис із власних векторів існує лише там, де для всіх λ стовпці заповнені до контуру і сума кратностей дорівнює n: ℰ і diag(2, 2, 5) — так; J₂(1) ⊕ (2) і d/dx на многочленах степеня ≤ 3 (приклад 6: корінь 0 кратності 4, dim V₀ = 1) — ні.",
)
def multiplicities(rng: np.random.Generator) -> plt.Figure:
    cases = [
        (r"$\mathcal{E}$ (3×3)", np.eye(3, dtype=int).tolist(), [1]),
        ("diag(2, 2, 5)", [[2, 0, 0], [0, 2, 0], [0, 0, 5]], [2, 5]),
        (r"$J_2(1)\oplus(2)$", [[1, 1, 0], [0, 1, 0], [0, 0, 2]], [1, 2]),
        (r"$d/dx$, deg $\leq 3$", L.derivative_monomial(3), [0]),
    ]
    fig, axes = plt.subplots(1, 4, figsize=(15, 4.4), sharey=True)
    for ax, (ttl, a, eig) in zip(axes, cases, strict=True):
        _spines(ax)
        ms = L.multiplicities(a, eig)
        xs = np.arange(len(eig))
        ax.bar(xs, [k for k, _ in ms], color="none", edgecolor=INK, lw=1.5, width=0.6)
        ok = all(k == d for k, d in ms)
        ax.bar(xs, [d for _, d in ms], color=GREEN if ok else RUST, alpha=0.7, width=0.6)
        ax.set_xticks(xs, [rf"$\lambda={lam}$" for lam in eig])
        ax.set_title(ttl + (": eigenbasis" if ok else ": no eigenbasis"), fontsize=12)
    axes[0].set_ylabel(r"multiplicity (outline) vs dim $V_\lambda$ (filled)")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-projector",
    node=NODE,
    caption="Приклади 4–5: косий розклад площини V = U ⊕ W. Проектор 𝒫 на U паралельно W відкидає W-компоненту: 𝒫(y + z) = y (точки сунуться вздовж W до U); відбиття ℛ(y + z) = y − z змінює її знак. Власні підпростори: U = V₁(𝒫) = V₁(ℛ), W = V₀(𝒫) = V₋₁(ℛ); у базисі (u, w) матриці diag(1, 0) і diag(1, −1). 𝒫² = 𝒫, ℛ² = ℰ (задачі 2–3). Проектор не ортогональний — W не перпендикулярна U.",
)
def projector(rng: np.random.Generator) -> plt.Figure:
    u = np.array([[1.0], [0.3]])
    w = np.array([[0.6], [1.0]])
    p, r = L.projector(u, w), L.reflection(u, w)
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.6))
    pts = rng.uniform(-1.4, 1.4, size=(2, 14))
    for ax, (op, ttl, c) in zip(
        axes,
        ((p, r"projector $\mathcal{P}$", BLUE), (r, r"reflection $\mathcal{R}$", RUST)),
        strict=True,
    ):
        for vec, lab, col in ((u[:, 0], "$U$", INK), (w[:, 0], "$W$", GREEN)):
            d = vec / np.linalg.norm(vec)
            ax.plot([-2.6 * d[0], 2.6 * d[0]], [-2.6 * d[1], 2.6 * d[1]], color=col, lw=1.2)
            ax.text(2.4 * d[0], 2.4 * d[1] + 0.12, lab, color=col, fontsize=13)
        img = op @ pts
        for k in range(pts.shape[1]):
            ax.plot(*pts[:, k], "o", color=GREY, ms=5)
            ax.annotate(
                "",
                xy=img[:, k],
                xytext=pts[:, k],
                arrowprops={"arrowstyle": "->", "color": c, "lw": 1.1, "alpha": 0.8},
            )
            ax.plot(*img[:, k], "o", color=c, ms=4)
        ax.set_xlim(-2.4, 2.4)
        ax.set_ylim(-2.4, 2.4)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(ttl + r": moves along $W$", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-fibonacci",
    node=NODE,
    caption="Задача 5: (F_{n+1}, F_n) = Aⁿ(1, 0), A = [[1, 1], [1, 0]]. Власні значення φ = 1,618…, ψ = −0,618… дають Fₙ = (φⁿ − ψⁿ)/√5. Ліворуч — вектори (F_{n+1}, F_n) швидко притискаються до власної прямої φ (пунктир): компонента вздовж ψ-прямої множиться на |ψ| < 1. Праворуч — відносна похибка наближення Fₙ ≈ φⁿ/√5 спадає як |ψ/φ|ⁿ.",
)
def task_fibonacci(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 5))
    phi, psi = (1 + math.sqrt(5)) / 2, (1 - math.sqrt(5)) / 2
    v = np.array([1.0, 0.0])
    pts = [v]
    a = np.array([[1.0, 1.0], [1.0, 0.0]])
    for _ in range(7):
        pts.append(a @ pts[-1])
    pts = np.array(pts)
    for lam, c, lab in ((phi, RUST, r"$\varphi$"), (psi, GREEN, r"$\psi$")):
        d = np.array([lam, 1.0])
        d = d / np.linalg.norm(d)
        ax0.plot([-25 * d[0], 25 * d[0]], [-25 * d[1], 25 * d[1]], color=c, ls="--", lw=1.2)
        ax0.text(20 * d[0], 20 * d[1] + 0.5, f"eigenline {lab}", color=c, fontsize=11)
    ax0.plot(pts[:, 0], pts[:, 1], "o-", color=BLUE, lw=1.2, ms=6)
    for k, (x, y) in enumerate(pts[:6]):
        ax0.text(x + 0.3, y - 0.7, rf"$A^{k}e_1$", fontsize=9, color=BLUE)
    ax0.set_xlim(-3, 23)
    ax0.set_ylim(-3, 15)
    ax0.set_aspect("equal")
    _spines(ax0)
    ax0.set_xlabel(r"$F_{n+1}$")
    ax0.set_ylabel(r"$F_n$")
    ns = np.arange(1, 41)
    exact = np.array([L.fibonacci_matrix_power(int(n)) for n in ns], dtype=float)
    err = np.abs(phi**ns / math.sqrt(5) - exact) / exact
    _spines(ax1)
    ax1.semilogy(ns, err, "o", color=BLUE, ms=4, label=r"$|\varphi^n/\sqrt{5}-F_n|/F_n$")
    ax1.semilogy(ns, (abs(psi) / phi) ** ns, color=RUST, lw=1.4, label=r"$|\psi/\varphi|^n$")
    ax1.set_xlabel("$n$")
    ax1.legend(frameon=False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-markov",
    node=NODE,
    caption="Задача 6: ланцюг Маркова з трьома станами. Стаціонарний розподіл π — власний вектор Pᵀ з власним значенням 1. Ліворуч — розподіли x_k = x₀Pᵏ з трьох різних стартів сходяться до π у трикутнику ймовірностей (симплексі). Праворуч — відстань до π спадає як |λ₂|ᵏ, де λ₂ — друге за модулем власне значення (спектральний розрив 1 − |λ₂| керує швидкістю, як у PageRank).",
)
def task_markov(rng: np.random.Generator) -> plt.Figure:
    p = np.array([[0.9, 0.1, 0.0], [0.2, 0.7, 0.1], [0.1, 0.3, 0.6]])
    pi = L.stationary_distribution(p)
    corners = np.array([[0.0, 0.0], [1.0, 0.0], [0.5, math.sqrt(3) / 2]])
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 5))
    tri = np.vstack([corners, corners[:1]])
    ax0.plot(tri[:, 0], tri[:, 1], color=INK, lw=1)
    for k, lab in enumerate(("state 1", "state 2", "state 3")):
        ax0.text(*(corners[k] + np.array([-0.05, -0.06 if k < 2 else 0.03])), lab, fontsize=10)
    lam2 = sorted(np.abs(np.linalg.eigvals(p)))[-2]
    for x0, c in zip(np.eye(3), (BLUE, GREEN, RUST), strict=True):
        xs = [x0]
        for _ in range(40):
            xs.append(xs[-1] @ p)
        xs = np.array(xs)
        pts = xs @ corners
        ax0.plot(pts[:, 0], pts[:, 1], "o-", color=c, ms=3, lw=1)
        ax1.semilogy(np.linalg.norm(xs - pi, axis=1, ord=1), color=c, lw=1.6)
    ax0.plot(*(pi @ corners), "*", color=GOLD, ms=18, mec=INK, label=r"$\pi$: $\pi P=\pi$")
    ax0.legend(frameon=False, loc="upper right")
    ax0.set_aspect("equal")
    ax0.axis("off")
    ks = np.arange(41)
    ax1.semilogy(
        ks,
        1.5 * lam2**ks,
        color=INK,
        ls="--",
        lw=1.2,
        label=rf"$|\lambda_2|^k$, $|\lambda_2|$ = {lam2:.3f}",
    )
    _spines(ax1)
    ax1.set_xlabel("$k$")
    ax1.set_ylabel(r"$\|x_k-\pi\|_1$")
    ax1.legend(frameon=False)
    fig.tight_layout()
    return fig
