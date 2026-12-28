"""Арнольд, §15 — розв'язки ẋ = Ax у просторі, (1 + z/m)ᵐ, ламані Ейлера, порядок множників, три чисельні кроки;
мушля наутилуса, спінова луна, багаторазове розмиття, поворотні позиційні коди."""

from __future__ import annotations

import cmath
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from scipy.linalg import expm

from mathkit.core import exponential_group as G
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.15"
GREY = "#bbbbbb"
PALE = "#cfcaba"
SAND = "#e6dfca"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


@figure(
    f"{NODE}-flow",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Розв'язки $x(t)=e^{tA}x_0$ тривимірного рівняння: у горизонтальній площині згасне обертання, уздовж осі розтяг. Кільце початкових точок (золоте) рухається як одне ціле: $e^{tA}$ — лінійне перетворення, тому кільце весь час лишається еліпсом.",
)
def flow(rng):
    fig = plt.figure(figsize=(5.2, 5.6))
    ax = fig.add_axes([-0.16, -0.14, 1.32, 1.28], projection="3d", computed_zorder=False)
    a = np.array([[-0.22, -1.6, 0], [1.6, -0.22, 0], [0, 0, 0.42]])
    t = np.linspace(0, 6, 241)
    s = np.linspace(0, TAU, 73)
    lean = np.stack([1.2 * np.cos(s), 1.2 * np.sin(s), 0.16 + 0.1 * np.cos(s)])
    steps = np.array([expm(u * a) for u in t])
    for i in range(0, 72, 9):
        ax.plot(*(steps @ lean[:, i]).T, color=BLUE, lw=1.3, alpha=0.75)
    ax.plot([0, 0], [0, 0], [0, 2.6], color=INK, lw=1, ls=":")
    ring = ax.plot([], [], [], color=GOLD, lw=3.4, zorder=5)[0]
    dots = ax.plot([], [], [], "o", color=RUST, ms=6, zorder=6)[0]
    ax.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), zlim=(0, 2.6))
    ax.set_box_aspect((1, 1, 1.25), zoom=0.95)
    ax.set_axis_off()

    def draw(k):
        now = steps[2 * k]
        ring.set_data_3d(*(now @ lean))
        dots.set_data_3d(*(now @ lean[:, :72:9]))
        ax.view_init(18, 30 + 3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-powers",
    node=NODE,
    kind="webp",
    fps=3,
    caption="Друге означення: $e^z=\\lim\\left(1+\\frac zm\\right)^m$ при $z=-0{,}3+\\frac{5\\pi}6i$. Кожне множення на $1+\\frac zm$ — малий поворот із малим розтягом; трикутники подібні. Зі зростанням $m$ ламана лягає на спіраль, а кінець іде до $e^z$ (іржава точка).",
)
def powers(rng):
    fig, ax = plt.subplots(figsize=(5.4, 4.6), layout="constrained")
    z = complex(-0.3, 5 * math.pi / 6)
    t = np.linspace(0, 1, 200)
    w = np.exp(z * t)
    ax.plot(w.real, w.imag, color=PALE, lw=6)
    ax.plot(cmath.exp(z).real, cmath.exp(z).imag, "o", color=RUST, ms=10, zorder=5)
    ax.plot([0, 1], [0, 0], color=GREY, lw=1)
    chain = ax.plot([], [], "-o", color=BLUE, lw=2, ms=4)[0]
    fans = [ax.plot([], [], color=BLUE, lw=0.7, alpha=0.6)[0] for _ in range(80)]
    ax.plot(0, 0, "o", color=INK, ms=6, zorder=5)
    mark = ax.text(0.03, 0.06, "", transform=ax.transAxes, fontsize=13)
    ax.set(xlim=(-2.0, 1.4), ylim=(-0.35, 2.75))
    ax.set_aspect("equal")
    _bare(ax)
    counts = [1, 2, 3, 4, 5, 6, 8, 10, 13, 17, 22, 30, 45, 70, 70, 70]

    def draw(k):
        m = counts[k]
        p = (1 + z / m) ** np.arange(m + 1)
        chain.set_data(p.real, p.imag)
        chain.set_markersize(5 if m < 20 else 2.5)
        for i, fan in enumerate(fans):
            fan.set_data([0, p[i].real], [0, p[i].imag]) if i <= m else fan.set_data([], [])
        mark.set_text(f"$m={m}$")
        return []

    return FuncAnimation(fig, draw, frames=len(counts))


