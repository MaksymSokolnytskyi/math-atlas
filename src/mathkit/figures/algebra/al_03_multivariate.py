"""Гл. 3 §7 Вінберга — многочлени від кількох змінних: одночлени й однорідні шари (задача 1),
теорема 1 і наслідок, лексикографічний порядок, старший член добутку, функції над 𝔽_q (задача 2),
лема Шварца — Зіппеля."""

from __future__ import annotations

import itertools

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from scipy.spatial import ConvexHull

from mathkit.core import mvpoly as M
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.03.07"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


@figure(
    f"{NODE}-monomials",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Задача 1. Одночлен x₁^k₁ x₂^k₂ x₃^k₃ — це точка (k₁, k₂, k₃) цілочислової решітки. Однорідні одночлени степеня d лежать на трикутнику k₁ + k₂ + k₃ = d. Кольором позначено d = 0…4; на шарі d точок C(d + 2, 2) = 1, 3, 6, 10, 15. Усі разом утворюють піраміду з C(4 + 3, 3) = 35 точок — базис многочленів степеня ≤ 4. Камера обертається, щоб було видно, що шари — плоскі трикутники.",
)
def monomials(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(5.4, 5.0))
    ax = fig.add_subplot(projection="3d")
    D = 4
    for d in range(D + 1):
        pts = np.array(M.monomials_of_degree(3, d))
        col = PALETTE[d % 5]
        ax.scatter(*pts.T, color=col, s=40, depthshade=False, label=f"d = {d}: {len(pts)}")
        if d:
            tri = np.array([[d, 0, 0], [0, d, 0], [0, 0, d], [d, 0, 0]])
            ax.plot(*tri.T, color=col, lw=1, alpha=0.6)
            ax.plot_trisurf(tri[:3, 0], tri[:3, 1], tri[:3, 2], color=col, alpha=0.07)
    ax.set(
        xlabel="$k_1$",
        ylabel="$k_2$",
        zlabel="$k_3$",
        xticks=range(5),
        yticks=range(5),
        zticks=range(5),
    )
    ax.legend(frameon=False, loc="upper left", fontsize=8)
    ax.view_init(elev=22, azim=30)
    return spin(fig, frames=48)


@figure(
    f"{NODE}-corollary",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Наслідок теореми 1. Функція (x³ − y³)/(x − y) означена лише поза прямою x = y: на поверхні там проріз, червоний пунктир. Поза прорізом вона збігається з x² + xy + y². Отже многочлени f = x³ − y³ і g = (x − y)(x² + xy + y²) рівні всюди, де h = x − y ≠ 0, і за наслідком f = g. Сітка — поверхня z = x² + xy + y², що «зашиває» проріз.",
)
def corollary(rng: np.random.Generator) -> FuncAnimation:
    fig = plt.figure(figsize=(5.4, 5.0))
    ax = fig.add_subplot(projection="3d")
    x, y = np.meshgrid(np.linspace(-1.5, 1.5, 41), np.linspace(-1.5, 1.5, 41))
    z = (x**3 - y**3) / np.where(np.abs(x - y) < 0.12, np.nan, x - y)
    ax.plot_surface(x, y, z, color=BLUE, alpha=0.55, lw=0)
    ax.plot_wireframe(x, y, x**2 + x * y + y**2, color="#999999", lw=0.3, rstride=4, cstride=4)
    t = np.linspace(-1.5, 1.5, 50)
    ax.plot(t, t, 3 * t**2, color=RUST, lw=2.5, ls="--", label="x = y: h = 0")
    ax.set(xlabel="x", ylabel="y", zlabel="z")
    ax.legend(frameon=False, loc="upper left")
    ax.view_init(elev=20, azim=-60)
    return spin(fig, frames=48, sweep=120, rock=True)


