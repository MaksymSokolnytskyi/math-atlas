"""Т. 2, гл. VI §2 Шварца (с. 97–110) — орієнтація: два класи базисів, комплексні відображення, векторний добуток,
дзеркальне відбиття обертання, стрічка Мебіуса, дослід Ву."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathkit.core import orientation as R
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.06.02"
GREY = "#bbbbbb"
PAPER = "#fbfaf5"


def _letter(scale: float = 1.0) -> np.ndarray:
    """Контур літери F — фігура без осей симетрії."""
    pts = [
        (0, 0),
        (0.24, 0),
        (0.24, 0.42),
        (0.52, 0.42),
        (0.52, 0.62),
        (0.24, 0.62),
        (0.24, 0.8),
        (0.64, 0.8),
        (0.64, 1.0),
        (0, 1.0),
    ]
    p = np.array(pts) - (0.3, 0.5)
    q = np.vstack([p, p[:1]])
    t = np.linspace(0, 1, 9)[:-1, None]
    return scale * np.vstack([a + t * (b - a) for a, b in itertools.pairwise(q)])


@figure(
    f"{NODE}-two-classes",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Базис e₁, e₂ неперервно змінюється: e₂ обертається. Орієнтована площа Δ (праворуч) змінює знак лише проходячи через нуль, а там вектори лежать на одній прямій і базису немає. Тому сині базиси й руді — два роз'єднані класи: неперервним шляхом із базисів перейти з одного в інший не можна.",
)
def two_classes(rng):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.2, 4.3), layout="constrained")
    n = 96
    th = 2 * np.pi * np.arange(n + 1) / n
    ln = 0.9 + 0.25 * np.cos(2 * th)
    e1 = np.array([1.0, 0.0])
    e2 = np.array([ln * np.cos(th), ln * np.sin(th)]).T
    d = e2[:, 1]
    (quad,) = ax.fill([0, 1, 1, 0], [0, 0, 1, 1], alpha=0.35, lw=0)
    v1 = ax.quiver(0, 0, 1, 0, angles="xy", scale_units="xy", scale=1, color=INK, width=0.013)
    v2 = ax.quiver(0, 0, 0, 1, angles="xy", scale_units="xy", scale=1, color=INK, width=0.013)
    ax.text(0.98, -0.2, "$e_1$", fontsize=14)
    lab = ax.text(0, 0, "$e_2$", fontsize=14, ha="center", va="center")
    ax.set(xlim=(-1.5, 2.3), ylim=(-1.45, 1.45), aspect="equal")
    ax.set_axis_off()
    bx.axhline(0, color=INK, lw=1)
    bx.fill_between(th, d, 0, where=d >= 0, color=BLUE, alpha=0.18, lw=0)
    bx.fill_between(th, d, 0, where=d <= 0, color=RUST, alpha=0.18, lw=0)
    bx.plot(th, d, color=GREY, lw=2)
    (dot,) = bx.plot([0], [0], "o", ms=10)
    bx.set(
        xlim=(0, 2 * np.pi),
        ylim=(-0.95, 0.95),
        xticks=[0, np.pi, 2 * np.pi],
        xticklabels=["0", r"$\pi$", r"$2\pi$"],
        yticks=[],
        xlabel="кут повороту $e_2$",
        title=r"$\Delta=\det(e_1,e_2)$",
    )
    bx.spines[["left", "bottom"]].set_visible(False)
    keep = (v1,)

    def update(k):
        col = BLUE if d[k] > 0.02 else RUST if d[k] < -0.02 else INK
        quad.set_xy(np.array([(0, 0), e1, e1 + e2[k], e2[k]]))
        quad.set_color(col)
        v2.set_UVC(*e2[k])
        v2.set_color(col)
        lab.set_position(e2[k] * 1.18)
        dot.set_data([th[k]], [d[k]])
        dot.set_color(col)
        return keep

    return FuncAnimation(fig, update, frames=n, interval=66)


@figure(
    f"{NODE}-complex-maps",
    node=NODE,
    caption="Теорема 10 наочно. Ліворуч — сітка літер. Комплексно-диференційовне w = z² їх повертає й розтягує, але ніколи не робить дзеркальними: дійсний якобіан дорівнює |2z|² > 0. Відображення w = z̄² (праворуч, руде) не голоморфне, його якобіан −|2z|², і кожна літера стає дзеркальною.",
)
def complex_maps(rng):
    fig, axs = plt.subplots(1, 3, figsize=(10.4, 3.9), layout="constrained")
    centers = [complex(x, y) for x in (0.55, 0.95, 1.35) for y in (0.15, 0.55, 0.95)]
    f = _letter(0.3)
    f = f[:, 0] + 1j * f[:, 1]
    maps = (
        (lambda z: z, "$z$", BLUE),
        (lambda z: z**2, "$z^2$", BLUE),
        (lambda z: np.conj(z) ** 2, r"$\bar z^{\,2}$", RUST),
    )
    for ax, (g, name, col) in zip(axs, maps, strict=True):
        pts = []
        for c in centers:
            w = g(c + f)
            ax.fill(w.real, w.imag, color=col, alpha=0.75, lw=0)
            pts.append(w)
        w = np.concatenate(pts)
        ax.plot([0], [0], "+", color=INK, ms=9)
        lo, hi = min(w.real.min(), 0), max(w.real.max(), 0)
        ax.set(
            xlim=(lo - 0.15, hi + 0.15),
            ylim=(min(w.imag.min(), 0) - 0.15, max(w.imag.max(), 0) + 0.15),
            aspect="equal",
            title=name,
        )
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-vector-product",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Векторний добуток Z = [X ∧ Y] (зелений). Вектор Y обертається навколо X у площині. Довжина Z дорівнює площі паралелограма, напрямок — перпендикуляр з того боку, де базис (Z, X, Y) додатний. Коли Y переходить через пряму X, площа стає нульовою і Z переходить на інший бік площини.",
)
def vector_product(rng):
    fig = plt.figure(figsize=(6.2, 5.2))
    ax = fig.add_axes((-0.25, -0.25, 1.5, 1.5), projection="3d", computed_zorder=False)
    g = 1.35
    ax.add_collection3d(
        Poly3DCollection(
            [[(-g, -g, 0), (g, -g, 0), (g, g, 0), (-g, g, 0)]], facecolor=GREY, alpha=0.22, zorder=1
        )
    )
    x = np.array([1.15, 0.0, 0.0])
    ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.2), zlim=(-1.2, 1.2))
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=0.88)
    ax.view_init(elev=22, azim=-55)
    keep = []
    n = 100

    def update(k, _t):
        while keep:
            keep.pop().remove()
        a = 2 * math.pi * k / n + 0.6
        y = np.array([math.cos(a), math.sin(a), 0.0])
        z = R.vector_product(x, y)
        up = z[2] > 0
        poly = Poly3DCollection([[0 * x, x, x + y, y]], facecolor=GOLD, alpha=0.5, zorder=3)
        ax.add_collection3d(poly)
        keep.append(poly)
        for v, col, name, zo in (
            (x, BLUE, "$X$", 5),
            (y, RUST, "$Y$", 5),
            (z, GREEN, "$Z$", 7 if up else 0),
        ):
            if np.linalg.norm(v) < 0.04:
                continue
            keep.append(ax.quiver(0, 0, 0, *v, color=col, lw=3, arrow_length_ratio=0.12, zorder=zo))
            keep.append(ax.text(*(v * 1.12 + (0, 0, 0.06)), name, color=col, fontsize=15, zorder=9))

    return spin(fig, frames=n, sweep=40, rock=True, update=update)


@figure(
    f"{NODE}-mirror",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Колесо та його відображення в дзеркалі (сіра площина). Швидкості точок (руді) відбиваються, як звичайні стрілки. А момент імпульсу L = r × p (зелений), обчислений для дзеркального колеса, дивиться у протилежний бік, хоча пряма стрілка, паралельна дзеркалу, мала б лишитися такою самою (штрихова). L — аксіальний вектор: насправді це не стрілка, а орієнтована площадка.",
)
def mirror(rng):
    fig = plt.figure(figsize=(7.6, 5.0))
    ax = fig.add_axes((-0.25, -0.25, 1.5, 1.5), projection="3d", computed_zorder=False)
    m = R.mirror([1, 0, 0])
    ax.add_collection3d(
        Poly3DCollection(
            [[(0, -1.1, -0.7), (0, 1.1, -0.7), (0, 1.1, 1.35), (0, -1.1, 1.35)]],
            facecolor=GREY,
            alpha=0.3,
            edgecolor=GREY,
            zorder=4,
        )
    )
    ax.set(xlim=(-1.9, 1.9), ylim=(-1.1, 1.1), zlim=(-0.75, 1.35))
    ax.set_axis_off()
    ax.set_box_aspect((3.8, 2.2, 2.1), zoom=0.98)
    ax.view_init(elev=20, azim=-65)
    c = np.array([1.05, 0, 0])
    t = np.linspace(0, 2 * np.pi, 73)
    rim = np.array([c[0] + 0.72 * np.cos(t), 0.72 * np.sin(t), 0 * t])
    for s, zo in ((np.eye(3), 6), (m, 2)):
        ax.plot(*(s @ rim), color=INK, lw=2.4, zorder=zo)
    keep = []
    n = 96

    def update(k, _t):
        while keep:
            keep.pop().remove()
        a0 = 2 * math.pi * k / n
        for s, zo in ((np.eye(3), 7), (m, 3)):
            total = np.zeros(3)
            for j in range(3):
                a = a0 + 2 * math.pi * j / 3
                r = 0.72 * np.array([math.cos(a), math.sin(a), 0.0])
                v = 0.62 * np.array([-math.sin(a), math.cos(a), 0.0])
                r2, v2 = s @ r, s @ v
                total += np.cross(r2, v2)
                o = s @ c
                keep.extend(
                    ax.plot(*np.array([o, o + r2]).T, color=INK, lw=1, alpha=0.6, zorder=zo)
                )
                keep.append(
                    ax.quiver(
                        *(o + r2), *v2, color=RUST, lw=2.4, arrow_length_ratio=0.22, zorder=zo
                    )
                )
            ell = total / np.linalg.norm(total) * (1.05 if total[2] > 0 else 0.7)
            keep.append(
                ax.quiver(
                    *(s @ c), *ell, color=GREEN, lw=3.4, arrow_length_ratio=0.15, zorder=zo + 1
                )
            )
            keep.append(
                ax.text(*(s @ c + ell * 1.12), "$L$", color=GREEN, fontsize=16, zorder=zo + 1)
            )
        o = m @ c
        keep.extend(
            ax.plot(
                *np.array([o, o + np.array([0, 0, 1.05])]).T,
                color=GREEN,
                lw=1.6,
                ls=(0, (4, 3)),
                alpha=0.6,
                zorder=2,
            )
        )

    return spin(fig, frames=n, sweep=36, rock=True, update=update)


@figure(
    f"{NODE}-mobius",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чому орієнтацію вибирають у кожній точці, а не раз назавжди. Базис (синій, рудий) їде стрічкою Мебіуса, весь час змінюючись неперервно. Після одного обходу синій вектор повертається собою, а рудий — перевернутим: базис опинився в іншому класі. Узгоджено зорієнтувати всю стрічку неможливо.",
)
def mobius(rng):
    fig = plt.figure(figsize=(6.8, 4.8))
    ax = fig.add_axes((-0.25, -0.25, 1.5, 1.5), projection="3d", computed_zorder=False)
    u, v = np.linspace(0, 2 * np.pi, 121), np.linspace(-0.38, 0.38, 7)
    s = R.mobius(u[:, None], v[None, :])
    ax.plot_surface(
        *s, color=GOLD, alpha=0.35, lw=0, antialiased=True, rstride=1, cstride=1, zorder=1
    )
    for w in (-0.38, 0.38):
        ax.plot(*R.mobius(u, w), color=INK, lw=1.2, zorder=2)
    ax.set(xlim=(-1.15, 1.15), ylim=(-1.15, 1.15), zlim=(-0.6, 0.6))
    ax.set_axis_off()
    ax.set_box_aspect((2.3, 2.3, 1.2), zoom=0.9)
    ax.view_init(elev=38, azim=-60)
    keep = []
    n = 108

    def frame(a):
        p = R.mobius(a, 0.0)
        du = (R.mobius(a + 1e-4, 0.0) - p) / 1e-4
        dv = (R.mobius(a, 1e-4) - p) / 1e-4
        return p, 0.5 * du / np.linalg.norm(du), 0.36 * dv

    p0, _, b0 = frame(0.0)
    ax.quiver(*p0, *b0, color=RUST, lw=1.6, alpha=0.45, arrow_length_ratio=0.25, zorder=5)
    ax.plot(*p0[:, None], "o", color=INK, ms=6, zorder=6)

    def update(k, _t):
        while keep:
            keep.pop().remove()
        p, a, b = frame(min(2 * math.pi, 2 * math.pi * k / (n - 12)))
        keep.append(ax.quiver(*p, *a, color=BLUE, lw=3, arrow_length_ratio=0.2, zorder=8))
        keep.append(ax.quiver(*p, *b, color=RUST, lw=3, arrow_length_ratio=0.25, zorder=8))

    return spin(fig, frames=n, sweep=30, rock=True, update=update)


@figure(
    f"{NODE}-task-wu",
    node=NODE,
    caption="До задачі 3: дослід Ву (1957). Ядра кобальту-60 крутяться в один бік, спін (зелений) дивиться вгору; електрони розпаду (руді) летять переважно вниз. У дзеркалі крутіння протилежне, спін униз, а електрони так само вниз — уздовж спіну. Таких ядер у природі не буває, тож природа відрізняє праве від лівого.",
)
def task_wu(rng):
    fig, ax = plt.subplots(figsize=(8.6, 4.2), layout="constrained")
    g = np.random.default_rng(4)
    cosines = []
    while len(cosines) < 26:
        c = g.uniform(-1, 1)
        if g.uniform(0, 2) < 1 - 0.95 * c:
            cosines.append(c)
    th = np.arccos(np.array(cosines)) * np.where(np.arange(26) % 2, 1, -1)
    t = np.linspace(-0.35, 2 * np.pi - 1.2, 80)
    for side in (1, -1):
        cx = 2.0 * side
        for a in th:
            p, q = 0.52, 1.35
            d = np.array([side * math.sin(a), math.cos(a)])
            ax.annotate(
                "",
                (cx + q * d[0], q * d[1]),
                (cx + p * d[0], p * d[1]),
                arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 1.3, "alpha": 0.75},
            )
        ax.add_patch(plt.Circle((cx, 0), 0.4, fc=BLUE, ec="none", alpha=0.85, zorder=3))
        x, y = cx + side * 0.62 * np.cos(t), 0.17 * np.sin(t)
        ax.plot(x, y, color=INK, lw=1.8, zorder=4)
        ax.annotate(
            "",
            (x[-1], y[-1]),
            (x[-4], y[-4]),
            arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.8},
            zorder=4,
        )
        ax.annotate(
            "",
            (cx, 1.65 * side),
            (cx, 0.3 * side),
            arrowprops={"arrowstyle": "-|>", "color": GREEN, "lw": 3.4, "mutation_scale": 20},
            zorder=5,
        )
        ax.text(cx + 0.14, 1.52 * side, "$S$", color=GREEN, fontsize=16, va="center")
    ax.axvline(0, color=GREY, lw=5, alpha=0.6)
    ax.text(2.0, 2.0, "природа", ha="center", fontsize=13, color=INK)
    ax.text(-2.0, 2.0, "дзеркало", ha="center", fontsize=13, color=INK)
    ax.set(xlim=(-3.8, 3.8), ylim=(-1.75, 2.25), aspect="equal")
    ax.set_axis_off()
    return fig
