"""Арнольд, §25 — квазімногочлени й горб, наближення √2, малі коливання, криві Лісажу, Чебишов;
молекула CO₂, флатер, різницеве стиснення, прискорений спуск."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import multiple_roots as M
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.25"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


@figure(
    f"{NODE}-hump",
    node=NODE,
    caption="Перший рядок матриці $e^{At}$ для клітки $4\\times4$ з $\\lambda=-1$: функції $\\frac{t^k}{k!}e^{-t}$. Кожна наступна росте довше й пізніше, але експонента врешті перемагає. Праворуч те саме при $\\lambda=\\pm i$: гальмувати нічому, і $t\\cos t$ розгойдується без меж.",
)
def hump(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.0), layout="constrained")
    t = np.linspace(0, 11, 400)
    for k, tone in zip(range(4), (BLUE, GREEN, GOLD, RUST), strict=True):
        axes[0].plot(t, t**k / math.factorial(k) * np.exp(-t), color=tone, lw=2)
    axes[0].set(xlim=(0, 11), ylim=(0, 1.03), xlabel="$t$", yticks=[0, 1])
    s = np.linspace(0, 40, 1200)
    axes[1].plot(s, s * np.cos(s), color=RUST, lw=1.6)
    axes[1].plot(s, np.cos(s), color=BLUE, lw=1.6)
    axes[1].plot(s, s, color=GREY, lw=1, ls="--")
    axes[1].plot(s, -s, color=GREY, lw=1, ls="--")
    axes[1].set(xlim=(0, 40), xlabel="$t$", yticks=[0])
    return fig


@figure(
    f"{NODE}-roots",
    node=NODE,
    caption="Послідовність $x_n=2x_{n-1}+x_{n-2}$. Ліворуч точки $(x_n,\\,x_{n+1}-x_n)$ тиснуться до прямої нахилу $\\sqrt2$, перестрибуючи з боку на бік. Праворуч похибка дробів $\\frac{x_{n+1}-x_n}{x_n}$: кожен крок дає три чверті десяткового знака; сірі точки — найкраще, що можна зробити з кожним знаменником.",
)
def roots(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.5), layout="constrained")
    pairs = M.sqrt2_convergents(7)
    ax = axes[0]
    gx, gy = np.meshgrid(np.arange(0, 14), np.arange(0, 19))
    ax.plot(gx.ravel(), gy.ravel(), ".", color=GREY, ms=3)
    ax.plot([0, 13], [0, 13 * math.sqrt(2)], color=BLUE, lw=1.6)
    pts = np.array([(0, 1), *[(q, p) for p, q in pairs[:4]]])
    ax.plot(*pts.T, "o-", color=RUST, lw=1, ms=6)
    ax.set(xlim=(-0.5, 13), ylim=(-0.5, 18.4), xticks=[1, 2, 5, 12], yticks=[1, 3, 7, 17])
    ax = axes[1]
    d = np.arange(1, 200)
    ax.plot(d, np.abs(np.rint(math.sqrt(2) * d) / d - math.sqrt(2)), ".", color=GREY, ms=4)
    ax.plot(
        [q for _, q in pairs],
        [abs(p / q - math.sqrt(2)) for p, q in pairs],
        "o-",
        color=RUST,
        lw=1.4,
        ms=6,
    )
    ax.set(
        xscale="log",
        yscale="log",
        xlabel="знаменник",
        ylabel="похибка",
        xlim=(0.9, 200),
        xticks=[1, 10, 100],
        xticklabels=["$1$", "$10$", "$100$"],
    )
    ax.minorticks_off()
    return fig


@figure(
    f"{NODE}-bowl",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Кулька в еліптичній мисці, $U=\\frac12(x_1^2+3x_2^2)$. Рух розкладається на два незалежні коливання вздовж головних осей. Відношення частот $\\sqrt3$ ірраціональне, тож слід на дні поступово заповнює прямокутник.",
)
def bowl(rng):
    fig = plt.figure(figsize=(5.6, 4.6))
    ax = fig.add_axes([-0.16, -0.27, 1.32, 1.42], projection="3d", computed_zorder=False)
    s = np.linspace(0, TAU, 90)
    for h in np.linspace(0.15, 1.5, 8):
        ax.plot(np.sqrt(2 * h) * np.cos(s), np.sqrt(2 * h / 3) * np.sin(s), h, color=PALE, lw=0.8)
    for a in np.arange(12) * TAU / 12:
        r = np.linspace(0, math.sqrt(3), 30)
        ax.plot(r * math.cos(a), r * math.sin(a) / math.sqrt(3), r**2 / 2, color=PALE, lw=0.8)
    t = np.linspace(0, 70, 1800)
    x, y = 1.15 * np.cos(t), 0.62 * np.cos(math.sqrt(3) * t + 0.9)
    z = (x**2 + 3 * y**2) / 2
    floor = -0.75
    ax.plot(
        [-1.15, 1.15, 1.15, -1.15, -1.15],
        [-0.62, -0.62, 0.62, 0.62, -0.62],
        floor,
        color=GREY,
        lw=1.2,
        ls="--",
    )
    shade = ax.plot([], [], [], color=BLUE, lw=1.0)[0]
    tail = ax.plot([], [], [], color=RUST, lw=2.0)[0]
    ball = ax.plot([], [], [], "o", color=INK, ms=8, zorder=6)[0]
    ax.set(xlim=(-1.6, 1.6), ylim=(-1.6, 1.6), zlim=(-0.8, 1.5))
    ax.set_box_aspect((3.2, 3.2, 2.3), zoom=0.98)
    ax.set_axis_off()

    def draw(k):
        j = 15 * k + 1
        a = max(0, j - 60)
        shade.set_data_3d(x[:j], y[:j], np.full(j, floor))
        tail.set_data_3d(x[a:j], y[a:j], z[a:j])
        ball.set_data_3d(x[j - 1 : j], y[j - 1 : j], z[j - 1 : j])
        ax.view_init(34, 30 + 3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-lissajous",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Криві Лісажу. Частоти $1:3$, $2:3$ і $1:\\sqrt2$. Перші дві замикаються (задача 1 автора), третя — ні.",
)
def lissajous(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.8, 3.1), layout="constrained")
    n = 1600
    t = np.linspace(0, 60, n)
    sets = []
    for ax, (a, b, s, tone) in zip(
        axes, ((1, 3, 0.7, BLUE), (2, 3, 0.5, GREEN), (1, math.sqrt(2), 0.4, RUST)), strict=True
    ):
        p = M.lissajous(a, b, s, t)
        ax.plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], color=PALE, lw=1)
        sets.append(
            (p, ax.plot([], [], color=tone, lw=1.6)[0], ax.plot([], [], "o", color=INK, ms=6)[0])
        )
        ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1))
        ax.set_aspect("equal")
        ax.set_axis_off()

    def draw(k):
        j = min(n, 16 * (k + 1))
        for p, line, dot in sets:
            line.set_data(p[0, :j], p[1, :j])
            dot.set_data(p[0, j - 1 : j], p[1, j - 1 : j])
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-chebyshev",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Крива Лісажу — тінь замкненої кривої на циліндрі: одне обертання, три коливання. Циліндр повертається; у ту мить, коли передня й задня частини збігаються, тінь стає графіком многочлена $T_3(x)=4x^3-3x$ (іржавий).",
)
def chebyshev(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.7), layout="constrained")
    s = np.linspace(0, TAU, 500)
    x = np.linspace(-1, 1, 200)
    ax = axes[0]
    ax.plot(x, M.chebyshev(3, x), color=RUST, lw=5, alpha=0.3)
    front = ax.plot([], [], color=BLUE, lw=2.2)[0]
    back = ax.plot([], [], color=BLUE, lw=1.1, ls="--")[0]
    ax.plot([-1, -1], [-1, 1], color=GREY, lw=1)
    ax.plot([1, 1], [-1, 1], color=GREY, lw=1)
    for h in (-1, 1):
        ax.plot(np.cos(s), h + 0.09 * np.sin(s), color=GREY, lw=1)
    for n, tone in ((2, GOLD), (3, RUST), (4, GREEN), (5, BLUE)):
        axes[1].plot(x, M.chebyshev(n, x), color=tone, lw=1.8)
    for ax in axes:
        ax.set(xlim=(-1.12, 1.12), ylim=(-1.15, 1.15))
        ax.set_aspect("equal")
        ax.set_axis_off()
    axes[1].plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], color=GREY, lw=1)

    def draw(k):
        a = TAU / 3 * k / 80
        u, v = np.cos(s + a), np.cos(3 * s)
        near = np.sin(s + a) < 0
        front.set_data(np.where(near, u, np.nan), v)
        back.set_data(np.where(near, np.nan, u), v)
        return []

    return FuncAnimation(fig, draw, frames=80)


@figure(
    f"{NODE}-molecule",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чотири коливання молекули CO₂. Угорі симетричний розтяг (вуглець нерухомий) і антисиметричний. Унизу згин у площині рисунка і той самий згин, повернутий на $90^\\circ$ (видно з кінця осі): одна частота, два незалежні напрямки.",
)
def molecule(rng):
    fig, axes = plt.subplots(2, 2, figsize=(7.6, 3.9), layout="constrained")
    _, v = M.co2()
    base = np.array([-1.0, 0, 1.0])
    flat = axes.ravel()
    parts = []
    for ax in flat:
        bond = ax.plot([], [], color=GREY, lw=5, zorder=1)[0]
        o = ax.plot([], [], "o", color=RUST, ms=22, zorder=3)[0]
        c = ax.plot([], [], "o", color=INK, ms=17, zorder=2)[0]
        parts.append((bond, o, c))
        ax.set(xlim=(-1.6, 1.6), ylim=(-0.75, 0.75))
        ax.set_aspect("equal")
        ax.set_axis_off()
    s, a = v[:3, 7] / np.abs(v[:3, 7]).max(), v[:3, 8] / np.abs(v[:3, 8]).max()
    fold = np.array([3 / 8, -1.0, 3 / 8])

    def draw(k):
        q = TAU * k / 60
        shapes = [
            (base + 0.22 * s * math.sin(2 * q), 0 * base),
            (base + 0.24 * a * math.sin(3 * q), 0 * base),
            (base, 0.32 * fold * math.sin(q)),
            (0.32 * fold * math.sin(q), 0 * base),
        ]
        for (x, y), (bond, o, c) in zip(shapes, parts, strict=True):
            bond.set_data(x, y)
            o.set_data(x[[0, 2]], y[[0, 2]])
            c.set_data(x[1:2], y[1:2])
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-flutter",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Флатер. Ліворуч частоти двох коливань крила залежно від швидкісного напору: вони сходяться, і в точці зустрічі (злиття в жорданову клітку) з'являється наростання. Праворуч переріз крила: напір трохи нижчий за критичний — биття; трохи вищий — розмах росте.",
)
def flutter(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.6), layout="constrained", width_ratios=(1, 1.15))
    qc = M.flutter_speed()
    q = np.linspace(0, 2.2, 400)
    w = np.array([np.sqrt(M.wing_squares(v)) for v in q])
    ok = np.abs(w.imag).max(axis=1) < 1e-6
    ax = axes[0]
    for j in (0, 1):
        ax.plot(q[ok], w.real[ok, j], color=BLUE, lw=2.2)
    ax.plot(q[~ok], w.real[~ok, 0], color=RUST, lw=2.2)
    ax.plot(q[~ok], np.abs(w.imag[~ok, 0]), color=RUST, lw=1.6, ls="--")
    ax.plot(qc, math.sqrt(M.wing_squares(qc).real.mean()), "o", color=INK, ms=7)
    ax.set(
        xlim=(0, 2.2),
        ylim=(0, 2.4),
        xlabel="швидкісний напір",
        ylabel="частота",
        xticks=[],
        yticks=[0, 1, 2],
    )
    n = 120
    t = np.linspace(0, 45, n)
    runs = []
    for v in (0.93 * qc, 1.02 * qc):
        m, k = M.wing(v)
        a = np.linalg.solve(m, k)
        mu, vec = np.linalg.eig(a.astype(complex))
        c = np.linalg.solve(vec, np.array([0.05, 0.05]))
        run = (vec @ (c[:, None] * np.cos(np.sqrt(mu)[:, None] * t))).real
        runs.append(run * (0.16 if v < qc else 0.45) / np.abs(run).max())
    s = np.linspace(0, np.pi, 40)
    top = 0.13 * np.sin(s) * (1 + 0.55 * np.cos(s))
    foil = np.stack([np.concatenate([-np.cos(s), np.cos(s)]), np.concatenate([top, -0.6 * top])])
    foil[0] *= -1
    ax = axes[1]
    skins = [ax.fill(foil[0], foil[1], color=tone, alpha=0.8, lw=0)[0] for tone in (BLUE, RUST)]
    ax.set(xlim=(-1.3, 1.3), ylim=(-1.25, 1.25))
    ax.set_aspect("equal")
    ax.set_axis_off()

    def draw(k):
        for skin, run, y0 in zip(skins, runs, (0.62, -0.55), strict=True):
            h, a = run[0, k], run[1, k]
            rot = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
            skin.set_xy((rot @ foil + np.array([[0], [y0 + h]])).T)
        return []

    return FuncAnimation(fig, draw, frames=n)


@figure(
    f"{NODE}-delta",
    node=NODE,
    caption="Скільки бітів на число після $0$, $1$, $2$ і $3$ різниць. Час опитування й лічильник ростуть лінійно, тож найкраща друга різниця (час — $1{,}4$ біта замість $40$). Температура майже стоїть: досить першої, а кожна зайва різниця лише множить шум.",
)
def delta(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.8, 2.9), layout="constrained")
    n = 20_000
    k = np.arange(n)
    streams = (
        ("час", k * 60 + (rng.random(n) < 0.05) * rng.integers(-1, 2, n)),
        ("лічильник", np.cumsum(rng.poisson(400, n))),
        ("температура", (200 + 20 * np.sin(k / 500) + rng.normal(0, 0.3, n)).round().astype(int)),
    )
    for ax, (name, x) in zip(axes, streams, strict=True):
        cost = [M.code_bits(M.residual(x, d)) for d in range(4)]
        best = int(np.argmin(cost))
        ax.bar(range(4), cost, color=[RUST if d == best else BLUE for d in range(4)], width=0.7)
        for d, c in enumerate(cost):
            ax.text(d, c, f"{c:.1f}".replace(".", ","), ha="center", va="bottom", fontsize=9)
        ax.set(title=name, xticks=range(4), yticks=[], ylim=(0, 1.15 * max(cost)), xlabel="різниць")
    return fig


@figure(
    f"{NODE}-descent",
    node=NODE,
    caption="Обумовленість $\\kappa=100$. Ліворуч множник похибки за $10$ кроків: сталий крок дає $(1-c\\lambda)^{10}$ (синій), Чебишов розподіляє похибку рівномірно по всьому відрізку (іржавий). Праворуч похибка за кроками.",
)
def descent(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.2), layout="constrained")
    x = np.linspace(1, 100, 800)
    axes[0].axhline(0, color=GREY, lw=1)
    axes[0].plot(x, (1 - 2 * x / 101) ** 10, color=BLUE, lw=2)
    axes[0].plot(
        x, M.chebyshev(10, (101 - 2 * x) / 99) / M.chebyshev(10, 101 / 99), color=RUST, lw=2
    )
    axes[0].set(
        xlim=(0, 100), ylim=(-0.4, 1), xlabel="$\\lambda$", yticks=[0, 1], xticks=[1, 50, 100]
    )
    lam = np.geomspace(1, 100, 60)
    e = np.ones(60) / math.sqrt(60)
    for how, tone in (("gradient", BLUE), ("chebyshev", RUST)):
        axes[1].plot(M.descent(lam, e, 40, how), color=tone, lw=2.2)
    axes[1].set(yscale="log", xlim=(0, 40), xlabel="крок", ylabel="похибка")
    return fig
