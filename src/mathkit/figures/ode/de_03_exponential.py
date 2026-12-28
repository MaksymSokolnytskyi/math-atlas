"""Арнольд, §14 — норма як найбільший розтяг, часткові суми ряду, зсув многочлена, власний базис, квазімногочлени;
ліфт, градієнтний стрижень, похідна на краю сітки, ланцюжок етапів."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle
from scipy.linalg import expm

from mathkit.core import exponential as X
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.14"
GREY = "#bbbbbb"
PALE = "#cfcaba"
SAND = "#e6dfca"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


@figure(
    f"{NODE}-norm",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Одиничний вектор $x$ (сірий) іде по колу, його образ $Ax$ (синій) — по еліпсу. Праворуч довжина $|Ax|$ залежно від кута: найбільше значення і є $\\|A\\|$. Іржаві точки — образи базисних векторів, тобто стовпці матриці: жоден із них не довший за $\\|A\\|$.",
)
def norm(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.8), layout="constrained", width_ratios=(1.1, 1))
    a = np.array([[1.1, 0.9], [-0.3, 0.8]])
    s = np.linspace(0, TAU, 361)
    circle = np.stack([np.cos(s), np.sin(s)])
    image = a @ circle
    size = np.linalg.norm(a, 2)
    ax = axes[0]
    ax.plot(*circle, color=GREY, lw=1.6)
    ax.plot(*image, color=BLUE, lw=2)
    ax.plot(*(size * circle), color=RUST, lw=1, ls="--")
    ax.plot(*a, "o", color=RUST, ms=7, zorder=5)
    rays = [ax.plot([], [], color=c, lw=w)[0] for c, w in ((INK, 1.6), (BLUE, 2.6))]
    ax.set(xlim=(-1.6, 1.6), ylim=(-1.6, 1.6))
    ax.set_aspect("equal")
    _bare(ax)
    ax = axes[1]
    ax.plot(s, np.hypot(*image), color=BLUE, lw=2)
    ax.axhline(size, color=RUST, lw=1, ls="--")
    ax.plot([0, np.pi / 2], np.hypot(*a), "o", color=RUST, ms=7, zorder=5)
    dot = ax.plot([], [], "o", color=INK, ms=8, zorder=6)[0]
    ax.set(
        xlim=(0, TAU),
        ylim=(0, 1.6),
        xticks=[0, np.pi, TAU],
        xticklabels=["$0$", "$\\pi$", "$2\\pi$"],
        yticks=[0, size],
        yticklabels=["$0$", "$\\|A\\|$"],
        ylabel="$|Ax|$",
    )

    def draw(k):
        q = TAU * k / 100
        x = np.array([math.cos(q), math.sin(q)])
        for ray, v in zip(rays, (x, a @ x), strict=True):
            ray.set_data([0, v[0]], [0, v[1]])
        dot.set_data([q], [np.hypot(*(a @ x))])
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-series",
    node=NODE,
    kind="webp",
    fps=3,
    caption="Часткові суми $S_m(tA)x_0$ для $A=\\begin{pmatrix}0&-1\\\\1&0\\end{pmatrix}$, $0\\le t\\le2\\pi$. $m=1$ — дотична, $m=2$ — парабола; далі многочлен дедалі довше тримається кола. На $m=20$ повний оберт збігається з колом. Збіжність рівномірна на кожному скінченному проміжку, але не на всій прямій.",
)
def series(rng):
    fig, ax = plt.subplots(figsize=(4.6, 4.8), layout="constrained")
    s = np.linspace(0, TAU, 361)
    ax.plot(np.cos(s), np.sin(s), color=PALE, lw=6)
    curve = ax.plot([], [], color=BLUE, lw=2.4)[0]
    end = ax.plot([], [], "o", color=RUST, ms=8, zorder=5)[0]
    ax.plot(1, 0, "o", color=INK, ms=7, zorder=6)
    mark = ax.text(0.04, 0.95, "", transform=ax.transAxes, va="top", fontsize=13)
    ax.set(xlim=(-2.2, 2.2), ylim=(-2.2, 2.2))
    ax.set_aspect("equal")
    _bare(ax)
    steps = [*range(1, 21), 20, 20, 20]

    def draw(k):
        m = steps[k]
        terms = [s**j / math.factorial(j) for j in range(m + 1)]
        x = sum((-1) ** (j // 2) * terms[j] for j in range(0, m + 1, 2))
        y = sum((-1) ** (j // 2) * terms[j] for j in range(1, m + 1, 2))
        curve.set_data(x, y)
        end.set_data([x[-1]], [y[-1]])
        mark.set_text(f"$m={m}$")
        return []

    return FuncAnimation(fig, draw, frames=len(steps))


@figure(
    f"{NODE}-shift",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Те саме двома мовами. Ліворуч многочлен $p$ степеня $2$ зсувається: $H^tp(x)=p(x+t)$. Праворуч його координати $(p(0),p'(0),p''(0))$ у просторі многочленів рухаються за рівнянням $\\dot c=Ac$, $A=\\frac d{dx}$: $p''$ стала, $p'$ росте лінійно, $p$ — квадратично. Траєкторії — параболи в горизонтальних площинах.",
)
def shift(rng):
    fig = plt.figure(figsize=(8.6, 4.3))
    left = fig.add_axes([0.03, 0.09, 0.4, 0.86])
    ax = fig.add_axes([0.36, -0.16, 0.7, 1.32], projection="3d", computed_zorder=False)
    x = np.linspace(-3, 3, 201)
    start = np.array([1.5, -2.0, 1.0])
    left.axvline(0, color=GREY, lw=0.8)
    left.axhline(0, color=GREY, lw=0.8)
    graph = left.plot([], [], color=BLUE, lw=2.6)[0]
    spot = left.plot([], [], "o", color=RUST, ms=8, zorder=5)[0]
    left.set(xlim=(-3, 3), ylim=(-2, 5), xlabel="$x$")
    _bare(left)
    t = np.linspace(-3.4, 3.4, 121)
    for level in (-1.0, 0.0, 1.0):
        q = np.array([[-6, -3.6], [6, -3.6], [6, 3.6], [-6, 3.6], [-6, -3.6]])
        ax.plot(q[:, 0], q[:, 1], level, color=PALE, lw=1.2)
        for c in (np.array([-2.0, 0, level]), np.array([1.5, 0, level])):
            if level == 0:
                c = np.array([0, c[0], 0.0])
            path = np.array([X.jordan_exp(0, 3, u) @ c for u in t])
            path[np.abs(path[:, 0]) > 6] = np.nan
            ax.plot(*path.T, color=BLUE, lw=1.3, alpha=0.6)
    path = np.array([X.jordan_exp(0, 3, u) @ start for u in np.linspace(-0.5, 4.5, 121)])
    ax.plot(*path.T, color=RUST, lw=2.8)
    dot = ax.plot([], [], [], "o", color=RUST, ms=9, zorder=6)[0]
    ax.set(xlim=(-6, 6), ylim=(-3.6, 3.6), zlim=(-1.2, 1.2))
    ax.set_box_aspect((1.3, 1, 0.8), zoom=0.92)
    ax.text(6.6, 0, -1.0, "$p$", fontsize=13)
    ax.text(0, 4.1, -1.0, "$p'$", fontsize=13)
    ax.text(-6, -3.9, 1.15, "$p''$", fontsize=13)
    ax.set_axis_off()

    def draw(k):
        u = 2 - 2.5 * math.cos(TAU * k / 120)
        c = X.jordan_exp(0, 3, u) @ start
        graph.set_data(x, X.quasi_value(c, 0.0, x))
        spot.set_data([0], [c[0]])
        dot.set_data_3d(*c[:, None])
        ax.view_init(24, -60 + 28 * math.sin(TAU * k / 120))
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-basis",
    node=NODE,
    caption="$A=\\begin{pmatrix}1&1\\\\1&1\\end{pmatrix}$ і $e^{tA}$ при $t=0;\\ 0{,}25;\\ 0{,}5$. У звичайному базисі квадрат перекошується незрозуміло як. У власному базисі $f_1=e_1+e_2$, $f_2=e_1-e_2$ (іржаві осі) усе просто: уздовж $f_1$ розтяг у $e^{2t}$ раз, уздовж $f_2$ нічого не змінюється.",
)
def basis(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.8, 3.1), layout="constrained")
    square = np.array([[0, 1, 1, 0, 0], [0, 0, 1, 1, 0]]) - 0.5
    tilted = np.array([[1, 0, -1, 0, 1], [0, 1, 0, -1, 0]]) * 0.75
    for ax, t in zip(axes, (0, 0.25, 0.5), strict=True):
        m = expm(t * np.ones((2, 2)))
        for s in (1, -1):
            ax.plot([-2, 2], [-2 * s, 2 * s], color=RUST, lw=1, ls="--")
        ax.fill(*(m @ square), color=BLUE, alpha=0.25)
        ax.plot(*(m @ square), color=BLUE, lw=2)
        ax.plot(*(m @ tilted), color=GREEN, lw=1.6)
        ax.set(xlim=(-1.75, 1.75), ylim=(-1.45, 1.45), xlabel=f"$t={t}$".replace(".", "{,}"))
        ax.set_aspect("equal")
        _bare(ax)
    return fig


@figure(
    f"{NODE}-quasi",
    node=NODE,
    caption="Базис квазімногочленів $e^{\\lambda x}\\frac{x^k}{k!}$, $k=0,1,2,3$, з показником $\\lambda=-1$. Похідна кожної функції — вона сама з множником $\\lambda$ плюс попередня: звідси одиниці над діагоналлю. Праворуч матриця $\\frac d{dx}$ у цьому базисі.",
)
def quasi(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.3), layout="constrained", width_ratios=(1.9, 1))
    x = np.linspace(-0.6, 9, 400)
    ax = axes[0]
    for k, tone in enumerate((INK, BLUE, RUST, GREEN)):
        ax.plot(x, X.quasi_value(np.eye(4)[k], -1.0, x), color=tone, lw=2.2, label=f"$k={k}$")
    ax.axhline(0, color=GREY, lw=0.8)
    ax.set(xlim=(-0.6, 9), ylim=(-0.6, 1.4), xlabel="$x$", yticks=[0, 1], xticks=[0, 3, 6, 9])
    ax.legend(frameon=False)
    ax = axes[1]
    for i in range(4):
        for j in range(4):
            tone = SAND if i == j else ("#f3d9cd" if j == i + 1 else "none")
            ax.add_patch(Rectangle((j, 3 - i), 1, 1, fc=tone, ec=PALE, lw=1))
            text = "$\\lambda$" if i == j else ("$1$" if j == i + 1 else "$0$")
            ax.text(
                j + 0.5,
                3.5 - i,
                text,
                ha="center",
                va="center",
                fontsize=13,
                color=INK if i <= j <= i + 1 else GREY,
            )
    ax.set(xlim=(-0.05, 4.05), ylim=(-0.05, 4.05))
    ax.set_aspect("equal")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-lift",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Ліфт на $100$ м. Ривок (знизу) — сталий на кожному відрізку, тоді прискорення лінійне, швидкість квадратична, шлях кубічний. Сірі лінії — поїздка без обмеження ривка: вона лише на секунду коротша, але прискорення там стрибає.",
)
def lift(rng):
    total, _, parts = X.lift(100, 1, 1)
    t = np.linspace(0, total, 526)
    s = np.array([X.lift_state(u, parts) for u in t]).T
    fig = plt.figure(figsize=(8.0, 5.0), layout="constrained")
    grid = fig.add_gridspec(4, 2, width_ratios=(1, 5.5))
    shaft = fig.add_subplot(grid[:, 0])
    shaft.set(xlim=(0, 1), ylim=(-6, 112), xticks=[], yticks=[0, 50, 100], ylabel="м")
    shaft.axvspan(0.2, 0.8, color=SAND, lw=0)
    car = shaft.add_patch(Rectangle((0.23, 0), 0.54, 8, fc=BLUE, ec=INK, zorder=3))
    simple = (
        lambda u: np.where(u < 10, u**2 / 2, 100 - (20 - u) ** 2 / 2),
        lambda u: np.where(u < 10, u, 20 - u),
        lambda u: np.where(u < 10, 1.0, -1.0),
    )
    names, spans, rows = (
        ("шлях", "швидкість", "прискорення", "ривок"),
        ((-5, 110), (-0.6, 11), (-1.3, 1.3), (-1.3, 1.3)),
        [],
    )
    u = np.linspace(0, 20, 401)
    for i in range(4):
        ax = fig.add_subplot(grid[i, 1])
        if i < 3:
            ax.plot(u, simple[i](u), color=GREY, lw=1.6)
        style = {"drawstyle": "steps-mid"} if i == 3 else {}
        ax.plot(t, s[i], color=(BLUE, GREEN, RUST, INK)[i], lw=2.2, **style)
        ax.set(
            xlim=(0, total),
            ylim=spans[i],
            ylabel=names[i],
            yticks=([0, 100], [0, 9.5], [-1, 0, 1], [-1, 0, 1])[i],
            xticks=[0, 5, 10, 15, 20],
        )
        if i == 1:
            ax.set_yticklabels(["$0$", "$9{,}5$"])
        if i < 3:
            ax.set_xticklabels([])
        else:
            ax.set_xlabel("$t$, с")
        rows.append(ax.axvline(0, color=GOLD, lw=1.6))

    def draw(k):
        j = min(5 * k, 525)
        car.set_y(s[0, j])
        for line in rows:
            line.set_xdata([t[j], t[j]])
        return []

    return FuncAnimation(fig, draw, frames=112)


@figure(
    f"{NODE}-rod",
    node=NODE,
    caption="Промені в градієнтному стрижні: $\\ddot r=-g^2r$, тобто кожен — синусоїда, а фокусування не потребує кривих поверхонь. Згори — паралельний пучок збирається кожні півперіоду. Посередині — стрижень довжиною в період переносить зображення (стрілку) на дальній торець прямим. Знизу — стрижень, на $10\\%$ коротший за чверть періоду: фокус винесено за торець, на робочу відстань.",
)
def rod(rng):
    g, n0 = 0.3, 1.6
    pitch = TAU / g
    fig, axes = plt.subplots(3, 1, figsize=(8.4, 5.4), layout="constrained")
    z = np.linspace(0, pitch, 400)
    for ax in axes[:2]:
        ax.add_patch(Rectangle((0, -1.15), pitch, 2.3, fc=SAND, ec=INK, lw=0.8))
        ax.set(xlim=(-2, pitch + 2), ylim=(-1.4, 1.4))
    for r in np.linspace(-0.9, 0.9, 7):
        axes[0].plot(z, r * np.cos(g * z), color=BLUE, lw=1.4)
        axes[0].plot([-2, 0], [r, r], color=BLUE, lw=1.4)
    for r, tone in ((0.8, RUST), (0.0, GREEN)):
        for p in (-0.32, 0, 0.32):
            axes[1].plot(z, r * np.cos(g * z) + p * np.sin(g * z), color=tone, lw=1.3)
    for x, s in ((0, 1), (pitch / 2, -1), (pitch, 1)):
        axes[1].annotate(
            "",
            (x, 0.8 * s),
            (x, 0),
            arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 2.2},
            zorder=6,
        )
    ax = axes[2]
    length = 0.9 * pitch / 4
    d = X.working_distance(g, n0, length)
    ax.add_patch(Rectangle((0, -1.15), length, 2.3, fc=SAND, ec=INK, lw=0.8))
    z = np.linspace(0, length, 200)
    for r in np.linspace(-0.9, 0.9, 7):
        end = X.rod(g, n0, length) @ [r, 0]
        ax.plot([-0.6, 0], [r, r], color=BLUE, lw=1.4)
        ax.plot(z, r * np.cos(g * z), color=BLUE, lw=1.4)
        ax.plot([length, length + 2.6 * d], [end[0], end[0] + 2.6 * d * end[1]], color=BLUE, lw=1.4)
    ax.plot(length + d, 0, "o", color=RUST, ms=8, zorder=5)
    ax.axvline(length + d, color=RUST, lw=1, ls=":")
    ax.set(
        xlim=(-0.6, 6.2),
        ylim=(-1.4, 1.4),
        xticks=[0, length, length + d],
        xticklabels=["$0$", "$4{,}71$", "$\\ \\ \\ \\ \\ \\ \\ \\ 5{,}05$ мм"],
        yticks=[],
    )
    axes[0].set(
        xticks=[0, pitch / 4, pitch / 2, 3 * pitch / 4, pitch],
        xticklabels=["$0$", "$5{,}2$", "$10{,}5$", "$15{,}7$", "$20{,}9$ мм"],
        yticks=[],
    )
    axes[1].set(
        xticks=[0, pitch / 2, pitch], xticklabels=["предмет", "перевернуте", "пряме"], yticks=[]
    )
    return fig


@figure(
    f"{NODE}-edge",
    node=NODE,
    caption="Температура скла біля поверхні, відома у п'яти точках. Проста різниця двох сусідніх значень (сіра) занижує нахил на $17{,}5\\%$. Формула з $\\ln(E+\\Delta)$ (іржава) використовує всі п'ять і для многочлена степеня до $4$ точна.",
)
def edge(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.5), layout="constrained", width_ratios=(1.5, 1))
    knots = np.arange(5)
    temps = np.array([20.0, 28.25, 34.0, 38.75, 44.0])
    x = np.linspace(0, 4, 201)
    fit = np.polyfit(knots, temps, 4)
    ax = axes[0]
    ax.plot(x, np.polyval(fit, x), color=BLUE, lw=2.2)
    ax.plot([0, 1.9], [20, 20 + 1.9 * 8.25], color=GREY, lw=2)
    ax.plot([0, 1.9], [20, 39], color=RUST, lw=2)
    ax.plot(knots, temps, "o", color=INK, ms=8, zorder=5)
    ax.set(xlabel="глибина, мм", ylabel="$T$, °C", xticks=knots, yticks=[20, 30, 40])
    ax = axes[1]
    c = X.edge_derivative(5)
    ax.bar(knots, c, color=[RUST if q > 0 else BLUE for q in c], width=0.62)
    ax.axhline(0, color=INK, lw=0.8)
    for k, (q, name) in enumerate(
        zip(c, ("-\\frac{25}{12}", "4", "-3", "\\frac{4}{3}", "-\\frac{1}{4}"), strict=True)
    ):
        ax.annotate(
            f"${name}$",
            (k, q),
            (0, 9 if q > 0 else -9),
            textcoords="offset points",
            ha="center",
            va="bottom" if q > 0 else "top",
            fontsize=12,
        )
    ax.set(ylim=(-4.4, 5.2), xticks=knots, xticklabels=[f"$f_{k}$" for k in knots], yticks=[])
    return fig


@figure(
    f"{NODE}-pipeline",
    node=NODE,
    caption="Запит проходить $n$ етапів, кожен у середньому $10$ мс. Ліворуч густина часу відповіді — квазімногочлен степеня $n-1$; праворуч частка запитів, довших за $t$, у логарифмічному масштабі. Пунктир — рівень $1\\%$: п'ять етапів дають p99 $=116$ мс, а не $5\\times46=230$.",
)
def pipeline(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.6), layout="constrained")
    t = np.linspace(0, 160, 500)
    for n, tone in zip((1, 2, 3, 5), (INK, GREEN, BLUE, RUST), strict=True):
        axes[0].plot(
            t,
            X.quasi_value([0] * (n - 1) + [1], -0.1, t) * 0.1**n * 1000,
            color=tone,
            lw=2.2,
            label=f"$n={n}$",
        )
        axes[1].plot(t, X.chain_tail(t / 10, n), color=tone, lw=2.2)
        q = 10 * X.chain_quantile(n, 0.99)
        axes[1].plot(q, 0.01, "o", color=tone, ms=7, zorder=5)
    axes[0].set(xlim=(0, 160), ylim=(0, None), xlabel="$t$, мс", yticks=[])
    axes[0].legend(frameon=False)
    axes[1].axhline(0.01, color=GREY, lw=1.2, ls="--")
    axes[1].set(
        yscale="log",
        xlim=(0, 160),
        ylim=(1e-3, 1.3),
        xlabel="$t$, мс",
        yticks=[1, 0.1, 0.01, 0.001],
        yticklabels=["$1$", "$0{,}1$", "$0{,}01$", "$0{,}001$"],
        xticks=[0, 46, 116],
        xticklabels=["$0$", "$46$", "$116$"],
    )
    axes[1].minorticks_off()
    return fig