@figure(
    f"{NODE}-lex-order",
    node=NODE,
    caption="Одночлени xᵃyᵇ, a, b ≤ 3, впорядковані двома способами; стрілки йдуть від старшого до молодшого. Ліворуч — лексикографічний порядок (§7): спершу за показником x, тому x ≻ y³ ≻ y², хоча степінь x менший. Праворуч — градуйований лексикографічний: спершу степінь, потім лекс. Обидва сумісні з множенням (пропозиція 2), але лише лексикографічний Вінберг використовує в §8.",
)
def lex_order(rng: np.random.Generator) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6))
    pts = list(itertools.product(range(4), repeat=2))
    for ax, key, title in ((axes[0], lambda u: u, "lex"), (axes[1], M.grlex_key, "grlex")):
        order = sorted(pts, key=key, reverse=True)
        for i, (u, v) in enumerate(itertools.pairwise(order)):
            ax.annotate(
                "",
                xy=v,
                xytext=u,
                arrowprops={"arrowstyle": "->", "color": plt.cm.viridis(i / 15), "lw": 1.4},
            )
        for r, (a, b) in enumerate(order):
            ax.plot(a, b, "o", color=INK, ms=5)
            ax.text(a + 0.08, b + 0.12, f"{r + 1}", fontsize=8, color="#666666")
        ax.set(
            xlabel="показник x (a)",
            ylabel="показник y (b)",
            title=title,
            xticks=range(4),
            yticks=range(4),
        )
        ax.set_xlim(-0.4, 3.5)
        ax.set_ylim(-0.4, 3.5)
        ax.set_aspect("equal")
        _spines(ax)
    fig.tight_layout()
    return fig


def _hull(ax, pts, col, label):
    pts = np.array(pts, float)
    ax.plot(*pts.T, "o", color=col, ms=5)
    if len(pts) >= 3:
        try:
            h = ConvexHull(pts)
            cyc = [*h.vertices, h.vertices[0]]
            ax.fill(pts[cyc, 0], pts[cyc, 1], color=col, alpha=0.15, label=label)
            ax.plot(pts[cyc, 0], pts[cyc, 1], color=col, lw=1.2)
            return
        except Exception:
            pass
    ax.plot(*pts.T, color=col, lw=1.2, label=label)


