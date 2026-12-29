"""Шабат, ч. 2, §17 — кернфункція: екстремальна функція, метрика кулі й бікруга, чип на платі, план досліду, відновлення, шлях."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Ellipse, Polygon

from mathkit.core import bergman_kernel as B
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.11.17"
GREY = "#bbbbbb"


def board(t):
    """Межа плати в полярних координатах."""
    return 1 + 0.22 * np.cos(2 * t) + 0.1 * np.cos(3 * t + 1)


@figure(
    f"{NODE}-extremal",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Модуль екстремальної функції $f_0$ у крузі: у точці $a$ (іржава) вона дорівнює $1$, а середній квадрат — найменший з можливих. Поки $a$ в центрі, $f_0\\equiv1$. Коли $a$ наближається до межі, $f_0$ стає гострим піком, а $K(a)=1/\\|f_0\\|^2$ росте.",
)
def extremal(rng):
    fig = plt.figure(figsize=(4.8, 3.8))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d")
    r, t = np.meshgrid(np.sqrt(np.linspace(0, 1, 26)), np.linspace(0, 2 * np.pi, 61))
    z = r * np.exp(1j * t)
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(0, 2.4))
    ax.set_box_aspect((2, 2, 1.3), zoom=1.3)
    ax.set_axis_off()
    drawn = []

    def draw(n):
        for item in drawn:
            item.remove()
        drawn.clear()
        a = 0.55 * (0.5 - 0.5 * np.cos(2 * np.pi * n / 80)) * np.exp(0.6j)
        size = np.abs((1 - abs(a) ** 2) / (1 - z * np.conj(a))) ** 2
        drawn.append(
            ax.plot_surface(
                z.real,
                z.imag,
                size,
                color=BLUE,
                alpha=0.55,
                linewidth=0.2,
                edgecolor="#1f3f5d66",
                rstride=2,
                cstride=2,
            )
        )
        drawn.extend(ax.plot([a.real] * 2, [a.imag] * 2, [0, 1], color=RUST, lw=2.5))
        drawn.extend(ax.plot([a.real], [a.imag], [1], "o", color=RUST, ms=7))
        drawn.extend(ax.plot(np.cos(t[:, 0]), np.sin(t[:, 0]), 0 * t[:, 0], color=GREY, lw=1))
        ax.view_init(elev=30, azim=-60 + 20 * np.sin(2 * np.pi * n / 80))
        return []

    return FuncAnimation(fig, draw, frames=80)


@figure(
    f"{NODE}-metric",
    node=NODE,
    caption="Куля й бікруг у координатах $|z_1|$, $|z_2|$. Лінії — рівні $\\ln K$, еліпси — «кулі» метрики Бергмана однакового радіуса. Біля гладкої межі кулі еліпси сплющуються вздовж нормалі сильніше, ніж уздовж дотичної; у бікрузі координати не помічають одна одної.",
)
def metric(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 4), layout="constrained")
    s = np.linspace(0, 0.995, 200)
    x, y = np.meshgrid(s, s)
    ball = np.where(x**2 + y**2 < 0.995, -3 * np.log(np.maximum(1 - x**2 - y**2, 1e-9)), np.nan)
    disc = -2 * np.log(1 - x**2) - 2 * np.log(1 - y**2)
    t = np.linspace(0, np.pi / 2, 100)
    axes[0].plot(np.cos(t), np.sin(t), color=INK, lw=1.8)
    axes[1].plot([0, 1, 1], [1, 1, 0], color=INK, lw=1.8)
    grid = [0.1, 0.3, 0.5, 0.7, 0.88]
    for ax, level, kernel, inside in (
        (axes[0], ball, B.ball_kernel, lambda a, b: a * a + b * b < 0.86),
        (axes[1], disc, B.polydisc_kernel, lambda a, b: True),
    ):
        ax.contour(x, y, level, levels=[0.3, 1, 2, 3.5, 5.5, 8], colors=GREY, linewidths=0.9)
        for a in grid:
            for b in grid:
                if inside(a, b):
                    values, vectors = np.linalg.eigh(B.metric(kernel, [a, b]).real)
                    ax.add_patch(
                        Ellipse(
                            (a, b),
                            *(0.24 / np.sqrt(values)),
                            angle=np.degrees(np.arctan2(vectors[1, 0], vectors[0, 0])),
                            facecolor=BLUE,
                            alpha=0.45,
                            edgecolor=BLUE,
                        )
                    )
        ax.set(aspect="equal", xlim=(0, 1.03), ylim=(0, 1.03), xlabel="$|z_1|$", ylabel="$|z_2|$")
    return fig


@figure(
    f"{NODE}-chip",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Плата з холодним краєм і чип, що переїжджає. Кольори — температура, лінії — ізотерми: рівні $|f|$ конформного відображення на круг, порахованого з кернфункції. Хрестик — місце, де $K(a)$ найменша, тобто конформний радіус найбільший: там чип нагрівся б *найсильніше*.",
)
def chip(rng):
    fig, ax = plt.subplots(figsize=(4.8, 4))
    fig.subplots_adjust(0, 0, 1, 1)
    region = B.Region(board, 45)
    s, t = np.meshgrid(np.linspace(0, 1, 34), np.linspace(0, 2 * np.pi, 121))
    z = s * board(t) * np.exp(1j * t)
    grid = (0.02 + 0.6 * np.linspace(0, 1, 12)[:, None]) * np.exp(
        1j * np.linspace(0, 2 * np.pi, 48)
    )
    size = (np.abs(region.basis(grid)) ** 2).sum(axis=0)
    hottest = grid.ravel()[size.argmin()]
    ax.set(xlim=(-1.32, 1.42), ylim=(-1.14, 1.14), aspect="equal")
    ax.set_axis_off()
    ax.plot(z[:, -1].real, z[:, -1].imag, color=INK, lw=2)
    ax.plot(hottest.real, hottest.imag, "x", color=INK, ms=9, mew=2.2, zorder=6)
    drawn = []

    def draw(n):
        for item in drawn:
            item.remove()
        drawn.clear()
        angle = 2 * np.pi * n / 60
        a = 0.15 + 0.62 * np.cos(angle) + 0.38j * np.sin(angle)
        heat = -np.log(np.maximum(np.abs(region.riemann(z, a, 24)), 1e-3)) / (2 * np.pi)
        drawn.append(
            ax.contourf(
                z.real,
                z.imag,
                heat,
                levels=np.linspace(0, 0.5, 26),
                cmap="YlOrRd",
                extend="both",
                zorder=0,
            )
        )
        drawn.append(
            ax.contour(
                z.real,
                z.imag,
                heat,
                levels=[0.03, 0.08, 0.15, 0.25, 0.4],
                colors=INK,
                linewidths=0.6,
                zorder=1,
            )
        )
        drawn.extend(ax.plot(a.real, a.imag, "s", color=BLUE, ms=9, zorder=5))
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-plan",
    node=NODE,
    caption="Де вимірювати, щоб підібрати кубічний многочлен. Криві — дисперсія прогнозу $K(x)$: рівномірна сітка (сіра) дає на краях майже вчетверо гіршу точність, ніж чотири місця, позначені іржавими стовпчиками. Для найкращого плану $K\\le4$, і рівність — рівно в цих місцях.",
)
def plan(rng):
    fig, ax = plt.subplots(figsize=(7.2, 3.6), layout="constrained")
    x = np.linspace(-1, 1, 201)
    v = np.vander(x, 4, increasing=True)
    weight = B.plan(v)
    ax.plot(x, B.spread(v, np.full(201, 1 / 201), v), color="#888888", lw=2)
    ax.plot(x, B.spread(v, weight, v), color=BLUE, lw=2)
    ax.axhline(4, color=INK, lw=0.8, ls="--")
    for place in (-1, -1 / np.sqrt(5), 1 / np.sqrt(5), 1):
        ax.vlines(place, 0, 4, color=RUST, lw=6, alpha=0.55)
    ax.set(xlabel="$x$", ylabel="$K(x)$", xlim=(-1.04, 1.04), ylim=(0, 16))
    return fig


@figure(
    f"{NODE}-recover",
    node=NODE,
    caption="Сім вимірювань (точки) і функція найменшої норми, що через них проходить (синя); справжня крива (штрихова) з нею майже збігається. Смуга — гарантована межа похибки: за межами вимірювань вона швидко розширюється.",
)
def recover(rng):
    fig, ax = plt.subplots(figsize=(7.2, 3.6), layout="constrained")
    points, x = np.linspace(-0.6, 0.6, 7), np.linspace(-0.92, 0.92, 300)
    guess, error = B.recover(points, resonance(points), x, 6)
    ax.fill_between(x, guess.real - error, guess.real + error, color=BLUE, alpha=0.2, lw=0)
    ax.plot(x, guess.real, color=BLUE)
    ax.plot(x, resonance(x), color=INK, ls="--", lw=1.2)
    ax.plot(points, resonance(points), "o", color=RUST, ms=7)
    ax.set(xlabel="$x$", ylim=(-1, 5), xlim=(-0.92, 0.92))
    return fig


def resonance(z):
    return 1 / (1.3 - z) + 0.3 / (1.2 + z)


@figure(
    f"{NODE}-barrier",
    node=NODE,
    caption="Пошук найвигіднішої точки многокутника. Шлях іде всередині; еліпси — одиничні кулі метрики $\\partial^2$ бар'єра в точках шляху. Вони завжди лежать усередині многокутника й самі стискаються біля стін, тож крок «на еліпс» ніколи не виводить назовні.",
)
def barrier(rng):
    fig, ax = plt.subplots(figsize=(5.4, 4.4), layout="constrained")
    a = np.array([[-1, 0], [0, -1], [1, 2], [3, 1], [1, 1]], float)
    b = np.array([0, 0, 8, 9, 5.0])
    ax.add_patch(
        Polygon([(0, 0), (3, 0), (2, 3), (0, 4)], facecolor=GOLD, alpha=0.2, edgecolor=INK, lw=1.6)
    )
    path = B.interior(a, b, [-3, -4], [0.35, 0.35])
    ax.plot(*path.T, "o-", color=RUST, ms=4, lw=1.4)
    for p in path[[0, 1, 2, 4, 7]]:
        values, vectors = np.linalg.eigh(B.hessian(a, b, p))
        ax.add_patch(
            Ellipse(
                p,
                *(2 / np.sqrt(values)),
                angle=np.degrees(np.arctan2(vectors[1, 0], vectors[0, 0])),
                facecolor=BLUE,
                alpha=0.18,
                edgecolor=BLUE,
            )
        )
    ax.set(aspect="equal", xlim=(-0.1, 3.2), ylim=(-0.1, 4.15), xticks=[], yticks=[])
    return fig
