"""Арнольд, §28 — стробоскоп, мультиплікатори, зони резонансу, маятник Капіци; іонна пастка й мас-фільтр,
сильне фокусування, гойдалка, мигання основного вузла, зони кристала."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import periodic_coefficients as P
from mathkit.core.variable_coefficients import swing, transition
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.28"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


@figure(
    f"{NODE}-strobe",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Стробоскоп: рух складний (сіра крива), але якщо дивитися лише раз на період, точки $x,Ax,A^2x,\\dots$ лягають на просту криву. Ліворуч $\\omega=0{,}38$: $|\\mathrm{tr}\\,A|<2$, еліпс. Праворуч $\\omega=0{,}48$ у зоні резонансу: гіпербола.",
)
def strobe(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.2), layout="constrained")
    n, per = 26, 60
    parts = []
    for ax, w, cut in zip(axes, (0.38, 0.48), (n, 9), strict=True):
        one = transition(
            swing(lambda s, w=w: w * w * (1 + 0.4 * math.cos(s))), np.linspace(0, TAU, per + 1)
        )
        x = np.array([1.0, 0.0])
        path, dots = [], [x]
        for _ in range(cut):
            path.append(one[:-1] @ x)
            x = one[-1] @ x
            dots.append(x)
        path, dots = np.concatenate(path), np.array(dots)
        top = 1.08 * np.abs(path).max(axis=0)
        ax.set(
            xlim=(-top[0], top[0]),
            ylim=(-top[1], top[1]),
            xticks=[],
            yticks=[],
            xlabel="$x$",
            ylabel="$\\dot x$",
        )
        ax.axhline(0, color=GREY, lw=0.8)
        ax.axvline(0, color=GREY, lw=0.8)
        a = one[-1]
        form = np.array([[a[1, 0], (a[1, 1] - a[0, 0]) / 2], [(a[1, 1] - a[0, 0]) / 2, -a[0, 1]]])
        gx, gy = np.meshgrid(np.linspace(-top[0], top[0], 200), np.linspace(-top[1], top[1], 200))
        level = form[0, 0] * gx**2 + 2 * form[0, 1] * gx * gy + form[1, 1] * gy**2
        ax.contour(gx, gy, level, levels=[form[0, 0]], colors=[PALE], linewidths=2.4)
        line = ax.plot([], [], color=GREY, lw=0.8)[0]
        marks = ax.plot([], [], "o", color=BLUE if cut == n else RUST, ms=6)[0]
        now = ax.plot([], [], "o", color=INK, ms=4)[0]
        parts.append((path, dots, line, marks, now, cut))

    def draw(k):
        for path, dots, line, marks, now, cut in parts:
            j = min(len(path) - 1, round(len(path) * k / 170))
            line.set_data(path[: j + 1, 0], path[: j + 1, 1])
            now.set_data(path[j : j + 1, 0], path[j : j + 1, 1])
            m = j // per + 1 + (k >= 170)
            marks.set_data(dots[: min(m, cut + 1), 0], dots[: min(m, cut + 1), 1])
        return []

    return FuncAnimation(fig, draw, frames=185)


@figure(
    f"{NODE}-multipliers",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Мультиплікатори $\\lambda_{1,2}$ при зміні $\\omega$ ($\\varepsilon=0{,}5$). Зійти з кола вони можуть, лише зустрівшись у $-1$ (півцілі $\\omega$) або в $+1$ (цілі): добуток мусить лишатися одиницею. Праворуч слід $A$; зони, де $|\\mathrm{tr}\\,A|>2$, зафарбовано.",
)
def multipliers(rng):
    w = np.linspace(0.2, 1.3, 1200)
    m = P.mathieu_map(w, 0.5)
    tr = m[0, 0] + m[1, 1]
    root = np.sqrt((tr / 2) ** 2 - 1 + 0j)
    one, two = tr / 2 + root, tr / 2 - root
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.7), layout="constrained", width_ratios=(1, 1.5))
    ax = axes[0]
    a = np.linspace(0, TAU, 200)
    ax.plot(np.cos(a), np.sin(a), color=GREY, lw=1.6)
    ax.plot([-1.75, 1.75], [0, 0], color=GREY, lw=1)
    first = ax.plot([], [], "o", color=RUST, ms=9)[0]
    second = ax.plot([], [], "o", color=BLUE, ms=9)[0]
    ax.set(xlim=(-1.8, 1.8), ylim=(-1.4, 1.4))
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax = axes[1]
    ax.plot(w, tr, color=INK, lw=2)
    ax.fill_between(w, -2.6, 2.6, where=abs(tr) > 2, color=RUST, alpha=0.25, lw=0)
    for v in (-2, 2):
        ax.axhline(v, color=GREY, lw=1, ls="--")
    dot = ax.plot([], [], "o", color=RUST, ms=8)[0]
    ax.set(
        xlim=(w[0], w[-1]),
        ylim=(-2.6, 2.6),
        xticks=[0.5, 1],
        xticklabels=["$\\frac{1}{2}$", "$1$"],
        yticks=[-2, 0, 2],
        xlabel="$\\omega$",
        ylabel="$\\mathrm{tr}\\,A$",
    )

    def draw(k):
        j = round(1199 * k / 179)
        first.set_data([one[j].real], [one[j].imag])
        second.set_data([two[j].real], [two[j].imag])
        dot.set_data([w[j]], [tr[j]])
        return []

    return FuncAnimation(fig, draw, frames=180)


@figure(
    f"{NODE}-tongues",
    node=NODE,
    caption="Області нестійкості рівняння Матьє $\\ddot x+\\omega^2(1+\\varepsilon\\cos t)x=0$. Ліворуч без тертя: язики торкаються осі в точках $\\omega=\\frac{k}{2}$, і що більше $k$, то вони тонші. Праворуч мале тертя: язики відірвалися від осі, кожен має свій поріг.",
)
def tongues(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.6), layout="constrained", sharey=True)
    near = np.geomspace(1e-4, 0.12, 60)
    grid = np.concatenate(
        [
            np.linspace(0.15, 1.75, 400),
            *(k + side * near for k in (0.5, 1, 1.5) for side in (-1, 1)),
        ]
    )
    w, e = np.meshgrid(np.sort(grid), np.linspace(-0.95, 0.95, 201))
    for ax, f, tone in zip(axes, (0.0, 0.02), (RUST, BLUE), strict=True):
        r = P.radius(P.mathieu_map(w, e, f))
        ax.contourf(w, e, np.log(r), levels=[3e-5, 5], colors=[tone], alpha=0.75)
        ax.axhline(0, color=INK, lw=1)
        ax.set(
            xticks=[0.5, 1, 1.5],
            xticklabels=["$\\frac{1}{2}$", "$1$", "$\\frac{3}{2}$"],
            xlabel="$\\omega$",
            yticks=[-0.5, 0, 0.5],
            yticklabels=["$-0{,}5$", "$0$", "$0{,}5$"],
        )
    axes[0].set_ylabel("$\\varepsilon$")
    return fig


@figure(
    f"{NODE}-kapitza",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Маятник догори дриґом: довжина $20$ см, точка підвісу тремтить на $1$ см. Ліворуч $20$ разів на секунду — падає. Праворуч $40$ разів — повертається до верхнього положення й стоїть. Сповільнено вчетверо; унизу кут від вертикалі.",
)
def kapitza(rng):
    fig, axes = plt.subplots(2, 2, figsize=(7.6, 5.2), layout="constrained", height_ratios=(2.3, 1))
    parts = []
    for col, rate, tone in ((0, 20, RUST), (1, 40, BLUE)):
        t, x = P.kapitza_run(0.55, 0.2, 0.01, rate, 3.0, 2.2, 120)
        ax = axes[0, col]
        ax.set(xlim=(-0.26, 0.26), ylim=(-0.25, 0.25))
        ax.set_aspect("equal")
        ax.set_axis_off()
        ax.plot([0, 0], [-0.24, 0.24], color=GREY, lw=1, ls=":")
        rod = ax.plot([], [], color=INK, lw=2.4)[0]
        bob = ax.plot([], [], "o", color=tone, ms=15)[0]
        pivot = ax.plot([], [], "s", color=INK, ms=8)[0]
        ax = axes[1, col]
        ax.plot(t, x, color=tone, lw=1.6)
        ax.axhline(0, color=GREY, lw=1)
        now = ax.axvline(0, color=INK, lw=1)
        ax.set(
            xlim=(0, t[-1]),
            ylim=(-0.8, 6.5) if col == 0 else (-0.65, 0.65),
            xticks=[],
            yticks=[0],
            xlabel="$t$",
        )
        parts.append((t, x, rate, rod, bob, pivot, now))
    n = 176

    def draw(k):
        for t, x, rate, rod, bob, pivot, now in parts:
            j = round((len(t) - 1) * k / (n - 1))
            s = 0.01 * math.cos(TAU * rate * t[j])
            px, py = 0.2 * math.sin(x[j]), s + 0.2 * math.cos(x[j])
            rod.set_data([0, px], [s, py])
            bob.set_data([px], [py])
            pivot.set_data([0], [s])
            now.set_xdata([t[j], t[j]])
        return []

    return FuncAnimation(fig, draw, frames=n)


@figure(
    f"{NODE}-saddle",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Іонна пастка Пауля: потенціал — сідло, яке раз у раз вивертається. З нерухомого сідла кулька скотилася б, а з такого не встигає: $q=0{,}35$, іон кружляє біля центра. Внизу слід на площині.",
)
def saddle(rng):
    a, q = 0.0, 0.35
    t = np.linspace(0, 12 * np.pi, 1201)
    gx = transition(lambda s: np.array([[0, 1.0], [-(a - 2 * q * math.cos(2 * s)), 0]]), t)
    gy = transition(lambda s: np.array([[0, 1.0], [(a - 2 * q * math.cos(2 * s)), 0]]), t)
    x, y = gx @ np.array([0.45, 0.0]), gy @ np.array([0.1, 0.13])
    fig = plt.figure(figsize=(5.8, 4.6))
    ax = fig.add_axes([-0.16, -0.18, 1.32, 1.42], projection="3d", computed_zorder=False)
    u, v = np.meshgrid(np.linspace(-1, 1, 21), np.linspace(-1, 1, 21))
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1.5, 0.8))
    ax.set_box_aspect((1, 1, 0.85), zoom=0.88)
    ax.set_axis_off()
    trail = ax.plot([], [], [], color=RUST, lw=1.2, zorder=1)[0]
    ball = ax.plot([], [], [], "o", color=RUST, ms=10, zorder=9)[0]
    wire = [None]

    def draw(k):
        j = round(1200 * k / 240)
        amp = 0.55 * math.cos(2 * t[j])
        if wire[0] is not None:
            wire[0].remove()
        wire[0] = ax.plot_surface(
            u,
            v,
            amp * (v**2 - u**2),
            color=BLUE,
            alpha=0.45,
            edgecolor=GREY,
            linewidth=0.4,
            zorder=3,
            shade=False,
        )
        px, py = x[j, 0], y[j, 0]
        ball.set_data_3d([px], [py], [amp * (py**2 - px**2) + 0.05])
        trail.set_data_3d(x[: j + 1, 0], y[: j + 1, 0], np.full(j + 1, -1.45))
        ax.view_init(27, -60 + 60 * k / 240)
        return []

    return FuncAnimation(fig, draw, frames=240)


@figure(
    f"{NODE}-spectrometer",
    node=NODE,
    caption="Мас-фільтр. Синій трикутник — параметри, за яких іон утримується за обома осями. За фіксованих напруг усі маси лежать на одному промені з початку координат (точки — маси від $70$ до $180$ через $10$). Промінь майже зачіпає вершину — і крізь прилад проходить одна маса, $100$.",
)
def spectrometer(rng):
    fig, ax = plt.subplots(figsize=(6.6, 3.9), layout="constrained")
    q, a = np.meshgrid(np.linspace(0, 1.05, 420), np.linspace(0, 0.3, 240))
    ax.contourf(q, a, P.ion_kept(a, q).astype(float), levels=[0.5, 1.5], colors=[BLUE], alpha=0.35)
    v = 260.0
    s = np.array([0, 1.05])
    ax.plot(s, 2 * 0.1675 * s, color=INK, lw=1.4)
    masses = np.arange(70, 181, 10)
    pa, pq = P.filter_point(masses, 0.1675 * v, v, 4e-3, 1.5e6)
    hit = masses == 100
    ax.plot(pq[~hit], pa[~hit], "o", color=GREY, ms=7, mec=INK, mew=0.6)
    ax.plot(pq[hit], pa[hit], "o", color=RUST, ms=10)
    ax.set(
        xlim=(0, 1.05),
        ylim=(0, 0.3),
        xlabel="$q\\sim V/m$",
        ylabel="$a\\sim U/m$",
        xticks=[0, 0.706, 0.908],
        xticklabels=["$0$", "$0{,}706$", "$0{,}908$"],
        yticks=[0, 0.237],
        yticklabels=["$0$", "$0{,}237$"],
    )
    return fig


@figure(
    f"{NODE}-focus",
    node=NODE,
    caption="Збиральні (сині) й розсіювальні (іржаві) лінзи однакової сили чергуються. Угорі $L=1{,}5f$: пучок утримано. Унизу $L=2{,}2f$: лінзи засильні, і промені розлітаються.",
)
def focus(rng):
    fig, axes = plt.subplots(2, 1, figsize=(8.8, 4.4), layout="constrained")
    start = np.stack([np.repeat(np.linspace(-0.5, 0.5, 5), 3), np.tile([-0.18, 0, 0.18], 5)])
    for ax, f, top in zip(axes, (1 / 1.5, 1 / 2.2), (2.6, 9), strict=True):
        x = P.beam(1.0, f, 7, start)
        ax.plot(np.arange(15), x, color=GREY, lw=1.1)
        for j in range(15):
            ax.plot(
                [j, j],
                [-0.9 * top, 0.9 * top],
                color=BLUE if j % 2 == 0 else RUST,
                lw=3,
                alpha=0.6,
                solid_capstyle="round",
            )
        ax.set(xlim=(-0.3, 14.3), ylim=(-top, top))
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-pumping",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Як розгойдатися без поштовхів: унизу встаємо (центр мас ближче до осі), у крайніх точках присідаємо. За кожен півцикл розмах множиться на $\\left(\\frac{l_1}{l_2}\\right)^{3/2}$. Праворуч шлях у фазовій площині: дві чверті різних еліпсів.",
)
def pumping(rng):
    r = 1.13
    l1, l2 = 1.0, 1.0 / r
    th, path = 0.16, []
    side = 1.0
    for _ in range(10):
        s = np.linspace(0, np.pi / 2, 12, endpoint=False)
        k1, k2 = l1**1.5, l2**1.5
        path += [(side * th * math.cos(c), -side * th * k1 * math.sin(c), l1) for c in s]
        p = -side * th * k1
        path += [(p / k2 * math.sin(c), p * math.cos(c), l2) for c in s]
        th *= r**1.5
        side = -side
    path = np.array(path)
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.9), layout="constrained")
    ax = axes[0]
    ax.set(xlim=(-0.95, 0.95), ylim=(-1.2, 0.1))
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax.plot([-0.3, 0.3], [0, 0], color=INK, lw=4)
    rope = ax.plot([], [], color=INK, lw=1.4)[0]
    seat = ax.plot([], [], color=INK, lw=4)[0]
    body = ax.plot([], [], "o", color=RUST, ms=13)[0]
    ax = axes[1]
    ax.axhline(0, color=GREY, lw=1)
    ax.axvline(0, color=GREY, lw=1)
    line = ax.plot([], [], color=BLUE, lw=1.8)[0]
    dot = ax.plot([], [], "o", color=RUST, ms=7)[0]
    top = 1.05 * np.abs(path[:, :2]).max()
    ax.set(
        xlim=(-top, top),
        ylim=(-top, top),
        xticks=[],
        yticks=[],
        xlabel="$\\theta$",
        ylabel="$l^2\\dot\\theta$",
    )
    ax.set_aspect("equal")

    def draw(k):
        x, _, length = path[k]
        s, c = math.sin(x), math.cos(x)
        rope.set_data([0, 1.12 * s], [0, -1.12 * c])
        seat.set_data(
            [1.12 * s - 0.08 * c, 1.12 * s + 0.08 * c], [-1.12 * c - 0.08 * s, -1.12 * c + 0.08 * s]
        )
        body.set_data([length * 0.98 * s], [-length * 0.98 * c])
        line.set_data(path[: k + 1, 0], path[: k + 1, 1])
        dot.set_data([path[k, 0]], [path[k, 1]])
        return []

    return FuncAnimation(fig, draw, frames=len(path))


@figure(
    f"{NODE}-flapping",
    node=NODE,
    caption="Мигання основного вузла. Кожен режим сам по собі розбирає черги. Ліворуч сумарна черга, якщо основний міняється щоразу через $1$ (іржава) чи через $3$ (синя) одиниці часу. Праворуч множник за цикл залежно від витримки: безпечно лише правіше $\\tau^*=1{,}62$.",
)
def flapping(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.3), layout="constrained")
    for hold, tone in ((1.0, RUST), (3.0, BLUE)):
        t = np.linspace(0, 18, 3601)
        g = transition(lambda s, h=hold: P.mode(3, int(s // h) % 2), t)
        axes[0].plot(t, (g @ np.array([1.0, 1.0])).sum(axis=1), color=tone, lw=2)
    axes[0].set(
        yscale="log",
        xlim=(0, 18),
        ylim=(1e-3, 300),
        xlabel="$t$",
        xticks=[0, 6, 12, 18],
        yticks=[1e-3, 1, 1e2],
    )
    axes[0].minorticks_off()
    h = np.linspace(0.02, 4, 200)
    v = np.array([P.flap_growth(3, s) for s in h])
    axes[1].plot(h, v, color=INK, lw=2)
    axes[1].fill_between(h, 1, v, where=v > 1, color=RUST, alpha=0.35, lw=0)
    axes[1].axhline(1, color=GREY, lw=1, ls="--")
    axes[1].set(
        xlim=(0, 4),
        ylim=(0, 1.65),
        xticks=[0, P.safe_hold(3), 4],
        xticklabels=["$0$", "$\\tau^*$", "$4$"],
        yticks=[0, 1],
    )
    return fig


@figure(
    f"{NODE}-bands",
    node=NODE,
    caption="Електрон у періодичному ланцюжку бар'єрів — та сама гойдалка, де час замінено координатою. Ліворуч півслід монодромії на одну комірку: дозволені енергії там, де він між $-1$ і $1$. Праворуч дозволені зони й заборонені щілини для різної висоти бар'єрів.",
)
def bands(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.5), layout="constrained")
    k = np.linspace(0.01, 3.4 * np.pi, 1500)
    y = P.crystal_trace(k, 3.0)
    ax = axes[0]
    ax.fill_between(k, -1, 1, where=abs(y) < 1, color=BLUE, alpha=0.3, lw=0)
    ax.plot(k, y, color=INK, lw=2)
    for v in (-1, 1):
        ax.axhline(v, color=GREY, lw=1, ls="--")
    ax.set(
        xlim=(0, k[-1]),
        ylim=(-1.8, 4),
        xticks=[0, np.pi, 2 * np.pi, 3 * np.pi],
        xticklabels=["$0$", "$\\pi$", "$2\\pi$", "$3\\pi$"],
        yticks=[-1, 1],
        xlabel="$\\sqrt{E}$",
    )
    s, e = np.meshgrid(np.linspace(0, 8, 300), np.linspace(0.01, 110, 900))
    ax = axes[1]
    ax.contourf(
        s,
        e,
        (abs(P.crystal_trace(np.sqrt(e), s)) < 1).astype(float),
        levels=[0.5, 1.5],
        colors=[BLUE],
        alpha=0.45,
    )
    ax.axvline(3, color=INK, lw=1, ls=":")
    ax.set(xlabel="висота бар'єрів", ylabel="$E$", xticks=[0, 3, 8], yticks=[0, 50, 100])
    return fig
