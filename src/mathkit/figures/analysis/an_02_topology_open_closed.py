"""Гл. II §2 — відкриті й замкнені множини: кулі, нескінченні перетини, Гаусдорф, внутрішність,
замикання, межа, ε-околи, підпростори; застосування й задачі."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle, Wedge

from mathkit.core import point_sets as ps
from mathkit.core.point_sets import EMPTY, FULL, RAT, LineSet
from mathkit.figures import figure
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.02"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _arrow(ax, a, b, color=FAINT, rad=0.0, lw=1.0, scale=10):
    ax.add_patch(
        FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=scale, shrinkA=2, shrinkB=2,
                        color=color, lw=lw, connectionstyle=f"arc3,rad={rad}")
    )  # fmt: skip


def _bare(ax, lim=None):
    if lim:
        ax.set(xlim=lim[0], ylim=lim[1])
    ax.set(aspect="equal", xticks=[], yticks=[])
    for s in ax.spines.values():
        s.set_visible(False)


def _draw_lineset(ax, s: LineSet, y: float, color=BLUE, lo=-0.6, hi=None):
    """Шматки LineSet на рівні y: повні проміжки — суцільна, ℚ — крапки, ірраціональні — штрих."""
    br = s.breaks
    hi = br[-1] + 0.6 if hi is None else hi
    edges = [lo, *br, hi]
    for j, g in enumerate(s.gaps):
        a, b = edges[j], edges[j + 1]
        if g == FULL:
            ax.plot([a, b], [y, y], color=color, lw=3, solid_capstyle="butt")
        elif g == RAT:
            ax.plot([a, b], [y, y], color=color, lw=3, ls=(0, (1, 1.6)))
        elif g != EMPTY:
            ax.plot([a, b], [y, y], color=color, lw=3, ls=(0, (4, 2)))
    for i, b in enumerate(br):
        near = s.gaps[i] != EMPTY or s.gaps[i + 1] != EMPTY
        if s.points[i]:
            ax.plot([b], [y], "o", color=color, ms=6, zorder=3)
        elif near:
            ax.plot([b], [y], "o", color="white", mec=color, ms=6, zorder=3)


# ── відкрита куля відкрита ────────────────────────────────────────────────────


@figure(
    f"{NODE}-open-ball",
    node=NODE,
    caption="Чому відкрита куля відкрита, а замкнена — замкнена (Шварц лише каже, що «це виправдовує назву»). Ліворуч: для x ∈ B₀(a, R) куля радіуса ρ = R − d(a, x) лежить у B₀(a, R) — нерівність трикутника d(a, y) < d(a, x) + ρ = R. Праворуч: для x поза B(a, R) куля радіуса d(a, x) − R не перетинає B(a, R), тож доповнення відкрите.",
)
def open_ball(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.6))
    a, R = np.array([0.0, 0.0]), 2.0
    for k, ax in enumerate(axs):
        ax.add_patch(Circle(a, R, fc=BLUE, alpha=0.12, ec=BLUE, lw=1.4, ls="--" if k == 0 else "-"))
        ax.plot(*a, "o", color=INK, ms=4)
        ax.text(-0.25, -0.35, "$a$", fontsize=13)
        x = np.array([1.2, 0.7]) if k == 0 else np.array([2.6, 1.4])
        dx = np.linalg.norm(x)
        rho = R - dx if k == 0 else dx - R
        ax.add_patch(
            Circle(x, rho, fc=RUST if k else GREEN, alpha=0.25, ec=RUST if k else GREEN, lw=1.2)
        )
        ax.plot(*x, "o", color=INK, ms=4)
        ax.text(x[0] + 0.08, x[1] + 0.12, "$x$", fontsize=13)
        ax.plot([a[0], x[0]], [a[1], x[1]], color=INK, lw=0.8)
        u = x / dx
        tip = x + rho * u
        ax.plot([x[0], tip[0]], [x[1], tip[1]], color=RUST if k else GREEN, lw=1.6)
        ax.text(
            *(x + rho * u * 0.5 + [0.05, -0.35]), "$\\rho$", fontsize=12, color=RUST if k else GREEN
        )
        _bare(ax, ((-2.6, 4.6), (-2.6, 2.9)))
    axs[0].set_title("$\\rho = R - d(a, x)$: $B_0(x, \\rho) \\subset B_0(a, R)$")
    axs[1].set_title("$\\rho = d(a, x) - R$: $B_0(x, \\rho) \\cap B(a, R) = \\varnothing$")
    return fig


@figure(
    f"{NODE}-finite-hausdorff",
    node=NODE,
    caption="Ліворуч — властивість b) (II, 2; 1): точка x лежить у трьох відкритих множинах, кожна містить кулю B(x, Rᵢ); куля радіуса R = min Rᵢ лежить у всіх. Для нескінченної сім'ї min замінюється на inf, а він може бути 0. Праворуч — аксіома Гаусдорфа d): кулі радіуса d(a, b)/3 не перетинаються, бо інакше d(a, b) ≤ 2d/3.",
)
def finite_hausdorff(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.4))
    ax = axs[0]
    x = np.array([0.0, 0.0])
    blobs = [((-0.9, 0.3), 1.5, BLUE), ((0.8, 0.5), 1.25, GREEN), ((0.2, -1.1), 1.4, PURPLE)]
    for c, r, col in blobs:
        ax.add_patch(Circle(c, r, fc=col, alpha=0.1, ec=col, lw=1.1, ls="--"))
        ri = r - np.linalg.norm(np.array(c) - x)
        ax.add_patch(Circle(x, ri, fc="none", ec=col, lw=0.8, ls=":"))
    rmin = min(r - np.linalg.norm(np.array(c) - x) for c, r, _ in blobs)
    ax.add_patch(Circle(x, rmin, fc=RUST, alpha=0.35, ec=RUST, lw=1.4))
    ax.plot(*x, "o", color=INK, ms=4)
    ax.text(0.05, 0.05, "$x$", fontsize=12)
    ax.set_title("$R = \\min_i R_i$")
    _bare(ax, ((-2.6, 2.3), (-2.6, 2.0)))
    ax = axs[1]
    a, b = np.array([0.0, 0.0]), np.array([3.0, 0.8])
    d = np.linalg.norm(b - a)
    for p, lab, col in ((a, "$a$", BLUE), (b, "$b$", RUST)):
        ax.add_patch(Circle(p, d / 3, fc=col, alpha=0.18, ec=col, lw=1.3))
        ax.plot(*p, "o", color=col, ms=5)
        ax.text(p[0] - 0.1, p[1] + 0.15, lab, fontsize=13, color=col)
    ax.plot(*zip(a, b, strict=True), color=FAINT, lw=0.8, ls="--")
    ax.text(
        1.5, -0.25, "$d/3$  …  $d/3$  …  $d/3$", ha="center", fontsize=10, color=INK, rotation=14
    )
    ax.set_title("Гаусдорф: $B_0(a, d/3) \\cap B_0(b, d/3) = \\varnothing$")
    _bare(ax, ((-1.4, 4.4), (-1.5, 2.2)))
    return fig


@figure(
    f"{NODE}-infinite-anim",
    node=NODE,
    kind="webp",
    fps=3,
    caption="Зауваження 1°: для нескінченних сімей властивості b) і b') ламаються. Угорі перетин відкритих ]−1/n, 1/n[ — точка {0}, вона замкнена, а не відкрита. Унизу об'єднання замкнених [1/n, 1 − 1/n] — відкритий ]0, 1[.",
)
def infinite_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, axs = plt.subplots(2, 1, figsize=(8, 3.8))
    ns = [1, 2, 3, 4, 5, 6, 8, 10, 14, 20, 30, 50]

    def frame(k: int):
        n = ns[min(k, len(ns) - 1)]
        for ax in axs:
            ax.clear()
            ax.set(xlim=(-1.2, 1.2), ylim=(-0.6, 0.8), yticks=[])
            ax.spines[["left"]].set_visible(False)
            ax.spines[["bottom"]].set_color("#bbbbbb")
        ax = axs[0]
        for m in ns[: min(k, len(ns) - 1) + 1]:
            ax.plot([-1 / m, 1 / m], [0, 0], color=BLUE, lw=6, alpha=0.18, solid_capstyle="butt")
        ax.plot([-1 / n, 1 / n], [0, 0], color=BLUE, lw=3, solid_capstyle="butt")
        ax.plot([-1 / n, 1 / n], [0, 0], "o", color="white", mec=BLUE, ms=6)
        ax.plot([0], [0], "o", color=RUST, ms=5)
        ax.set_title(
            f"$\\bigcap_{{m \\leq {n}}}\\, ]-1/m, 1/m[\\; = \\;]-1/{n}, 1/{n}[$   $\\to$   $\\{{0\\}}$",
            fontsize=11,
        )
        ax = axs[1]
        ax.set(xlim=(-0.1, 1.1))
        lo, hi = (1 / n, 1 - 1 / n) if n >= 2 else (0.5, 0.5)
        ax.plot([0, 1], [0, 0], "o", color="white", mec=FAINT, ms=6)
        ax.plot([lo, hi], [0, 0], color=GREEN, lw=3, solid_capstyle="butt")
        ax.plot([lo, hi], [0, 0], "o", color=GREEN, ms=6)
        ax.set_title(
            f"$\\bigcup_{{m \\leq {n}}} [1/m, 1 - 1/m] = [1/{n}, 1 - 1/{n}]$   $\\to$   $]0, 1[$",
            fontsize=11,
        )
        fig.tight_layout()
        return ()

    frames = list(range(len(ns))) + [len(ns) - 1] * 3
    return FuncAnimation(fig, frame, frames=frames, blit=False)


# ── внутрішність, замикання, межа на площині ─────────────────────────────────────


def _planar_parts(ax, which: str):
    c, r = np.array([0.0, 0.0]), 1.0
    hole = np.array([0.35, -0.2])
    antenna = (np.array([1.0, 0.0]), np.array([1.9, 0.0]))
    iso = np.array([2.3, 0.9])
    fill = {"A": True, "int": True, "cl": True, "bd": False}[which]
    if fill:
        ax.add_patch(Circle(c, r, fc=BLUE, alpha=0.22, ec="none"))
    t1 = np.linspace(0, np.pi, 200)
    t2 = np.linspace(np.pi, 2 * np.pi, 200)
    upper_in = which in ("A", "cl", "bd")
    lower_in = which in ("cl", "bd")
    ax.plot(
        np.cos(t1), np.sin(t1), color=BLUE, lw=2.2 if upper_in else 1, ls="-" if upper_in else "--"
    )
    ax.plot(
        np.cos(t2), np.sin(t2), color=BLUE, lw=2.2 if lower_in else 1, ls="-" if lower_in else "--"
    )
    hole_in = which in ("cl", "bd")
    ax.plot(*hole, "o", ms=6, color=BLUE if hole_in else "white", mec=BLUE)
    if which in ("A", "cl", "bd"):
        ax.plot(*zip(*antenna, strict=True), color=RUST, lw=2.2)
        ax.plot(*iso, "o", color=RUST, ms=6)
    elif which == "int":
        ax.plot(*zip(*antenna, strict=True), color=FAINT, lw=1, ls=":")
        ax.plot(*iso, "o", color="white", mec=FAINT, ms=6)
    _bare(ax, ((-1.3, 2.6), (-1.3, 1.3)))


@figure(
    f"{NODE}-planar-parts",
    node=NODE,
    caption="Чотири частини однієї множини A ⊂ ℝ² (теореми 2–4). A — відкритий круг без однієї точки, плюс верхня півколо межі, «антена»-відрізок і ізольована точка. Внутрішність — круг без точки (антена й ізольована точка не містять жодної кулі). Замикання додає нижню півколо й виколоту точку. Межа = замикання ∖ внутрішність: коло, виколота точка, антена й ізольована точка.",
)
def planar_parts(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 4, figsize=(13, 3.4))
    for ax, w, t in zip(axs, ("A", "int", "cl", "bd"), ("$A$", "$\\mathring{A}$ — внутрішність", "$\\bar{A}$ — замикання", "межа $\\bar{A} \\setminus \\mathring{A}$"), strict=True):  # fmt: skip
        _planar_parts(ax, w)
        ax.set_title(t, fontsize=11)
    return fig


@figure(
    f"{NODE}-eps-neighbourhood",
    node=NODE,
    caption="Окіл частини A порядку ε (с. 47) — об'єднання куль радіуса ε з центрами в A; це відкрита множина, що містить A. Для ε = 0.05, 0.15, 0.35 околи «розмивають» множину, склеюють близькі шматки й заповнюють дірки. Перетин усіх ε-околів — замикання Ā (вправа 2).",
)
def eps_neighbourhood(rng: np.random.Generator) -> plt.Figure:
    n = 360
    yy, xx = np.mgrid[0:n, 0:n] / n * 3 - 1.5
    mask = ((xx + 0.55) ** 2 + yy**2 < 0.5**2) & ~((xx + 0.55) ** 2 + yy**2 < 0.18**2)
    mask |= (np.abs(xx - 0.55) < 0.35) & (np.abs(yy) < 0.06)
    mask |= (np.abs(xx - 0.95) < 0.05) & (np.abs(yy - 0.45) < 0.4)
    pts = rng.uniform(0.75, 1.3, size=(12, 2)) * [1, -1] + [0, 0.2]
    for p in pts:
        mask |= (xx - p[0]) ** 2 + (yy - p[1]) ** 2 < 0.012**2
    fig, axs = plt.subplots(1, 3, figsize=(12, 4.0))
    for ax, eps in zip(axs, (0.05, 0.15, 0.35), strict=True):
        r = int(eps / 3 * n)
        nb = ps.dilate(mask, r)
        ax.imshow(
            np.where(nb, 1.0, np.nan),
            cmap="Blues",
            vmin=0,
            vmax=3,
            extent=(-1.5, 1.5, -1.5, 1.5),
            origin="lower",
        )
        ax.imshow(
            np.where(mask, 1.0, np.nan),
            cmap="Greys",
            vmin=0,
            vmax=1.6,
            extent=(-1.5, 1.5, -1.5, 1.5),
            origin="lower",
        )
        ax.set_title(f"$\\varepsilon = {eps}$")
        _bare(ax)
    return fig


@figure(
    f"{NODE}-subspace",
    node=NODE,
    caption="Теорема 5: відкрите в підпросторі F — це F ∩ (відкрите в E). Ліворуч F = [0, 1] ⊂ ℝ: A = [0, 1/2[ = F ∩ ]−1/2, 1/2[ відкрита в F, хоча в ℝ — ні (у точці 0 немає кулі в A, але «куля в F» — [0, ρ[ — є). Праворуч F — замкнений круг, A — його частина в відкритій півплощині y > 0 разом з дугою: відкрита в F, не відкрита в ℝ².",
)
def subspace(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.8), gridspec_kw={"width_ratios": [1.3, 1]})
    ax = axs[0]
    ax.plot([0, 1], [0, 0], color=FAINT, lw=8, solid_capstyle="butt", alpha=0.5)
    ax.plot([-0.5, 0.5], [0.25, 0.25], color=GREEN, lw=2.5)
    ax.plot([-0.5, 0.5], [0.25, 0.25], "o", color="white", mec=GREEN, ms=6)
    ax.plot([0, 0.5], [0, 0], color=BLUE, lw=4, solid_capstyle="butt")
    ax.plot([0], [0], "o", color=BLUE, ms=6)
    ax.plot([0.5], [0], "o", color="white", mec=BLUE, ms=6)
    ax.add_patch(Rectangle((-0.012, -0.08), 0.12, 0.16, fc="none", ec=RUST, lw=1.2))
    ax.text(0.0, -0.22, "$[0, \\rho[\\ \\subset A$ — «куля в F»", fontsize=10, color=RUST)
    ax.text(-0.5, 0.33, "$A_1 = ]-1/2, 1/2[$ відкрита в $\\mathbb{R}$", fontsize=10, color=GREEN)
    ax.text(0.55, -0.06, "$F = [0, 1]$", fontsize=10, color=FAINT)
    ax.set(xlim=(-0.7, 1.2), ylim=(-0.4, 0.5), yticks=[])
    ax.spines[["left"]].set_visible(False)
    ax.spines[["bottom"]].set_color("#bbbbbb")
    ax = axs[1]
    ax.add_patch(Circle((0, 0), 1, fc=FAINT, alpha=0.2, ec=FAINT, lw=1.5))
    ax.add_patch(Wedge((0, 0), 1, 0, 180, fc=BLUE, alpha=0.3, ec="none"))
    t = np.linspace(0.02, np.pi - 0.02, 100)
    ax.plot(np.cos(t), np.sin(t), color=BLUE, lw=2.4)
    ax.plot([-1, 1], [0, 0], color=BLUE, lw=1, ls="--")
    ax.axhspan(0.0, 1.4, xmin=0, xmax=1, color=GREEN, alpha=0.06)
    ax.text(-1.25, 1.2, "$A_1 = \\{y > 0\\}$", fontsize=10, color=GREEN)
    ax.text(0.2, 0.35, "$A = F \\cap A_1$", fontsize=10, color=BLUE)
    _bare(ax, ((-1.3, 1.3), (-1.2, 1.35)))
    return fig


# ── застосування ─────────────────────────────────────────────────────────────


@figure(
    f"{NODE}-morphology",
    node=NODE,
    caption="Морфологія = внутрішність і окіл з кроком ε. Область класу A (сіра) і дві операції з кулею радіуса ε: ерозія {x : B(x, ε) ⊂ A} (синя) — точки, стійкі до будь-якого збурення ‖δ‖ ≤ ε, і нарощування — ε-окіл (контур). Ерозія — це «ε-внутрішність»: при ε → 0 вона зростає до Å. Тонкі виступи й вузькі перешийки зникають при ерозії першими.",
)
def morphology(rng: np.random.Generator) -> plt.Figure:
    n = 420
    yy, xx = np.mgrid[0:n, 0:n] / n * 4 - 2
    th = np.arctan2(yy, xx)
    rad = np.hypot(xx, yy)
    mask = rad < 1.1 + 0.25 * np.sin(3 * th) + 0.12 * np.cos(7 * th)
    mask |= (np.abs(yy + 0.2) < 0.06) & (xx > 0) & (xx < 1.8)
    r = int(0.15 / 4 * n)
    er, di = ps.erode(mask, r), ps.dilate(mask, r)
    fig, ax = plt.subplots(figsize=(6.4, 6.0))
    ext = (-2, 2, -2, 2)
    ax.imshow(np.where(mask, 1.0, np.nan), cmap="Greys", vmin=0, vmax=3, extent=ext, origin="lower")
    ax.imshow(
        np.where(er, 1.0, np.nan),
        cmap="Blues",
        vmin=0,
        vmax=1.6,
        extent=ext,
        origin="lower",
        alpha=0.8,
    )
    ax.contour(
        np.linspace(-2, 2, n),
        np.linspace(-2, 2, n),
        di.astype(float),
        levels=[0.5],
        colors=RUST,
        linewidths=1.2,
    )
    ax.add_patch(Circle((0.9, 1.25), 0.15, fc="none", ec=INK, lw=1))
    ax.text(1.08, 1.35, "$\\varepsilon$", fontsize=12)
    ax.text(
        -1.9, -1.85, "сіре: A;  синє: ерозія (стійкі точки);  рудий контур: ε-окіл", fontsize=9.5
    )
    _bare(ax, ((-2, 2), (-2, 2)))
    return fig


@figure(
    f"{NODE}-tda",
    node=NODE,
    caption="Топологічний аналіз даних: об'єднання куль радіуса ε з центрами в шумних точках кола — ε-окіл скінченної множини. При малому ε — багато компонент; при середньому — одна компонента з діркою (коло «впізнано»); при великому дірка заростає. Персистентна гомологія записує, при яких ε з'являються й зникають компоненти й дірки.",
)
def tda(rng: np.random.Generator) -> plt.Figure:
    t = rng.uniform(0, 2 * np.pi, 40)
    pts = np.c_[np.cos(t), np.sin(t)] + rng.normal(scale=0.07, size=(40, 2))
    fig, axs = plt.subplots(1, 3, figsize=(12, 4.0))
    for ax, eps in zip(axs, (0.1, 0.3, 0.9), strict=True):
        for p in pts:
            ax.add_patch(Circle(p, eps, fc=BLUE, alpha=0.12, ec="none"))
        ax.plot(*pts.T, "o", color=INK, ms=2.5)
        ax.set_title(f"$\\varepsilon = {eps}$: компонент {ps.components_of_balls(pts, eps)}")
        _bare(ax, ((-2, 2), (-2, 2)))
    return fig


@figure(
    f"{NODE}-de9im",
    node=NODE,
    caption="Просторові бази даних (PostGIS, Oracle Spatial, JTS) описують відношення фігур матрицею DE-9IM: розмірності перетинів внутрішності I, межі B і зовнішності E однієї фігури з тими самими частинами другої — рівно три частини Шварца. Для двох квадратів, що перекриваються, матриця 212101212 означає «Overlaps»; ST_Touches — межі перетинаються, внутрішності ні.",
)
def de9im(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.2), gridspec_kw={"width_ratios": [1.2, 1]})
    ax = axs[0]
    for (x0, y0), c, lab in (((0, 0), BLUE, "$P$"), ((1.2, 0.8), RUST, "$Q$")):
        ax.add_patch(Rectangle((x0, y0), 2, 2, fc=c, alpha=0.18, ec=c, lw=2.2))
        ax.text(x0 + 0.1, y0 + 1.75, lab, fontsize=14, color=c)
    ax.text(1.6, 1.4, "$I_P \\cap I_Q$", fontsize=10, ha="center")
    _bare(ax, ((-0.5, 3.7), (-0.5, 3.3)))
    ax = axs[1]
    mat = [["2", "1", "2"], ["1", "0", "1"], ["2", "1", "2"]]
    lab = ["I", "B", "E"]
    for i in range(3):
        for j in range(3):
            ax.add_patch(
                Rectangle(
                    (j, 2 - i), 1, 1, fc=BLUE, alpha=0.08 * (int(mat[i][j]) + 1), ec=INK, lw=0.7
                )
            )
            ax.text(j + 0.5, 2.5 - i, mat[i][j], ha="center", va="center", fontsize=14)
        ax.text(-0.3, 2.5 - i, lab[i] + "(P)", ha="right", va="center", fontsize=10, color=BLUE)
        ax.text(i + 0.5, 3.2, lab[i] + "(Q)", ha="center", fontsize=10, color=RUST)
    ax.text(1.5, -0.45, "dim(перетину): 2 — площа, 1 — лінія, 0 — точки", ha="center", fontsize=9)
    _bare(ax, ((-1.2, 3.2), (-0.8, 3.6)))
    return fig


# ── задачі ───────────────────────────────────────────────────────────────────

_KLAB = ["$A$", "$c$", "$k$", "$ck$", "$kc$", "$kck$", "$ckc$", "$ckck$", "$kckc$", "$kckck$", "$ckckc$",
         "$ckckck$", "$kckckc$", "$ckckckc$"]  # fmt: skip


def _kuratowski_named():
    a = ps.kuratowski_example()
    out, frontier = [("A", a)], [("A", a)]
    seen = [a]
    while frontier:
        nxt = []
        for name, s in frontier:
            for op, t in (("k", s.closure()), ("c", s.complement())):
                if t not in seen:
                    seen.append(t)
                    nm = op + ("" if name == "A" else name)
                    out.append((nm, t))
                    nxt.append((nm, t))
        frontier = nxt
    return out


@figure(
    f"{NODE}-problem-kuratowski",
    node=NODE,
    caption="Задача 1: A = ]0, 1[ ∪ ]1, 2[ ∪ {3} ∪ (ℚ ∩ ]4, 5[) і всі 14 множин, які з неї дають замикання k і доповнення c (слово читаємо справа наліво: kc — замикання доповнення). Суцільна риса — проміжок, крапки — раціональні точки, штрих — ірраціональні, кружки — кінці (зафарбований — входить).",
)
def problem_kuratowski(rng: np.random.Generator) -> plt.Figure:
    named = _kuratowski_named()
    fig, ax = plt.subplots(figsize=(10, 7.4))
    for i, (name, s) in enumerate(named):
        y = -i
        color = BLUE if not name.startswith("c") else RUST
        _draw_lineset(ax, s, y, color=color, lo=-0.7, hi=5.7)
        ax.text(
            -0.9,
            y,
            "$" + (name if name != "A" else "A") + "$",
            ha="right",
            va="center",
            fontsize=11,
        )
    for b in (0, 1, 2, 3, 4, 5):
        ax.axvline(b, color="#eeeeee", lw=0.8, zorder=0)
    ax.set(xlim=(-1.8, 5.8), ylim=(-len(named) + 0.4, 0.8), yticks=[], xticks=[0, 1, 2, 3, 4, 5])
    ax.spines[["left"]].set_visible(False)
    ax.spines[["bottom"]].set_color("#bbbbbb")
    ax.set_title(f"{len(named)} різних множин", fontsize=12)
    return fig


@figure(
    f"{NODE}-problem-sine",
    node=NODE,
    caption="Задача 2: «синусоїда тополога» A = {(x, sin(1/x)) : 0 < x ≤ 1}. Кожна точка (0, y), |y| ≤ 1, — точка дотику: графік нескінченно разів проходить висоту y біля нуля (руді точки xₖ з sin(1/xₖ) = y). Замикання = A ∪ ({0} × [−1, 1]); внутрішність порожня; межа = замикання.",
)
def problem_sine(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.0), gridspec_kw={"width_ratios": [1.4, 1]})
    for ax, xmax in zip(axs, (1.0, 0.08), strict=True):
        x = np.geomspace(1e-4, xmax, 30000)
        ax.plot(x, np.sin(1 / x), color=BLUE, lw=0.6)
        ax.plot([0, 0], [-1, 1], color=RUST, lw=2.5)
        y0 = 0.6
        ks = np.arange(2, 400)
        xk = 1 / (np.arcsin(y0) + 2 * np.pi * ks)
        sel = xk <= xmax
        ax.plot(xk[sel], np.full(sel.sum(), y0), "o", color=RUST, ms=3)
        ax.axhline(y0, color=RUST, lw=0.5, ls=":")
        ax.set(xlim=(-0.03 * xmax, xmax), ylim=(-1.25, 1.25))
        ax.spines[["left", "bottom"]].set_color("#bbbbbb")
    axs[0].set_title("$\\sin(1/x)$ і $\\{0\\} \\times [-1, 1]$")
    axs[1].set_title("збільшено біля 0")
    return fig


@figure(
    f"{NODE}-problem-cantor-eps",
    node=NODE,
    caption="Задача 3: замкнені ε-околи канторової множини C для ε = 3⁻ᵏ/2 (k = 0..4) — об'єднання відрізків [a − ε, b + ε] по 2ᵏ відрізках k-го кроку. Довжина 2(2/3)ᵏ = 2(2ε)^{1−d}, d = log 2/log 3 ≈ 0.631; у лог-шкалі нахил 1 − d — це розмірність Мінковського.",
)
def problem_cantor_eps(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 3.9), gridspec_kw={"width_ratios": [1.5, 1]})
    ax = axs[0]
    for k in range(5):
        eps = 3.0**-k / 2
        ivs = sorted((a - eps, b + eps) for a, b in ps.cantor_level(k))
        for a, b in ivs:
            ax.plot([a, b], [-k, -k], color=BLUE, lw=6, alpha=0.35, solid_capstyle="butt")
        for a, b in ps.cantor_level(k):
            ax.plot([a, b], [-k, -k], color=INK, lw=2, solid_capstyle="butt")
        ax.text(1.62, -k, f"k={k}: {ps.cantor_eps_measure(eps):.4f}", va="center", fontsize=9)
    ax.set(xlim=(-0.55, 2.1), ylim=(-4.6, 0.6), yticks=[])
    ax.spines[["left"]].set_visible(False)
    ax.spines[["bottom"]].set_color("#bbbbbb")
    ax.set_title("$C_\\varepsilon$ (синє) навколо відрізків $k$-го кроку")
    ax = axs[1]
    eps = np.geomspace(1e-5, 0.5, 60)
    ax.loglog(eps, [ps.cantor_eps_measure(e) for e in eps], color=BLUE, lw=1.4)
    d = math.log(2) / math.log(3)
    ax.loglog(eps, 2 * (2 * eps) ** (1 - d), ":", color=RUST, label="$2(2\\varepsilon)^{1-d}$")
    ax.set(xlabel="$\\varepsilon$", ylabel="$|C_\\varepsilon|$")
    ax.legend(fontsize=9)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")
    return fig


@figure(
    f"{NODE}-problem-subspace",
    node=NODE,
    caption="Задача 4: F = [0, 1[ ∪ {2} ∪ (ℚ ∩ ]3, 4[) (сіра) і чотири її частини. [0, 1/2[ відкрита в F, не в ℝ; [1/2, 1[ замкнена в F, не в ℝ; {2} і ℚ ∩ ]3, 4[ — одночасно відкриті й замкнені в F (F «розпадається» на шматки). Відповідь — за теоремою 5.",
)
def problem_subspace(rng: np.random.Generator) -> plt.Figure:
    br = (0.0, 0.5, 1.0, 2.0, 3.0, 4.0)
    f = LineSet(
        br, (True, True, False, True, False, False), (EMPTY, FULL, FULL, EMPTY, EMPTY, RAT, EMPTY)
    )
    parts = [
        ("$[0, 1/2[$: відкр. в F", LineSet(br, (True,) + (False,) * 5, (EMPTY, FULL) + (EMPTY,) * 5), BLUE),
        ("$[1/2, 1[$: замкн. в F", LineSet(br, (False, True) + (False,) * 4, (EMPTY, EMPTY, FULL) + (EMPTY,) * 4), GREEN),
        ("$\\{2\\}$: відкр. і замкн.", LineSet(br, (False, False, False, True, False, False), (EMPTY,) * 7), PURPLE),
        ("$\\mathbb{Q} \\cap ]3, 4[$: відкр. і замкн.", LineSet(br, (False,) * 6, (EMPTY,) * 5 + (RAT, EMPTY)), RUST),
    ]  # fmt: skip
    fig, ax = plt.subplots(figsize=(10, 3.4))
    _draw_lineset(ax, f, 0, color=FAINT, lo=-0.5, hi=4.5)
    ax.text(-0.6, 0, "$F$", ha="right", va="center", fontsize=12)
    for i, (lab, s, c) in enumerate(parts, start=1):
        _draw_lineset(ax, s, -i * 0.8, color=c, lo=-0.5, hi=4.5)
        ax.text(4.6, -i * 0.8, lab, va="center", fontsize=9.5, color=c)
    ax.set(xlim=(-0.8, 6.6), ylim=(-3.8, 0.6), yticks=[], xticks=[0, 0.5, 1, 2, 3, 4])
    ax.spines[["left"]].set_visible(False)
    ax.spines[["bottom"]].set_color("#bbbbbb")
    return fig


@figure(
    f"{NODE}-problem-linf",
    node=NODE,
    caption="Задача 5: у ℓ^∞ (обмежені послідовності, d = sup|xₙ − yₙ|) 0/1-послідовностей стільки ж, скільки частин ℕ — континуум (§01.05), і будь-які дві різні на відстані рівно 1. Кулі радіуса 1/2 навколо них попарно не перетинаються, тож щільна множина мусить мати точку в кожній — незліченно багато. ℓ^∞ не сепарабельний. Ліворуч — 16 таких послідовностей (перші 4 члени), праворуч — схема неперетинних куль.",
)
def problem_linf(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.2), gridspec_kw={"width_ratios": [0.8, 1.2]})
    ax = axs[0]
    import itertools

    rows = np.array(list(itertools.product((0, 1), repeat=4)))
    full = np.c_[rows, rng.integers(0, 2, (16, 6))]
    ax.imshow(full, cmap="Blues", vmin=-0.3, vmax=1.3, aspect="auto")
    ax.axvline(3.5, color=RUST, lw=1)
    ax.set(
        xticks=range(10),
        xticklabels=[str(i + 1) for i in range(10)],
        yticks=[],
        title="$x^{(j)} \\in \\{0,1\\}^{\\mathbb{N}}$",
    )
    ax = axs[1]
    centers = rng.uniform(-3, 3, size=(26, 2))
    keep = []
    for c in centers:
        if all(np.linalg.norm(c - k) > 1.05 for k in keep):
            keep.append(c)
    for c in keep:
        ax.add_patch(Circle(c, 0.5, fc=BLUE, alpha=0.15, ec=BLUE))
        ax.plot(*c, "o", color=BLUE, ms=3)
        q = c + rng.normal(scale=0.15, size=2)
        ax.plot(*q, "x", color=RUST, ms=5)
    ax.text(
        -3.4,
        -3.9,
        "сині — центри (d = 1 між будь-якими двома);  руді × — точки щільної множини",
        fontsize=8.5,
    )
    _bare(ax, ((-3.6, 3.6), (-4.1, 3.6)))
    return fig
