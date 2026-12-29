"""Шабат, ч. 2, §15 — множина особливостей: вкладене ребро, три радіуси, вибух розв'язку, критична точка, шаблони, спіни."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from scipy.integrate import solve_ivp

from mathkit.core import singular_sets as S
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.10.15"
GREY = "#bbbbbb"
FAIR = {"a": 0.5, "b": 0.5}


@figure(
    f"{NODE}-edge",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Доведення теореми Кнезера. Осі — значення $\\varphi_1$, $\\varphi_2$ і параметр $\\operatorname{Im}\\zeta$. Функція голоморфна всюди, крім клина $\\varphi_1\\ge0$, $\\varphi_2\\ge0$ (іржавий). Аналітичні поверхні $S_t$ (сині) опускаються до ребра $\\Gamma$ і торкаються його в одній точці — принцип неперервності продовжує функцію крізь неї.",
)
def edge(rng):
    fig = plt.figure(figsize=(4.8, 4.4))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d")
    r, a = np.meshgrid(np.linspace(0, 0.62, 12), np.linspace(0, 2 * np.pi, 61))
    x, y = r * np.cos(a), r * np.sin(a)
    one, two = 2 * x + x**2 - y**2, -2 * x + x**2 - y**2
    size, tall = 1.3, 0.75
    faces = [
        [(0, 0, -tall), (size, 0, -tall), (size, 0, tall), (0, 0, tall)],
        [(0, 0, -tall), (0, size, -tall), (0, size, tall), (0, 0, tall)],
        [(0, 0, tall), (size, 0, tall), (size, size, tall), (0, size, tall)],
    ]
    ax.add_collection3d(Poly3DCollection(faces, facecolor=RUST, alpha=0.22, edgecolor="none"))
    ax.plot([0, 0], [0, 0], [-tall, tall], color=RUST, lw=3)
    ax.plot([0], [0], [0], "o", color=INK, ms=5)
    ax.set(xlim=(-1.7, 1.3), ylim=(-1.7, 1.3), zlim=(-0.8, 0.8))
    ax.set_box_aspect((3, 3, 1.9), zoom=1.12)
    ax.set_axis_off()
    drawn = []

    def draw(n):
        for item in drawn:
            item.remove()
        drawn.clear()
        t = 0.3 * max(0, 1 - n / 60) ** 1.5
        drawn.append(
            ax.plot_surface(
                one - 2 * t,
                two - 2 * t,
                y,
                color=BLUE,
                alpha=0.5,
                linewidth=0.25,
                edgecolor="#1f3f5d88",
                rstride=3,
                cstride=2,
            )
        )
        drawn.extend(ax.plot(one[:, -1] - 2 * t, two[:, -1] - 2 * t, y[:, -1], color=BLUE, lw=2))
        ax.view_init(elev=28, azim=15 + 40 * np.sin(2 * np.pi * n / 90))
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-radii",
    node=NODE,
    caption="Як знайти особливість, маючи самі ряди. Розкладаємо функцію в трьох точках (хрестики) і беремо радіуси збіжності: три кола сходяться в особливій точці. Радіус з одного центра дає лише відстань; саме тому в доведенні теореми Гартогса центр обертають на кут $\\theta$.",
)
def radii(rng):
    fig, ax = plt.subplots(figsize=(4.6, 4.4), layout="constrained")
    pole = 0.35 + 0.2j
    t = np.linspace(0, 2 * np.pi, 300)
    for angle, color in ((2.6, BLUE), (4.4, GREEN), (0.2, PURPLE)):
        center = 1.3 * np.exp(1j * angle)
        r = S.radius(S.shifted([pole], center))
        circle = center + r * np.exp(1j * t)
        ax.plot(circle.real, circle.imag, color=color, lw=1.6)
        ax.plot([center.real, pole.real], [center.imag, pole.imag], color=color, lw=0.9, ls="--")
        ax.plot(center.real, center.imag, "x", color=color, ms=9, mew=2)
    ax.plot(pole.real, pole.imag, "o", color=RUST, ms=10, zorder=5)
    ax.set(aspect="equal", xticks=[], yticks=[])
    return fig


@figure(
    f"{NODE}-explosion",
    node=NODE,
    caption="$y'=y^2+t$. Ліворуч: розв'язки з різними початковими значеннями і час вибуху кожного (іржаві лінії), передбачений з ряду Тейлора в нулі. Праворуч: час вибуху як функція *комплексного* початкового значення; сітка квадратиків перейшла в криволінійну, а прямі кути збереглися.",
)
def explosion(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), layout="constrained")
    top = lambda t, y: y[0] - 30  # noqa: E731
    top.terminal = True
    for start, color in ((0.5, BLUE), (1, GREEN), (2, PURPLE)):
        run = solve_ivp(
            lambda t, y: y**2 + t, (0, 2), [start], events=top, rtol=1e-9, max_step=0.01
        )
        axes[0].plot(run.t, run.y[0], color=color)
        axes[0].axvline(S.explosion(start).real, color=RUST, lw=1.2, ls="--")
    axes[0].set(ylim=(0, 14), xlim=(0, 1.6), xlabel="$t$", ylabel="$y$")
    fine = np.linspace(0, 1, 25)
    for s in np.linspace(0, 1, 7):
        for line, color in (
            (0.7 + s + 1.2j * (fine - 0.5), BLUE),
            (0.7 + fine + 1.2j * (s - 0.5), GREEN),
        ):
            image = np.array([S.explosion(y, 60) for y in line])
            axes[1].plot(image.real, image.imag, color=color, lw=1.2)
    axes[1].set(aspect="equal", xlabel="$\\mathrm{Re}\\,t_*$", ylabel="$\\mathrm{Im}\\,t_*$")
    return fig


@figure(
    f"{NODE}-critical",
    node=NODE,
    caption="Ліворуч: відношення сусідніх коефіцієнтів ряду намагніченості проти $1/k$. Точки лежать майже на прямій; вона перетинає вісь у $1/t_c$ (риска — точне значення). Праворуч: критична лінія для ґратки з різними зв'язками; точки — з дванадцяти членів ряду, крива — формула Онсаґера.",
)
def critical(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), layout="constrained")
    k = np.arange(1, 12)
    for x, color in ((0.35, BLUE), (0.45, GREEN)):
        r, mu = S.ratios(S.magnetization(x, 12))
        axes[0].plot(1 / k[2:], r[2:], "o", color=color, ms=5)
        slope = (r[-1] - r[-2]) / (1 / k[-1] - 1 / k[-2])
        axes[0].plot([0, 0.36], [mu[-1], mu[-1] + 0.36 * slope], color=color, lw=1)
        axes[0].plot([-0.012, 0.012], [((1 + x) / (1 - x)) ** 2] * 2, color=RUST, lw=3)
    axes[0].set(xlabel="$1/k$", ylabel="$c_k/c_{k-1}$", xlim=(-0.015, 0.37))
    grid = np.linspace(0.02, 0.98, 200)
    axes[1].plot(grid, (1 - grid) / (1 + grid), color=GREY, lw=4)
    some = np.linspace(0.08, 0.9, 12)
    axes[1].plot(
        some,
        [np.sqrt(1 / S.ratios(S.magnetization(x, 12))[1][-1]) for x in some],
        "o",
        color=RUST,
        ms=5,
    )
    axes[1].fill_between(grid, 0, (1 - grid) / (1 + grid), color=GOLD, alpha=0.2, lw=0)
    axes[1].text(0.13, 0.27, "магніт", color=INK)
    axes[1].text(0.6, 0.65, "не магніт", color=INK)
    axes[1].set(xlabel="$e^{-2K_1}$", ylabel="$e^{-2K_2}$", xlim=(0, 1), ylim=(0, 1))
    return fig


@figure(
    f"{NODE}-patterns",
    node=NODE,
    caption="Скільки разів шаблон із трьох літер трапляється в рядку з $400$ випадкових літер $a$, $b$. Середнє однакове, розкид — ні: `aaa` збирається купками, `abb` — розподілений рівно. Криві — нормальні з дисперсією, прочитаною з полюса твірної функції.",
)
def patterns(rng):
    fig, ax = plt.subplots(figsize=(7.4, 3.6), layout="constrained")
    n = np.arange(401)
    for pattern, color in (("abb", BLUE), ("aba", GREEN), ("aaa", RUST)):
        ax.vlines(
            n + {"abb": -0.25, "aba": 0, "aaa": 0.25}[pattern],
            0,
            S.distribution(pattern, FAIR, 400),
            color=color,
            lw=2.2,
            alpha=0.65,
        )
        mean, spread = (400 * v for v in S.moments(pattern, FAIR))
        x = np.linspace(15, 90, 400)
        ax.plot(
            x,
            np.exp(-((x - mean) ** 2) / (2 * spread)) / np.sqrt(2 * np.pi * spread),
            color=color,
            lw=1.4,
            label=pattern,
        )
    ax.set(xlim=(18, 86), ylim=(0, None), xlabel="входжень", ylabel="імовірність")
    ax.legend(frameon=False)
    return fig


@figure(
    f"{NODE}-spins",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Спінове поле, задане парою $(\\zeta^2-1,\\ \\zeta)$. Далеко всі стрілки дивляться вниз, у точці $\\zeta=0$ — теж униз, а в нулях першої функції $\\zeta=\\pm1$ — угору. Скільки разів поле накриває сферу, не залежить від того, де рахувати: двічі.",
)
def spins(rng):
    fig = plt.figure(figsize=(5.2, 3.6))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d")
    axis = np.linspace(-3, 3, 19)
    x, y = np.meshgrid(axis, axis)
    z = x + 1j * y
    v = S.spins(z**2 - 1, z)
    shade = plt.get_cmap("coolwarm")((v[..., 2].ravel() + 1) / 2)
    length = 0.36
    for (px, py), arrow, color in zip(
        np.column_stack([x.ravel(), y.ravel()]), v.reshape(-1, 3), shade, strict=True
    ):
        base, tip = (
            np.array([px, py, 0]) - length / 2 * arrow,
            np.array([px, py, 0]) + length / 2 * arrow,
        )
        ax.plot(*np.array([base, tip]).T, color=color, lw=2)
        ax.plot(*tip[:, None], "o", color=color, ms=3)
    ax.set(xlim=(-3, 3), ylim=(-3, 3), zlim=(-0.8, 0.8))
    ax.set_box_aspect((6, 6, 1.6), zoom=1.35)
    ax.set_axis_off()

    def draw(n):
        ax.view_init(elev=38, azim=3.6 * n)
        return []

    return FuncAnimation(fig, draw, frames=100)
