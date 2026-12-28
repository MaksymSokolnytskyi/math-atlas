"""Арнольд, §17 — розклад за власними векторами, вузол у двох базисах, три рухи маятника з сильним тертям,
вузол у просторі, перевернутий маятник; наркоз, генератор технецію, репліки, смуги в потоці."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from mathkit.core import real_spectrum as R
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.17"
GREY = "#bbbbbb"
PALE = "#cfcaba"
SAND = "#e6dfca"
SLOW = np.array([-3.0, 1]) / math.sqrt(10)
FAST = np.array([1.0, -3]) / math.sqrt(10)


def _bare(ax):
    ax.set(xticks=[], yticks=[])


def _arrow(ax, p, i, tone):
    ax.annotate(
        "",
        p[:, i + 1],
        p[:, i],
        arrowprops={"arrowstyle": "-|>", "color": tone, "lw": 1.2, "mutation_scale": 13},
    )


@figure(
    f"{NODE}-modes",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Рецепт §17 в дії. Початковий вектор розкладено за власними напрямками; кожна складова просто зменшується за своєю експонентою, без жодного повороту. Кінець паралелограма малює розв'язок: спершу зникає швидка складова (зелена), далі рух іде вздовж повільної (золотої).",
)
def modes(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.9), layout="constrained", width_ratios=(1.1, 1))
    a = R.pendulum(10 / 3)
    start = np.array([1.35, 1.0])
    c = np.linalg.solve(np.stack([SLOW, FAST], 1), start)
    t = np.concatenate([np.linspace(0, 1.5, 60), np.linspace(1.55, 9, 60)])
    path = R.solve(a, start, t)
    ax = axes[0]
    for d, tone in ((SLOW, GOLD), (FAST, GREEN)):
        ax.plot(*np.outer(d, [-3, 3]), color=tone, lw=1, alpha=0.6)
    ax.plot(*path, color=PALE, lw=3)
    slow = ax.plot([], [], color=GOLD, lw=4, solid_capstyle="round")[0]
    fast = ax.plot([], [], color=GREEN, lw=4, solid_capstyle="round")[0]
    sides = [ax.plot([], [], color=GREY, lw=1, ls="--")[0] for _ in range(2)]
    dot = ax.plot([], [], "o", color=RUST, ms=9, zorder=5)[0]
    ax.set(xlim=(-0.8, 2.1), ylim=(-0.95, 1.65), xlabel="$x_1$", ylabel="$x_2$")
    ax.set_aspect("equal")
    _bare(ax)
    ax = axes[1]
    ax.plot(t, abs(c[0]) * np.exp(-t / 3), color=GOLD, lw=2, label=r"$|C_1|e^{-t/3}$")
    ax.plot(t, abs(c[1]) * np.exp(-3 * t), color=GREEN, lw=2, label=r"$|C_2|e^{-3t}$")
    marks = [ax.plot([], [], "o", color=tone, ms=8)[0] for tone in (GOLD, GREEN)]
    ax.set(xlim=(0, 9), ylim=(0, 2.2), xlabel="$t$", xticks=[0, 3, 6, 9], yticks=[0, 1, 2])
    ax.legend(frameon=False)

    def draw(k):
        s, f = c[0] * math.exp(-t[k] / 3) * SLOW, c[1] * math.exp(-3 * t[k]) * FAST
        slow.set_data([0, s[0]], [0, s[1]])
        fast.set_data([0, f[0]], [0, f[1]])
        for side, v in zip(sides, (s, f), strict=True):
            side.set_data([v[0], s[0] + f[0]], [v[1], s[1] + f[1]])
        dot.set_data([s[0] + f[0]], [s[1] + f[1]])
        marks[0].set_data([t[k]], [abs(c[0]) * math.exp(-t[k] / 3)])
        marks[1].set_data([t[k]], [abs(c[1]) * math.exp(-3 * t[k])])
        return []

    return FuncAnimation(fig, draw, frames=len(t))


@figure(
    f"{NODE}-node",
    node=NODE,
    caption="Маятник із сильним тертям, $k=3\\frac13$. Ліворуч — у власному базисі: криві $|y_2|=C|y_1|^9$. Праворуч той самий вузол у звичайних координатах $(x,\\dot x)$. Майже всі криві входять у нуль уздовж повільного (золотого) напрямку. Позначено три рухи, I–III.",
)
def node(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.1), layout="constrained")
    basis = np.stack([SLOW, FAST], 1)
    t = np.linspace(0, 14, 1200)
    for ax, m in zip(axes, (np.eye(2), basis), strict=True):
        for x0 in np.r_[-np.linspace(0.15, 2.6, 7), np.linspace(0.15, 2.6, 7)]:
            for y0 in (-2.6, 2.6):
                p = m @ np.stack([x0 * np.exp(-t / 3), y0 * np.exp(-3 * t)])
                ax.plot(*p, color=BLUE, lw=1, alpha=0.75)
                _arrow(ax, p, 14, BLUE)
        for d, tone in ((m[:, 0], GOLD), (m[:, 1], GREEN)):
            ax.plot(*np.outer(d, [-4, 4]), color=tone, lw=2)
            for s in (-1, 1):
                ax.annotate(
                    "",
                    s * d * 1.0,
                    s * d * 1.35,
                    arrowprops={"arrowstyle": "-|>", "color": tone, "lw": 2, "mutation_scale": 15},
                )
        ax.plot(0, 0, "o", color=INK, ms=6, zorder=5)
        ax.set(xlim=(-2.2, 2.2), ylim=(-2.2, 2.2))
        ax.set_aspect("equal")
        _bare(ax)
    axes[0].set(xlabel="$y_1$", ylabel="$y_2$")
    axes[1].set(xlabel="$x$", ylabel=r"$\dot x$")
    for s, name in (([-1.05, 1.8], "I"), ([-0.6, 1.8], "II"), ([-0.2, 1.8], "III")):
        p = R.solve(R.pendulum(10 / 3), s, t)
        axes[1].plot(*p, color=RUST, lw=2, zorder=4)
        axes[1].plot(*s, "o", color=RUST, ms=6, zorder=5)
        axes[1].text(s[0], s[1] + 0.13, name, ha="center", fontsize=12, color=RUST)
    return fig


@figure(
    f"{NODE}-motions",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Ті самі три рухи наяву (маятник у густій рідині). Усі відпущено ліворуч зі швидкістю праворуч. I: повільно доповзає. II: точно вздовж швидкого напрямку — найшвидше. III: проскакує вертикаль один раз і повертається з іншого боку. Двічі не проскочить ніхто.",
)
def motions(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.8), layout="constrained", width_ratios=(1, 1.35))
    a = R.pendulum(10 / 3)
    starts = ([-1.0, 2.1], [-0.7, 2.1], [-0.3, 2.1])
    tones = (BLUE, GREEN, RUST)
    t = np.linspace(0, 8, 120)
    xs = [R.solve(a, s, t)[0] for s in starts]
    ax = axes[0]
    ax.fill([-1.25, 1.25, 1.25, -1.25], [-1.25, -1.25, 0.1, 0.1], color=BLUE, alpha=0.08)
    ax.plot([0, 0], [0, -1.2], color=GREY, lw=1, ls=":")
    ax.plot([-0.4, 0.4], [0, 0], color=INK, lw=4)
    rods, bobs = [], []
    for tone in tones:
        rods.append(ax.plot([], [], color=tone, lw=2.2)[0])
        bobs.append(ax.plot([], [], "o", color=tone, ms=16)[0])
    ax.set(xlim=(-1.25, 1.25), ylim=(-1.25, 0.15))
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax = axes[1]
    ax.axhline(0, color=INK, lw=0.9)
    trace = []
    for x, tone, name in zip(xs, tones, ("I", "II", "III"), strict=True):
        ax.plot(t, x, color=tone, lw=1, alpha=0.35)
        trace.append(ax.plot([], [], color=tone, lw=2.6, label=name)[0])
    ax.set(
        xlim=(0, 8), ylim=(-1.05, 0.4), xlabel="$t$", ylabel="$x$", xticks=[0, 4, 8], yticks=[-1, 0]
    )
    ax.legend(frameon=False, loc="lower right")

    def draw(k):
        for x, rod, bob, line in zip(xs, rods, bobs, trace, strict=True):
            p = (math.sin(x[k]), -math.cos(x[k]))
            rod.set_data([0, p[0]], [0, p[1]])
            bob.set_data([p[0]], [p[1]])
            line.set_data(t[: k + 1], x[: k + 1])
        return []

    return FuncAnimation(fig, draw, frames=len(t))


@figure(
    f"{NODE}-space",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Три дійсні від'ємні власні числа, $-1$, $-2$, $-6$. Рух іде поверхами: спершу гине найшвидша складова (зелена вісь), і всі криві лягають на площину двох повільних, далі — на найповільнішу пряму (золота).",
)
def space(rng):
    fig = plt.figure(figsize=(5.4, 5.0))
    ax = fig.add_axes([-0.14, -0.14, 1.28, 1.28], projection="3d", computed_zorder=False)
    h = np.array([[1, 0.35, 0.25], [0.1, 1, -0.3], [0.15, -0.1, 1.0]]).T
    h = h / np.linalg.norm(h, axis=0)
    w = np.array([-1.0, -2, -6])
    q = np.linspace(-1.15, 1.15, 13)
    seg = [h @ np.array([[u, u], [-1.15, 1.15], [0, 0]]) for u in q] + [
        h @ np.array([[-1.15, 1.15], [u, u], [0, 0]]) for u in q
    ]
    ax.add_collection3d(Line3DCollection([s.T for s in seg], colors=PALE, linewidths=0.8))
    for i, tone in enumerate((GOLD, BLUE, GREEN)):
        ax.plot(*np.outer(h[:, i], [-1.3, 1.3]), color=tone, lw=2.4)
    t = np.concatenate([np.linspace(0, 1, 100), np.linspace(1.02, 5, 80)])
    starts = np.array(
        [[a, b, c] for a in (-1, -0.45, 0.45, 1) for b in (-1, 1) for c in (-1, 1)], dtype=float
    ).T
    paths = h @ (starts[:, :, None] * np.exp(np.multiply.outer(w, t))[:, None, :]).reshape(3, -1)
    paths = paths.reshape(3, starts.shape[1], -1)
    for i in range(starts.shape[1]):
        ax.plot(*paths[:, i], color=INK, lw=0.8, alpha=0.45)
    dots = ax.plot([], [], [], "o", color=RUST, ms=5, zorder=6)[0]
    ax.plot([0], [0], [0], "o", color=INK, ms=6)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    ax.set_box_aspect((1, 1, 1), zoom=0.82)
    ax.set_axis_off()

    def draw(k):
        dots.set_data_3d(*paths[..., min(int(1.6 * k), len(t) - 1)])
        ax.view_init(20, 3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-inverted",
    node=NODE,
    caption="Перевернутий маятник із тертям, $\\ddot x=x-k\\dot x$, при $k=1$. За будь-якого тертя це сідло. Золота пряма $\\dot x=\\lambda_1x$ — як він падає; зелена $\\dot x=\\lambda_2x$ — єдиний спосіб підштовхнути так, щоб він зупинився вгорі.",
)
def inverted(rng):
    fig, ax = plt.subplots(figsize=(5.4, 4.5), layout="constrained")
    a = R.inverted(1.0)
    w, _ = R.modes(a)
    g = np.linspace(-2.2, 2.2, 60)
    x, y = np.meshgrid(g, g)
    ax.streamplot(x, y, y, x - y, color=BLUE, density=1.0, linewidth=1, arrowsize=1.2)
    ax.plot(g, w[0] * g, color=GOLD, lw=3)
    ax.plot(g, w[1] * g, color=GREEN, lw=3)
    ax.plot(0, 0, "o", color=INK, ms=7, zorder=5)
    ax.set(xlim=(-2.1, 2.1), ylim=(-2.1, 2.1), xlabel="$x$", ylabel=r"$\dot x$")
    ax.set_aspect("equal")
    _bare(ax)
    return fig


@figure(
    f"{NODE}-sleep",
    node=NODE,
    caption="Наркоз. Ліворуч одна доза: у крові (синя) рівень падає двома темпами — спершу ліки втікають у тканини (золота), а вже потім повільно виводяться. Людина прокидається на порозі $0{,}35$ за $12$ хв, хоча $95\\%$ ліків ще в тілі. Праворуч: дозу повторюють щоразу, коли пацієнт прокидається. Тканини заповнюються, і той самий укол діє $12$, $21$, $159$, $228$ хв.",
)
def sleep(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.6), layout="constrained", width_ratios=(1, 1.5))
    a = R.compartments(0.4, 6.0, 1.6)
    t = np.linspace(0, 1.5, 400)
    p = R.solve(a, [1, 0], t)
    ax = axes[0]
    ax.plot(60 * t, p[0], color=BLUE, lw=2.4, label="кров")
    ax.plot(60 * t, p[1], color=GOLD, lw=2, label="тканини")
    ax.plot(60 * t, p.sum(0), color=GREY, lw=1.6, label="разом")
    first = R.wake_times(a, 0.35, 4)
    ax.plot([60 * first[0]], [0.35], "o", color=RUST, ms=8, zorder=5)
    ax.axhline(0.35, color=RUST, lw=1, ls="--")
    ax.set(
        xlim=(0, 90), ylim=(0, 1.05), xlabel="хвилини", xticks=[0, 30, 60, 90], yticks=[0, 0.35, 1]
    )
    ax.legend(frameon=False, fontsize=9)
    ax = axes[1]
    state, now = np.array([1.0, 0]), 0.0
    for d in first:
        s = np.linspace(0, d, 200)
        q = R.solve(a, state, s)
        ax.plot(60 * (now + s), q[0], color=BLUE, lw=2)
        ax.plot(60 * (now + s), q[1], color=GOLD, lw=1.8)
        state = np.array([1.0, q[1, -1]])
        now += d
        ax.plot([60 * now] * 2, [0.35, 1], color=BLUE, lw=1, ls=":")
    ax.axhline(0.35, color=RUST, lw=1, ls="--")
    ax.set(xlim=(0, 60 * now), ylim=(0, 2.1), xlabel="хвилини", yticks=[0, 1, 2])
    return fig


@figure(
    f"{NODE}-milking",
    node=NODE,
    caption="Генератор технецію: молібден (сірий) розпадається за $66$ год, технецій (синій) — за $6$ год. Щоранку технецій вимивають, і він нагромаджується знову. Найбільша активність — через $23$ год: якраз до наступного ранку. Пунктир — що було б, якби не чіпати.",
)
def milking(rng):
    fig, ax = plt.subplots(figsize=(7.8, 3.5), layout="constrained")
    parent, child = math.log(2) / 66, math.log(2) / 6.01
    a = np.array([[-parent, 0], [parent, -child]])
    t = np.linspace(0, 144, 1000)
    free = R.solve(a, [1, 0], t)
    ax.plot(t, free[0], color=GREY, lw=2)
    ax.plot(t, free[1] * child / parent, color=BLUE, lw=1.2, ls=":")
    for day in range(6):
        s = np.linspace(0, 24, 100)
        p = R.solve(a, [math.exp(-24 * parent * day), 0], s)
        ax.plot(24 * day + s, p[1] * child / parent, color=BLUE, lw=2.6)
        ax.plot([24 * day + 24] * 2, [0, p[1, -1] * child / parent], color=BLUE, lw=1, ls="--")
    ax.set(
        xlim=(0, 144),
        ylim=(0, 1.03),
        xlabel="доби",
        xticks=24 * np.arange(7),
        xticklabels=[f"${i}$" for i in range(7)],
        ylabel="активність",
        yticks=[0, 0.5, 1],
        yticklabels=["$0$", "$0{,}5$", "$1$"],
    )
    return fig


@figure(
    f"{NODE}-replicas",
    node=NODE,
    caption="Середній час до втрати даних залежно від часу відновлення копії (диск виходить з ладу раз на $25$ років). Одна копія — $25$ років; дві (сині) — у $\\mu/2\\lambda$ разів довше; три (зелені) — ще раз множник такого ж порядку. На логарифмічній шкалі нахил дорівнює кількості запасних копій.",
)
def replicas(rng):
    fig, ax = plt.subplots(figsize=(6.6, 3.9), layout="constrained")
    hours = np.logspace(0, 3, 40)
    for n, tone in ((1, GREY), (2, BLUE), (3, GREEN)):
        ax.loglog(
            hours,
            [R.mean_life(R.replicas(0.04, 8760 / u, n)) for u in hours],
            color=tone,
            lw=2.6,
            label=f"$n={n}$",
        )
    for n in (2, 3):
        ax.plot(8, R.mean_life(R.replicas(0.04, 1095, n)), "o", color=RUST, ms=8, zorder=5)
    ax.set(
        xlabel="години на відновлення",
        ylabel="роки до втрати",
        xticks=[1, 10, 100, 1000],
        yticks=[1e2, 1e5, 1e8, 1e11],
    )
    ax.minorticks_off()
    ax.legend(frameon=False)
    return fig


@figure(
    f"{NODE}-streaks",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Обидва власні числа від'ємні, а вектор довго росте. Власні напрямки (золотий і зелений) майже паралельні, тому маленький вектор — різниця двох великих. Швидка складова вмирає вдвічі швидше, різниця розкривається, і лише потім гине все. Праворуч довжина вектора при $R=12$.",
)
def streaks(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.8), layout="constrained")
    r = 12.0
    a = R.streak(r)
    t = np.linspace(0, 5 * r, 110)
    p = R.solve(a, [1, 0], t)
    ax = axes[0]
    g1, g2 = np.array([1, r]), np.array([0, -r])
    one = ax.plot([], [], color=GOLD, lw=4, solid_capstyle="round")[0]
    two = ax.plot([], [], color=GREEN, lw=4, solid_capstyle="round")[0]
    ax.plot(*p, color=PALE, lw=3)
    vec = ax.plot([], [], color=RUST, lw=4, zorder=5, solid_capstyle="round")[0]
    ax.plot(0, 0, "o", color=INK, ms=6, zorder=6)
    ax.set(xlim=(-0.6, 1.6), ylim=(-0.5, 12.5), xlabel="вихор", ylabel="смуга")
    _bare(ax)
    ax = axes[1]
    size = np.hypot(*p)
    ax.plot(t, size, color=PALE, lw=2.4)
    ax.axhline(1, color=GREY, lw=1, ls="--")
    line = ax.plot([], [], color=RUST, lw=2.8)[0]
    ax.set(xlim=(0, t[-1]), ylim=(0, 3.4), xlabel="$t$", xticks=[0, 20, 40, 60], yticks=[0, 1, 3])

    def draw(k):
        u, v = g1 * math.exp(-t[k] / r), g2 * math.exp(-2 * t[k] / r)
        one.set_data([0, u[0]], [0, u[1]])
        two.set_data([u[0], u[0] + v[0]], [u[1], u[1] + v[1]])
        vec.set_data([0, p[0, k]], [0, p[1, k]])
        line.set_data(t[: k + 1], size[: k + 1])
        return []

    return FuncAnimation(fig, draw, frames=len(t))
