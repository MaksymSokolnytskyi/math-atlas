"""Вінберг, гл. 5 §6 — ермітові простори: чому білінійна «довжина» в ℂ не працює (q(e^{iθ}) =
e^{2iθ}), ℂ як ℝ² — Re (x, y) скалярний добуток, Im (x, y) орієнтована площа, і пастка порядку
аргументів у проєкції; метод Якобі для сім'ї ермітових матриць; ермітові ↔ дійсна пряма,
унітарні ↔ одиничне коло; задачі — ряд Фур'є як проєкція і поворот сфери Блоха унітарним гейтом."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import hermitian as H
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.05.06"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


def _arrow(ax, v, c, lab=None, start=(0, 0), lw=2.2, at=1.08):
    ax.annotate(
        "",
        xy=(start[0] + v[0], start[1] + v[1]),
        xytext=start,
        arrowprops={"arrowstyle": "-|>", "color": c, "lw": lw, "mutation_scale": 14},
    )
    if lab:
        ax.text(start[0] + at * v[0], start[1] + at * v[1], lab, color=c, fontsize=13)


@figure(
    f"{NODE}-why-sesquilinear",
    node=NODE,
    caption="Чому в комплексному просторі потрібні півторалінійні функції (с. 230). Ліворуч: «білінійний квадрат» q(z) = z² на одиничному колі |z| = 1 — значення e^{2iθ} обходять коло двічі і не є навіть дійсними; q(iz) = −q(z), тож додатно визначеної симетричної білінійної функції на ℂⁿ немає, а q(1, i) = 1 + i² = 0 для ненульового вектора. Праворуч: ермітова q(z) = z̄z = |z|² — на всьому колі дорівнює 1, як і належить довжині.",
)
def why_sesquilinear(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12, 5.4))
    th = np.linspace(0, 2 * np.pi, 400)
    for ax in (ax0, ax1):
        _spines(ax)
        ax.plot(np.cos(th), np.sin(th), color=GREY, lw=1, ls="--")
        ax.axhline(0, color=GREY, lw=0.6)
        ax.axvline(0, color=GREY, lw=0.6)
        ax.set_aspect("equal")
        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.5, 1.5)
    pts = np.linspace(0, 2 * np.pi, 13)[:-1]
    cmap = plt.get_cmap("viridis")
    for t in pts:
        c = cmap(t / (2 * np.pi))
        z = np.exp(1j * t)
        if t < np.pi:
            ax0.scatter(z.real, z.imag, color=c, s=28)
            ax0.scatter((z * z).real, (z * z).imag, color=c, s=70, marker="x")
            ax0.plot([z.real, (z * z).real], [z.imag, (z * z).imag], color=c, lw=0.8, alpha=0.7)
        ax1.scatter(z.real, z.imag, color=c, s=20)
    ax0.scatter([], [], color=INK, s=20, label=r"$z=e^{i\theta}$")
    ax0.scatter([], [], color=INK, marker="x", s=60, label=r"$q(z)=z^2=e^{2i\theta}$")
    ax0.legend(frameon=False, loc="upper right", fontsize=10)
    ax0.set_title(r"bilinear: half circle $\theta\in[0,\pi)$ $\mapsto$ whole circle", fontsize=12)
    ax1.scatter([1], [0], color=RUST, s=120, marker="x", zorder=5, label=r"$q(z)=\bar zz=|z|^2=1$")
    ax1.legend(frameon=False, loc="upper right", fontsize=10)
    ax1.set_title(r"Hermitian: $q(z)=\bar z z>0$", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-realification",
    node=NODE,
    caption="ℂ¹ як площина ℝ². Ліворуч: для x, y ∈ ℂ число (x, y) = x̄y має дійсну частину |x||y|cos θ — звичайний скалярний добуток векторів (Re x, Im x) і (Re y, Im y), і уявну частину |x||y|sin θ — орієнтовану площу паралелограма (кососиметрична форма). Отже, ермітів простір ℂⁿ — це евклідів ℝ²ⁿ з додатковою симплектичною формою Im (x, y). Праворуч — пастка порядку аргументів: для x = i·e₁ і U = ⟨e₁⟩ правильна формула pr_U x = (e₁, x)/(e₁, e₁)·e₁ = i·e₁ = x, а «евклідова» (29) з (x, e₁) дає спряжений коефіцієнт −i і точку −x.",
)
def realification(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 5.6))
    x, y = 1.4 * np.exp(0.35j), 1.1 * np.exp(1.35j)
    for ax in (ax0, ax1):
        _spines(ax)
        ax.axhline(0, color=GREY, lw=0.6)
        ax.axvline(0, color=GREY, lw=0.6)
        ax.set_aspect("equal")
    ax0.fill(
        [0, x.real, (x + y).real, y.real],
        [0, x.imag, (x + y).imag, y.imag],
        color=GOLD,
        alpha=0.35,
        lw=0,
    )
    _arrow(ax0, (x.real, x.imag), BLUE, r"$x$")
    _arrow(ax0, (y.real, y.imag), RUST, r"$y$")
    t = np.linspace(0.35, 1.35, 40)
    ax0.plot(0.45 * np.cos(t), 0.45 * np.sin(t), color=INK, lw=1)
    ax0.text(0.5, 0.42, r"$\theta$", fontsize=12)
    ip = H.inner(np.array([x]), np.array([y]))
    ax0.text(
        -0.9,
        2.05,
        rf"$(x,y)=\bar xy$ = {ip.real:.2f} + {ip.imag:.2f}$i$" + "\n"
        r"Re = $|x||y|\cos\theta$ (dot product)" + "\n" + r"Im = $|x||y|\sin\theta$ (area)",
        fontsize=11,
    )
    ax0.set_xlim(-1.0, 2.2)
    ax0.set_ylim(-0.3, 2.6)
    ax0.set_title(r"$\mathbb{C}^1\cong\mathbb{R}^2$", fontsize=12)
    e1 = np.array([1.0, 0.0])
    xv = np.array([0.0, 1.0])  # x = i·e₁ у площині ℂ
    _arrow(ax1, e1, INK, r"$e_1$")
    _arrow(ax1, xv, BLUE, r"$x=ie_1$")
    ax1.scatter([0], [1], color=GREEN, s=90, zorder=5, label=r"$(e_1,x)e_1=i\,e_1=x$")
    ax1.scatter([0], [-1], color=RUST, s=90, marker="x", zorder=5, label=r"$(x,e_1)e_1=-i\,e_1$")
    ax1.set_xlim(-1.4, 1.6)
    ax1.set_ylim(-1.5, 1.5)
    ax1.legend(frameon=False, loc="lower right", fontsize=10)
    ax1.set_title(r"$\mathrm{pr}_U x=\sum (e_i,x)/(e_i,e_i)\,e_i$, not $(x,e_i)$", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-jacobi",
    node=NODE,
    caption="Метод Якобі для ермітових матриць A(t) = [[1, t·e^{iπ/3}], [t·e^{−iπ/3}, 1/2]]. Кутові мінори δ₁ = 1 і δ₂ = 1/2 − t² дійсні (det A* = conj det A). Поки δ₂ > 0 (|t| < 1/√2), обидва власні значення додатні і форма додатно визначена (критерій Сильвестра); після переходу δ₂ через нуль у послідовності 1, δ₁, δ₂ з'являється зміна знака — від'ємний індекс інерції стає 1. Фаза e^{iπ/3} на інерцію не впливає: важить лише |t|.",
)
def jacobi(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    _spines(ax)
    ts = np.linspace(0, 1.4, 300)
    ph = np.exp(1j * np.pi / 3)
    ev = np.array([np.linalg.eigvalsh(np.array([[1, t * ph], [t * np.conj(ph), 0.5]])) for t in ts])
    d2 = 0.5 - ts**2
    ax.axvspan(0, 1 / math.sqrt(2), color=GREEN, alpha=0.08)
    ax.axvspan(1 / math.sqrt(2), 1.4, color=RUST, alpha=0.06)
    ax.plot(ts, ev[:, 0], color=BLUE, lw=2, label=r"eigenvalues of $A(t)$")
    ax.plot(ts, ev[:, 1], color=BLUE, lw=2)
    ax.plot(ts, np.ones_like(ts), color=GOLD, lw=1.6, ls="--", label=r"$\delta_1=1$")
    ax.plot(ts, d2, color=RUST, lw=1.8, ls="--", label=r"$\delta_2=1/2-t^2$")
    ax.axhline(0, color=INK, lw=0.8)
    ax.text(0.15, -1.3, "inertia (2, 0)\npositive definite", color=GREEN, fontsize=11)
    ax.text(0.85, -1.3, "inertia (1, 1)\none sign change in 1, δ₁, δ₂", color=RUST, fontsize=11)
    ax.set_xlabel("$t$")
    ax.set_ylim(-1.6, 2.3)
    ax.legend(frameon=False, loc="upper left")
    ax.set_title(
        r"$A(t)=\left[\left[1,\ te^{i\pi/3}\right],\left[te^{-i\pi/3},\ 1/2\right]\right]$",
        fontsize=12,
    )
    return fig


@figure(
    f"{NODE}-spectra",
    node=NODE,
    caption="Ермітові матриці поводяться як дійсні числа, унітарні — як числа з модулем 1 (с. 233: ермітові простори корисні «з тієї ж причини, що й комплексні числа»). Власні значення 200 випадкових ермітових матриць 4×4 лежать на дійсній осі, унітарних (Q з QR-розкладу) — на одиничному колі; визначник унітарної матриці теж на колі (|det C| = 1). Загальні комплексні матриці розкидані по площині.",
)
def spectra(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.4, 6.6))
    _spines(ax)
    th = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(th), np.sin(th), color=GREY, lw=1, ls="--")
    for i in range(200):
        a = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
        h = (a + H.star(a)) / 4
        q, _ = np.linalg.qr(a)
        lab = i == 0
        ax.scatter(
            np.linalg.eigvalsh(h),
            np.zeros(4),
            color=BLUE,
            s=6,
            alpha=0.4,
            label=r"Hermitian: $\lambda\in\mathbb{R}$" if lab else None,
        )
        ev = np.linalg.eigvals(q)
        ax.scatter(
            ev.real,
            ev.imag,
            color=GREEN,
            s=6,
            alpha=0.4,
            label=r"unitary: $|\lambda|=1$" if lab else None,
        )
        d = np.linalg.det(q)
        ax.scatter(
            d.real, d.imag, color=RUST, s=14, marker="x", label=r"$\det$ unitary" if lab else None
        )
        g = np.linalg.eigvals(a / 2.5)
        ax.scatter(g.real, g.imag, color=GREY, s=4, alpha=0.3, label="general" if lab else None)
    ax.set_aspect("equal")
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-2.2, 2.2)
    ax.legend(frameon=False, loc="upper left", fontsize=10, markerscale=2)
    ax.set_title(r"$A^*=A$ ~ real line, $C^*=C^{-1}$ ~ unit circle", fontsize=12)
    return fig


@figure(
    f"{NODE}-task-fourier",
    node=NODE,
    caption="Задача 2: у просторі неперервних комплексних функцій на [0, 1] зі скалярним добутком ∫ f̄g (приклад 2) експоненти e_k = e^{2πikx} ортонормовані, і проєкція f(x) = x на ⟨e_{−N}, …, e_N⟩ — частинна сума ряду Фур'є з коефіцієнтами (e_k, f) = i/(2πk), (e₀, f) = 1/2 (порядок аргументів, як у формулі проєкції Вінберга!). Праворуч: квадрат відстані 1/12 − Σ_{k≤N} 1/(2π²k²) → 0, звідки Σ 1/k² = π²/6.",
)
def task_fourier(rng: np.random.Generator) -> plt.Figure:
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(13, 4.8))
    for ax in (ax0, ax1):
        _spines(ax)
    x = np.linspace(0, 1, 1200)
    ax0.plot(x, x, color=INK, lw=2.4, label=r"$f(x)=x$")
    for c, n in zip((GOLD, GREEN, PURPLE), (1, 3, 12), strict=True):
        s = 0.5 + sum(
            2 * (1j / (2 * math.pi * k) * np.exp(2j * math.pi * k * x)).real
            for k in range(1, n + 1)
        )
        ax0.plot(x, s, color=c, lw=1.5, label=rf"$\mathrm{{pr}}_{{T_{{{n}}}}}f$")
    ax0.legend(frameon=False, loc="upper left")
    ax0.set_title(r"$\sum_{|k|\leq N}(e_k,f)\,e_k$", fontsize=12)
    ns = np.arange(1, 41)
    dist = [1 / 12 - sum(1 / (2 * math.pi**2 * k * k) for k in range(1, n + 1)) for n in ns]
    ax1.loglog(ns, dist, "o-", color=BLUE, ms=3, lw=1.4, label=r"$\rho(f,T_N)^2$")
    ax1.loglog(
        ns, 1 / (2 * math.pi**2 * ns), color=RUST, ls="--", lw=1.2, label=r"$\approx1/(2\pi^2N)$"
    )
    ax1.set_xlabel("$N$")
    ax1.legend(frameon=False, loc="upper right")
    ax1.set_title(r"$|f|^2-\sum|(e_k,f)|^2\to0$ $\Rightarrow$ $\sum 1/k^2=\pi^2/6$", fontsize=12)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-task-bloch",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Задача 4: стан кубіта — одиничний вектор ψ = (a, b) ермітового простору ℂ² з точністю до фази; вектор Блоха (2 Re āb, 2 Im āb, |a|² − |b|²) лежить на одиничній сфері, і |(ψ, φ)|² = (1 + ⟨b_ψ, b_φ⟩)/2. Унітарний гейт exp(−iθσ_z/2) зберігає скалярні добутки, тож діє на сфері поворотом — тут навколо осі z; синій стан обертається, червоний (на осі) нерухомий. Сфера повільно обертається для об'ємності.",
)
def task_bloch(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(6.6, 6.4))
    ax = fig.add_subplot(projection="3d")
    fig.subplots_adjust(0, 0, 1, 1)
    psi = np.array([math.cos(0.6), complex(math.cos(0.4), math.sin(0.4)) * math.sin(0.6)])
    fixed = np.array([1.0, 0.0])
    u, v = np.mgrid[0 : 2 * np.pi : 40j, 0 : np.pi : 20j]

    def update(fr):
        ax.clear()
        th = 2 * np.pi * fr / 60
        ax.plot_wireframe(
            np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v), color=GREY, lw=0.3, alpha=0.5
        )
        path = np.array([H.bloch_vector(H.rz(t) @ psi) for t in np.linspace(0, th, 50)])
        ax.plot(*path.T, color=BLUE, lw=1.2)
        b = H.bloch_vector(H.rz(th) @ psi)
        ax.plot([0, b[0]], [0, b[1]], [0, b[2]], color=BLUE, lw=2.6)
        ax.scatter(*b, color=BLUE, s=25)
        f = H.bloch_vector(H.rz(th) @ fixed)
        ax.plot([0, f[0]], [0, f[1]], [0, f[2]], color=RUST, lw=2.2)
        ax.plot([0, 0], [0, 0], [-1.2, 1.2], color=INK, lw=0.8, ls="--")
        ax.text(0, 0, 1.3, r"$z$", fontsize=12)
        ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
        ax.set_box_aspect((1, 1, 1))
        ax.set_axis_off()
        ax.view_init(elev=20, azim=30 + 2 * fr)
        p = H.transition_probability(H.rz(th) @ psi, fixed)
        ax.set_title(
            rf"$e^{{-i\theta\sigma_z/2}}$, $\theta$ = {math.degrees(th):.0f}°;"
            rf" $|(\psi,e_1)|^2$ = {p:.3f}",
            fontsize=12,
        )

    return FuncAnimation(fig, update, frames=60)