@figure(
    f"{NODE}-polygons",
    node=NODE,
    caption="Ламані Ейлера для $\\ddot x=-x$ за час $2\\pi$. Ліворуч у фазовій площині: крок іде по дотичній, тож кожна ламана розкручується назовні. Праворуч похибка в кінці: удвічі більше кроків — удвічі менша похибка (нахил $-1$).",
)
def polygons(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.9), layout="constrained", width_ratios=(1.1, 1))
    a = np.array([[0.0, 1], [-1, 0]])
    ax = axes[0]
    s = np.linspace(0, TAU, 200)
    ax.plot(np.cos(s), -np.sin(s), color=INK, lw=2.6)
    for n, tone in ((12, RUST), (24, GOLD), (48, GREEN), (192, BLUE)):
        p = G.euler_polygon(a, [1, 0], TAU, n)
        ax.plot(*p.T, "-o" if n < 40 else "-", color=tone, lw=1.6, ms=3.5, label=f"$N={n}$")
    ax.plot(1, 0, "o", color=INK, ms=7, zorder=6)
    ax.set(xlim=(-3.3, 5.6), ylim=(-3.6, 3.6), xlabel="$x$", ylabel="$\\dot x$")
    ax.set_aspect("equal")
    ax.legend(frameon=False, loc="lower right")
    _bare(ax)
    n = 2 ** np.arange(4, 15)
    err = [np.linalg.norm(G.compound(G.explicit(a), TAU, int(q)) @ [1, 0] - [1, 0]) for q in n]
    axes[1].loglog(n, err, "o-", color=BLUE, lw=1.6, ms=5)
    axes[1].loglog(n, TAU**2 / 2 / n, color=GREY, lw=1.4, ls="--")
    axes[1].set(xlabel="$N$", ylabel="похибка", xticks=[1e2, 1e3, 1e4], yticks=[1e-2, 1])
    axes[1].minorticks_off()
    return fig


@figure(
    f"{NODE}-order",
    node=NODE,
    caption="$A=\\begin{pmatrix}0&1\\\\0&0\\end{pmatrix}$ (зсув уздовж $x_1$) і $B=A^\\top$ (зсув уздовж $x_2$). Квадрат після $e^Ae^B$, після $e^Be^A$ і після $e^{A+B}$ — три різні паралелограми. Площа в усіх однакова, бо сліди $A$ й $B$ нульові (§16).",
)
def order(rng):
    fig, axes = plt.subplots(
        1, 3, figsize=(8.8, 3.1), layout="constrained", sharex=True, sharey=True
    )
    a = np.array([[0.0, 1], [0, 0]])
    square = np.array([[0, 1, 1, 0, 0], [0, 0, 1, 1, 0]], dtype=float)
    cases = (
        (expm(a) @ expm(a.T), "$e^Ae^B$", BLUE),
        (expm(a.T) @ expm(a), "$e^Be^A$", GREEN),
        (expm(a + a.T), "$e^{A+B}$", RUST),
    )
    for ax, (m, name, tone) in zip(axes, cases, strict=True):
        ax.plot(*square, color=GREY, lw=1.6)
        ax.fill(*(m @ square), color=tone, alpha=0.22)
        ax.plot(*(m @ square), color=tone, lw=2.2)
        ax.set(xlim=(-0.2, 3.2), ylim=(-0.2, 3.2), xlabel=name)
        ax.set_aspect("equal")
        _bare(ax)
    return fig


@figure(
    f"{NODE}-schemes",
    node=NODE,
    caption="Коливання, пораховане з кроком $h=0{,}25$ трьома способами: $E+hA$ розкручується, $(E-hA)^{-1}$ скручується, $(E-\\frac h2A)^{-1}(E+\\frac h2A)$ лишається на колі. Усі три при $h\\to0$ дають $e^{tA}$.",
)
def schemes(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.8, 3.1), layout="constrained")
    a = np.array([[0.0, 1], [-1, 0]])
    h, n = 0.25, 50
    s = np.linspace(0, TAU, 200)
    for ax, scheme, tone, name in zip(
        axes,
        (G.explicit, G.implicit, G.midpoint),
        (RUST, BLUE, GREEN),
        ("явний", "неявний", "середня точка"),
        strict=True,
    ):
        step = scheme(a)(h)
        p = [np.array([0.85, 0.0])]
        for _ in range(n):
            p.append(step @ p[-1])
        p = np.array(p)
        ax.plot(0.85 * np.cos(s), 0.85 * np.sin(s), color=GREY, lw=3)
        ax.plot(*p.T, "-o", color=tone, lw=1.2, ms=3)
        ax.plot(0.85, 0, "o", color=INK, ms=6, zorder=5)
        ax.set(xlim=(-2.4, 2.4), ylim=(-2.2, 2.2), xlabel=name)
        ax.set_aspect("equal")
        _bare(ax)
    return fig


