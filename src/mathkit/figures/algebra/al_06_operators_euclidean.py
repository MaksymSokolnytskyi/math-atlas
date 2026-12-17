"""Вінберг, гл. 6 §3 — оператори в евклідовому просторі: образ кола при симетричному й
несиметричному операторі (осі еліпса = власні вектори лише для симетричного), q на колі і
пропозиція 2, q на сфері з підйомом до максимуму (обертова webp), метод Якобі як конструктивна
теорема 1, група O₂ — два відбиття дають поворот на подвоєний кут, полярний розклад зсуву;
задачі — головні осі еліпса, композиція поворотів (теорема Ейлера, анімація), задача Прокруста."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import linear_operators as L
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.06.03"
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


@figure(
    f"{NODE}-symmetric-ellipse",
    node=NODE,
    caption="Образ одиничного кола. Ліворуч симетричний оператор A = [[2, 1], [1, 2]]: еліпс 𝒜(S) має осі вздовж власних векторів (1, 1) і (1, −1), півосі — власні значення 3 і 1, і власні вектори ортогональні (наслідок 1). Праворуч несиметричний A = [[2, 1], [0, 1]]: власні вектори (1, 0) і (1, −1) не ортогональні, а осі еліпса — інші напрями (їх дають сингулярні вектори, задача 2). Тонкі відрізки з'єднують x і 𝒜x.",
)
def symmetric_ellipse(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 5.6))
    t = np.linspace(0, 2 * math.pi, 400)
    circ = np.stack([np.cos(t), np.sin(t)])
    mats = [
        (np.array([[2.0, 1.0], [1.0, 2.0]]), "symmetric: axes = eigenvectors"),
        (np.array([[2.0, 1.0], [0.0, 1.0]]), "not symmetric: axes $\\neq$ eigenvectors"),
    ]
    for ax, (a, ttl) in zip(axs, mats, strict=True):
        _spines(ax)
        img = a @ circ
        ax.plot(*circ, color=GREY, lw=1)
        ax.plot(*img, color=BLUE, lw=2)
        for k in range(0, 400, 25):
            ax.plot([circ[0, k], img[0, k]], [circ[1, k], img[1, k]], color=GREY, lw=0.5)
        w, v = np.linalg.eig(a)
        w, v = np.real(w), np.real(v)
        for i in range(2):
            d = v[:, i] / np.linalg.norm(v[:, i])
            ax.plot(*np.array([-3.3 * d, 3.3 * d]).T, color=RUST, lw=0.8, ls="--")
            _arrow(ax, w[i] * d, RUST, rf"$\lambda={w[i]:.0f}$")
        u, s, _ = np.linalg.svd(a)
        for i in range(2):
            _arrow(ax, s[i] * u[:, i], GREEN, lw=1.4)
        ax.set_aspect("equal")
        ax.set_xlim(-3.4, 3.4)
        ax.set_ylim(-3.4, 3.4)
        ax.set_title(ttl, fontsize=13)
    axs[1].text(-3.2, -3.2, "green: semi-axes (SVD)", color=GREEN, fontsize=11)
    return fig


@figure(
    f"{NODE}-rayleigh-circle",
    node=NODE,
    caption="Пропозиція 2 на площині: q(x) = 5x² + 4xy + 8y² на одиничному колі x = (cos θ, sin θ). Максимум 9 і мінімум 4 досягаються у власних векторах (1, 2)/√5 і (2, −1)/√5 — ортогональних напрямах, рознесених на π/2; інших критичних точок немає. Ліворуч — лінії рівня q і коло; у точці максимуму градієнт 2𝒜x перпендикулярний колу, тобто 𝒜x ∥ x.",
)
def rayleigh_circle(rng: np.random.Generator) -> plt.Figure:
    a = np.array([[5.0, 2.0], [2.0, 8.0]])
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12.5, 5.0))
    for ax in (ax0, ax1):
        _spines(ax)
    g = np.linspace(-1.6, 1.6, 300)
    xx, yy = np.meshgrid(g, g)
    qq = 5 * xx**2 + 4 * xx * yy + 8 * yy**2
    ax0.contour(xx, yy, qq, levels=[2, 4, 6, 9, 12, 16], colors=GREY, linewidths=0.8)
    th = np.linspace(0, 2 * math.pi, 400)
    ax0.plot(np.cos(th), np.sin(th), color=BLUE, lw=2)
    w, v = L.principal_axes(a)
    for i, col in ((0, RUST), (1, GREEN)):
        _arrow(ax0, v[:, i], col, rf"$\lambda={w[i]:.0f}$")
        _arrow(ax0, 0.08 * (a @ v[:, i]), col, start=tuple(v[:, i]), lw=1.2)
    ax0.set_aspect("equal")
    ax0.set_title(r"levels of $q$ and the unit circle", fontsize=13)
    q = 5 * np.cos(th) ** 2 + 4 * np.cos(th) * np.sin(th) + 8 * np.sin(th) ** 2
    ax1.plot(th, q, color=BLUE)
    for i, col in ((0, RUST), (1, GREEN)):
        t0 = math.atan2(v[1, i], v[0, i]) % math.pi
        for t in (t0, t0 + math.pi):
            ax1.axvline(t, color=col, lw=0.8, ls="--")
        ax1.axhline(w[i], color=col, lw=0.8)
    ax1.set_xlabel(r"$\theta$")
    ax1.set_title(r"$q(\cos\theta,\sin\theta)$: max $=\lambda_1$, min $=\lambda_2$", fontsize=13)
    return fig


@figure(
    f"{NODE}-rayleigh-sphere",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Пропозиція 2 у ℝ³: q(x) = (𝒜x, x) на одиничній сфері для 𝒜 з власними значеннями 3, 1, −1 (колір — значення q). Максимум — у ±e₁ (червоні полюси), мінімум — у ±e₃, а ±e₂ — сідлові критичні точки: необхідна умова максимуму виконується в будь-якій критичній точці. Чорна траєкторія — підйом по сфері (градієнт 2𝒜x, спроєктований на дотичну площину (x, dx) = 0): він сходиться до власного вектора з найбільшим λ.",
)
def rayleigh_sphere(rng: np.random.Generator) -> FuncAnimation:
    q = L.rotation_axis([1, 2, 0.5], 0.6)
    a = q @ np.diag([3.0, 1.0, -1.0]) @ q.T
    u, v = np.meshgrid(np.linspace(0, 2 * math.pi, 80), np.linspace(0, math.pi, 40))
    pts = np.stack([np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v)])
    vals = np.einsum("i...,ij,j...->...", pts, a, pts)
    cmap = plt.get_cmap("coolwarm")
    colors = cmap((vals + 1) / 4)
    path = [np.array([0.2, -0.9, 0.4]) / np.linalg.norm([0.2, -0.9, 0.4])]
    for _ in range(40):
        x = path[-1]
        g = 2 * a @ x
        g = g - (g @ x) * x
        y = x + 0.08 * g
        path.append(y / np.linalg.norm(y))
    path = np.array(path) * 1.01
    fig = plt.figure(figsize=(6.4, 6.4))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 1)

    def update(fr):
        ax.clear()
        ax.plot_surface(
            *pts, facecolors=colors, rstride=1, cstride=1, linewidth=0, shade=False, alpha=0.75
        )
        for i, col in ((0, RUST), (1, GOLD), (2, BLUE)):
            e = q[:, i]
            ax.plot(*np.array([-1.45 * e, 1.45 * e]).T, color=col, lw=2.2)
        ax.plot(*path.T, color=INK, lw=2.2)
        ax.scatter(*path[0], color=INK, s=30)
        ax.scatter(*path[-1], color=GOLD, s=60, marker="*")
        ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), zlim=(-1.1, 1.1))
        ax.set_box_aspect((1, 1, 1))
        ax.set_axis_off()
        ax.view_init(elev=22, azim=-60 + 6 * fr)
        ax.set_title(r"$q(x)=(\mathcal{A}x,x)$ on $S^2$: $\lambda=3,1,-1$", fontsize=12)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-jacobi",
    node=NODE,
    caption="Теорема 1 як алгоритм (метод Якобі). Кожен крок — поворот у площині ⟨e_p, e_q⟩, що діагоналізує 2×2-блок, — саме той двовимірний випадок, на який Вінберг зводить доведення. Зверху — |a_ij| симетричної 6×6 матриці після 0, 1, 2 і 3 «обходів» усіх пар (p, q): позадіагональні елементи гаснуть. Знизу — норма позадіагональної частини за кроками: збіжність прискорюється з кожним обходом (асимптотично — квадратична). Добуток поворотів — ортогональна Q з QᵀAQ = diag(λ).",
)
def jacobi(rng: np.random.Generator) -> plt.Figure:
    n = 6
    b = np.random.default_rng(5).standard_normal((n, n))
    a = (b + b.T) / 2
    snaps, offs = [a.copy()], []
    m = a.copy()
    for _sweep in range(4):
        for p in range(n - 1):
            for r in range(p + 1, n):
                offs.append(float(np.linalg.norm(m - np.diag(np.diag(m)))))
                theta = 0.5 * math.atan2(2 * m[p, r], m[r, r] - m[p, p])
                c, s = math.cos(theta), math.sin(theta)
                j = np.eye(n)
                j[p, p] = j[r, r] = c
                j[p, r], j[r, p] = s, -s
                m = j.T @ m @ j
        snaps.append(m.copy())
    fig = plt.figure(figsize=(13, 6.6))
    gs = fig.add_gridspec(2, 4, height_ratios=[1.2, 1])
    for k in range(4):
        ax = fig.add_subplot(gs[0, k])
        ax.imshow(np.log10(np.abs(snaps[k]) + 1e-17), cmap="magma", vmin=-16, vmax=0.5)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_title(f"sweep {k}", fontsize=12)
    ax = fig.add_subplot(gs[1, :])
    _spines(ax)
    ax.semilogy(np.maximum(offs, 1e-17), color=BLUE)
    for k in range(1, 4):
        ax.axvline(k * n * (n - 1) // 2, color=GREY, lw=0.8, ls="--")
    ax.set_xlabel("rotation number")
    ax.set_ylabel(r"$\|A-\mathrm{diag}A\|$")
    return fig


@figure(
    f"{NODE}-o2-reflections",
    node=NODE,
    caption="Приклад 4 (рис. 2–3 Вінберга): у групі O₂ добуток двох відбиттів — поворот на подвоєний кут між їхніми осями, r_α r_β = s_{2(α−β)}. Точка x відбивається спершу відносно прямої під кутом β (x ↦ r_β x), потім відносно прямої під кутом α; результат — x, повернутий на 2(α − β). Звідси O₂ породжується відбиттями (і задача 1: O(V) — відбиттями відносно гіперплощин).",
)
def o2_reflections(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.4, 7.0))
    _spines(ax)
    al, be = math.radians(70), math.radians(25)
    for ang, col, lab in ((be, GREEN, r"$\beta$"), (al, PURPLE, r"$\alpha$")):
        d = np.array([math.cos(ang), math.sin(ang)])
        ax.plot(*np.array([-1.6 * d, 1.6 * d]).T, color=col, lw=1.2, ls="--")
        ax.text(*(1.65 * d), lab, color=col, fontsize=14)
    x = np.array([1.2, -0.3])
    y = L.reflection_line(be) @ x
    z = L.reflection_line(al) @ y
    assert np.allclose(z, L.rotation(2 * (al - be)) @ x)
    for p, lab, col in (
        (x, r"$x$", INK),
        (y, r"$r_\beta x$", GREEN),
        (z, r"$r_\alpha r_\beta x$", PURPLE),
    ):
        ax.plot(*p, "o", color=col)
        dx = -0.62 if col == PURPLE else 0.06
        ax.text(p[0] + dx, p[1] + 0.08, lab, color=col, fontsize=13)
    ax.plot(*np.array([x, y]).T, color=GREEN, lw=0.8)
    ax.plot(*np.array([y, z]).T, color=PURPLE, lw=0.8)
    r = np.linalg.norm(x)
    t0 = math.atan2(x[1], x[0])
    th = np.linspace(t0, t0 + 2 * (al - be), 100)
    ax.plot(r * np.cos(th), r * np.sin(th), color=RUST, lw=2)
    ax.text(-0.15, 0.25, r"$2(\alpha-\beta)$", color=RUST, fontsize=14)
    ax.set_aspect("equal")
    ax.set_xlim(-1.7, 1.7)
    ax.set_ylim(-1.7, 1.8)
    ax.set_title(r"$r_\alpha r_\beta=s_{2(\alpha-\beta)}$", fontsize=14)
    return fig


def _letter_f():
    pts = [(0, 0), (0, 2), (1.2, 2), (1.2, 1.7), (0.3, 1.7), (0.3, 1.15), (1.0, 1.15), (1.0, 0.85)]
    pts += [(0.3, 0.85), (0.3, 0), (0, 0)]
    return np.array(pts).T - np.array([[0.6], [1.0]])


@figure(
    f"{NODE}-polar",
    node=NODE,
    caption="Теорема 4 (полярний розклад) на зсуві A = [[1, 1], [0, 1]]: A = 𝒞𝒪. Спершу ортогональний 𝒪 — поворот на −arctan ½ ≈ −26,6°, «жорсткий рух» без напружень; потім симетричний додатно визначений 𝒞 — розтяг у φ ≈ 1,618 і стиск у 1/φ ≈ 0,618 уздовж двох ортогональних власних напрямів (зелені). Це приклад 5: 𝒞 — «чиста деформація» (тензор деформації), 𝒪 — поворот.",
)
def polar(rng: np.random.Generator) -> plt.Figure:
    a = np.array([[1.0, 1.0], [0.0, 1.0]])
    c, o = L.polar(a)
    f = _letter_f()
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.9))
    stages = [
        (f, "x"),
        (o @ f, r"$\mathcal{O}x$ (rotation)"),
        (c @ o @ f, r"$\mathcal{C}\mathcal{O}x=Ax$"),
    ]
    th = np.linspace(0, 2 * math.pi, 300)
    circ = 1.3 * np.stack([np.cos(th), np.sin(th)])
    mats = [np.eye(2), o, c @ o]
    for ax, (pts, ttl), m in zip(axs, stages, mats, strict=True):
        _spines(ax)
        e = m @ circ
        ax.plot(*e, color=GREY, lw=1)
        ax.fill(*pts, color=BLUE, alpha=0.35)
        ax.plot(*pts, color=BLUE, lw=1.5)
        ax.set_aspect("equal")
        ax.set_xlim(-2.4, 2.4)
        ax.set_ylim(-2.2, 2.2)
        ax.set_title(ttl, fontsize=13)
    w, v = np.linalg.eigh(c)
    for i in range(2):
        _arrow(axs[2], 1.3 * w[i] * v[:, i], GREEN, f"{w[i]:.3f}")
    assert np.allclose(c @ o @ f, a @ f)
    return fig


@figure(
    f"{NODE}-task-quadric",
    node=NODE,
    caption="Задача 3: крива 5x² + 4xy + 8y² = 36. Матриця [[5, 2], [2, 8]] має власні значення 9 і 4 з ортогональними власними векторами (1, 2)/√5 і (2, −1)/√5. У повернутих осях x′, y′ рівняння набуває вигляду 9x′² + 4y′² = 36, тобто x′²/4 + y′²/9 = 1: еліпс з півосями 2 (уздовж (1, 2)) і 3 (уздовж (2, −1)). Це приведення до головних осей (наслідок 2).",
)
def task_quadric(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6.8, 6.4))
    _spines(ax)
    g = np.linspace(-4, 4, 400)
    xx, yy = np.meshgrid(g, g)
    ax.contour(xx, yy, 5 * xx**2 + 4 * xx * yy + 8 * yy**2, levels=[36], colors=[BLUE])
    w, v = L.principal_axes(np.array([[5.0, 2.0], [2.0, 8.0]]))
    for i, col, lab in ((0, RUST, "x'"), (1, GREEN, "y'")):
        d = v[:, i] * np.sign(v[0, i] + v[1, i] + 1e-9)
        ax.plot(*np.array([-3.8 * d, 3.8 * d]).T, color=col, lw=0.9, ls="--")
        semi = math.sqrt(36 / w[i])
        _arrow(ax, semi * d, col, f"{lab}: semi-axis {semi:g}")
    ax.set_aspect("equal")
    ax.set_title(r"$5x^2+4xy+8y^2=36$  $\to$  $9x'^2+4y'^2=36$", fontsize=13)
    return fig


@figure(
    f"{NODE}-task-euler",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Задача 4 (теорема Ейлера): композиція R_x(90°)·R_z(90°) поворотів навколо різних осей — знову поворот, на 120° навколо осі (1, −1, 1). Анімація: стандартний репер e₁, e₂, e₃ (кольорові) обертається навколо знайденої осі (чорна) на кут від 0 до 120°; кінцеве положення збігається з образами R_x R_z eᵢ (кільця): e₁ ↦ e₃, e₂ ↦ −e₁, e₃ ↦ −e₂. Сцена повільно обертається.",
)
def task_euler(rng: np.random.Generator) -> FuncAnimation:
    m = L.rotation_axis([1, 0, 0], math.pi / 2) @ L.rotation_axis([0, 0, 1], math.pi / 2)
    axis, ang = L.rotation_axis_angle(m)
    fig = plt.figure(figsize=(6.4, 6.4))
    ax = fig.add_subplot(projection="3d")
    fig.subplots_adjust(0, 0, 1, 1)
    cols = (RUST, GREEN, BLUE)
    frames = 72

    def update(fr):
        ax.clear()
        t = min(1.0, fr / 48)
        r = L.rotation_axis(axis, t * ang)
        ax.plot(*np.array([-1.5 * axis, 1.5 * axis]).T, color=INK, lw=2)
        th = np.linspace(0, 2 * math.pi, 100)
        u = np.cross(axis, [1, 0, 0])
        u /= np.linalg.norm(u)
        w = np.cross(axis, u)
        for i in range(3):
            e = np.eye(3)[i]
            p = r @ e
            ax.plot([0, p[0]], [0, p[1]], [0, p[2]], color=cols[i], lw=2.5)
            ax.scatter(*(m @ e), s=80, facecolors="none", edgecolors=cols[i], lw=1.5)
            h = (e @ axis) * axis
            rad = np.linalg.norm(e - h)
            circ = h[:, None] + rad * (np.outer(u, np.cos(th)) + np.outer(w, np.sin(th)))
            ax.plot(*circ, color=cols[i], lw=0.5, alpha=0.5)
        ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), zlim=(-1.1, 1.1))
        ax.set_box_aspect((1, 1, 1))
        ax.set_axis_off()
        ax.view_init(elev=20, azim=30 + 2 * fr)
        ax.set_title(rf"rotation about $(1,-1,1)$ by {math.degrees(t * ang):.0f}°", fontsize=12)

    return FuncAnimation(fig, update, frames=frames)


@figure(
    f"{NODE}-task-kabsch",
    node=NODE,
    caption="Задача 6 (Прокруст/Кабш): дано дві хмари точок — модель P і зашумлену повернуту копію Q. Найкраще обертання R (мінімум Σ‖R pᵢ − qᵢ‖²) — ортогональний множник полярного розкладу матриці QPᵀ (з поправкою знака, щоб det R = 1). Ліворуч — хмари до суміщення, праворуч — R·P поверх Q: похибка кута — менше пів градуса при шумі 0,05.",
)
def task_kabsch(rng: np.random.Generator) -> plt.Figure:
    g = np.random.default_rng(11)
    t = np.linspace(0, 2 * math.pi, 60, endpoint=False)
    p = np.stack([np.cos(t) * (1 + 0.4 * np.cos(3 * t)), 0.6 * np.sin(t)])
    p -= p.mean(axis=1, keepdims=True)
    alpha = 1.0
    q = L.rotation(alpha) @ p + 0.05 * g.standard_normal(p.shape)
    q -= q.mean(axis=1, keepdims=True)
    r = L.kabsch(p, q)
    est = math.atan2(r[1, 0], r[0, 0])
    fig, axs = plt.subplots(1, 2, figsize=(12, 5.2))
    for ax in axs:
        _spines(ax)
        ax.set_aspect("equal")
        ax.set_xlim(-1.8, 1.8)
        ax.set_ylim(-1.6, 1.6)
    axs[0].scatter(*p, color=BLUE, s=14, label="P (model)")
    axs[0].scatter(*q, color=RUST, s=14, label="Q (observed)")
    axs[0].legend(frameon=False)
    axs[0].set_title("before", fontsize=13)
    axs[1].scatter(*q, color=RUST, s=14)
    axs[1].scatter(*(r @ p), color=BLUE, s=14, marker="x")
    axs[1].set_title(
        rf"$RP$ over $Q$: angle {math.degrees(est):.2f}° (true {math.degrees(alpha):.2f}°)",
        fontsize=13,
    )
    return fig