@figure(
    f"{NODE}-leading-term",
    node=NODE,
    caption="Пропозиція 3 у площині показників (a, b) одночленів xᵃyᵇ. Множини показників f (синя), g (зелена) і fg (червона). Показники добутку лежать у сумі Мінковського многокутників f і g — це многокутники Ньютона. Старший лексикографічний член — найправіша, а серед них найвища точка (зірочка). Для добутку він дорівнює сумі старших членів множників і не скорочується: інші пари дають строго молодші одночлени.",
)
def leading_term(rng: np.random.Generator) -> plt.Figure:
    f = M.mv([(1, (2, 1)), (-2, (1, 3)), (1, (0, 0)), (3, (0, 2)), (1, (2, 0))])
    g = M.mv([(1, (1, 1)), (1, (0, 2)), (-1, (1, 0)), (2, (0, 0))])
    fg = M.mv_mul(f, g)
    fig, ax = plt.subplots(figsize=(7, 5.6))
    for p, col, lab in ((f, BLUE, "f"), (g, GREEN, "g"), (fg, RUST, "fg")):
        _hull(ax, list(p), col, lab)
        lt = M.leading_term(p)[0]
        ax.plot(*lt, "*", color=col, ms=18, mec="white")
    ax.annotate(
        "старший(fg) = старший(f) + старший(g)",
        xy=M.leading_term(fg)[0],
        xytext=(0.5, 5.4),
        arrowprops={"arrowstyle": "->"},
    )
    ax.set(xlabel="показник x", ylabel="показник y", xticks=range(5), yticks=range(7))
    ax.set_aspect("equal")
    ax.legend(frameon=False, loc="lower right")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-finite-field",
    node=NODE,
    caption="Задача 2 і зауваження 2 для 𝔽₃. Ліворуч — значення дев'яти одночленів xᵃyᵇ, a, b < 3, у дев'яти точках 𝔽₃²; матриця 9×9 невироджена за модулем 3, тож ці функції — базис простору всіх 3⁹ функцій 𝔽₃² → 𝔽₃. Праворуч — x³ − x: ненульовий многочлен, що задає нульову функцію на 𝔽₃. Тому теорема 1 потребує нескінченного поля або обмеження степенів kᵢ < q.",
)
def finite_field(rng: np.random.Generator) -> plt.Figure:
    p, n = 3, 2
    m = np.array(M.monomial_function_matrix(n, p))
    monos = list(itertools.product(range(p), repeat=n))
    pts = list(itertools.product(range(p), repeat=n))
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1.3, 1]})
    ax = axes[0]
    cmap = plt.matplotlib.colors.ListedColormap(["#f2f2f2", BLUE, RUST])
    ax.imshow(m, cmap=cmap, vmin=0, vmax=2)
    for i, j in itertools.product(range(9), range(9)):
        ax.text(
            j,
            i,
            str(m[i, j]),
            ha="center",
            va="center",
            fontsize=8,
            color="white" if m[i, j] else INK,
        )
    ax.set_yticks(range(9), [f"$x^{a}y^{b}$" for a, b in monos])
    ax.set_xticks(range(9), [f"({a},{b})" for a, b in pts], rotation=60, fontsize=8)
    ax.set_title(f"rank mod 3 = {M.rank_mod_p(m.tolist(), p)}")
    ax = axes[1]
    xs = np.arange(p)
    f = M.mv([(1, (3,)), (-1, (1,))])
    ax.bar(xs, [M.mv_eval(f, (x,), p) for x in xs], color=BLUE, width=0.5)
    xx = np.linspace(-0.3, 2.3, 200)
    ax.plot(xx, xx**3 - xx, color="#bbbbbb", lw=1, label="$x^3-x$ над $\\mathbb{R}$")
    ax.plot(xs, [0] * p, "o", color=RUST, ms=10, label="значення в $\\mathbb{F}_3$: 0, 0, 0")
    ax.set(xticks=xs, ylim=(-1, 8), xlabel="x")
    ax.legend(frameon=False, loc="upper left")
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-schwartz-zippel",
    node=NODE,
    caption="Задача 3, лема Шварца — Зіппеля. Частка нулів ненульового многочлена степеня d на сітці Sⁿ не перевищує d/|S| (пунктир). Точки — точний підрахунок для трьох многочленів від двох змінних. (x − 0)(x − 1)(x − 2) досягає межі, коли 0, 1, 2 ∈ S. Тому одна випадкова точка з великої S майже напевно викриває ненульовий многочлен — на цьому стоїть імовірнісна перевірка тотожностей (PIT).",
)
def schwartz_zippel(rng: np.random.Generator) -> plt.Figure:
    x, y = M.var(0, 2), M.var(1, 2)
    one = M.const(1, 2)
    polys = {
        "x(x−1)(x−2), d = 3": M.mv_mul(M.mv_mul(x, M.mv_sub(x, one)), M.mv_sub(x, M.const(2, 2))),
        "xy − 1, d = 2": M.mv_sub(M.mv_mul(x, y), one),
        "x² + y² − 25, d = 2": M.mv_sub(M.mv_add(M.mv_mul(x, x), M.mv_mul(y, y)), M.const(25, 2)),
    }
    sizes = range(3, 26)
    fig, ax = plt.subplots(figsize=(8, 4.3))
    for (lab, f), col in zip(polys.items(), (RUST, GREEN, BLUE), strict=True):
        fr = [M.zero_fraction(f, range(-(s // 2), s - s // 2), 2) for s in sizes]
        ax.plot(sizes, fr, "o-", color=col, ms=4, label=lab)
        d = M.total_degree(f)
        ax.plot(sizes, [d / s for s in sizes], ls="--", color=col, lw=1)
    ax.set(xlabel="|S|", ylabel="частка нулів на $S^2$", yscale="log")
    ax.legend(frameon=False)
    _spines(ax)
    fig.tight_layout()
    return fig
