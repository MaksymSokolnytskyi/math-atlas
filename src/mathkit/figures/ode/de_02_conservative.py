"""Арнольд, §12 — рівні енергії над ямами, відповіді до задач, лема Морса, циліндр маятника, майже
сепаратриса, автоколивання, обертання під дією моменту; молекула, чорна діра, енергомережа, годинник."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import conservative as C
from mathkit.core.rectification import transition
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.02.12"
GREY = "#bbbbbb"
PALE = "#cfcaba"
SAND = "#e6dfca"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


def _path(field, start, times, sub):
    out = [np.asarray(start, dtype=float)]
    for a, b in itertools.pairwise(times):
        out.append(transition(field, out[-1], a, b, sub))
    return np.array(out).T


def _wells(x):
    return x**4 / 4 - x**2 / 2 + 0.12 * x


@figure(
    f"{NODE}-wells",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Повна енергія $E$ поволі росте (іржавий рівень). Над відрізками, де $U\\le E$, висять фазові криві: спершу один овал у глибшій ямі, потім два, на рівні горба — вісімка з трьох кривих, вище — один великий обхід. Усе змінюється лише на критичних рівнях.",
)
def wells(rng):
    fig, axes = plt.subplots(
        2, 1, figsize=(5.6, 5.8), layout="constrained", sharex=True, height_ratios=(1, 1.25)
    )
    x = np.linspace(-1.95, 1.85, 1601)
    crit = sorted(np.roots([1, 0, -1, 0.12]).real)
    levels = _wells(np.array(crit))
    low, high = levels.min(), 0.45
    ax = axes[0]
    ax.plot(x, _wells(x), color=INK, lw=2.4)
    line = ax.plot([], [], color=RUST, lw=1.8)[0]
    fill = [None]
    for c in crit:
        ax.plot(c, _wells(c), "o", color=INK, ms=6, zorder=5)
    ax.set(ylim=(-0.45, 0.55), ylabel="$U$")
    _bare(ax)
    ax = axes[1]
    gx, gy = np.meshgrid(x[::8], np.linspace(-1.4, 1.4, 141))
    ax.contour(
        gx,
        gy,
        gy**2 / 2 + _wells(gx),
        levels=sorted(levels),
        colors=PALE,
        linewidths=1.4,
        linestyles="solid",
    )
    curves = [ax.plot([], [], color=RUST, lw=2.8)[0] for _ in range(2)]
    ax.plot(crit, [0, 0, 0], "o", color=INK, ms=6, zorder=5)
    ax.set(ylim=(-1.4, 1.4), xlim=(-1.95, 1.85), xlabel="$x_1$", ylabel="$x_2$")
    turn = np.linspace(0, TAU, 401)
    _bare(ax)

    def draw(k):
        u = (1 - math.cos(TAU * k / 120)) / 2
        e = low + 0.002 + (high - low) * u
        ends = np.roots([0.25, 0, -0.5, 0.12, -e])
        ends = np.sort(ends[np.abs(ends.imag) < 1e-9].real).reshape(-1, 2)
        for i, c in enumerate(curves):
            if i < len(ends):
                a, b = ends[i]
                q = (a + b) / 2 - (b - a) / 2 * np.cos(turn)
                c.set_data(q, np.sign(np.sin(turn)) * np.sqrt(np.maximum(2 * (e - _wells(q)), 0)))
            else:
                c.set_data([], [])
        line.set_data([-1.95, 1.85], [e, e])
        if fill[0] is not None:
            fill[0].remove()
        fill[0] = axes[0].fill_between(
            x, _wells(x), e, where=_wells(x) < e, color=RUST, alpha=0.18, lw=0
        )
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-quiz",
    node=NODE,
    caption="Відповіді до задач на рисування. Згори потенціал, знизу фазові криві; іржаві — критичні рівні. Зліва направо: ефективний потенціал Кеплера $-\\frac1x+\\frac C{x^2}$; яма з горбом і обривом; $\\frac{\\sin x}x$; $x\\sin x$.",
)
def quiz(rng):
    fig, axes = plt.subplots(2, 4, figsize=(9.0, 4.4), layout="constrained", height_ratios=(1, 1.4))

    def safe(x):
        return np.sinc(x / np.pi)

    cases = (
        (
            lambda x: -1 / x + 0.5 / x**2,
            (0.42, 6),
            (-0.6, 0.55),
            1.4,
            (-0.5, -0.4, -0.25, -0.1, 0.15, 0.4),
            (),
        ),
        (
            lambda x: 3 * x**2 - 2 * x**3,
            (-0.62, 1.75),
            (-0.8, 1.9),
            1.9,
            (0.2, 0.6, 1.4, 1.8),
            (1.0,),
        ),
        (safe, (-11, 11), (-0.35, 1.1), 1.7, (-0.15, 0.03, 0.4, 1.35), (1.0, 0.1284)),
        (lambda x: x * np.sin(x), (-9, 9), (-6, 9), 5.2, (-3.5, 1.0, 5.0), (0.0, 1.8197, -4.8145)),
    )
    for (top, bottom), (u, span, ys, vmax, plain, critical) in zip(axes.T, cases, strict=True):
        x = np.linspace(*span, 700)
        top.plot(x, u(x), color=INK, lw=2)
        for e in critical:
            top.axhline(e, color=RUST, lw=0.9, ls=":")
        top.set(xlim=span, ylim=ys)
        gx, gy = np.meshgrid(x, np.linspace(-vmax, vmax, 301))
        e = gy**2 / 2 + u(gx)
        bottom.contour(
            gx, gy, e, levels=sorted(plain), colors=BLUE, linewidths=1.1, linestyles="solid"
        )
        if critical:
            bottom.contour(
                gx, gy, e, levels=sorted(critical), colors=RUST, linewidths=1.7, linestyles="solid"
            )
        bottom.set(xlim=span, ylim=(-vmax, vmax))
        _bare(top)
        _bare(bottom)
    return fig


@figure(
    f"{NODE}-morse",
    node=NODE,
    caption="Лема Морса. Ліворуч лінії рівня $\\frac{x_2^2}2+U(x_1)$ біля максимуму $U$ криві; пунктир — дотичні до сепаратрис $x_2=\\pm\\sqrt{|U''|}\\,x_1$. Праворуч ті самі лінії в координаті $y=\\operatorname{sgn}x_1\\sqrt{|U|}$: рівно гіперболи й дві прямі.",
)
def morse(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.8), layout="constrained")

    def u(x):
        return -(x**2) * (1 + 0.55 * x) / 2

    x = np.linspace(-1.1, 1.1, 401)
    levels = (-0.4, -0.2, -0.07, 0.07, 0.2, 0.4)
    gx, gy = np.meshgrid(x, np.linspace(-1.2, 1.2, 401))
    y = C.morse_coordinate(u, x)
    for ax, first in zip(axes, (gx, np.broadcast_to(y, gx.shape)), strict=True):
        e = gy**2 / 2 + u(gx)
        ax.contour(first, gy, e, levels=levels, colors=BLUE, linewidths=1.5, linestyles="solid")
        ax.contour(first, gy, e, levels=[0], colors=RUST, linewidths=2.4)
        ax.plot(0, 0, "o", color=INK, ms=7, zorder=5)
        _bare(ax)
        ax.set(ylim=(-1.2, 1.2), ylabel="$x_2$")
    for s in (1, -1):
        axes[0].plot([-1.1, 1.1], [-1.1 * s, 1.1 * s], color=INK, lw=1, ls="--")
    axes[0].set(xlim=(-1.1, 1.1), xlabel="$x_1$")
    axes[1].set(xlim=(-0.6, 0.85), xlabel="$y$")
    return fig


@figure(
    f"{NODE}-cylinder",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Фазовий простір маятника — циліндр: кут $x_1$ іде по колу, швидкість $x_2$ угору. Сині криві — гойдання, зелені — обертання; іржаві сепаратриси виходять із верхнього положення й повертаються в нього. На циліндрі замкнені всі криві, крім цих двох.",
)
def cylinder(rng):
    fig = plt.figure(figsize=(5.4, 5.4))
    ax = fig.add_axes([-0.12, -0.12, 1.24, 1.24], projection="3d", computed_zorder=False)
    a, z = np.meshgrid(np.linspace(0, TAU, 61), np.linspace(-2.7, 2.7, 9))
    ax.plot_surface(
        0.985 * np.cos(a),
        0.985 * np.sin(a),
        z,
        color=SAND,
        alpha=1,
        lw=0,
        rasterized=True,
        zorder=1,
        rstride=1,
        cstride=1,
        shade=False,
    )
    items = []
    for e, tone, w in (
        (-0.85, BLUE, 1.8),
        (-0.4, BLUE, 1.8),
        (0.3, BLUE, 1.8),
        (1.0, RUST, 3.0),
        (1.6, GREEN, 1.8),
        (2.6, GREEN, 1.8),
    ):
        edge = np.pi if e >= 1 else math.acos(-e)
        s = edge * np.sin(np.linspace(-np.pi / 2, np.pi / 2, 201))
        v = np.sqrt(np.maximum(2 * (e + np.cos(s)), 0))
        for sign in (1, -1):
            pts = np.array([np.cos(s), np.sin(s), sign * v]).T
            items.append((pts, ax.plot([], [], [], color=tone, lw=w, zorder=4)[0]))
    marks = [
        (np.array([[1.0, 0, 0]]), ax.plot([], [], [], "o", color=INK, ms=9, zorder=6)[0]),
        (np.array([[-1.0, 0, 0]]), ax.plot([], [], [], "o", color=RUST, ms=9, zorder=6)[0]),
    ]
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-2.7, 2.7))
    ax.set_box_aspect((1, 1, 1.25), zoom=0.84)
    ax.set_axis_off()

    def draw(k):
        azim = 3 * k
        ax.view_init(14, azim)
        eye = np.array([math.cos(math.radians(azim)), math.sin(math.radians(azim)), 0])
        for pts, art in (*items, *marks):
            seen = np.where((pts @ eye > -0.02)[:, None], pts, np.nan)
            art.set_data_3d(*seen.T)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-almost",
    node=NODE,
    caption="Маятник, якому до верхньої точки бракує однієї мільйонної енергії. Кут (синій) надовго завмирає вгорі, швидкість (іржава) — рідкі сплески. Праворуч: період росте лише як логарифм — щоб подвоїти його, бракувати має не вдвічі менше, а на порядки.",
)
def almost(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.5), layout="constrained", width_ratios=(1.5, 1))
    gap = 1e-6
    a = math.acos(-(1 - gap))
    period = C.pendulum_period(a)
    t = np.linspace(0, 1.5 * period, 601)
    z = _path(C.newton(np.sin), [0.0, math.sqrt(2 * (2 - gap))], t, 12)
    axes[0].plot(t, z[0], color=BLUE, lw=2.4)
    axes[0].plot(t, z[1], color=RUST, lw=1.8)
    axes[0].axhline(0, color=GREY, lw=0.8)
    axes[0].set(
        yticks=[-np.pi, 0, np.pi],
        yticklabels=["$-\\pi$", "$0$", "$\\pi$"],
        xticks=[0, period],
        xticklabels=["$0$", "$T$"],
        xlim=(0, t[-1]),
        xlabel="$t$",
    )
    g = np.logspace(-9, 0, 60)
    axes[1].plot(g, [C.pendulum_period(math.acos(-(1 - q))) / TAU for q in g], color=BLUE, lw=2.6)
    axes[1].plot(g, 2 * np.log(32 / g) / TAU, color=RUST, lw=1.4, ls="--")
    axes[1].set(
        xscale="log",
        xlim=(1, 1e-9),
        ylim=(0, 8.2),
        xticks=[1, 1e-3, 1e-6, 1e-9],
        yticks=[1, 4, 8],
        xlabel="$E_1-E$",
        ylabel="період, у малих періодах",
    )
    axes[1].minorticks_off()
    return fig


@figure(
    f"{NODE}-vanderpol",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рівняння ван дер Поля, $\\varepsilon=0{,}15$. Два старти — зсередини (синій) і ззовні (зелений) — приходять на один цикл поблизу кола радіуса $2$. Праворуч приріст енергії за оберт $F(A)=\\pi\\left(A^2-\\frac{A^4}4\\right)$: ліворуч від кореня амплітуда росте, праворуч спадає.",
)
def vanderpol(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 4.0), layout="constrained", width_ratios=(1.1, 1))
    eps = 0.15
    t = np.linspace(0, 7 * TAU, 841)
    runs = [_path(C.van_der_pol(eps), s, t, 3) for s in ([0.25, 0.0], [3.6, 0.0])]
    cycle = _path(
        C.van_der_pol(eps),
        transition(C.van_der_pol(eps), np.array([2.0, 0]), 0, 100, 5000),
        np.linspace(0, 6.35, 200),
        4,
    )
    ax = axes[0]
    ax.plot(*cycle, color=RUST, lw=3)
    art = [
        (ax.plot([], [], color=c, lw=1.5)[0], ax.plot([], [], "o", color=c, ms=8, zorder=5)[0])
        for c in (BLUE, GREEN)
    ]
    ax.set(xlim=(-3.9, 3.9), ylim=(-3.9, 3.9), aspect="equal", xlabel="$x_1$", ylabel="$x_2$")
    _bare(ax)
    ax = axes[1]
    a = np.linspace(0, 2.6, 200)
    ax.axhline(0, color=GREY, lw=1)
    ax.plot(a, np.pi * (a**2 - a**4 / 4), color=INK, lw=2.4)
    ax.plot(2, 0, "o", color=RUST, ms=10, zorder=5)
    on = [ax.plot([], [], "o", color=c, ms=9, zorder=6)[0] for c in (BLUE, GREEN)]
    ax.set(xlim=(0, 2.75), ylim=(-9, 4.2), xlabel="$A$", ylabel="$F(A)$", xticks=[0, 2], yticks=[0])
    size = [np.hypot(*r) for r in runs]

    def draw(k):
        n = 7 * k
        for (line, dot), r in zip(art, runs, strict=True):
            line.set_data(*r[:, : n + 1])
            dot.set_data(r[0, n : n + 1], r[1, n : n + 1])
        for m, q in zip(on, size, strict=True):
            m.set_data(
                [min(q[n], 2.65)], [np.pi * (min(q[n], 2.65) ** 2 - min(q[n], 2.65) ** 4 / 4)]
            )
        return []

    return FuncAnimation(fig, draw, frames=121)


@figure(
    f"{NODE}-torque",
    node=NODE,
    caption="Маятник із малим тертям і сталим моментом $M$: $\\ddot x+\\sin x+\\varepsilon\\dot x=M$, $\\varepsilon=0{,}15$, $M=0{,}4$. Залежно від старту він або заспокоюється (синє), або обертається вічно, приходячи на один і той самий режим (іржавий). Обидва режими стійкі.",
)
def torque(rng):
    fig, ax = plt.subplots(figsize=(8.0, 3.7), layout="constrained")
    field = C.newton(np.sin, 0.15, 0.4)
    t = np.linspace(0, 60, 1201)
    end = 5 * TAU
    for start, tone in (
        ([0, 0.8], BLUE),
        ([0, 1.4], BLUE),
        ([0, 1.9], GREEN),
        ([0, 3.5], GREEN),
        ([0, 4.2], GREEN),
    ):
        z = _path(field, start, t, 3)
        ax.plot(*z[:, z[0] < end], color=tone, lw=1.5)
    settled = transition(field, np.array([0.0, 2.7]), 0, 200, 8000)
    settled[0] = settled[0] % TAU - TAU
    z = _path(field, settled, t, 3)
    ax.plot(*z[:, z[0] < end], color=RUST, lw=3)
    for k in range(5):
        ax.plot(math.asin(0.4) + k * TAU, 0, "o", color=INK, ms=6, zorder=5)
        ax.plot(np.pi - math.asin(0.4) + k * TAU, 0, "o", color="white", mec=INK, ms=6, zorder=5)
    ax.axhline(0, color=GREY, lw=0.8, zorder=0)
    ax.set(
        xlim=(0, 26),
        ylim=(-1.2, 4.4),
        xlabel="$x$",
        ylabel="$\\dot x$",
        yticks=[0],
        xticks=[0, TAU, 2 * TAU, 3 * TAU, 4 * TAU],
        xticklabels=["$0$", "$2\\pi$", "$4\\pi$", "$6\\pi$", "$8\\pi$"],
    )
    return fig


@figure(
    f"{NODE}-molecule",
    node=NODE,
    caption="Потенціал Морзе й рівні енергії HCl. Угорі яма м'якшає, період довшає, і рівні густішають. Стрілки — три лінії в інфрачервоному спектрі: дві виміряли, третю передбачили.",
)
def molecule(rng):
    fig, ax = plt.subplots(figsize=(6.6, 4.2), layout="constrained")
    w, c, depth = C.anharmonic(2886, 5668)
    x = np.linspace(-0.62, 3.6, 400)

    def u(x):
        return depth * (1 - np.exp(-x)) ** 2

    ax.plot(x, u(x), color=INK, lw=2.4)
    n = np.arange(int(w / (2 * c)))
    for k in n:
        e = w * (k + 0.5) - c * (k + 0.5) ** 2
        q = math.sqrt(e / depth)
        ax.plot(
            [-math.log(1 + q), -math.log(1 - q)],
            [e, e],
            color=BLUE if k < 4 else PALE,
            lw=1.8 if k < 4 else 1.0,
        )
    ax.axhline(depth, color=GREY, ls=":", lw=1.3)
    e = [w * (k + 0.5) - c * (k + 0.5) ** 2 for k in range(4)]
    for k, (pos, tone) in enumerate(((-0.12, GREEN), (0.0, GREEN), (0.12, RUST)), start=1):
        ax.annotate(
            "",
            (pos, e[k]),
            (pos, e[0]),
            arrowprops={"arrowstyle": "-|>", "color": tone, "lw": 2.2, "shrinkA": 0, "shrinkB": 0},
        )
    ax.set(
        xlim=(-0.7, 3.6),
        ylim=(0, 1.12 * depth),
        xlabel="відхилення від рівноваги",
        ylabel="енергія",
        yticks=[0, depth],
        yticklabels=["$0$", "$D$"],
        xticks=[0],
    )
    return fig


@figure(
    f"{NODE}-hole",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Ефективний потенціал біля чорної діри, коли момент $h$ поступово втрачається. Кругова орбіта — дно ями (синя точка). Дно піднімається до горба, при $h^2=12$ вони зливаються на $r=6GM/c^2$ (іржава мітка), і далі ями немає: лишається тільки падати.",
)
def hole(rng):
    fig, ax = plt.subplots(figsize=(6.8, 4.0), layout="constrained")
    x = np.linspace(2.0, 32, 900)
    curve = ax.plot([], [], color=INK, lw=2.6)[0]
    ax.plot(x, -1 / x + 6 / x**2 - 12 / x**3, color=PALE, lw=1.4)
    stable = ax.plot([], [], "o", color=BLUE, ms=11, zorder=5)[0]
    hump = ax.plot([], [], "o", color="white", mec=INK, ms=8, zorder=4)[0]
    ax.plot(6, -1 / 18, "o", color=RUST, ms=8, zorder=3)
    ax.axhline(0, color=GREY, lw=0.9)
    label = ax.text(0.97, 0.93, "", transform=ax.transAxes, ha="right", va="top", fontsize=12)
    ax.set(
        xlim=(2, 32),
        ylim=(-0.095, 0.045),
        xticks=[2, 6, 12, 30],
        yticks=[0],
        xlabel="$r$, у $GM/c^2$",
        ylabel="$U$",
    )
    hs = np.concatenate([np.linspace(4.35, math.sqrt(12), 90), np.linspace(math.sqrt(12), 3.1, 20)])

    def draw(k):
        h = float(hs[k])
        curve.set_data(x, C.black_hole_potential(x, h))
        orbits = C.circular_orbits(h)
        if orbits:
            stable.set_data([orbits[1]], [C.black_hole_potential(orbits[1], h)])
            hump.set_data([orbits[0]], [C.black_hole_potential(orbits[0], h)])
        else:
            q = max(2.05, 6 - 0.012 * (k - 89) ** 2)
            stable.set_data([q], [C.black_hole_potential(q, h)])
            hump.set_data([], [])
        label.set_text(f"$h^2 = {h * h:.1f}$".replace(".", "{,}"))
        return []

    return FuncAnimation(fig, draw, frames=len(hs))


@figure(
    f"{NODE}-grid",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Генератор після короткого замикання: кут ротора й швидкість. Поки лінія закорочена, точка йде по іржавій параболі. Вимкнули за $0{,}28$ с — вона ще всередині сепаратриси й обертається довкола рівноваги (синя). За $0{,}31$ с — уже ззовні, і генератор випадає із синхронізму (зелена).",
)
def grid(rng):
    fig, ax = plt.subplots(figsize=(7.2, 4.2), layout="constrained")
    load, k = 0.5, TAU * 50 / 8
    start = math.asin(load)
    top = np.pi - start
    level = -load * top - math.cos(top)
    left = C.turning_points(lambda q: -load * q - math.cos(q), level - 1e-3, start, 2.7)[0]
    d = top - (top - left) * np.sin(np.linspace(0, np.pi / 2, 300)) ** 2
    v = np.sqrt(np.maximum(2 * k * (level + load * d + np.cos(d)), 0))
    ax.plot(np.concatenate([d, d[::-1]]), np.concatenate([v, -v[::-1]]), color=INK, lw=2.2)
    t = np.linspace(0, 1.0, 401)
    runs = []
    for cleared, tone in ((0.28, BLUE), (0.31, GREEN)):
        a = C.swing(load, 4, cleared, t)
        runs.append((a, np.gradient(a, t), round(cleared / t[1]), tone))
    arts = []
    for *_, tone in runs:
        arts.append(
            (
                ax.plot([], [], color=RUST, lw=2.6)[0],
                ax.plot([], [], color=tone, lw=2.2)[0],
                ax.plot([], [], "o", color=tone, ms=9, zorder=6)[0],
            )
        )
    ax.plot(start, 0, "o", color=INK, ms=7, zorder=5)
    ax.plot(top, 0, "o", color="white", mec=INK, ms=7, zorder=5)
    ax.set(
        xlim=(-0.9, 4.2),
        ylim=(-7.5, 9.5),
        xlabel="кут ротора",
        ylabel="швидкість",
        yticks=[0],
        xticks=[start, top],
        xticklabels=["$30^\\circ$", "$150^\\circ$"],
    )

    def draw(f):
        n = min(400, 3 * f)
        for (a, v, c, _), (red, line, dot) in zip(runs, arts, strict=True):
            red.set_data(a[: min(n, c) + 1], v[: min(n, c) + 1])
            line.set_data(a[c : n + 1], v[c : n + 1])
            dot.set_data([a[n]], [v[n]])
        return []

    return FuncAnimation(fig, draw, frames=140)


@figure(
    f"{NODE}-clock",
    node=NODE,
    caption="Амплітуда годинникового маятника. Хоч би як сильно його штовхнули спочатку, за кілька хвилин вона приходить до $2^\\circ$: на цьому рівні поштовх гирі за період рівно покриває втрати. Пунктир — той самий маятник без гирі.",
)
def clock(rng):
    fig, ax = plt.subplots(figsize=(7.2, 3.6), layout="constrained")
    energy = 9.81 * 0.994 * math.radians(2) ** 2 / 2
    push = 4 * 9.81 * 1.6 / (8 * 86400) * 2
    n = np.arange(0, 241)

    def degrees(e):
        return np.degrees(np.sqrt(2 * e / (9.81 * 0.994)))

    for a, tone in ((5.0, GREEN), (3.5, GREEN), (0.4, BLUE), (1.2, BLUE)):
        ax.plot(
            n / 30, degrees(C.clock_energy(n, energy * (a / 2) ** 2, push, 205)), color=tone, lw=2.2
        )
    ax.plot(n / 30, degrees(C.clock_energy(n, energy * 6.25, 0, 205)), color=INK, lw=1.3, ls="--")
    ax.axhline(2, color=RUST, lw=1.6, ls=":")
    ax.set(
        xlim=(0, 8),
        ylim=(0, 5.3),
        xlabel="хвилини",
        ylabel="амплітуда, градуси",
        yticks=[0, 2, 5],
        xticks=[0, 2, 4, 6, 8],
    )
    return fig
