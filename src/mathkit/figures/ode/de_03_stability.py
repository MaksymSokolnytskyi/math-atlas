"""Арнольд, §23 — стійкість і асимптотична стійкість, притягання без стійкості, критичні випадки, область притягання,
область Рауса — Гурвіца; регулятор Ватта, притримування записів, палиця на пальці, асоціативна пам'ять."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from mathkit.core import stability as S
from mathkit.core.trajectories import trajectory
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.03.23"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


def _arrow(ax, p, j, tone, step=4):
    ax.annotate("", p[:, j + step], p[:, j], arrowprops={"arrowstyle": "-|>", "color": tone})


@figure(
    f"{NODE}-kinds",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Інтегральні криві в розширеному фазовому просторі (вісь — час). Стійка рівновага: вийшовши з малого диска $\\delta$, крива не покидає трубки $\\varepsilon$. Асимптотично стійка: ще й прямує до осі. Нестійка: хоч який малий диск, хтось трубку покине.",
)
def kinds(rng):
    fig = plt.figure(figsize=(9.4, 3.3))
    t = np.linspace(0, 1, 260)
    axes = []
    circle = np.linspace(0, TAU, 60)
    for j, (rate, tone) in enumerate(((0.0, BLUE), (-2.6, GREEN), (1.35, RUST))):
        ax = fig.add_axes(
            [-0.06 + 0.33 * j, -0.35, 0.46, 1.7], projection="3d", computed_zorder=False
        )
        axes.append(ax)
        for h in np.linspace(0, 1, 9):
            ax.plot(np.full(60, 3 * h), np.cos(circle), np.sin(circle), color=PALE, lw=0.7)
        for u in np.arange(12) * TAU / 12:
            ax.plot([0, 3], [math.cos(u)] * 2, [math.sin(u)] * 2, color=PALE, lw=0.5)
        ax.plot(0 * circle, 0.42 * np.cos(circle), 0.42 * np.sin(circle), color=GOLD, lw=2)
        ax.plot([0, 3], [0, 0], [0, 0], color=INK, lw=1.2)
        for u in (0.4, 2.5, 4.6):
            z = 0.4 * np.exp((rate + 14j) * t + 1j * u)
            y, w = z.real * (1.0 if rate else 1.6), z.imag
            ax.plot(3 * t, y, w, color=tone, lw=1.6)
        ax.set(xlim=(0, 3), ylim=(-1.5, 1.5), zlim=(-1.5, 1.5))
        ax.set_box_aspect((1, 1, 1), zoom=1.05)
        ax.set_axis_off()

    def draw(k):
        for ax in axes:
            ax.view_init(16, -62 + 26 * math.sin(TAU * k / 90))
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-loop",
    node=NODE,
    caption="Притягання без стійкості. Усі точки (крім нуля) приходять у рівновагу $(1,0)$. Але точка, що почала трохи вище за неї (іржава), спершу обходить ціле коло, відійшовши на відстань $2$. Тож за означенням рівновага *нестійка*.",
)
def loop(rng):
    fig, ax = plt.subplots(figsize=(4.7, 4.3), layout="constrained")
    t = np.linspace(0, 120, 2400)
    for r, u in [(0.1, u) for u in np.arange(6) * TAU / 6 + 0.3] + [
        (1.6, u) for u in np.arange(9) * TAU / 9 + 0.25
    ]:
        p = trajectory(S.big_loop, [r * math.cos(u), r * math.sin(u)], t, 2)
        ax.plot(*p, color=BLUE, lw=1)
        _arrow(ax, p, 14 if r > 1 else 45, BLUE)
    p = trajectory(S.big_loop, [math.cos(0.22), math.sin(0.22)], t, 2)
    ax.plot(*p, color=RUST, lw=2.6)
    j = int(np.argmax(np.arctan2(p[1], p[0]) > 2.0))
    _arrow(ax, p, j, RUST, 6)
    ax.plot(1, 0, "o", color=INK, ms=8, zorder=5)
    ax.plot(0, 0, "o", mfc="white", mec=INK, ms=6, zorder=5)
    ax.set(xlim=(-1.65, 1.65), ylim=(-1.6, 1.6))
    ax.set_aspect("equal")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-powers",
    node=NODE,
    caption="Задача автора: $\\dot x_1=x_2$, $\\dot x_2=-x_1^n$. Лінійна частина в обох однакова, власні числа нульові. При $n=2$ є криві, що тікають у нескінченність, — нестійко; при $n=3$ криві замкнені — стійко, але не асимптотично.",
)
def powers(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.5), layout="constrained")
    x, y = np.meshgrid(np.linspace(-1.6, 1.6, 300), np.linspace(-1.3, 1.3, 260))
    for ax, n in zip(axes, (2, 3), strict=True):
        e = y * y / 2 + x ** (n + 1) / (n + 1)
        levels = (
            [-0.9, -0.45, -0.15, -0.03, 0.03, 0.15, 0.45, 0.9]
            if n == 2
            else [0.004, 0.03, 0.1, 0.25, 0.5, 0.9]
        )
        ax.contour(x, y, e, levels=levels, colors=[BLUE], linewidths=1.2, linestyles="solid")
        if n == 2:
            ax.contour(x, y, e, levels=[0], colors=[RUST], linewidths=2.4)
        ax.plot(0, 0, "o", color=INK, ms=6)
        for px, py in ((0.0, 0.55), (0.0, -0.55), (0.0, 0.95), (0.0, -0.95)):
            ax.annotate(
                "",
                (px + 0.07 * np.sign(py), py),
                (px - 0.07 * np.sign(py), py),
                arrowprops={"arrowstyle": "-|>", "color": BLUE},
            )
        ax.set(xlabel=f"$n={n}$")
        ax.set_aspect("equal")
        _bare(ax)
    return fig


@figure(
    f"{NODE}-basin",
    node=NODE,
    caption="Скільки обіцяє функція Ляпунова. Рівняння ван дер Поля зі зворотним часом: нуль притягує все всередині циклу (іржавий). Квадратична форма лінійного наближення дає *гарантовану* частину — синій еліпс, на якому поле всюди дивиться всередину. Вона скромніша за справжню область, зате здобута без розв'язування рівняння.",
)
def basin(rng):
    fig, ax = plt.subplots(figsize=(5.4, 4.6), layout="constrained")
    a = S.jacobian(S.reversed_van_der_pol, np.zeros(2))
    p, level = S.certified_level(S.reversed_van_der_pol, a)
    w, v = np.linalg.eigh(p)
    s = np.linspace(0, TAU, 200)
    ell = v @ np.diag(w**-0.5) @ np.stack([np.cos(s), np.sin(s)])
    for c in (1.0, 0.6, 0.3):
        ax.plot(*(math.sqrt(c * level) * ell), color=BLUE, lw=2.4 if c == 1 else 1)
    ax.fill(*(math.sqrt(level) * ell), color=BLUE, alpha=0.12, lw=0)
    cyc = trajectory(lambda x: -S.reversed_van_der_pol(x), [2.0, 0.0], np.linspace(0, 30, 3000), 2)[
        :, -800:
    ]
    ax.plot(*cyc, color=RUST, lw=2.6)
    t = np.linspace(0, 12, 500)
    for x0 in ([1.95, 0.4], [-1.95, -0.4], [0.5, 2.0], [-0.5, -2.0], [1.7, 1.7], [-1.7, -1.7]):
        q = trajectory(S.reversed_van_der_pol, x0, t, 4)
        ax.plot(*q, color=GREEN, lw=1.1)
        _arrow(ax, q, 30, GREEN, 6)
    ax.plot(0, 0, "o", color=INK, ms=5)
    ax.set(xlim=(-2.9, 2.9), ylim=(-3, 3), xlabel="$x$", ylabel=r"$\dot x$")
    _bare(ax)
    return fig


@figure(
    f"{NODE}-region",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Многочлени $\\lambda^3+a\\lambda^2+b\\lambda+c$ як точки простору $(a,b,c)$. Стійкі лежать між площиною $c=0$ (сітка) і поверхнею $c=ab$ (синя). Через площину дійсний корінь переходить у нуль; через поверхню пара $\\pm i\\sqrt b$ перетинає уявну вісь — починаються коливання.",
)
def region(rng):
    fig = plt.figure(figsize=(5.0, 4.6))
    ax = fig.add_axes([-0.14, -0.16, 1.28, 1.32], projection="3d", computed_zorder=False)
    a, b = np.meshgrid(np.linspace(0, 1, 25), np.linspace(0, 1, 25))
    q = np.linspace(0, 1, 9)
    seg = [[(u, 0, 0), (u, 1, 0)] for u in q] + [[(0, u, 0), (1, u, 0)] for u in q]
    ax.add_collection3d(Line3DCollection(seg, colors=PALE, linewidths=1))
    ax.plot_surface(a, b, a * b, color=BLUE, alpha=0.4, lw=0)
    for u in q:
        ax.plot([u, u], [0, 1], [0, u], color=BLUE, lw=0.8)
        ax.plot([0, 1], [u, u], [0, u], color=BLUE, lw=0.8)
    ax.plot([0.8, 0.8], [0.8, 0.8], [0, 0.64], color=GREEN, lw=3)
    ax.plot([0.8, 0.8], [0.8, 0.8], [0.64, 1.05], color=RUST, lw=3)
    ax.plot([0.8], [0.8], [0.64], "o", color=INK, ms=6, zorder=6)
    ax.set(xlim=(0, 1), ylim=(0, 1), zlim=(0, 1), xticks=[], yticks=[], zticks=[])
    ax.set_xlabel("$a$", labelpad=-10)
    ax.set_ylabel("$b$", labelpad=-10)
    ax.set_zlabel("$c$", labelpad=-10)
    ax.set_box_aspect((1, 1, 0.9), zoom=0.8)

    def draw(k):
        ax.view_init(20, -60 + 45 * math.sin(TAU * k / 100))
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-governor",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Відцентровий регулятор. Машина прискорилась — кулі розходяться, прикривають пару. Ліворуч тертя досить ($bJ\\nu/m=1{,}7$): після поштовху все заспокоюється. Праворуч тертя мало ($0{,}85$): кулі розгойдуються дедалі сильніше. Унизу — кут розхилу з часом.",
)
def governor(rng):
    fig, axes = plt.subplots(2, 2, figsize=(7.6, 4.8), layout="constrained", height_ratios=(1.7, 1))
    rest = S.governor_rest()
    t = np.linspace(0, 60, 1201)
    sets = []
    for col, (b, tone) in enumerate(((0.6, BLUE), (0.3, RUST))):
        p = trajectory(S.governor(b, 2.0), rest + np.array([0.16, 0, 0]), t, 3)
        turn = np.cumsum(p[2]) * (t[1] - t[0])
        ax = axes[0, col]
        ax.plot([0, 0], [-1.15, 0.25], color=GREY, lw=6, solid_capstyle="round")
        arms = [ax.plot([], [], color=INK, lw=2)[0] for _ in range(2)]
        balls = [ax.plot([], [], "o", color=tone, mec=INK)[0] for _ in range(2)]
        ax.set(xlim=(-1.6, 1.6), ylim=(-1.25, 0.35))
        ax.set_aspect("equal")
        ax.set_axis_off()
        low = axes[1, col]
        low.axhline(rest[0], color=GREY, lw=1)
        low.plot(t, p[0], color=tone, lw=0.8, alpha=0.35)
        line = low.plot([], [], color=tone, lw=2)[0]
        low.set(xlim=(0, 60), ylim=(0.3, 1.75), xlabel="$t$")
        _bare(low)
        sets.append((p, turn, arms, balls, line))

    def draw(k):
        j = 8 * k
        for p, turn, arms, balls, line in sets:
            for side, (arm, ball) in enumerate(zip(arms, balls, strict=True)):
                a = turn[j] + math.pi * side
                x, y, depth = (
                    math.sin(p[0, j]) * math.cos(a),
                    -math.cos(p[0, j]),
                    math.sin(p[0, j]) * math.sin(a),
                )
                arm.set_data([0, x], [0, y])
                ball.set_data([x], [y])
                ball.set_markersize(15 + 4 * depth)
            line.set_data(t[: j + 1], p[0, : j + 1])
        return []

    return FuncAnimation(fig, draw, frames=150)


@figure(
    f"{NODE}-stall",
    node=NODE,
    caption="Швидкість запису, яку дозволяє база на LSM-дереві. Різке правило (іржава, ширина $200$ МБ) — запис смикається від $3$ до $37$ МБ/с з періодом близько $43$ с; плавне (синя, $800$ МБ) — після збурення спокійно тримає $20$. Середня швидкість майже однакова.",
)
def stall(rng):
    fig, ax = plt.subplots(figsize=(7.6, 3.2), layout="constrained")
    t = np.linspace(0, 420, 1401)
    for width, tone in ((200, RUST), (800, BLUE)):
        p = trajectory(S.write_stall(width), [4600.0, 4000.0, 20.0], t, 3)
        ax.plot(t, p[2], color=tone, lw=2.2)
    ax.axhline(20, color=GREY, lw=1, ls="--")
    ax.set(
        xlim=(0, 420),
        ylim=(0, 42),
        xlabel="секунди",
        ylabel="запис, МБ/с",
        xticks=[0, 200, 400],
        yticks=[0, 20, 40],
    )
    return fig


@figure(
    f"{NODE}-stick",
    node=NODE,
    caption="Чи можна втримати палицю на пальці. По горизонталі довжина, по вертикалі час реакції; вище за криву $\\tau=\\sqrt{4L/3g}$ не допоможе жодне вміння. При людських $0{,}2$ с межа — $29$ см: олівець (іржавий) падає, указка й швабра (зелені) стоять.",
)
def stick(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.3), layout="constrained", width_ratios=(1.2, 1))
    ax = axes[0]
    length = np.linspace(0, 1.5, 300)
    edge = np.sqrt(4 * length / (3 * 9.8))
    ax.fill_between(length, 0, edge, color=GREEN, alpha=0.14, lw=0)
    ax.fill_between(length, edge, 0.5, color=RUST, alpha=0.12, lw=0)
    ax.plot(length, edge, color=INK, lw=2)
    ax.axhline(0.2, color=GREY, lw=1.2, ls="--")
    ax.plot(0.18, 0.2, "o", color=RUST, ms=8)
    ax.plot([0.8, 1.3], [0.2, 0.2], "o", color=GREEN, ms=8)
    ax.set(
        xlim=(0, 1.5),
        ylim=(0, 0.5),
        xlabel="довжина, м",
        ylabel="реакція, с",
        xticks=[0, 0.5, 1, 1.5],
        xticklabels=["$0$", "$0{,}5$", "$1$", "$1{,}5$"],
        yticks=[0, 0.2, 0.4],
        yticklabels=["$0$", "$0{,}2$", "$0{,}4$"],
    )
    ax = axes[1]
    ax.axhline(0, color=GREY, lw=0.8)
    for fall, gain, damp, tone in ((0.735, 0.9, 1.12, GREEN), (3.27, 3.6, 2.6, RUST)):
        x = S.balance(fall, 1.0, gain, damp, 60.0, 0.005)
        x = x / 0.01
        away = np.abs(x) > 6
        stop = int(np.argmax(away)) + 1 if away.any() else len(x)
        ax.plot(np.arange(stop) * 0.005, x[:stop], color=tone, lw=2.2)
    ax.set(xlim=(0, 20), ylim=(-6, 6), xlabel="час у реакціях", ylabel="відхилення")
    ax.set(xticks=[0, 10, 20], yticks=[0])
    return fig


@figure(
    f"{NODE}-memory",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Мережа Гопфілда згадує літери. Угорі — стан мережі: з кожної літери зіпсовано $13$ пікселів із $64$, далі працює лише диференціальне рівняння. Унизу — енергія: функція Ляпунова спадає, доки стан не осяде в одну з запам'ятованих рівноваг.",
)
def memory(rng):
    z = S.patterns()
    w = S.memory_weights(z)
    t = np.linspace(0, 5, 61)
    fig, axes = plt.subplots(2, 3, figsize=(7.2, 4.0), layout="constrained", height_ratios=(1.9, 1))
    sets = []
    for j in range(3):
        start = z[j].copy()
        start[rng.choice(64, 13, replace=False)] *= -1
        p = trajectory(S.hopfield(w), 0.06 * start, t, 5)
        e = S.hopfield_energy(w, p)
        img = axes[0, j].imshow(
            np.tanh(4 * p[:, 0]).reshape(8, 8),
            cmap="PuOr",
            vmin=-1.3,
            vmax=1.3,
            interpolation="nearest",
        )
        axes[0, j].set_axis_off()
        axes[1, j].plot(t, e, color=GREY, lw=1)
        dot = axes[1, j].plot([], [], "o", color=RUST, ms=7)[0]
        axes[1, j].set(xlim=(-0.2, 5), xlabel="$t$")
        _bare(axes[1, j])
        sets.append((p, e, img, dot))

    def draw(k):
        i = min(max(k - 8, 0), 60)
        for p, e, img, dot in sets:
            img.set_data(np.tanh(4 * p[:, i]).reshape(8, 8))
            dot.set_data([t[i]], [e[i]])
        return []

    return FuncAnimation(fig, draw, frames=84)
