"""Гл. II §9 — зв'язні простори: означення, проміжні значення, шляхи (лемніската), синусоїда тополога,
перехід через межу; застосування (ε-зв'язність, антиподальні точки) і задачі."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Polygon

from mathkit.core import connectedness as C
from mathkit.figures import figure
from mathkit.figures.analysis.an_02_topology_open_closed import _bare
from mathkit.viz.style import FAINT, INK, PALETTE

NODE = "an.02.09"
BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")


def _blob(cx, cy, sx, sy, k=0.2, n=300):
    t = np.linspace(0, 2 * np.pi, n)
    r = 1 + k * np.sin(3 * t)
    return np.c_[cx + sx * r * np.cos(t), cy + sy * r * np.sin(t)]


@figure(
    f"{NODE}-definition",
    node=NODE,
    caption="Зв'язність. Ліворуч — зв'язна множина: її не розбити на дві неперетинні відкриті частини. У центрі — незв'язна: A і B відкриті в E = A ∪ B, не перетинаються, і кожна з них відкрито-замкнена в E. Праворуч — ℚ: між будь-якими двома раціональними є ірраціональне c, і ℚ = (ℚ ∩ ]−∞, c[) ∪ (ℚ ∩ ]c, +∞[) — розбиття на дві відкриті частини. ℚ «розсипається» на точки.",
)
def definition(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.8))
    ax = axs[0]
    ax.add_patch(Polygon(_blob(0, 0, 1.6, 1.0), closed=True, fc=BLUE, alpha=0.2, ec=BLUE, lw=1.5))
    ax.text(0, 0, "$E$", ha="center", fontsize=14, color=BLUE)
    _bare(ax, ((-2.2, 2.2), (-1.5, 1.5)))
    ax.set_title("зв'язна")
    ax = axs[1]
    ax.add_patch(
        Polygon(_blob(-1.0, 0, 0.8, 0.9), closed=True, fc=BLUE, alpha=0.2, ec=BLUE, lw=1.5)
    )
    ax.add_patch(
        Polygon(_blob(1.2, 0.1, 0.7, 0.6, k=0.3), closed=True, fc=RUST, alpha=0.2, ec=RUST, lw=1.5)
    )
    ax.text(-1.0, 0, "$A$", ha="center", fontsize=14, color=BLUE)
    ax.text(1.2, 0.1, "$B$", ha="center", fontsize=14, color=RUST)
    _bare(ax, ((-2.2, 2.2), (-1.5, 1.5)))
    ax.set_title("незв'язна: $E = A \\cup B$")
    ax = axs[2]
    q = np.array([p / r for r in range(1, 12) for p in range(0, 2 * r + 1)])
    q = np.unique(q[(q >= 0) & (q <= 2)])
    ax.plot(q, np.zeros_like(q), "|", color=BLUE, ms=12)
    c = math.sqrt(2) / 1.6
    ax.axvline(c, color=RUST, lw=1.2, ls="--")
    ax.text(c, 0.25, "$c \\notin \\mathbb{Q}$", color=RUST, ha="center")
    ax.text(0.3, -0.3, "$\\mathbb{Q} \\cap\\, ]-\\infty, c[$", color=BLUE, fontsize=9)
    ax.text(1.3, -0.3, "$\\mathbb{Q} \\cap\\, ]c, +\\infty[$", color=BLUE, fontsize=9)
    ax.set(xlim=(-0.1, 2.1), ylim=(-0.5, 0.5), yticks=[], title="$\\mathbb{Q}$ незв'язна")
    ax.spines[["top", "right", "left"]].set_visible(False)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-intermediate-values",
    node=NODE,
    caption="Наслідок теореми 33: неперервна функція на зв'язному просторі набуває всіх проміжних значень — образ [a, b] є інтервалом. Ліворуч — кожен рівень y між f(a) і f(b) перетинається. Праворуч — обернене хибне: sin(1/x), f(0) = 0 на будь-якому [a, b] набуває всіх проміжних значень (на кожному ]0, ε[ — усіх значень з [−1, 1]), але розривна в 0. Властивість проміжних значень не характеризує неперервність.",
)
def intermediate_values(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    ax = axs[0]
    x = np.linspace(0, 3, 600)
    y = 0.3 + np.sin(2.2 * x) * x / 2 + 0.25 * x
    ax.plot(x, y, color=BLUE, lw=2)
    for lvl in (0.0, 0.6, 1.2):
        ax.axhline(lvl, color=FAINT, lw=0.8, ls=":")
        idx = np.flatnonzero(np.diff(np.sign(y - lvl)))
        ax.plot(x[idx], y[idx], "o", color=RUST, ms=5)
    ax.plot([0, 3], [y[0], y[-1]], "s", color=INK, ms=5)
    ax.set(xlabel="$x$", title="кожен рівень між $f(a)$ і $f(b)$ досягається")
    _spines(ax)
    ax = axs[1]
    x = np.geomspace(1e-3, 1, 20000)
    ax.plot(x, np.sin(1 / x), color=BLUE, lw=0.6)
    ax.plot(-x, np.sin(-1 / x), color=BLUE, lw=0.6)
    ax.plot(0, 0, "o", color=RUST, ms=6)
    ax.set(
        xlabel="$x$",
        title="$\\sin(1/x)$, $f(0) = 0$: є проміжні значення, але розривна",
        xlim=(-0.4, 0.4),
    )
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-paths",
    node=NODE,
    caption="Шлях — це відображення, а не множина. Лемніскату Бернуллі можна обійти у двох напрямках: це два різні шляхи (різні відображення [0, 2π] → ℝ²) з тим самим образом. Праворуч — склеювання: шлях від a до b і шлях від b до c дають шлях від a до c (кожен проходиться вдвічі швидше). Тому «з'єднуються шляхом» — відношення еквівалентності, а його класи — компоненти лінійної зв'язності.",
)
def paths(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.6))
    t = np.linspace(0, 2 * np.pi, 400)
    for ax, rev, col in ((axs[0], False, BLUE), (axs[1], True, RUST)):
        p = C.lemniscate(t, reverse=rev)
        ax.plot(p[:, 0], p[:, 1], color=col, lw=2)
        for k in (30, 130, 230, 330):
            ax.annotate("", p[k + 4], p[k], arrowprops=dict(arrowstyle="-|>", color=col, lw=1.5))
        ax.plot(*p[0], "o", color=INK, ms=4)
        _bare(ax, ((-1.2, 1.2), (-0.6, 0.6)))
    axs[0].set_title("обхід 1")
    axs[1].set_title("обхід 2: той самий образ")
    ax = axs[2]
    s = np.linspace(0, 1, 100)
    a, b, c = np.array([0, 0]), np.array([1.2, 0.8]), np.array([2.4, 0.1])
    p1 = a + np.outer(s, b - a) + np.c_[np.zeros(100), 0.3 * np.sin(np.pi * s)]
    p2 = b + np.outer(s, c - b) + np.c_[np.zeros(100), -0.25 * np.sin(np.pi * s)]
    ax.plot(p1[:, 0], p1[:, 1], color=BLUE, lw=2, label="$p$: $t \\in [0, 1/2]$")
    ax.plot(p2[:, 0], p2[:, 1], color=GREEN, lw=2, label="$q$: $t \\in [1/2, 1]$")
    for pt, lab in ((a, "a"), (b, "b"), (c, "c")):
        ax.plot(*pt, "o", color=INK)
        ax.text(pt[0], pt[1] + 0.12, f"${lab}$", ha="center")
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    _bare(ax, ((-0.3, 2.7), (-0.5, 1.4)))
    ax.set_title("склеювання шляхів")
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-sine-curve",
    node=NODE,
    caption="Синусоїда тополога (приклад Шварца, с. 91–92): графік y = sin(1/x), 0 < x ≤ 1, разом з відрізком x = 0, |y| ≤ 1. Множина зв'язна: це замикання зв'язного графіка (образу ]0, 1]). Але точки (0, 0) і (a, sin(1/a)) не з'єднати шляхом: шлях мусив би за скінченний час пройти нескінченно багато коливань між −1 і 1 і в момент досягнення відрізка мати границю, якої немає. Зв'язність не тягне лінійну зв'язність.",
)
def sine_curve(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(9, 4.2))
    x = np.geomspace(2e-3, 1, 40000)
    ax.plot(x, np.sin(1 / x), color=BLUE, lw=0.7)
    ax.plot([0, 0], [-1, 1], color=RUST, lw=3)
    ax.plot(0, 0, "o", color=INK)
    a = 0.7
    ax.plot(a, math.sin(1 / a), "o", color=INK)
    ax.text(0.02, 0.05, "$(0, 0)$")
    ax.text(a + 0.02, math.sin(1 / a) + 0.08, "$(a, \\sin 1/a)$")
    ax.annotate(
        "шляху немає",
        (0.05, -0.6),
        (0.35, -0.9),
        arrowprops=dict(arrowstyle="->", color=RUST),
        color=RUST,
    )
    ax.set(xlim=(-0.05, 1.05), ylim=(-1.2, 1.2), xlabel="$x$")
    _spines(ax)
    return fig


@figure(
    f"{NODE}-customs",
    node=NODE,
    caption="Теорема 36 («про перехід через митницю»). Шлях з внутрішньої точки a множини A у зовнішню точку b обов'язково перетинає межу ∂A. Загальніше: зв'язна B, що має точки й у внутрішності, й у зовнішності A, перетинає межу. Інакше B розпалася б на дві відкриті частини — B ∩ Å і B ∩ (зовнішність A). Руда точка знайдена бісекцією по параметру шляху — це і є алгоритм виявлення зіткнень.",
)
def customs(rng: np.random.Generator) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7, 5))
    blob = _blob(0, 0, 1.4, 1.0, k=0.25)
    ax.add_patch(Polygon(blob, closed=True, fc=BLUE, alpha=0.18, ec=BLUE, lw=2))
    s = np.linspace(0, 1, 300)
    path = np.c_[-0.6 + 3.2 * s, -0.2 + 1.6 * np.sin(2.5 * s) * (1 - 0.5 * s)]
    ax.plot(path[:, 0], path[:, 1], color=INK, lw=1.8)
    from matplotlib.path import Path as MPath

    poly = MPath(blob)
    inside = lambda p: bool(poly.contains_point(p))  # noqa: E731
    f = lambda t: np.array([-0.6 + 3.2 * t, -0.2 + 1.6 * math.sin(2.5 * t) * (1 - 0.5 * t)])  # noqa: E731
    tc = C.boundary_crossing(f, inside, 0.0, 1.0, tol=1e-6)
    ax.plot(*f(tc), "o", color=RUST, ms=8)
    ax.plot(*path[0], "o", color=BLUE)
    ax.plot(*path[-1], "o", color=INK)
    ax.text(path[0, 0] - 0.1, path[0, 1] - 0.25, "$a \\in \\mathring{A}$", color=BLUE)
    ax.text(path[-1, 0], path[-1, 1] + 0.12, "$b$ — зовнішня", ha="center")
    ax.text(*(f(tc) + np.array([0.1, 0.15])), "$\\partial A$", color=RUST)
    ax.text(-1.0, -0.6, "$A$", color=BLUE, fontsize=14)
    _bare(ax, ((-2, 3), (-1.6, 1.8)))
    return fig


@figure(
    f"{NODE}-ivt-anim",
    node=NODE,
    kind="webp",
    fps=2,
    caption="Задача 2: x³ + x − 1 = 0 на [0, 1]. f(0) = −1 < 0 < 1 = f(1), а [0, 1] зв'язний, тож корінь існує (наслідок теореми 33). Бісекція робить існування алгоритмом: на кожному кроці лишаємо половину, на кінцях якої f має різні знаки. Після 20 кроків довжина 2⁻²⁰ < 10⁻⁶, корінь ≈ 0,682328.",
)
def ivt_anim(rng: np.random.Generator) -> FuncAnimation:
    fig, ax = plt.subplots(figsize=(7, 4.2))
    f = lambda x: x**3 + x - 1  # noqa: E731
    x = np.linspace(0, 1, 400)
    ax.plot(x, f(x), color=BLUE, lw=2)
    ax.axhline(0, color=FAINT, lw=0.8)
    a, b = 0.0, 1.0
    frames = [(a, b)]
    for _ in range(10):
        c = (a + b) / 2
        if (f(c) > 0) == (f(a) > 0):
            a = c
        else:
            b = c
        frames.append((a, b))
    span = ax.plot([], [], color=RUST, lw=7, solid_capstyle="butt", alpha=0.6)[0]
    ends = ax.plot([], [], "o", color=RUST)[0]
    txt = ax.text(0.02, 0.8, "")
    ax.set(xlabel="$x$", ylabel="$x^3 + x - 1$", ylim=(-1.1, 1.1))
    _spines(ax)

    def update(i):
        lo, hi = frames[i]
        span.set_data([lo, hi], [0, 0])
        ends.set_data([lo, hi], [f(lo), f(hi)])
        txt.set_text(f"крок {i}: $[{lo:.4f}, {hi:.4f}]$")
        return span, ends, txt

    return FuncAnimation(fig, update, frames=len(frames), blit=False)


@figure(
    f"{NODE}-eps-components",
    node=NODE,
    caption="Задача 3 і застосування: ε-зв'язність хмари точок. З'єднуємо точки на відстані ≤ ε і рахуємо компоненти. Ліворуч — два концентричні кола по 60 точок при ε = 0,5: дві компоненти. Праворуч — кількість компонент як функція ε (сходинки — ребра мінімального кістякового дерева): 120 → 61 при ε = 0,105 (хорда малого кола), → 2 при 0,209 (хорда великого), → 1 при ε = 1. Довга «полиця» при двох компонентах — це те, що персистентна гомологія називає стійкою ознакою.",
)
def eps_components(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.8))
    pts = C.two_circles(60)
    k, lab = C.eps_components(pts, 0.5)
    ax = axs[0]
    for j, col in zip(range(k), (BLUE, RUST), strict=False):
        sel = pts[lab == j]
        ax.plot(sel[:, 0], sel[:, 1], "o", color=col, ms=4)
    ax.add_patch(Circle(pts[0], 0.25, fc="none", ec=FAINT, ls=":"))
    _bare(ax, ((-2.3, 2.3), (-2.3, 2.3)))
    ax.set_title("$\\varepsilon = 0.5$: 2 компоненти")
    ax = axs[1]
    eps = np.linspace(0.01, 1.3, 600)
    counts = [C.eps_components(pts, e)[0] for e in eps]
    ax.step(eps, counts, where="post", color=BLUE, lw=2)
    ax.set(yscale="log", xlabel="$\\varepsilon$", ylabel="кількість компонент")
    for e, lab_ in ((C.chord(1, 60), "0.105"), (C.chord(2, 60), "0.209"), (1.0, "1")):
        ax.axvline(e, color=FAINT, ls=":")
        ax.text(e + 0.01, 70, lab_, fontsize=8)
    _spines(ax)
    fig.tight_layout()
    return fig


@figure(
    f"{NODE}-antipodal",
    node=NODE,
    caption="Задача 4: на колі (екваторі) знайдуться дві діаметрально протилежні точки з однаковою «температурою» f. Функція g(θ) = f(θ) − f(θ + π) неперервна на зв'язному [0, π] і g(π) = −g(0), тож має нуль. Ліворуч — f по колу, справа — g і її нуль θ* ≈ 3,036 (f(θ*) = f(θ* + π) ≈ 0,489). Це одновимірна теорема Борсука–Улама.",
)
def antipodal(rng: np.random.Generator) -> plt.Figure:
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.6))
    f = lambda t: np.sin(t) + 0.5 * np.cos(2 * t) + 0.3 * np.sin(3 * t) + 0.2 * np.cos(t)  # noqa: E731
    th = C.antipodal_point(lambda t: float(f(t)))
    ax = axs[0]
    t = np.linspace(0, 2 * np.pi, 400)
    r = 1.5 + 0.35 * f(t)
    ax.plot(np.cos(t), np.sin(t), color=FAINT, lw=1)
    sc = ax.scatter(np.cos(t), np.sin(t), c=f(t), cmap="coolwarm", s=12)
    ax.plot(r * np.cos(t), r * np.sin(t), color=BLUE, lw=1.2)
    for a in (th, th + math.pi):
        ax.plot([0, math.cos(a)], [0, math.sin(a)], color=RUST, lw=1.2)
        ax.plot(math.cos(a), math.sin(a), "o", color=RUST)
    fig.colorbar(sc, ax=ax, shrink=0.7, label="$f(\\theta)$")
    _bare(ax, ((-2.2, 2.2), (-2.2, 2.2)))
    ax = axs[1]
    t = np.linspace(0, math.pi, 400)
    ax.plot(
        t,
        f(t) - f(t + math.pi),
        color=BLUE,
        lw=2,
        label="$g(\\theta) = f(\\theta) - f(\\theta + \\pi)$",
    )
    ax.axhline(0, color=FAINT, lw=0.8)
    ax.plot(th, 0, "o", color=RUST)
    ax.text(th - 0.6, 0.25, f"$\\theta^* = {th:.3f}$", color=RUST)
    ax.set(xlabel="$\\theta$")
    ax.legend(frameon=False, loc="lower left")
    _spines(ax)
    fig.tight_layout()
    return fig
