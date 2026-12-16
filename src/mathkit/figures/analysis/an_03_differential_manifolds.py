"""Гл. III §9 — диференційовні многовиди: атласи сфери, випрямлення (анімація), переходи між
картами, дотичний простір і нормаль, лемніската й конус (контрприклади), постійний ранг,
gimbal lock кутів Ейлера."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import derivatives as D
from mathkit.core import manifolds as M
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

NODE = "an.03.09"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


@figure(
    f"{NODE}-sphere-atlas",
    node=NODE,
    caption="Приклад 4° (с. 328–329): два атласи сфери S². Ліворуч — атлас з 2N = 6 карт-графіків (III, 9; 4). Кожна відкрита півсфера {x_j ≷ 0} — графік x_j = ±√(1 − …) над відкритим кругом, тож карти перекриваються. Колір показує, яку карту зручно взяти в точці: ту, де |x_j| найбільша. Праворуч — стереографічна карта (III, 9; 10). Промінь з північного полюса N переводить точку площини u у точку сфери; рівномірна сітка площини стискається біля N, а сам N не покритий. Друга карта (з південного полюса) закриває його: атлас з двох карт.",
)
def sphere_atlas(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(11, 5.2))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    t, s = np.meshgrid(np.linspace(0, 2 * np.pi, 80), np.linspace(0, np.pi, 40))
    x, y, z = np.sin(s) * np.cos(t), np.sin(s) * np.sin(t), np.cos(s)
    pts = np.stack([x, y, z], -1)
    idx = np.argmax(np.abs(pts), axis=-1) * 2 + (
        np.take_along_axis(pts, np.argmax(np.abs(pts), -1)[..., None], -1)[..., 0] > 0
    )
    cols = np.array([BLUE, RUST, GREEN, PURPLE, GOLD, "#7a7a7a"])
    ax.plot_surface(
        x, y, z, facecolors=cols[idx], linewidth=0, alpha=0.85, shade=False, rasterized=True
    )
    ax.set_box_aspect((1, 1, 1))
    ax.set_axis_off()
    ax.set_title("6 карт-графіків: $x_j=\\pm\\sqrt{1-\\sum_{i\\ne j}x_i^2}$")
    ax = fig.add_subplot(1, 2, 2, projection="3d")
    ax.plot_wireframe(x, y, z, color="#cccccc", lw=0.3, rstride=4, cstride=4)
    for c in np.linspace(-2, 2, 9):
        line = np.linspace(-2, 2, 120)
        for uu in (
            np.stack([line, np.full_like(line, c)], -1),
            np.stack([np.full_like(line, c), line], -1),
        ):
            p = np.array([M.stereo_inv(u) for u in uu])
            ax.plot(p[:, 0], p[:, 1], p[:, 2], color=BLUE, lw=0.8)
            ax.plot(uu[:, 0], uu[:, 1], np.full(len(uu), -1.0), color="#bbbbbb", lw=0.5)
    u0 = np.array([1.2, 0.8])
    p0 = M.stereo_inv(u0)
    ax.plot([0, u0[0]], [0, u0[1]], [1, -1], color=RUST, lw=1.2)
    ax.scatter(*p0, color=RUST, s=25)
    ax.scatter(0, 0, 1, color=INK, s=30)
    ax.text(0, 0, 1.15, "N")
    ax.set(xlim=(-2, 2), ylim=(-2, 2), zlim=(-1, 1))
    ax.set_box_aspect((2, 2, 1))
    ax.set_axis_off()
    ax.set_title("стереографічна карта $\\Phi_+$")
    return fig


@figure(
    f"{NODE}-straighten-anim",
    node=NODE,
    kind="webp",
    fps=6,
    caption="Наслідок 2₂ теореми 32. Многовид — це те, що C^m-дифеоморфізмом локально випрямляється в лінійний підпростір. Φ̃_t(u₁, u₂) = (u₁, u₂ + t·G(u₁)) деформує сітку площини: при t = 1 вісь u₂ = 0 (червона) переходить у криву x₂ = G(x₁), а сусідні горизонталі — у паралельні їй криві. Обернене Φ̃⁻¹(x) = (x₁, x₂ − G(x₁)) (III, 9; 3₃) так само гладке.",
)
def straighten_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(6.4, 5))

    def g(x):
        return 0.6 * np.sin(1.5 * x) + 0.15 * x**2

    ts = np.r_[np.linspace(0, 1, 16), np.ones(6)]
    line = np.linspace(-2.5, 2.5, 200)

    def update(i):
        ax.clear()
        t = ts[i]
        for c in np.linspace(-2, 2, 11):
            ax.plot(
                line,
                c + t * g(line),
                color=RUST if c == 0 else "#bbbbbb",
                lw=2.5 if c == 0 else 0.8,
            )
        for c in np.linspace(-2.5, 2.5, 11):
            yy = np.linspace(-2, 2, 50)
            ax.plot(np.full_like(yy, c), yy + t * g(c), color="#bbbbbb", lw=0.8)
        ax.set(
            xlim=(-2.5, 2.5),
            ylim=(-2.6, 3.3),
            aspect="equal",
            title=f"$\\tilde\\Phi_t$, $t={t:.2f}$",
        )
        _spines(ax)

    return FuncAnimation(fig, update, frames=len(ts), blit=False)


@figure(
    f"{NODE}-transition",
    node=NODE,
    caption="Наслідок 1 теореми 33 на колі S¹. Ліворуч: дві стереографічні карти, з північного полюса (синя) і з південного (червона). Точка кола має координати u₊ і u₋. Праворуч: перехідне відображення Φ₋⁻¹ ∘ Φ₊: u ↦ 1/u — C^∞-дифеоморфізм ℝ ∖ {0} на себе. Саме гладкість переходів робить колекцію карт атласом класу C^∞ (аксіома 2° абстрактного многовиду, с. 334).",
)
def transition(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.8))
    ax = axs[0]
    th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(th), np.sin(th), color=INK, lw=2)
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    p = np.array([np.cos(0.5), np.sin(0.5)])
    up, um = M.stereo(p, 1)[0], M.stereo(p, -1)[0]
    ax.plot([0, up], [1, 0], color=BLUE, lw=1.3)
    ax.plot([0, p[0]], [-1, p[1]], color=RUST, lw=1.3)
    ax.plot(*p, "o", color=INK)
    ax.plot(up, 0, "o", color=BLUE)
    ax.plot(um, 0, "o", color=RUST)
    ax.text(up, -0.15, "$u_+$", color=BLUE, ha="center")
    ax.text(um, 0.08, "$u_-$", color=RUST, ha="center")
    ax.plot(0, 1, "s", color=BLUE)
    ax.plot(0, -1, "s", color=RUST)
    ax.set(aspect="equal", xlim=(-1.5, 4), ylim=(-1.3, 1.3), title="дві карти кола")
    _spines(ax)
    ax = axs[1]
    for sgn in (-1, 1):
        u = sgn * np.linspace(0.15, 5, 200)
        ax.plot(u, 1 / u, color=PURPLE, lw=2)
    ax.plot(up, um, "o", color=INK)
    ax.axhline(0, color="#bbbbbb", lw=0.8)
    ax.axvline(0, color="#bbbbbb", lw=0.8)
    ax.set(
        xlabel="$u_+$",
        ylabel="$u_-$",
        title="$\\Phi_-^{-1}\\circ\\Phi_+:\\ u\\mapsto 1/u$",
        xlim=(-5, 5),
        ylim=(-5, 5),
    )
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-tangent-torus",
    node=NODE,
    caption="Теорема 33₄ і наслідки 1, 4, 5. Тор задано і параметрично Φ(t, s), і рівнянням F = (√(x² + y²) − 2)² + z² − 1 = 0. Дотична площина в a породжена ∂Φ/∂t, ∂Φ/∂s (синя й червона стрілки, (III, 9; 16)). Водночас вона — ядро F'(a), тобто (III, 9; 21), а grad F(a) (золота стрілка) — нормаль. Тест перевіряє збіг двох описів у випадкових точках.",
)
def tangent_torus(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(7.5, 6))
    ax = fig.add_subplot(projection="3d")
    t, s = np.meshgrid(np.linspace(0, 2 * np.pi, 60), np.linspace(0, 2 * np.pi, 30))
    xyz = np.array([(2 + np.cos(s)) * np.cos(t), (2 + np.cos(s)) * np.sin(t), np.sin(s)])
    ax.plot_surface(*xyz, color="#dddddd", alpha=0.5, linewidth=0, rasterized=True)
    al = np.array([-1.0, 1.2])

    def tor(p):
        return np.array(
            [(2 + np.cos(p[1])) * np.cos(p[0]), (2 + np.cos(p[1])) * np.sin(p[0]), np.sin(p[1])]
        )

    def eq(x):
        return np.array([(np.hypot(x[0], x[1]) - 2) ** 2 + x[2] ** 2 - 1])

    a = tor(al)
    j = D.jacobian(tor, al)
    grad = D.jacobian(eq, a)[0]
    grad = grad / np.linalg.norm(grad)
    g1, g2 = np.meshgrid(np.linspace(-1.0, 1.0, 2), np.linspace(-1.0, 1.0, 2))
    plane = (
        a[:, None, None]
        + j[:, 0, None, None] * g1 / np.linalg.norm(j[:, 0])
        + j[:, 1, None, None] * g2
    )
    ax.plot_surface(*plane, color=BLUE, alpha=0.35)
    for v, c in ((j[:, 0] / np.linalg.norm(j[:, 0]), BLUE), (j[:, 1], RUST), (grad, GOLD)):
        ax.quiver(*a, *(1.3 * v), color=c, lw=2.5, arrow_length_ratio=0.15)
    ax.scatter(*a, color=INK, s=20)
    ax.set_box_aspect((1, 1, 0.35))
    ax.view_init(elev=40, azim=-60)
    ax.set_axis_off()
    ax.set_title("$T(a;V)=\\Phi'(\\alpha)\\mathbb{R}^2=\\ker F'(a)$")
    return fig


@figure(
    f"{NODE}-lemniscate-cone",
    node=NODE,
    caption="Чому в параметричному представленні потрібен гомеоморфізм, а в теоремі 33₅ — сталий ранг. Ліворуч: параметризація лемніскати (III, 9; 29), колір — параметр u. Вона C^∞, ін'єктивна, ранг 1 всюди. Але при u → ±∞ точки (сірі хвости) знову підходять до Φ(0) = 0, тож обернене розривне, і лемніската — не многовид (особлива точка). Праворуч: (r, φ) ↦ (r cos φ, r sin φ, r) (III, 9; 30). Ранг падає з 2 до 1 на прямій r = 0, і образ — конус з вершиною, а не многовид.",
)
def lemniscate_cone(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(11.5, 4.8))
    ax = fig.add_subplot(1, 2, 1)
    u = np.linspace(-6, 6, 2000)
    p = M.lemniscate_param(u)
    sc = ax.scatter(p[:, 0], p[:, 1], c=np.arctan(u), cmap="coolwarm", s=3, rasterized=True)
    tail = M.lemniscate_param(np.r_[np.linspace(6, 60, 200), np.linspace(-60, -6, 200)])
    ax.plot(tail[:, 0], tail[:, 1], ".", color="#999999", ms=2)
    ax.plot(0, 0, "o", color=INK)
    cb = fig.colorbar(sc, ax=ax, ticks=[-1.4, 0, 1.4])
    cb.ax.set_yticklabels(["$u\\to-\\infty$", "$u=0$", "$u\\to+\\infty$"])
    ax.set(aspect="equal", title="$\\Phi(\\mathbb{R})$: ін'єктивна, ранг 1, не гомеоморфізм")
    _spines(ax)
    ax = fig.add_subplot(1, 2, 2, projection="3d")
    r, ph = np.meshgrid(np.linspace(-1, 1, 30), np.linspace(0, 2 * np.pi, 60))
    ax.plot_surface(
        r * np.cos(ph), r * np.sin(ph), r, color=BLUE, alpha=0.5, linewidth=0, rasterized=True
    )
    ax.scatter(0, 0, 0, color=RUST, s=40)
    ax.set_axis_off()
    ax.set_title("конус: ранг $\\Phi'$ падає при $r=0$")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-constant-rank",
    node=NODE,
    caption="Теорема 33₅ і залежні функції. Відображення Ψ(u, v) = (cos(u + v), sin(u + v)) має сталий ранг 1. Її образ — многовид розмірності l = 1 (коло), а прообраз кожної точки — пряма u + v = const, тобто многовид розмірності n − l = 1 (зауваження 3°). Ліворуч — шари Ψ у площині (кольором), праворуч — їхні образи на колі.",
)
def constant_rank(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.6))
    ax = axs[0]
    cs = np.linspace(-np.pi, np.pi, 13)[:-1]
    cmap = plt.cm.twilight
    for k, c in enumerate(cs):
        u = np.linspace(-2, 2, 50)
        ax.plot(u, c - u, color=cmap(k / len(cs)), lw=2)
    ax.set(
        xlim=(-2, 2), ylim=(-2, 2), aspect="equal", xlabel="$u$", ylabel="$v$", title="шари $u+v=c$"
    )
    _spines(ax)
    ax = axs[1]
    th = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(th), np.sin(th), color="#bbbbbb")
    for k, c in enumerate(cs):
        ax.plot(np.cos(c), np.sin(c), "o", color=cmap(k / len(cs)), ms=9)
    ax.set(
        aspect="equal", xlim=(-1.4, 1.4), ylim=(-1.4, 1.4), title="$\\Psi$: образ — коло ($l=1$)"
    )
    _spines(ax)
    fig.tight_layout()
    return fig


def _euler(angles):
    a, b, c = angles

    def rz(t):
        return np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])

    def rx(t):
        return np.array([[1, 0, 0], [0, np.cos(t), -np.sin(t)], [0, np.sin(t), np.cos(t)]])

    return (rz(a) @ rx(b) @ rz(c)).ravel()


@figure(
    f"{NODE}-gimbal-lock",
    node=NODE,
    caption="Гіроскоп Шварца (с. 335): множина положень твердого тіла — абстрактний 3-вимірний многовид SO(3), а кути Ейлера (ψ, θ, φ) — лише карта. Відображення кути → матриця R ∈ ℝ⁹ має ранг 3 при 0 < θ < π. При θ → 0 найменше сингулярне число якобіана → 0, ранг падає до 2, і карта перестає бути параметричним представленням. Це gimbal lock: при θ = 0 важить лише сума ψ + φ. Тому в робототехніці й ML на SO(3) беруть атлас з кількох карт або кватерніони.",
)
def gimbal_lock(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    thetas = np.linspace(0.0, np.pi, 200)
    smin = [
        np.linalg.svd(D.jacobian(_euler, np.array([0.4, th, 1.1])), compute_uv=False)[2]
        for th in thetas
    ]
    ax.plot(thetas, smin, color=BLUE, lw=2)
    ax.axvline(0, color=RUST, ls="--")
    ax.axvline(np.pi, color=RUST, ls="--")
    ax.set(
        xlabel="$\\theta$",
        ylabel="$\\sigma_{\\min}$ якобіана",
        title="кути Ейлера: ранг 3 лише при $0<\\theta<\\pi$",
    )
    _spines(ax)
    return fig


@figure(
    f"{NODE}-viviani",
    node=NODE,
    caption="Задача 2: крива Вівіані — перетин сфери x² + y² + z² = 4 і циліндра (x − 1)² + y² = 1. Система двох рівнянь нормальна (градієнти незалежні) всюди, крім точки (2, 0, 0). Там градієнти паралельні, і крива має самоперетин (дві гілки, червона точка). В інших точках дотична — це ker F'(a), тобто напрям grad F₁ × grad F₂ (золота стрілка в (1, 1, √2)).",
)
def viviani(rng: np.random.Generator) -> plt.Figure:
    fig = plt.figure(figsize=(7, 6))
    ax = fig.add_subplot(projection="3d")
    t = np.linspace(0, 2 * np.pi, 400)
    x, y = 1 + np.cos(t), np.sin(t)
    z = np.sqrt(np.clip(4 - x**2 - y**2, 0, None))
    ax.plot(x, y, z, color=BLUE, lw=2.5)
    ax.plot(x, y, -z, color=BLUE, lw=2.5)
    u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 50), np.linspace(0, np.pi, 25))
    ax.plot_wireframe(
        2 * np.sin(v) * np.cos(u), 2 * np.sin(v) * np.sin(u), 2 * np.cos(v), color="#dddddd", lw=0.4
    )
    ax.scatter(2, 0, 0, color=RUST, s=50)
    a = np.array([1.0, 1.0, np.sqrt(2)])
    d = np.cross(2 * a, np.array([2 * (a[0] - 1), 2 * a[1], 0.0]))
    d = d / np.linalg.norm(d)
    ax.quiver(*a, *d, color=GOLD, lw=2.5, arrow_length_ratio=0.2)
    ax.scatter(*a, color=INK, s=20)
    ax.set_box_aspect((1, 1, 1))
    ax.set_axis_off()
    return fig