@figure(
    f"{NODE}-shell",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Мушля наутилуса: $r=e^{b\\theta}$, утричі більша за кожен оберт. Чи вона обертається, чи збільшується? Сказати неможливо: для такої спіралі поворот на $\\varphi$ і розтяг у $e^{-b\\varphi}$ раз — одне й те саме. Тому равлик росте, не змінюючи форми.",
)
def shell(rng):
    fig, ax = plt.subplots(figsize=(5.0, 5.0), layout="constrained")
    b = G.spiral_growth(3)
    th = np.linspace(-6 * TAU, 0, 2400)
    wall = np.exp((b + 1j) * th)
    inner = np.exp((b + 1j) * (th - TAU))
    curve = ax.plot([], [], color=INK, lw=2.4, zorder=4)[0]
    body = ax.fill([0, 1, 1], [0, 0, 1], color=GOLD, alpha=0.22, lw=0)[0]
    count = 18 * 5
    septa = [ax.plot([], [], color=RUST, lw=1.5, zorder=3)[0] for _ in range(count)]
    q = np.linspace(0, 1, 25)
    ax.set(xlim=(-1.02, 1.02), ylim=(-1.02, 1.02))
    ax.set_aspect("equal")
    ax.set_axis_off()
    whole = np.concatenate([wall, inner[::-1]])

    def draw(k):
        turn = TAU * k / 100
        w = 5.2 * np.exp(1j * turn)
        zoomed = w * wall
        curve.set_data(zoomed.real, zoomed.imag)
        p = w * whole
        body.set_xy(np.stack([p.real, p.imag], 1))
        for i, line in enumerate(septa):
            a = -TAU * i / 18
            # перегородка від внутрішнього витка до зовнішнього, вигнута назад
            r = np.exp(b * (a - TAU)) ** (1 - q) * np.exp(b * a) ** q
            p = w * r * np.exp(1j * (a - 0.42 * np.sin(np.pi * q)))
            line.set_data(p.real, p.imag)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-echo",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Спінова луна. Стрілки — намагніченості в різних місцях зразка; кожна крутиться зі своєю швидкістю $\\delta$, і віяло розходиться: сигнал (довжина суми, синя крива) зникає. У момент $\\tau=60$ мс імпульс відбиває площину. Швидкі опиняються позаду й наздоганяють: у момент $2\\tau$ сигнал повертається. Іржава крива $e^{-t/T_2}$ — те, що втрачено справді.",
)
def echo(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.9), layout="constrained", width_ratios=(1, 1.5))
    tau, t2 = 60.0, 100.0
    show = np.linspace(-0.055, 0.055, 15)
    cloud = rng.normal(0, 0.035, 6000)
    ax = axes[0]
    s = np.linspace(0, TAU, 200)
    ax.plot(np.cos(s), np.sin(s), color=PALE, lw=1.4)
    tones = [plt.cm.coolwarm(0.05 + 0.9 * i / 14) for i in range(15)]
    rays = [ax.plot([], [], color=c, lw=2)[0] for c in tones]
    total = ax.plot([], [], color=INK, lw=5, solid_capstyle="round", zorder=5)[0]
    ax.set(xlim=(-1.08, 1.08), ylim=(-1.08, 1.08))
    ax.set_aspect("equal")
    ax.set_axis_off()
    t = np.linspace(0, 170, 511)
    y = G.echo_signal(t, tau, cloud, t2)
    ax = axes[1]
    ax.plot(t, np.exp(-t / t2), color=RUST, lw=1.6, ls="--")
    ax.plot(t, y, color=PALE, lw=2)
    past = ax.plot([], [], color=BLUE, lw=2.6)[0]
    ax.axvline(tau, color=GREY, lw=1, ls=":")
    ax.axvline(2 * tau, color=GREY, lw=1, ls=":")
    ax.set(
        xlim=(0, 170),
        ylim=(0, 1.05),
        xticks=[0, tau, 2 * tau],
        xticklabels=["$0$", "$\\tau$", "$2\\tau$"],
        yticks=[0, 1],
        ylabel="сигнал",
    )

    def draw(k):
        u = min(1.36 * k, 169.9)
        phase = show * u if u < tau else show * (u - 2 * tau)
        size = math.exp(-u / t2)
        for ray, p in zip(rays, phase, strict=True):
            ray.set_data([0, size * math.sin(p)], [0, size * math.cos(p)])
        z = float(G.echo_signal(np.array(u), tau, cloud, t2))
        total.set_data([0, 0], [0, z])
        n = int(np.searchsorted(t, u)) + 1
        past.set_data(t[:n], y[:n])
        return []

    return FuncAnimation(fig, draw, frames=125)


