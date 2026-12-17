"""Вінберг, гл. 5 §5 — евклідів простір: рис. 7 (найближча точка підпростору) обертовою 3D-анімацією,
Коші — Буняковський для функцій, ортогоналізація 1, x, x², x³ (приклад 5) і найближчий до x³ тричлен
(приклад 6), об'єм як основа × висота і √det G (теорема 4), QR як Грам — Шмідт стовпців (задача 2);
задачі — двогранний кут тетраедра (обертова 3D), МНК як проєкція, об'єм правильного симплекса."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import affine as A
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.05.05"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _arrow3(ax, v, c, lab, start=np.zeros(3), ls="-", lw=2.6, at=1.06):
    ax.plot(*np.c_[start, start + v], color=c, lw=lw, ls=ls)
    ax.scatter(*(start + v), color=c, s=18)
    if lab:
        ax.text(*(start + v * at), lab, color=c, fontsize=13)


@figure(
    f"{NODE}-projection-3d",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Рис. 7 Вінберга в русі (теорема 2). x = y + z, y = pr_U x ∈ U, z = ort_U x ⊥ U. Для будь-якого іншого y′ ∈ U вектор z′ = x − y′ = z + u, u = y − y′ ∈ U, і за Піфагором |z′|² = |z|² + |u|² > |z|². Тому pr_U x — єдина найближча до x точка площини U, а ρ(x, U) = |ort_U x|.",
)
def projection_3d(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(6.6, 6.2))
    ax = fig.add_subplot(projection="3d")
    fig.subplots_adjust(0, 0, 1, 1)
    basis = np.array([[1.0, 0.0, 0.0], [0.3, 1.0, 0.0]])
    x = np.array([0.7, 0.9, 1.2])
    y = A.projection(x, basis)
    yp = np.array([1.3, 0.2, 0.0])
    s = np.linspace(-0.6, 1.8, 2)
    S, T = np.meshgrid(s, s)

    def update(fr):
        ax.clear()
        P = S[..., None] * basis[0] + T[..., None] * basis[1]
        ax.plot_surface(P[..., 0], P[..., 1], P[..., 2], color=BLUE, alpha=0.15, edgecolor="none")
        _arrow3(ax, x, INK, r"$x$")
        _arrow3(ax, y, BLUE, r"$y=\mathrm{pr}_U x$")
        _arrow3(ax, x - y, RUST, r"$z$", start=y, at=0.5)
        _arrow3(ax, yp, PURPLE, r"$y'$")
        _arrow3(ax, x - yp, GOLD, r"$z'$", start=yp, at=0.55)
        _arrow3(ax, yp - y, GREEN, r"$u$", start=y, lw=2.0, at=0.5)
        # прямий кут між z і U
        e = (x - y) / np.linalg.norm(x - y) * 0.12
        f = (yp - y) / np.linalg.norm(yp - y) * 0.12
        ax.plot(*np.c_[y + e, y + e + f, y + f], color=INK, lw=1)
        ax.text(1.5, 1.7, 0, r"$U$", color=BLUE, fontsize=14)
        ax.set(xlim=(-0.3, 1.6), ylim=(-0.3, 1.6), zlim=(0, 1.3))
        ax.set_box_aspect((1, 1, 0.7))
        ax.set_axis_off()
        ax.view_init(elev=20, azim=-80 + 6 * fr)
        d, d2 = np.linalg.norm(x - y), np.linalg.norm(x - yp)
        ax.set_title(rf"$|z|$ = {d:.3f} < $|z'|$ = {d2:.3f}", fontsize=13)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-cauchy-bunyakovsky",
    node=NODE,
    caption="Коші — Буняковський у C₂[0, 1] (приклад 4). Ліворуч — пари функцій і «кут» між ними: cos φ = (f, g)/(|f||g|). Ортогональні sin 2πx і cos 2πx мають φ = 90°, а x і x² — лише ≈ 14,5°: майже пропорційні. Праворуч — (24): (∫f)² ≤ ∫f², тобто кут між f і сталою 1. Для fₐ(x) = 1 + a·(x − ½) зазор ∫f² − (∫f)² = a²/12 — дисперсія; рівність лише для сталої (a = 0).",
)
def cauchy_bunyakovsky(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.8))
    for ax in (ax0, ax1):
        _spines(ax)
    x = np.linspace(0, 1, 2001)
    pairs = [
        (np.sin(2 * np.pi * x), np.cos(2 * np.pi * x), r"$\sin 2\pi x,\ \cos 2\pi x$", BLUE),
        (x, x**2, r"$x,\ x^2$", RUST),
        (np.ones_like(x), np.exp(x), r"$1,\ e^x$", GREEN),
    ]
    for k, (f, g, lab, c) in enumerate(pairs):
        ip = np.trapezoid(f * g, x)
        nf, ng = np.sqrt(np.trapezoid(f * f, x)), np.sqrt(np.trapezoid(g * g, x))
        phi = np.degrees(np.arccos(np.clip(ip / (nf * ng), -1, 1)))
        ax0.plot(x, f + 2.6 * k, color=c, lw=1.6)
        ax0.plot(x, g + 2.6 * k, color=c, lw=1.6, ls="--")
        ax0.text(1.03, 2.6 * k + 0.3, lab + "\n" + rf"$\varphi$ = {phi:.1f}°", color=c, fontsize=11)
    ax0.set_xlim(0, 1.45)
    ax0.set_yticks([])
    ax0.set_title(r"angle in $C_2[0,1]$: $\cos\varphi=(f,g)/(|f||g|)$", fontsize=12)
    a = np.linspace(-3, 3, 121)
    gap = [
        np.trapezoid((1 + t * (x - 0.5)) ** 2, x) - np.trapezoid(1 + t * (x - 0.5), x) ** 2
        for t in a
    ]
    ax1.plot(a, gap, color=PURPLE, lw=2, label=r"$\int f_a^2-(\int f_a)^2$")
    ax1.plot(a, a**2 / 12, color=INK, lw=1, ls=":", label=r"$a^2/12$")
    ax1.plot([0], [0], "o", color=RUST, ms=7)
    ax1.text(0.15, 0.03, "equality: constant", color=RUST, fontsize=11)
    ax1.legend(frameon=False)
    ax1.set_xlabel(r"$a$")
    ax1.set_title(r"(24): $(\int f)^2\leq\int f^2$, $f_a=1+a(x-\frac{1}{2})$", fontsize=12)
    return fig


@figure(
    f"{NODE}-legendre",
    node=NODE,
    caption="Приклад 5: ортогоналізація 1, x, x², x³ у C₂[0, 1] дає зсунуті многочлени Лежандра f₁ = 1, f₂ = x − ½, f₃ = x² − x + ⅙, f₄ = x³ − 3/2·x² + 3/5·x − 1/20; |fₖ|² = 1, 1/12, 1/180, 1/2800. Праворуч — приклад 6: найближчий до x³ тричлен p = 3/2·x² − 3/5·x + 1/20 = x³ − f₄. Похибка x³ − p = f₄ ортогональна до всіх тричленів, і ρ = |f₄| = 1/(20√7) ≈ 0,0189. Для порівняння: тейлорівський «тричлен» 0 у нулі дає похибку |x³| = 1/√7 ≈ 0,378.",
)
def legendre(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.8))
    for ax in (ax0, ax1):
        _spines(ax)
    x = np.linspace(0, 1, 801)
    fs = A.poly_gram_schmidt_01(4)
    cols = [INK, BLUE, GREEN, RUST]
    for k, (f, c) in enumerate(zip(fs, cols, strict=True)):
        y = sum(float(a) * x**i for i, a in enumerate(f))
        scale = 1 / math.sqrt(float(A.poly_inner_01(f, f)))
        ax0.plot(x, y * scale, color=c, lw=1.8, label=rf"$f_{k + 1}/|f_{k + 1}|$")
    ax0.axhline(0, color=GREY, lw=0.8)
    ax0.legend(frameon=False, ncol=2, loc="lower left")
    ax0.set_title("orthonormal shifted Legendre polynomials", fontsize=12)
    p = 1.5 * x**2 - 0.6 * x + 0.05
    ax1.plot(x, x**3, color=INK, lw=2, label=r"$x^3$")
    ax1.plot(x, p, color=BLUE, lw=1.8, ls="--", label=r"$\frac{3}{2}x^2-\frac{3}{5}x+\frac{1}{20}$")
    ax1.fill_between(x, x**3, p, color=GOLD, alpha=0.5, label=r"$f_4=x^3-p$")
    ax1.legend(frameon=False, loc="upper left")
    ax1.set_title(
        rf"$\rho(x^3,\ \deg\leq 2)$ = 1/(20$\sqrt{{7}}$) = {1 / (20 * math.sqrt(7)):.4f}",
        fontsize=12,
    )
    return fig


@figure(
    f"{NODE}-volume",
    node=NODE,
    caption="Означення 5 і теорема 4. Ліворуч — об'єм паралелограма = основа × висота, висота h = |ort_⟨a₁⟩ a₂| = ρ(a₂, ⟨a₁⟩). Зсув a₂ уздовж a₁ (пунктир) не змінює h, а з ним і площі. Праворуч — det G(a₁, a₂) = |a₁|²|a₂|² sin²φ = (площа)² як функція кута φ при |a₁| = 1, |a₂| = 1,5; нуль — при φ = 0, π (залежні вектори, теорема 1).",
)
def volume(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.8))
    _spines(ax1)
    a1, a2 = np.array([2.0, 0.3]), np.array([0.8, 1.4])
    h_vec = A.orth_part(a2, [a1])
    for shift, ls, alpha in ((0.0, "-", 0.3), (1.0, "--", 0.0)):
        b2 = a2 + shift * a1 / np.linalg.norm(a1)
        quad = np.array([[0, 0], a1, a1 + b2, b2, [0, 0]])
        ax0.plot(*quad.T, color=BLUE if shift == 0 else PURPLE, lw=1.6, ls=ls)
        if alpha:
            ax0.fill(*quad.T, color=BLUE, alpha=alpha)
    pr = a2 - h_vec
    ax0.annotate("", xy=a2, xytext=pr, arrowprops={"arrowstyle": "<->", "color": RUST, "lw": 2})
    ax0.text(*(pr + a2) / 2 + np.array([0.08, 0]), r"$h$", color=RUST, fontsize=14)
    ax0.annotate("", xy=a1, xytext=(0, 0), arrowprops={"arrowstyle": "->", "color": INK, "lw": 2})
    ax0.annotate("", xy=a2, xytext=(0, 0), arrowprops={"arrowstyle": "->", "color": INK, "lw": 2})
    ax0.text(*a1 * 1.03, r"$a_1$", fontsize=14)
    ax0.text(*a2 * 1.06, r"$a_2$", fontsize=14)
    v = A.volume_inductive([a1, a2])
    ax0.set_title(
        rf"$|a_1|\cdot h$ = {v:.3f} = $\sqrt{{\det G}}$ = {math.sqrt(A.gram_det([a1, a2])):.3f}",
        fontsize=12,
    )
    ax0.set_aspect("equal")
    ax0.axis("off")
    phi = np.linspace(0, np.pi, 300)
    dets = [A.gram_det([[1, 0], [1.5 * np.cos(t), 1.5 * np.sin(t)]]) for t in phi]
    ax1.plot(phi, dets, color=PURPLE, lw=2, label=r"$\det G(a_1,a_2)$")
    ax1.plot(
        phi, (1.5 * np.sin(phi)) ** 2, color=INK, lw=1, ls=":", label=r"$(|a_1||a_2|\sin\varphi)^2$"
    )
    ax1.set_xticks([0, np.pi / 2, np.pi], ["0", "π/2", "π"])
    ax1.legend(frameon=False)
    ax1.set_title(r"$\det G\geq 0$, $=0$ only for dependent vectors", fontsize=12)
    return fig


@figure(
    f"{NODE}-qr",
    node=NODE,
    caption="Задача 2 Вінберга: A = O·B. Процес ортогоналізації (30) застосовано до стовпців a₁, a₂ матриці A: o₁ = a₁/|a₁|, o₂ — нормований ort_⟨a₁⟩ a₂. Тоді a₁ = b₁₁o₁, a₂ = b₁₂o₁ + b₂₂o₂, тобто A = OB з верхньотрикутною B і bₖₖ = |ort aₖ| > 0. Праворуч — матриці O і B для 3 × 3 прикладу; єдиність: якщо O₁B₁ = O₂B₂, то O₂⁻¹O₁ = B₂B₁⁻¹ — ортогональна і трикутна з додатною діагоналлю, тобто E.",
)
def qr(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(14, 4.8))
    gs = fig.add_gridspec(1, 4, width_ratios=[1.6, 1, 1, 1], wspace=0.15)
    ax0 = fig.add_subplot(gs[0])
    a = np.array([[2.0, 1.0], [0.5, 1.6]])
    o, b = A.qr_gram_schmidt(a)
    vecs = ((a[:, 0], INK, r"$a_1$", 1.07), (a[:, 1], INK, r"$a_2$", 1.07))
    vecs += ((o[:, 0], BLUE, r"$o_1$", 0.0), (o[:, 1], RUST, r"$o_2$", 1.1))
    for vec, c, lab, k in vecs:
        ax0.annotate(
            "", xy=vec, xytext=(0, 0), arrowprops={"arrowstyle": "->", "color": c, "lw": 2}
        )
        if k:
            ax0.text(*(vec * k), lab, color=c, fontsize=14)
    ax0.text(*(o[:, 0] * 0.5 + np.array([-0.15, 0.12])), r"$o_1$", color=BLUE, fontsize=14)
    comp = b[0, 1] * o[:, 0]
    ax0.plot(*np.c_[comp, a[:, 1]], color=RUST, ls="--", lw=1.4)
    ax0.plot(*np.c_[[0, 0], comp], color=BLUE, lw=5, alpha=0.3)
    ax0.text(
        *(comp * 0.55 + np.array([0.05, -0.32])),
        rf"$b_{{12}}$ = {b[0, 1]:.2f}",
        color=BLUE,
        fontsize=12,
    )
    ax0.set_xlim(-0.6, 2.4)
    ax0.set_ylim(-0.6, 2.0)
    ax0.set_aspect("equal")
    ax0.axis("off")
    ax0.set_title(rf"$b_{{11}}$ = {b[0, 0]:.2f}, $b_{{22}}$ = {b[1, 1]:.2f}", fontsize=12)
    a3 = np.array([[1.0, 2, 0], [1, 0, 1], [0, 1, 2]])
    o3, b3 = A.qr_gram_schmidt(a3)
    for k, (m, name) in enumerate(((a3, r"$A$"), (o3, r"$O$"), (b3, r"$B$"))):
        ax = fig.add_subplot(gs[k + 1])
        ax.imshow(np.abs(m), cmap="Blues", vmin=0, vmax=3)
        for i_ in range(3):
            for j_ in range(3):
                ax.text(
                    j_,
                    i_,
                    f"{m[i_, j_]:.2f}".rstrip("0").rstrip(".") or "0",
                    ha="center",
                    va="center",
                    fontsize=11,
                )
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_title(name + (r"$=OB$" if k == 0 else ""), fontsize=13)
    return fig


@figure(
    f"{NODE}-task-tetrahedron",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Задача 1: правильний тетраедр і одиничні зовнішні нормалі nᵢ до його граней. Чотири вектори в ℝ³ лінійно залежні, тож det G(n₁, …, n₄) = 0 (теорема 1), а G має 1 на діагоналі і −cos φᵢⱼ поза нею (φᵢⱼ — двогранний кут при спільному ребрі). Для правильного тетраедра всі φ рівні, і det(E − c(J − E)) = (1 + c)³(1 − 3c) = 0 дає c = cos φ = 1/3, φ ≈ 70,53°.",
)
def task_tetrahedron(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(6.6, 6.2))
    ax = fig.add_subplot(projection="3d")
    fig.subplots_adjust(0, 0, 1, 1)
    v = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)
    n, _ = A.face_normals(v)
    phi = np.degrees(A.dihedral_angles(v)[0, 1])
    cols = [BLUE, RUST, GREEN, PURPLE]

    def update(fr):
        ax.clear()
        for i in range(4):
            face = np.array([v[j] for j in range(4) if j != i])
            tri = np.vstack([face, face[:1]])
            ax.plot(*tri.T, color=INK, lw=1.2)
            ax.plot_trisurf(*face.T, color=cols[i], alpha=0.12, edgecolor="none")
            c = face.mean(axis=0)
            _arrow3(ax, 1.1 * n[i], cols[i], rf"$n_{i + 1}$", start=c)
        ax.set(xlim=(-1.5, 1.5), ylim=(-1.5, 1.5), zlim=(-1.5, 1.5))
        ax.set_box_aspect((1, 1, 1))
        ax.set_axis_off()
        ax.view_init(elev=18, azim=20 + 6 * fr)
        ax.set_title(
            rf"$\det G(n_1,\dots,n_4)=0$, $\cos\varphi=1/3$, $\varphi$ = {phi:.2f}°", fontsize=13
        )

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-task-regression",
    node=NODE,
    caption="Задача 3: метод найменших квадратів — це теорема 2. Вектор спостережень y ∈ ℝ¹² проєктуємо на підпростір U = ⟨1, x, x²⟩ (стовпці матриці X). Ліворуч — точки і найкраща парабола; руді відрізки — компоненти залишку r = ort_U y. Праворуч — r ⊥ U: скалярні добутки r з трьома стовпцями X нульові (з точністю до округлення), а |r|² = det G(1, x, x², y)/det G(1, x, x²) (теорема 3).",
)
def task_regression(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1.6, 1]})
    for ax in (ax0, ax1):
        _spines(ax)
    r_ = np.random.default_rng(7)
    xs = np.linspace(0, 1, 12)
    X = np.vstack([np.ones_like(xs), xs, xs**2])
    y = np.sin(3 * xs) + 0.1 * r_.normal(size=12)
    fit = A.projection(y, X)
    res = y - fit
    t = np.linspace(0, 1, 300)
    coef = np.linalg.lstsq(X.T, y, rcond=None)[0]
    ax0.plot(
        t, coef[0] + coef[1] * t + coef[2] * t**2, color=BLUE, lw=2, label=r"$\mathrm{pr}_U y$"
    )
    ax0.scatter(xs, y, color=INK, s=22, zorder=3, label=r"$y$")
    ax0.vlines(xs, fit, y, color=RUST, lw=1.6, label=r"$\mathrm{ort}_U y$")
    ax0.legend(frameon=False)
    ax0.set_title(
        rf"$|r|$ = {np.linalg.norm(res):.4f}, Gram formula: {A.distance_gram_formula(y, X):.4f}",
        fontsize=12,
    )
    dots = [abs(float(res @ c)) for c in X]
    ax1.bar(
        [r"$(r,1)$", r"$(r,x)$", r"$(r,x^2)$"], np.maximum(dots, 1e-17), color=[BLUE, GREEN, PURPLE]
    )
    ax1.set_yscale("log")
    ax1.set_ylim(1e-18, 1)
    ax1.set_title(r"$r\perp U$: inner products $\approx 0$", fontsize=12)
    return fig


@figure(
    f"{NODE}-task-simplex",
    node=NODE,
    caption="Задача 4: об'єм правильного n-симплекса з ребром 1. Ребра з однієї вершини мають матрицю Грама G = ½(E + J) (довжини 1, кути 60°), det G = (n + 1)/2ⁿ, тож паралелепіпед на них має об'єм √(n + 1)/2^(n/2), а симплекс — в n! разів менший (теорема 4). Об'єм спадає надекспоненційно: уже в розмірності 10 він ~10⁻⁸ — ще один прояв «прокляття розмірності».",
)
def task_simplex(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10, 4.6))
    _spines(ax)
    ns = np.arange(1, 16)
    vols = []
    for n in ns:
        gm = 0.5 * (np.eye(n) + np.ones((n, n)))
        vols.append(A.volume_inductive(np.linalg.cholesky(gm)) / math.factorial(n))
    exact = [math.sqrt(n + 1) / (math.factorial(n) * 2 ** (n / 2)) for n in ns]
    ax.semilogy(ns, vols, "o", color=RUST, ms=7, label=r"base $\times$ height (Def. 5) / $n!$")
    ax.semilogy(ns, exact, color=INK, lw=1.2, label=r"$\sqrt{n+1}/(n!\,2^{n/2})$")
    ax.set_xlabel(r"$n$")
    ax.legend(frameon=False)
    ax.set_title("volume of the regular simplex with unit edge", fontsize=12)
    return fig
