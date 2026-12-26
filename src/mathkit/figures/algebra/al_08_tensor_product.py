"""Гл. 8 §1 Вінберга (с. 338–346) — тензорний добуток: таблиця множення x ⊗ y і сума двох таблиць,
діаграма універсальності (9), конус розкладних елементів як поверхня Сегре (обертова webp),
матриця Кронекера (27) і власні значення λ_i μ_j, наближення зображення сумою розкладних (14),
моди квадратної мембрани u_i ⊗ u_j (обертова webp)."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import tensor_product as T
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.08.01"
GREY = "#bbbbbb"
CMAP = "RdBu_r"


def _heat(ax, Z, vmax, title="", fmt="{:g}", size=11):
    Z = np.atleast_2d(Z)
    ax.imshow(Z, cmap=CMAP, vmin=-vmax, vmax=vmax)
    if fmt:
        for (i, j), v in np.ndenumerate(Z):
            ax.text(
                j,
                i,
                fmt.format(v),
                ha="center",
                va="center",
                fontsize=size,
                color=INK if abs(v) < 0.6 * vmax else "white",
            )
    ax.set(xticks=[], yticks=[])
    ax.set_title(title, fontsize=12)


@figure(
    f"{NODE}-outer",
    node=NODE,
    caption="Елемент V ⊗ W у базисах — таблиця координат z_ij (10). Розкладний x ⊗ y — це «таблиця множення» z_ij = x_i y_j: усі рядки пропорційні y, усі стовпці — x, ранг 1. Сума двох розкладних уже має ранг 2, і таблиці множення для неї не існує.",
)
def outer(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(11.4, 3.7))
    x1, y1 = np.array([1, 2, -1]), np.array([2, 1, -1, 1])
    x2, y2 = np.array([1, -1, 1]), np.array([0, 1, 2, -1])
    a, b = T.tensor(x1, y1), T.tensor(x2, y2)
    for ax, z, x, y, t in (
        (axs[0], a, x1, y1, r"$x\otimes y$, rank 1"),
        (axs[1], b, x2, y2, r"$x'\otimes y'$, rank 1"),
        (axs[2], a + b, None, None, rf"sum, rank {T.rank(a + b)}"),
    ):
        _heat(ax, z, 5, t)
        if x is not None:
            for i, v in enumerate(x):
                ax.text(-0.75, i, f"{v}", ha="center", va="center", color=RUST, fontsize=12)
            for j, v in enumerate(y):
                ax.text(j, 2.78, f"{v}", ha="center", va="center", color=BLUE, fontsize=12)
    axs[0].text(3.95, 1, "+", fontsize=20, ha="center", va="center")
    axs[1].text(3.95, 1, "=", fontsize=20, ha="center", va="center")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-universal",
    node=NODE,
    caption="Пропозиція 2: усяке білінійне φ проходить через ⊗. Нелінійність «зібрана» в одному стандартному відображенні ⊗ (воно не залежить від φ), а далі діє лінійне ψ. Праворуч — приклад φ(x, y) = (x₁y₁ + x₂y₂, x₁y₂ − x₂y₁): стовпці матриці ψ — значення φ на парах базисних векторів.",
)
def universal(rng: np.random.Generator) -> plt.Figure:
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.0, 3.9), width_ratios=(1.1, 1))
    pos = {"$V\\times W$": (0, 1), "$V\\otimes W$": (1.5, 1), "$U$": (1.5, 0)}
    for s, (x, y) in pos.items():
        a.text(x, y, s, ha="center", va="center", fontsize=17)
    arrow = {"arrowstyle": "-|>", "lw": 2, "shrinkA": 0, "shrinkB": 0}
    a.annotate("", (1.18, 1), (0.32, 1), arrowprops={**arrow, "color": GREY})
    a.annotate("", (1.5, 0.14), (1.5, 0.86), arrowprops={**arrow, "color": BLUE, "ls": "--"})
    a.annotate("", (1.38, 0.08), (0.2, 0.87), arrowprops={**arrow, "color": RUST})
    a.text(0.75, 1.07, r"$\otimes$ (fixed, bilinear)", ha="center", fontsize=11, color=INK)
    a.text(1.55, 0.5, r"$\psi$ linear, unique", fontsize=12, color=BLUE, va="center")
    a.text(0.68, 0.38, r"$\varphi$ bilinear", fontsize=12, color=RUST, ha="right", va="center")
    a.set(xlim=(-0.35, 2.35), ylim=(-0.2, 1.25))
    a.axis("off")

    def phi(x, y):
        return np.array([x[0] * y[0] + x[1] * y[1], x[0] * y[1] - x[1] * y[0]])

    P = T.linearize(phi, 2, 2)
    _heat(b, P, 2.2, r"matrix of $\psi$")
    b.set_xticks(
        range(4),
        [
            r"$e_1\!\otimes\! f_1$",
            r"$e_1\!\otimes\! f_2$",
            r"$e_2\!\otimes\! f_1$",
            r"$e_2\!\otimes\! f_2$",
        ],
        fontsize=11,
    )
    b.set_yticks(range(2), [r"$\varphi_1$", r"$\varphi_2$"], fontsize=12)
    b.tick_params(length=0)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-segre",
    node=NODE,
    caption="Розкладні елементи в K² ⊗ K²: чотиривимірний простір таблиць (z_ij), а розкладні задано одним рівнянням z₁₁z₂₂ = z₁₂z₂₁. На карті z₁₁ = 1 це сідло z₂₂ = z₁₂z₂₁ у тривимірному просторі (поверхня Сегре). Прямі двох родин — це {x ⊗ y} при сталому x (сині) та при сталому y (руді). Сума двох розкладних (хорда між золотими точками) з поверхні сходить: її середина (фіолетова) нерозкладна.",
    kind="webp",
    fps=12,
)
def segre(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(7.0, 6.2))
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    fig.subplots_adjust(0, 0, 1, 0.94)
    s = np.linspace(-1.4, 1.4, 41)
    A, B = np.meshgrid(s, s)
    p, q = np.array([-1.0, -1.0, 1.0]), np.array([1.0, 1.0, 1.0])

    def update(fr):
        ax.clear()
        ax.plot_surface(A, B, A * B, color=GOLD, alpha=0.28, lw=0)
        for c in np.linspace(-1.4, 1.4, 11):
            ax.plot(s, np.full_like(s, c), c * s, color=BLUE, lw=1.1)
            ax.plot(np.full_like(s, c), s, c * s, color=RUST, lw=1.1)
        ax.plot(*np.column_stack([p, q]), color=PURPLE, lw=2)
        ax.scatter(*np.column_stack([p, q]), color=GOLD, edgecolor=INK, s=46)
        ax.scatter(*((p + q) / 2), color=PURPLE, s=46)
        ax.set(xlim=(-1.4, 1.4), ylim=(-1.4, 1.4), zlim=(-1.9, 1.9))
        ax.set_box_aspect((1, 1, 1.1), zoom=1.0)
        ax.set_axis_off()
        ax.view_init(elev=24, azim=20 + 6 * fr)
        ax.set_title(r"decomposable: $z_{22}=z_{12}z_{21}$ (chart $z_{11}=1$)", fontsize=12)

    return FuncAnimation(fig, update, frames=60)


@figure(
    f"{NODE}-kronecker",
    node=NODE,
    caption="Матриця Кронекера (27): у кожну клітинку A вставлено копію B, помножену на a_ij. Праворуч — задача 4: власні значення A ⊗ B — усі добутки λ_i μ_j (сітка гіпербол λμ = const показує, які добутки збігаються).",
)
def kronecker_fig(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(13.2, 3.8), width_ratios=(0.6, 0.8, 1.35, 1.25))
    A = np.array([[2.0, 1], [1, 2]])
    B = np.array([[1.0, -1, 0], [-1, 2, -1], [0, -1, 1]])
    K = T.kronecker(A, B)
    _heat(axs[0], A, 4.5, "$A$")
    _heat(axs[1], B, 4.5, "$B$")
    _heat(axs[2], K, 4.5, r"$A\otimes B=(a_{ij}B)$", size=10)
    for c in (2.5,):
        axs[2].axhline(c, color=INK, lw=1.6)
        axs[2].axvline(c, color=INK, lw=1.6)
    ax = axs[3]
    la, mu = np.linalg.eigvalsh(A), np.linalg.eigvalsh(B)
    x, y = np.meshgrid(np.linspace(0, 3.8, 200), np.linspace(-0.3, 3.6, 200))
    ax.contour(x, y, x * y, levels=[1, 3, 9], colors=[GREY], linewidths=1)
    for i in la:
        for j in np.round(mu, 12):
            ax.scatter(i, j, color=RUST, s=40, zorder=3)
            ax.annotate(
                f"{i * j + 0:.0f}",
                (i, j),
                xytext=(7, 6),
                textcoords="offset points",
                fontsize=12,
                color=INK,
            )
    ax.set(
        xlabel=r"$\lambda$ (eigenvalues of $A$)",
        ylabel=r"$\mu$ (eigenvalues of $B$)",
        xticks=la,
        yticks=np.round(mu, 6),
    )
    ax.set_title(r"eigenvalues $\lambda_i\mu_j$", fontsize=12)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def _picture(n: int = 96) -> np.ndarray:
    """Синтетичне зображення: диск, діагональна смуга, шахівниця."""
    y, x = np.mgrid[0 : 1 : n * 1j, 0 : 1 : n * 1j]
    im = 0.25 + 0.2 * x
    im += 0.6 * ((x - 0.35) ** 2 + (y - 0.4) ** 2 < 0.06)
    im -= 0.35 * (np.abs(x + y - 1.45) < 0.07)
    im += 0.25 * ((np.floor(8 * x) + np.floor(8 * y)) % 2) * (y > 0.75)
    return im


@figure(
    f"{NODE}-lowrank",
    node=NODE,
    caption="Зображення 96 × 96 — елемент ℝ⁹⁶ ⊗ ℝ⁹⁶. Сума r розкладних доданків (r найбільших сингулярних трійок) потребує лише r(96 + 96 + 1) чисел замість 9216. Шахівниця має ранг 2 і видна вже при r = 4; круг і діагональ потребують багатьох доданків. Праворуч — сингулярні числа: як швидко вони спадають, так добре працює стиснення.",
)
def lowrank(rng: np.random.Generator) -> plt.Figure:
    im = _picture()
    u, s, vt = np.linalg.svd(im)
    rs = (1, 4, 12)
    fig, axs = plt.subplots(1, 5, figsize=(14.2, 3.2), width_ratios=(1, 1, 1, 1, 1.25))
    axs[0].imshow(im, cmap="gray", vmin=0, vmax=1.1)
    axs[0].set_title("original", fontsize=12)
    for ax, r in zip(axs[1:4], rs, strict=True):
        ax.imshow((u[:, :r] * s[:r]) @ vt[:r], cmap="gray", vmin=0, vmax=1.1)
        err = math.sqrt(float(np.sum(s[r:] ** 2) / np.sum(s**2)))
        ax.set_title(f"r = {r}: error {100 * err:.0f}%", fontsize=12)
    for ax in axs[:4]:
        ax.set(xticks=[], yticks=[])
    k = np.arange(1, 41)
    axs[4].semilogy(k, s[:40], "o-", ms=3.5, lw=1, color=BLUE)
    for r in rs:
        axs[4].axvline(r, color=RUST, lw=1, ls="--")
    axs[4].set(xlabel="$k$")
    axs[4].set_title(r"singular values $\sigma_k$", fontsize=12)
    axs[4].spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-membrane",
    node=NODE,
    caption="Квадратна мембрана. Лапласіан на квадраті — це A ⊗ E + E ⊗ A, тому його власні функції розкладні: u_i ⊗ u_j = sin(iπx) sin(jπy) (ліворуч, i = 2, j = 1). Праворуч — сума u₂⊗u₁ + u₁⊗u₂ з тим самим власним значенням: теж мода, але вже не розкладна, і вузлова лінія в неї діагональна.",
    kind="webp",
    fps=15,
)
def membrane(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(10.0, 4.8))
    axs = [fig.add_subplot(1, 2, k, projection="3d") for k in (1, 2)]
    fig.subplots_adjust(0, 0, 1, 0.9, wspace=0)
    t = np.linspace(0, 1, 33)
    X, Y = np.meshgrid(t, t, indexing="ij")
    u1, u2 = np.sin(np.pi * t), np.sin(2 * np.pi * t)
    modes = [T.tensor(u2, u1), 0.65 * (T.tensor(u2, u1) + T.tensor(u1, u2))]
    titles = [r"$u_2\otimes u_1$, rank 1", r"$u_2\otimes u_1+u_1\otimes u_2$, rank 2"]
    frames = 60

    def update(fr):
        c = math.cos(4 * math.pi * fr / frames)
        for ax, Z, name in zip(axs, modes, titles, strict=True):
            ax.clear()
            ax.plot_surface(
                X,
                Y,
                c * Z,
                cmap=CMAP,
                vmin=-1,
                vmax=1,
                lw=0.15,
                edgecolor="white",
                rstride=2,
                cstride=2,
            )
            ax.set(xlim=(0, 1), ylim=(0, 1), zlim=(-1, 1))
            ax.set_box_aspect((1, 1, 0.55), zoom=1.1)
            ax.set_axis_off()
            ax.view_init(elev=32, azim=30 + 6 * fr)
            ax.set_title(name, fontsize=13)

    return FuncAnimation(fig, update, frames=frames)