@figure(
    f"{NODE}-blur",
    node=NODE,
    caption="Повторюємо слабке розмиття $\\left(\\frac14,\\frac12,\\frac14\\right)$: після $1$, $5$ і $50$ проходів ядро вже не відрізнити від кривої Гаусса. Праворуч дешевий спосіб: одне «коробкове» розмиття шириною $10$ (сіре), два (зелене), три (синє) — і гауссова крива з тим самим $\\sigma$ (іржавий пунктир).",
)
def blur(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.5), layout="constrained")
    ax = axes[0]
    base = np.array([1, 2, 1]) / 4
    for m, tone in ((1, GREY), (5, GREEN), (50, BLUE)):
        k = G.repeated(base, m)
        n = np.arange(len(k)) - m
        ax.plot(n, k, "o-", color=tone, ms=3.5, lw=1.2, label=f"$m={m}$")
    x = np.linspace(-18, 18, 300)
    ax.plot(
        x, np.exp(-(x**2) / 50) / math.sqrt(50 * math.pi), color=RUST, lw=1.4, ls="--", zorder=5
    )
    ax.set(xlim=(-18, 18), ylim=(0, 0.52), yticks=[], xlabel="пікселі")
    ax.legend(frameon=False)
    ax = axes[1]
    box = np.ones(10) / 10
    for m, tone in ((1, GREY), (2, GREEN), (3, BLUE)):
        k = G.repeated(box, m)
        n = np.arange(len(k)) - (len(k) - 1) / 2
        ax.plot(
            np.concatenate([[n[0] - 1], n, [n[-1] + 1]]),
            np.concatenate([[0], k, [0]]),
            "-",
            color=tone,
            lw=2,
            drawstyle="steps-mid" if m == 1 else "default",
        )
    s2 = 99 / 4
    ax.plot(
        x, np.exp(-(x**2) / 2 / s2) / math.sqrt(TAU * s2), color=RUST, lw=1.6, ls="--", zorder=5
    )
    ax.set(xlim=(-18, 18), ylim=(0, 0.112), yticks=[], xlabel="пікселі")
    return fig


@figure(
    f"{NODE}-rotary",
    node=NODE,
    caption="Ліворуч кути $\\theta_jt$ по модулю оберту для $32$ пар координат і перших $256$ позицій: від секундної стрілки до майже нерухомої. Праворуч скалярні добутки $\\langle P_mq,P_nk\\rangle$ для двох випадкових векторів: сталі вздовж діагоналей, тобто залежать лише від $n-m$.",
)
def rotary(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.7), layout="constrained", width_ratios=(1.6, 1))
    rates = G.rotary_rates(64)
    pos = np.arange(256)
    axes[0].imshow(
        np.cos(np.outer(rates, pos)),
        aspect="auto",
        cmap="RdBu",
        vmin=-1.2,
        vmax=1.2,
        interpolation="nearest",
        rasterized=True,
    )
    axes[0].set(
        xlabel="позиція $t$",
        ylabel="пара $j$",
        xticks=[0, 64, 128, 192, 255],
        yticks=[0, 8, 16, 24, 31],
    )
    q, k = rng.normal(size=(2, 64))
    n = np.arange(48)
    left = np.array([G.rotary(q, i, rates) for i in n])
    right = np.array([G.rotary(k, i, rates) for i in n])
    m = left @ right.T
    axes[1].imshow(
        m,
        cmap="RdBu",
        vmin=-np.abs(m).max(),
        vmax=np.abs(m).max(),
        interpolation="nearest",
        rasterized=True,
    )
    axes[1].set(xlabel="$n$", ylabel="$m$", xticks=[0, 47], yticks=[0, 47])
    return fig
