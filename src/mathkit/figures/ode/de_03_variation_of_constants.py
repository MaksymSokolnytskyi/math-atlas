"""Арнольд, §29 — випрямлення потоком, дрейф «сталих», сума поштовхів; землетрус, перигелій, рейтинг, годинник."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import variation_of_constants as C
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.29"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


@figure(
    f"{NODE}-straighten",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Розширений фазовий простір. Сірі гвинти — розв'язки однорідного рівняння $\\ddot x+x=0$; у координатах $(t,c)$ вони розкручуються в прямі. Іржава крива — розв'язок з силою: у нових координатах видно лише те, що зробила сила.",
)
def straighten(rng):
    t = np.linspace(0, 14, 421)
    g = C.rotation(1.0, t)
    f = np.stack([0 * t, 0.35 * np.exp(-(((t - 5) / 1.4) ** 2)) + 0.12 * np.sin(0.3 * t)], 1)
    c = C.constants(g, f, t, [0.35, 0.0])
    a = np.arange(8) * TAU / 8
    seeds = 0.9 * np.stack([np.cos(a), np.sin(a)], 1)
    fig = plt.figure(figsize=(7.6, 4.0))
    ax = fig.add_axes([-0.12, -0.36, 1.24, 1.72], projection="3d", computed_zorder=False)
    helices = [ax.plot([], [], [], color=GREY, lw=1.0)[0] for _ in seeds]
    main = ax.plot([], [], [], color=RUST, lw=2.8, zorder=5)[0]
    ax.plot([0, 15], [0, 0], [0, 0], color=INK, lw=1)
    ax.set(xlim=(0, 14), ylim=(-1.3, 1.3), zlim=(-1.3, 1.3))
    ax.set_box_aspect((2.6, 1, 1), zoom=1.2)
    ax.set_axis_off()

    def draw(k):
        s = 0.5 + 0.5 * math.cos(TAU * k / 150)
        s = min(1.0, max(0.0, 1.3 * s - 0.15))
        turn = C.rotation(1.0, s * t)
        for line, seed in zip(helices, seeds, strict=True):
            p = turn @ seed
            line.set_data_3d(t, p[:, 0], p[:, 1])
        p = np.einsum("tij,tj->ti", turn, c)
        main.set_data_3d(t, p[:, 0], p[:, 1])
        ax.view_init(20, -62 + 18 * math.sin(TAU * k / 150))
        return []

    return FuncAnimation(fig, draw, frames=150)


@figure(
    f"{NODE}-drift",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рівняння $\\ddot x+x=f(t)$. Ліворуч точка $(x,\\dot x)$ кружляє (синя), і її «стала» $c$ (іржава) видна, якщо обертатися разом з нею. Праворуч: доки сили немає, $c$ стоїть; три поштовхи — три кроки.",
)
def drift(rng):
    t = np.linspace(0, 26, 1041)
    f = sum(
        h * np.exp(-(((t - m) / 0.25) ** 2)) for h, m in ((1.3, 5.0), (-1.1, 12.0), (1.5, 18.6))
    )
    force = np.stack([0 * t, f], 1)
    g = C.rotation(1.0, t)
    c = C.constants(g, force, t, [0.8, 0.0])
    x = np.einsum("tij,tj->ti", g, c)
    top = 1.1 * np.abs(x).max()
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.9), layout="constrained", width_ratios=(1, 1.45))
    ax = axes[0]
    ax.axhline(0, color=GREY, lw=1)
    ax.axvline(0, color=GREY, lw=1)
    tail = ax.plot([], [], color=BLUE, lw=1.4)[0]
    dot = ax.plot([], [], "o", color=BLUE, ms=8)[0]
    trace = ax.plot([], [], color=RUST, lw=2)[0]
    still = ax.plot([], [], "o", color=RUST, ms=8)[0]
    ax.set(
        xlim=(-top, top), ylim=(-top, top), xticks=[], yticks=[], xlabel="$x$", ylabel="$\\dot x$"
    )
    ax.set_aspect("equal")
    ax = axes[1]
    ax.fill_between(t, 0, f / 1.5, color=PALE, lw=0)
    ax.plot(t, 3.2 + x[:, 0] / top, color=BLUE, lw=1.6)
    ax.plot(t, 5.6 + c[:, 0] / top, color=RUST, lw=2)
    ax.plot(t, 5.6 + c[:, 1] / top, color=RUST, lw=2, ls="--")
    now = ax.axvline(0, color=INK, lw=1)
    ax.set(
        xlim=(0, 26),
        ylim=(-1, 6.8),
        xticks=[],
        yticks=[0, 3.2, 5.6],
        yticklabels=["$f$", "$x$", "$c_1,c_2$"],
        xlabel="$t$",
    )

    def draw(k):
        j = round(1040 * k / 199)
        lo = max(0, j - 180)
        tail.set_data(x[lo : j + 1, 0], x[lo : j + 1, 1])
        dot.set_data([x[j, 0]], [x[j, 1]])
        trace.set_data(c[: j + 1, 0], c[: j + 1, 1])
        still.set_data([c[j, 0]], [c[j, 1]])
        now.set_xdata([t[j], t[j]])
        return []

    return FuncAnimation(fig, draw, frames=200)


@figure(
    f"{NODE}-impulses",
    node=NODE,
    caption="Той самий інтеграл інакше: силу розрізали на короткі поштовхи; кожен запускає власне коливання $\\frac{\\sin\\omega(t-\\tau)}{\\omega}$ (сірі), а їх сума — розв'язок (іржава).",
)
def impulses(rng):
    t = np.linspace(0, 16, 1601)
    f = np.where((t > 1) & (t < 7), np.sin((t - 1) * np.pi / 6) ** 2, 0)
    fig, ax = plt.subplots(figsize=(7.6, 3.6), layout="constrained")
    x = np.zeros_like(t)
    for m in np.arange(1.25, 7, 0.5):
        h = np.interp(m, t, f) * 0.5
        part = np.where(t > m, h * np.sin(1.3 * (t - m)) / 1.3, 0)
        x += part
        ax.bar(m, h * 1.6, 0.42, bottom=-2.4, color=BLUE, alpha=0.6)
        ax.plot(t, part, color=GREY, lw=1)
    ax.plot(t, x, color=RUST, lw=2.6)
    ax.axhline(-2.4, color=INK, lw=1)
    ax.set(
        xlim=(0, 16),
        ylim=(-2.45, 1.7),
        xticks=[],
        yticks=[-2, 0],
        yticklabels=["$f$", "$x$"],
        xlabel="$t$",
    )
    return fig


@figure(
    f"{NODE}-quake",
    node=NODE,
    caption="Угорі прискорення ґрунту й відгук трьох будинків із власними періодами $0{,}1$, $0{,}5$ і $3$ с. Унизу спектр відгуку: найбільше прискорення даху залежно від періоду при затуханні $2$, $5$ і $20\\%$. Пунктир — прискорення ґрунту. Будинок на м'яких опорах (праворуч) землетрусу майже не чує.",
)
def quake(rng):
    t = np.linspace(0, 30, 6001)
    ground = C.quake(t)
    fig, axes = plt.subplots(2, 1, figsize=(8.6, 5.4), layout="constrained")
    ax = axes[0]
    ax.plot(t, ground, color=GREY, lw=1)
    for k, (p, tone) in enumerate(((0.1, GREEN), (0.5, RUST), (3.0, BLUE)), 1):
        acc = (TAU / p) ** 2 * C.building(p, 0.05, t, ground)
        ax.plot(t, acc - 10 * k, color=tone, lw=1.1)
    ax.set(
        xlim=(0, 20),
        ylim=(-33, 4),
        xticks=[0, 10, 20],
        yticks=[0, -10, -20, -30],
        yticklabels=["ґрунт", "$0{,}1$ с", "$0{,}5$ с", "$3$ с"],
    )
    ax = axes[1]
    p = np.geomspace(0.05, 4, 160)
    for z, tone in ((0.02, RUST), (0.05, INK), (0.2, BLUE)):
        ax.plot(p, C.spectrum(p, z, t, ground), color=tone, lw=2)
    ax.axhline(np.abs(ground).max(), color=GREY, lw=1.2, ls="--")
    ax.set(
        xlim=(0.05, 4),
        ylim=(0, 13),
        xticks=[0.1, 0.5, 1, 2, 3, 4],
        xticklabels=["$0{,}1$", "$0{,}5$", "$1$", "$2$", "$3$", "$4$"],
        yticks=[0, 5, 10],
        xlabel="власний період, с",
        ylabel="м/с$^2$",
    )
    return fig


@figure(
    f"{NODE}-perihelion",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Орбіта з малою добавкою до тяжіння (збільшено в сотні тисяч разів). Щомиті планета рухається «своїм» еліпсом (сірий), але його сталі повільно пливуть: перигелій (іржава стрілка) повертається. Праворуч шлях точки $(c_1,c_2)$: довжина — ексцентриситет — майже не змінюється, кут росте.",
)
def perihelion(rng):
    small, e = 0.045, 0.45
    phi, u, du = C.orbit(small, e, 7, 2100)
    c1, c2 = C.elements(phi, u, du)
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.4), layout="constrained", width_ratios=(1.35, 1))
    ax = axes[0]
    x, y = np.cos(phi) / u, np.sin(phi) / u
    ax.plot(0, 0, "o", color=GOLD, ms=14)
    ell = ax.plot([], [], color=GREY, lw=1.4)[0]
    path = ax.plot([], [], color=BLUE, lw=1.2)[0]
    planet = ax.plot([], [], "o", color=BLUE, ms=8)[0]
    arrow = ax.plot([], [], color=RUST, lw=2.4)[0]
    ax.set(xlim=(-2.2, 2.2), ylim=(-2.2, 2.2))
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax = axes[1]
    a = np.linspace(0, TAU, 400)
    ax.plot(e * np.cos(a), e * np.sin(a), color=GREY, lw=1, ls="--")
    ax.axhline(0, color=GREY, lw=1)
    ax.axvline(0, color=GREY, lw=1)
    drift_line = ax.plot([], [], color=RUST, lw=1.8)[0]
    point = ax.plot([], [], "o", color=RUST, ms=8)[0]
    ax.set(xlim=(-0.6, 0.6), ylim=(-0.6, 0.6), xticks=[], yticks=[], xlabel="$c_1$", ylabel="$c_2$")
    ax.set_aspect("equal")

    def draw(k):
        j = round(2100 * k / 219)
        r = 1 / (1 + c1[j] * np.cos(a) + c2[j] * np.sin(a))
        ell.set_data(r * np.cos(a), r * np.sin(a))
        path.set_data(x[: j + 1], y[: j + 1])
        planet.set_data([x[j]], [y[j]])
        s = math.hypot(c1[j], c2[j])
        arrow.set_data([0, c1[j] / s / (1 + s)], [0, c2[j] / s / (1 + s)])
        drift_line.set_data(c1[: j + 1], c2[: j + 1])
        point.set_data([c1[j]], [c2[j]])
        return []

    return FuncAnimation(fig, draw, frames=220)


@figure(
    f"{NODE}-ranking",
    node=NODE,
    caption="Рейтинг, який сам згасає. Ліворуч бали трьох дописів: щомиті міняються всі. Праворуч те саме, помножене на $e^{\\lambda t}$ (логарифм): між подіями кожен рядок стоїть, а порядок той самий. У базу треба писати лише сходинки.",
)
def ranking(rng):
    rate = math.log(2) / 6
    t = np.linspace(0, 48, 2401)
    hits = [
        np.sort(r.uniform(a, b, n))
        for r, a, b, n in ((rng, 1, 14, 26), (rng, 10, 30, 20), (rng, 26, 46, 14))
    ]
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.4), layout="constrained")
    for times, tone in zip(hits, (BLUE, RUST, GREEN), strict=True):
        c = np.array([np.exp(rate * times[times <= s]).sum() for s in t])
        axes[0].plot(t, c * np.exp(-rate * t), color=tone, lw=1.8)
        with np.errstate(divide="ignore"):
            axes[1].plot(t, np.log(c), color=tone, lw=1.8)
    axes[0].set(
        xlim=(0, 48),
        ylim=(0, None),
        xticks=[0, 24, 48],
        yticks=[0, 5, 10],
        xlabel="години",
        ylabel="$x$",
    )
    axes[1].set(
        xlim=(0, 48),
        ylim=(0, 8),
        xticks=[0, 24, 48],
        yticks=[0, 4, 8],
        xlabel="години",
        ylabel="$\\ln c$",
    )
    return fig


@figure(
    f"{NODE}-clock",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Поштовх додає до $\\dot x$, тобто зсуває точку вгору. Ліворуч штовхаємо внизу ($x=0$): точка переходить на більше коло, але *кут* той самий. Праворуч штовхаємо пізніше: змінюється й фаза, годинник відстає. Іржавий промінь — ідеальний годинник.",
)
def clock(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 4.1), layout="constrained")
    loss, per = 0.8, 44
    runs = []
    for angle in (0.0, math.radians(55)):
        step, phase, amp = TAU / per, angle, 1.0
        pts = [(phase, amp)]
        for _ in range(5 * per):
            phase += step
            amp *= loss ** (1 / per)
            over = phase - angle - TAU
            if over >= 0:
                # поштовх саме в мить, коли фаза дорівнює angle; він повертає енергію до сталого рівня
                x = amp * math.sin(angle)
                phase = math.atan2(x, math.sqrt(1 - x * x)) + over
                amp = 1.0
            pts.append((phase, amp))
        runs.append((angle, np.array(pts)))
    parts = []
    for ax, (angle, _) in zip(axes, runs, strict=True):
        ax.axhline(0, color=GREY, lw=1)
        ax.axvline(0, color=GREY, lw=1)
        ideal = ax.plot([], [], color=RUST, lw=1.6)[0]
        line = ax.plot([], [], color=BLUE, lw=1.6)[0]
        dot = ax.plot([], [], "o", color=BLUE, ms=9)[0]
        x = loss * math.sin(angle)
        v = loss * math.cos(angle)
        ax.annotate(
            "",
            xy=(x, math.sqrt(1 - x * x)),
            xytext=(x, v),
            arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 2.4},
        )
        ax.set(
            xlim=(-1.15, 1.15),
            ylim=(-1.15, 1.15),
            xticks=[],
            yticks=[],
            xlabel="$x$",
            ylabel="$\\dot x$",
        )
        ax.set_aspect("equal")
        parts.append((ideal, line, dot))

    def draw(k):
        for (angle, pts), (ideal, line, dot) in zip(runs, parts, strict=True):
            lo = max(0, k - 30)
            line.set_data(
                pts[lo : k + 1, 1] * np.sin(pts[lo : k + 1, 0]),
                pts[lo : k + 1, 1] * np.cos(pts[lo : k + 1, 0]),
            )
            dot.set_data([pts[k, 1] * math.sin(pts[k, 0])], [pts[k, 1] * math.cos(pts[k, 0])])
            a = angle + TAU * k / per
            ideal.set_data([0, 1.08 * math.sin(a)], [0, 1.08 * math.cos(a)])
        return []

    return FuncAnimation(fig, draw, frames=5 * per)
