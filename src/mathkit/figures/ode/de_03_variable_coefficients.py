"""Арнольд, §27 — трубка розв'язків, оманливе заморожування, кут Штурма, порівняння, власні коливання;
рівні аміаку, лінза у фазовій площині, відмови сплесками, маятник, що коротшає."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from mathkit.core import variable_coefficients as V
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.27"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


@figure(
    f"{NODE}-tube",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Розширений фазовий простір гойдалки $\\ddot x+q(t)x=0$: час іде вздовж трубки. Коло початкових умов переходить в еліпси: їх розтягує, повертає, але площа не змінюється, бо слід матриці нульовий. Тому всі розв'язки разом до нуля прямувати не можуть.",
)
def tube(rng):
    t = np.linspace(0, 9, 541)
    g = V.transition(V.swing(lambda s: 1 + 0.75 * math.sin(1.3 * s)), t)
    a = np.linspace(0, TAU, 61)
    ring = 0.55 * np.stack([np.cos(a), np.sin(a)])
    pts = np.einsum("tij,jk->tik", g, ring)
    fig = plt.figure(figsize=(7.6, 4.0))
    ax = fig.add_axes([-0.12, -0.36, 1.24, 1.72], projection="3d", computed_zorder=False)
    rings = [np.stack([np.full(61, t[j]), pts[j, 0], pts[j, 1]], 1) for j in range(0, 541, 15)]
    lines = [np.stack([t, pts[:, 0, k], pts[:, 1, k]], 1) for k in range(0, 60, 5)]
    ax.add_collection3d(Line3DCollection(rings, colors=GREY, linewidths=0.8))
    ax.add_collection3d(Line3DCollection(lines, colors=BLUE, linewidths=0.8, alpha=0.55))
    ax.plot([0, 9.6], [0, 0], [0, 0], color=INK, lw=1)
    front = ax.plot([], [], [], color=RUST, lw=2.6, zorder=6)[0]
    ax.set(xlim=(0, 9), ylim=(-1.7, 1.7), zlim=(-1.7, 1.7))
    ax.set_box_aspect((2.6, 1, 1), zoom=1.25)
    ax.set_axis_off()

    def draw(k):
        j = round(540 * (0.5 - 0.5 * math.cos(TAU * k / 120)))
        front.set_data_3d(np.full(61, t[j]), pts[j, 0], pts[j, 1])
        ax.view_init(20, -62 + 26 * math.sin(TAU * k / 120))
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-trap",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Оманливе заморожування. У кожну окрему мить поле (стрілки) — стійкий фокус з числами $\\frac{-1\\pm i\\sqrt7}4$. Але картина обертається, і точка раз у раз потрапляє туди, де поле її виштовхує: справжній розв'язок росте як $e^{t/2}$.",
)
def trap(rng):
    fig, ax = plt.subplots(figsize=(4.8, 4.8), layout="constrained")
    gx, gy = np.meshgrid(np.linspace(-1, 1, 13), np.linspace(-1, 1, 13))
    p = np.stack([gx.ravel(), gy.ravel()])
    arrows = ax.quiver(gx, gy, gx, gy, color=GREY, angles="xy", scale=26, width=0.005)
    t = np.linspace(0, 3 * np.pi, 601)
    x = 0.0085 * np.exp(t / 2) * np.stack([-np.cos(t), np.sin(t)])
    line = ax.plot([], [], color=RUST, lw=2.2)[0]
    dot = ax.plot([], [], "o", color=INK, ms=7)[0]
    ghost = ax.plot([], [], color=BLUE, lw=1.4, ls="--")[0]
    ax.set(xlim=(-1.08, 1.08), ylim=(-1.08, 1.08))
    ax.set_aspect("equal")
    ax.set_axis_off()
    s = np.linspace(0, 12, 200)

    def draw(k):
        j = 5 * k
        a = V.frozen_trap(t[j])
        f = a @ p
        arrows.set_UVC(f[0].reshape(gx.shape), f[1].reshape(gx.shape))
        line.set_data(x[0, : j + 1], x[1, : j + 1])
        dot.set_data(x[0, j : j + 1], x[1, j : j + 1])
        w, v = np.linalg.eig(a)
        c = np.linalg.solve(v, x[:, j].astype(complex))
        path = (v @ (c[:, None] * np.exp(np.outer(w, s)))).real
        ghost.set_data(*path)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-chase",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чому нулі чергуються. Ліворуч фазова площина $(x,\\dot x)$: два розв'язки того самого рівняння. Вісь $x=0$ обидва перетинають лише за годинниковою стрілкою, а обігнати один одного не можуть (вектори незалежні). Праворуч їхні графіки: між двома нулями синього — рівно один нуль іржавого.",
)
def chase(rng):
    t = np.linspace(0, 12, 961)

    def q(s):
        return 1.6 + np.sin(1.1 * s) + 0.4 * np.sin(2.7 * s)

    g = V.transition(V.swing(q), t)
    runs = [g @ np.array(v) for v in ([0, 1.0], [0.75, 0.2])]
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.4), layout="constrained", width_ratios=(1, 1.7))
    ax = axes[0]
    ax.axvline(0, color=INK, lw=1.2)
    ax.axhline(0, color=GREY, lw=1)
    top = max(np.abs(r).max() for r in runs) * 1.08
    ax.set(
        xlim=(-top, top), ylim=(-top, top), xticks=[], yticks=[], xlabel="$x$", ylabel="$\\dot x$"
    )
    ax.set_aspect("equal")
    parts = []
    for r, tone in zip(runs, (BLUE, RUST), strict=True):
        ray = ax.plot([], [], color=tone, lw=2.2)[0]
        dot = ax.plot([], [], "o", color=tone, ms=7)[0]
        curve = axes[1].plot([], [], color=tone, lw=2)[0]
        null = axes[1].plot([], [], "o", color=tone, ms=6)[0]
        z = np.flatnonzero(np.diff(np.sign(r[:, 0])) != 0)
        parts.append((r, ray, dot, curve, null, z))
    axes[1].axhline(0, color=INK, lw=1.2)
    axes[1].set(
        xlim=(0, 12),
        ylim=(
            -1.1 * max(np.abs(r[:, 0]).max() for r in runs),
            1.1 * max(np.abs(r[:, 0]).max() for r in runs),
        ),
        xticks=[],
        yticks=[],
        xlabel="$t$",
    )

    def draw(k):
        j = min(960, 8 * k)
        for r, ray, dot, curve, null, z in parts:
            ray.set_data([0, r[j, 0]], [0, r[j, 1]])
            dot.set_data(r[j : j + 1, 0], r[j : j + 1, 1])
            curve.set_data(t[: j + 1], r[: j + 1, 0])
            seen = z[z <= j]
            null.set_data(t[seen], 0 * seen)
        return []

    return FuncAnimation(fig, draw, frames=121)


@figure(
    f"{NODE}-string",
    node=NODE,
    caption="Струна з неоднорідністю (сіра крива — $-q$). Ліворуч кут $\\varphi(l,\\lambda)$ у частках $\\pi$: він росте з $\\lambda$ і щоразу, перетинаючи ціле число, дає власне значення. Праворуч перші чотири власні функції: $k$-та має рівно $k-1$ нуль усередині.",
)
def string(rng):
    t = np.linspace(0, 1, 401)

    def q(s):
        return -60 * np.exp(-(((s - 0.35) / 0.09) ** 2))

    lam = V.eigenvalues(q, t, 4, -10, 400)
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.5), layout="constrained")
    e = np.linspace(-40, 230, 300)
    phi = V.sturm_angle(lambda s: q(s) + e, t)[-1] / np.pi
    axes[0].plot(e, phi, color=BLUE, lw=2.2)
    for k, value in enumerate(lam, 1):
        axes[0].plot([e[0], value, value], [k, k, 0], color=GREY, lw=1, ls="--")
        axes[0].plot(value, k, "o", color=RUST, ms=6)
    axes[0].set(
        xlim=(e[0], e[-1]),
        ylim=(0, 4.6),
        yticks=[1, 2, 3, 4],
        xticks=lam,
        xticklabels=[f"$\\lambda_{k}$" for k in range(1, 5)],
        ylabel="$\\varphi/\\pi$",
    )
    axes[1].fill_between(t, 0.4, 0.4 - q(t) / 60 * 0.7, color=PALE, alpha=0.8, lw=0)
    for k, value in enumerate(lam, 1):
        x = V.solution(lambda s, v=value: q(s) + v, t)[:, 0]
        axes[1].axhline(k, color=GREY, lw=0.8)
        axes[1].plot(
            t, k + 0.42 * x / np.abs(x).max(), color=(BLUE, RUST, GREEN, PURPLE)[k - 1], lw=2
        )
    axes[1].set(
        xlim=(0, 1),
        ylim=(0.35, 4.6),
        xticks=[0, 1],
        xticklabels=["$0$", "$l$"],
        yticks=[1, 2, 3, 4],
    )
    return fig


@figure(
    f"{NODE}-ammonia",
    node=NODE,
    caption="Молекула аміаку: атом азоту по один чи по другий бік від площини водню. Ліворуч яма $U=20(x^2-1)^2$, рівні й перші дві функції: одна без нуля, друга з одним. Рівні ходять парами, але ніколи не збігаються. Праворуч відстань у парі спадає експоненційно з висотою бар'єра.",
)
def ammonia(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.5), layout="constrained", width_ratios=(1.4, 1))
    u = V.double_well(20)
    e = V.well_levels(20, steps=800)
    x = np.linspace(-2, 2, 801)
    ax = axes[0]
    ax.plot(x, u(x), color=GREY, lw=2)
    for v in e:
        ax.axhline(v, color=PALE, lw=1.2)
    half = np.linspace(-2, 0, 401)
    for v, sign, tone in ((e[0], 1, BLUE), (e[1], -1, RUST)):
        s = V.solution(lambda r, v=v: v - u(r), half, 0.0, 1.0)[:, 0]
        full = np.concatenate([s, sign * s[-2::-1]])
        ax.plot(x, v + 6 * full / np.abs(full).max(), color=tone, lw=2)
    ax.set(xlim=(-2, 2), ylim=(0, 32), xticks=[0], yticks=[])
    b = np.array([8, 12, 16, 20, 25, 30])
    gap = [float(np.diff(V.well_levels(v, 2, steps=600))[0]) for v in b]
    axes[1].plot(b, gap, "o-", color=RUST, lw=2)
    axes[1].set(
        yscale="log",
        xlabel="висота бар'єра",
        ylabel="$E_2-E_1$",
        xticks=[10, 20, 30],
        yticks=[0.1, 1],
        yticklabels=["$0{,}1$", "$1$"],
    )
    axes[1].minorticks_off()
    return fig


@figure(
    f"{NODE}-lens",
    node=NODE,
    caption="Лінза не може «стиснути» світло. Угорі промені від краю й центра Сонця (кут перебільшено). Унизу те саме світло у фазовій площині (місце, кут): широкий низький прямокутник скошується лінзою і прольотом у вузький високий. Площа та сама, тож менша пляма — це більший розкид кутів.",
)
def lens(rng):
    fig, axes = plt.subplots(
        2, 3, figsize=(8.8, 4.6), layout="constrained", height_ratios=(1.15, 1)
    )
    gs = axes[0, 0].get_gridspec()
    for a in axes[0]:
        a.remove()
    ax = fig.add_subplot(gs[0, :])
    f, r, th = 1.0, 0.5, 0.12
    for angle, tone in ((-th, BLUE), (0, GOLD), (th, RUST)):
        for y in np.linspace(-r, r, 7):
            ax.plot([-1.1, 0], [y - 1.1 * angle, y], color=tone, lw=0.9)
            ax.plot([0, f], [y, y + f * (angle - y / f)], color=tone, lw=0.9)
    s = np.linspace(-r * 1.1, r * 1.1, 50)
    bulge = 0.06 * (1 - (s / (r * 1.1)) ** 2)
    ax.fill_betweenx(s, -bulge, bulge, color=PALE)
    ax.plot([f, f], [-th * f, th * f], color=INK, lw=4)
    ax.set(xlim=(-1.1, 1.25), ylim=(-0.75, 0.75))
    ax.set_aspect("equal")
    ax.set_axis_off()
    box = np.array([[-r, r, r, -r], [-th, -th, th, th]])
    after = np.array([[1, 0], [-1 / f, 1]]) @ box
    spot = np.array([[1, f], [0, 1]]) @ after
    for ax, q, tone in zip(axes[1], (box, after, spot), (BLUE, GREEN, RUST), strict=True):
        ax.axhline(0, color=GREY, lw=1)
        ax.axvline(0, color=GREY, lw=1)
        ax.fill(*q, color=tone, alpha=0.75, lw=0)
        ax.set(
            xlim=(-0.7, 0.7), ylim=(-0.7, 0.7), xticks=[], yticks=[], xlabel="місце", ylabel="кут"
        )
        ax.set_aspect("equal")
    return fig


@figure(
    f"{NODE}-replicas",
    node=NODE,
    caption="Три копії даних, та сама середня частота відмов. Ліворуч ймовірність втратити все за $90$ діб: відмови рівномірні (синій) і зібрані в одну погану добу на місяць (іржавий). Праворуч два тижні зблизька: ймовірність, що втрачено дві копії з трьох.",
)
def replicas(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.2), layout="constrained")
    t = np.linspace(0, 2160, 4321)
    for fail, tone in ((lambda s: 1e-3, BLUE), (V.burst(1e-3, 0.9, 1 / 30, 720.0), RUST)):
        g = V.transition(V.replica_rates(fail, 0.1), t)
        axes[0].plot(t / 24, np.maximum(g[:, 3, 0], 1e-7), color=tone, lw=2.2)
        axes[1].plot(t / 24, np.maximum(g[:, 2, 0], 1e-7), color=tone, lw=2.2)
    axes[0].set(yscale="log", xlim=(0, 90), ylim=(1e-6, 0.5), xlabel="доби", xticks=[0, 30, 60, 90])
    axes[1].set(yscale="log", xlim=(27, 41), ylim=(1e-5, 0.3), xlabel="доби", xticks=[30, 35, 40])
    return fig


@figure(
    f"{NODE}-shorten",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Маятник, який повільно підтягують. Частота росте вдвічі, розмах спадає, а площа фазового еліпса $2\\pi\\frac E\\omega$ — стала: енергія росте рівно настільки, наскільки частота. Унизу $E$ (іржава) і $\\frac E\\omega$ (синя).",
)
def shorten(rng):
    ratio, dur = 2.0, 40.0
    t, w, g = V.slow_pendulum(ratio, dur, 20)
    x = g @ np.array([1.0, 0.0])
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.6), layout="constrained", width_ratios=(1, 1.6))
    ax = axes[0]
    ax.set(xlim=(-0.8, 0.8), ylim=(-1.15, 0.12))
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax.plot([-0.25, 0.25], [0, 0], color=INK, lw=4)
    rope = ax.plot([], [], color=INK, lw=1.4)[0]
    bob = ax.plot([], [], "o", color=BLUE, ms=14)[0]
    ax = axes[1]
    act = V.action(x[:, 0], x[:, 1], w)
    ax.plot(t, x[:, 0] * 0.4, color=GREY, lw=0.8)
    ax.plot(t, act * w * 2, color=RUST, lw=2)
    ax.plot(t, act * 2, color=BLUE, lw=2)
    now = ax.axvline(t[0], color=INK, lw=1)
    ax.set(xlim=(t[0], t[-1]), ylim=(-0.5, 2.3), xticks=[], yticks=[0, 1, 2], xlabel="$t$")
    n = 160

    def draw(k):
        j = round((len(t) - 1) * k / (n - 1))
        length = 1 / w[j] ** 2
        a = math.asin(0.22 * x[j, 0] / length)
        rope.set_data([0, length * math.sin(a)], [0, -length * math.cos(a)])
        bob.set_data([length * math.sin(a)], [-length * math.cos(a)])
        now.set_xdata([t[j], t[j]])
        return []

    return FuncAnimation(fig, draw, frames=n)
