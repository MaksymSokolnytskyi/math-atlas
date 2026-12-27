"""Вінберг, гл. 12 §4 — драбина ваг, оболонки водню, полярне сяйво, реліктове випромінювання,
піони на протонах."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import LinearSegmentedColormap

from mathkit.core import sl2_representations as S
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "al.12.04"
GREY = "#bbbbbb"
TAU = 2 * np.pi
HEAT = LinearSegmentedColormap.from_list(
    "heat", ["#17406d", "#6ea0c9", "#f4efe2", "#dd9166", "#8c2f16"]
)


def _sphere(m, n):
    phi, theta = np.meshgrid(np.linspace(0, TAU, m), np.linspace(0, np.pi, n))
    return theta, phi


@figure(
    f"{NODE}-ladder",
    node=NODE,
    kind="webp",
    fps=15,
    caption="П'ятивимірне незвідне представлення: сферичні функції другого порядку. Відстань від центра — модуль функції, колір — знак. Числа — модулі ваг (дійсна форма змішує $+$ і $-$). Повороти перемішують усі п'ять форм, і менших наборів, замкнених відносно поворотів, тут немає.",
)
def ladder(rng):
    fig = plt.figure(figsize=(8.0, 2.5))
    ax = fig.add_axes((-0.3, -0.95, 1.6, 2.9), projection="3d", computed_zorder=False)
    ax.set_axis_off()
    ax.set_box_aspect((5.4, 1.4, 1.4), zoom=1.0)
    ax.set(xlim=(-5.4, 5.4), ylim=(-1.4, 1.4), zlim=(-1.4, 1.4))
    ax.view_init(16, -90)
    theta, phi = _sphere(30, 18)
    unit = np.stack([np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)])
    bodies = []
    for i, m in enumerate((2, 1, 0, -1, -2)):
        f = S.real_harmonic(2, m, theta, phi)
        bodies.append(
            (
                2.15 * (i - 2),
                1.75 * np.abs(f) * unit,
                np.where(f[:-1, :-1] + f[1:, 1:] > 0, "#dc9a78", "#8fb3d6"),
            )
        )
        fig.text(0.5 + 0.176 * (i - 2), 0.05, f"${2 * abs(m)}$", ha="center", fontsize=13)
    skins = []

    def draw(k):
        while skins:
            skins.pop().remove()
        c, s = np.cos(TAU * k / 72), np.sin(TAU * k / 72)
        for x, body, tone in bodies:
            skins.append(
                ax.plot_surface(
                    c * body[0] - s * body[1] + x,
                    s * body[0] + c * body[1],
                    body[2],
                    facecolors=tone,
                    lw=0,
                    rstride=1,
                    cstride=1,
                    zorder=2,
                )
            )
        return []

    return FuncAnimation(fig, draw, frames=72)


@figure(
    f"{NODE}-shells",
    node=NODE,
    caption="Перші чотири оболонки водню. Квадрат — стан: дві ваги двох груп $SU_2$. Колір — момент $l$ відносно звичайних поворотів: куточки з $1$, $3$, $5$, $7$ клітинок складаються в квадрат.",
)
def shells(rng):
    fig, axes = plt.subplots(1, 4, figsize=(8.0, 2.6), layout="constrained")
    tones = (GOLD, BLUE, GREEN, RUST)
    for k, ax in enumerate(axes):
        for a in range(k + 1):
            for b in range(k + 1):
                ax.add_patch(
                    plt.Rectangle((a + 0.06, b + 0.06), 0.88, 0.88, color=tones[max(a, b)], lw=0)
                )
        ax.set(
            xlim=(-0.1, 4.1), ylim=(-0.1, 4.1), aspect="equal", title=f"$n={k + 1}$: {(k + 1) ** 2}"
        )
        ax.set_axis_off()
    for degree, name in enumerate("spdf"):
        axes[0].text(
            1.5,
            3.6 - 0.8 * degree,
            f"${name}$: $l={degree}$",
            color=tones[degree],
            fontsize=12,
            va="center",
        )
    return fig


@figure(
    f"{NODE}-aurora",
    node=NODE,
    caption="Рівні атома кисню, що світять у полярному сяйві. Обидва переходи заборонені для звичайного випромінювання, тому атом чекає: $0{,}7$ с для зеленого світла і майже дві хвилини для червоного. Праворуч — висоти, де це світло видно.",
)
def aurora(rng):
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(7.4, 3.7), layout="constrained", width_ratios=(1.35, 1)
    )
    levels = ((0.0, "$l=1$, спін 1"), (1.967, "$l=2$, спін 0"), (4.190, "$l=0$, спін 0"))
    for energy, name in levels:
        left.plot([0, 1], [energy, energy], color=INK, lw=3)
        left.text(1.06, energy, name, va="center")
    for x, a, b, tone, name in (
        (0.35, 4.19, 1.967, "#3f9b3f", "557,7 нм\n0,7 с"),
        (0.65, 1.967, 0, "#c23b2e", "630 нм\n110 с"),
    ):
        left.annotate(
            "",
            (x, b + 0.04),
            (x, a - 0.04),
            arrowprops={"arrowstyle": "-|>", "color": tone, "lw": 3.4},
        )
        left.text(x + 0.05, (a + b) / 2, name, color=tone, va="center", fontsize=10)
    left.set(xlim=(-0.05, 1.75), ylim=(-0.3, 4.6), xticks=[], ylabel="енергія, еВ")
    height, x = np.meshgrid(np.linspace(80, 320, 240), np.linspace(0, 1, 160), indexing="ij")
    fold = 0.5 + 0.28 * np.sin(23 * x + 2.5 * np.sin(6 * x)) + 0.22 * np.sin(57 * x + 1.3)
    green = np.exp(-(((height - 118 - 10 * fold) / 26) ** 2)) * (0.35 + 0.65 * fold)
    red = np.exp(-(((height - 235) / 48) ** 2)) * (0.3 + 0.4 * fold)
    picture = np.stack(
        [
            0.05 + 0.85 * red + 0.2 * green,
            0.06 + 0.9 * green + 0.1 * red,
            0.14 + 0.25 * green + 0.15 * red,
        ],
        -1,
    )
    right.imshow(np.clip(picture, 0, 1), origin="lower", extent=(0, 1, 80, 320), aspect="auto")
    right.set(xticks=[], yticks=[100, 200, 300], ylabel="висота, км")
    return fig


@figure(
    f"{NODE}-sky",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Випадкове небо, складене з функцій лише одного порядку: $l=2$, $l=6$, $l=16$. Поворот змінює кожен коефіцієнт, але не суму їхніх квадратів. Велетенських плям на небі всього кілька, тож їх середню силу неможливо виміряти точно.",
)
def sky(rng):
    fig = plt.figure(figsize=(8.0, 2.8))
    theta, phi = _sphere(121, 61)
    unit = np.stack([np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)])
    stages = []
    for i, degree in enumerate((2, 6, 16)):
        ax = fig.add_axes((i / 3 - 0.06, -0.17, 0.45, 1.34), projection="3d", computed_zorder=False)
        ax.set_axis_off()
        ax.set_box_aspect((1, 1, 1), zoom=1.12)
        ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
        f = sum(
            a * S.real_harmonic(degree, m, theta, phi)
            for a, m in zip(
                rng.normal(size=2 * degree + 1), range(-degree, degree + 1), strict=True
            )
        )
        f = f / (2.2 * np.sqrt((f**2 * np.sin(theta)).sum() / np.sin(theta).sum()))
        ax.plot_surface(
            *unit,
            facecolors=HEAT(0.5 + 0.5 * np.clip(f, -1, 1)),
            lw=0,
            rstride=1,
            cstride=1,
            shade=False,
            antialiased=False,
            rasterized=True,
        )
        stages.append(ax)

    def draw(k):
        for ax in stages:
            ax.view_init(18, 360 * k / 60)
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-delta",
    node=NODE,
    caption="Імовірність розсіяння піона на протоні біля енергії $\\Delta$-частинки (проста резонансна крива, верх позитивного піона взято за $9$). Негативний піон розсіюється втричі рідше, і то здебільшого з перетворенням на нейтральний.",
)
def delta(rng):
    fig, ax = plt.subplots(figsize=(6.4, 3.3), layout="constrained")
    mass = np.linspace(1100, 1400, 400)
    curve = 58.5**2 / ((mass - 1232) ** 2 + 58.5**2)
    for size, tone, name in (
        (9, RUST, "$\\pi^+p\\to\\pi^+p$"),
        (2, BLUE, "$\\pi^-p\\to\\pi^0n$"),
        (1, GREEN, "$\\pi^-p\\to\\pi^-p$"),
    ):
        ax.plot(mass, size * curve, color=tone, lw=2.4)
        ax.text(
            1240 if size > 1 else 1330,
            size + 0.12 if size > 1 else 0.62,
            name,
            color=tone,
            va="bottom",
        )
    ax.set(
        xlim=(1100, 1400),
        ylim=(0, 10.4),
        yticks=[1, 2, 9],
        xticks=[1100, 1232, 1400],
        xlabel="повна енергія, МеВ",
    )
    return fig
