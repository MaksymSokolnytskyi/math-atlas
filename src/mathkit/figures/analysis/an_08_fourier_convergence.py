"""Додаток Шварца (с. 502–521) — часткові суми ряду Фур'є, локалізація, промені зірок,
струна, тихий тон біля гучного, сталі Лебега."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import fourier_convergence as F
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.08.01"
GREY = "#bbbbbb"
TAU = 2 * np.pi
GRID = np.arange(2048) / 2048


@figure(
    f"{NODE}-corner",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Часткові суми ряду Фур'є для трьох функцій. Ліворуч стрибок: у самій точці стрибка сума завжди проходить посередині. У центрі кут: збіжність рівномірна, але повільна. Праворуч гладка функція: кількох членів уже досить.",
)
def corner(rng):
    x = GRID
    shapes = (
        np.where(x < 0.5, 0.8, -0.8),
        0.9 - 3.6 * np.abs(x - 0.5),
        1.1 * np.exp(1.2 * np.cos(TAU * (x - 0.4))) / np.exp(1.2) - 0.4,
    )
    fig, axes = plt.subplots(1, 3, figsize=(8.6, 2.7), layout="constrained")
    lines = []
    for ax, f, tone in zip(axes, shapes, (RUST, BLUE, GREEN), strict=True):
        ax.plot(x, f, color=GREY, lw=4)
        lines.append(ax.plot([], [], color=tone, lw=1.8)[0])
        ax.set(xlim=(0, 1), ylim=(-1.25, 1.25), xticks=[], yticks=[])
    axes[0].plot([0.5], [0], "o", color=INK, ms=7, zorder=5)
    note = axes[1].set_title("")

    def draw(k):
        n = round(1.09 ** min(k, 44)) + min(k, 6)
        for line, f in zip(lines, shapes, strict=True):
            line.set_data(x, F.partial_sum(f, n))
        note.set_text(f"$N={n}$")
        return []

    return FuncAnimation(fig, draw, frames=58)


@figure(
    f"{NODE}-local",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Дві функції збігаються лише всередині смуги, а поза нею зовсім різні. Коефіцієнти Фур'є в них різні всі. Але часткові суми всередині смуги зближуються: поведінка ряду в точці залежить лише від функції поблизу неї.",
)
def local(rng):
    x = GRID
    common = 0.5 * np.abs(x - 0.5) * 6 - 0.4
    f = common
    g = np.where(np.abs(x - 0.5) < 0.17, common, np.where(x < 0.5, -0.9, 0.6 - 1.4 * (x - 0.67)))
    fig, (top, low) = plt.subplots(
        2, 1, figsize=(6.6, 3.9), layout="constrained", height_ratios=(2, 1)
    )
    for ax in (top, low):
        ax.axvspan(0.33, 0.67, color=GOLD, alpha=0.18, lw=0)
        ax.set(xlim=(0, 1), xticks=[], yticks=[])
    a = top.plot([], [], color=BLUE, lw=1.8)[0]
    b = top.plot([], [], color=RUST, lw=1.8)[0]
    c = low.plot([], [], color=INK, lw=1.4)[0]
    top.set(ylim=(-1.3, 1.4))
    low.set(ylim=(-0.55, 0.55), ylabel="різниця")

    def draw(k):
        n = 2 + round(1.085 ** min(k, 52))
        s, r = F.partial_sum(f, n), F.partial_sum(g, n)
        a.set_data(x, s)
        b.set_data(x, r)
        c.set_data(x, s - r)
        return []

    return FuncAnimation(fig, draw, frames=66)


@figure(
    f"{NODE}-spikes",
    node=NODE,
    caption="Угорі — форма отвору телескопа, унизу — зображення однієї точкової зірки (яскравість у логарифмічній шкалі). Шестикутне дзеркало дає шість променів, перпендикулярних до сторін. Кругле дає лише кільця, а чотири розтяжки перед ним — хрест.",
)
def spikes(rng):
    fig, axes = plt.subplots(2, 3, figsize=(7.4, 5.0), layout="constrained", height_ratios=(1, 2.4))
    side = np.linspace(-90, 90, 420)
    kx, ky = np.meshgrid(side + 0.013, side + 0.017)
    corners = [(np.cos(a), np.sin(a)) for a in np.arange(6) * np.pi / 3 + np.pi / 6]
    bar = 0.035
    beams = [
        [(-1, -bar), (1, -bar), (1, bar), (-1, bar)],
        [(-bar, -1), (bar, -1), (bar, 1), (-bar, 1)],
    ]
    disc = F.disc_transform(1, kx, ky)
    cross = disc - sum(F.polygon_transform(b, kx, ky) for b in beams)
    waves = (F.polygon_transform(corners, kx, ky), disc, cross)
    ring = np.linspace(0, TAU, 100)
    for k, (ax, low, wave) in enumerate(zip(axes[0], axes[1], waves, strict=True)):
        if k == 0:
            ax.fill(*np.array(corners).T, color="#f3ead0")
        else:
            ax.fill(np.cos(ring), np.sin(ring), color="#f3ead0")
        if k == 2:
            for b in beams:
                ax.fill(*np.array(b).T, color="#0d1420")
        ax.set(aspect="equal", xlim=(-1.6, 1.6), ylim=(-1.25, 1.25))
        ax.add_patch(plt.Rectangle((-1.6, -1.25), 3.2, 2.5, color="#0d1420", zorder=0))
        ax.set_axis_off()
        level = np.log10(np.abs(wave) ** 2 + 1e-12)
        low.imshow(level, cmap="magma", vmin=-6.2, vmax=0.4, origin="lower")
        low.set_axis_off()
    return fig


@figure(
    f"{NODE}-string",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Струну відтягли в точці на одній сьомій довжини й відпустили. Кут розпадається на два, що біжать назустріч. Унизу — сила обертонів: сьомий і чотирнадцятий (іржаві) відсутні, бо в точці щипка в них вузол.",
)
def string(rng):
    fig, (top, low) = plt.subplots(
        2, 1, figsize=(6.8, 3.9), layout="constrained", height_ratios=(1.7, 1)
    )
    p = 1 / 7
    x = np.linspace(0, 1, 500)
    ghosts = [top.plot([], [], color=BLUE, lw=1, alpha=a)[0] for a in (0.12, 0.2, 0.32)]
    (line,) = top.plot([], [], color=BLUE, lw=2.8)
    top.plot([0, 1], [0, 0], "o", color=INK, ms=8)
    top.set(xlim=(-0.02, 1.02), ylim=(-1.12, 1.12), xticks=[], yticks=[])
    b = np.abs(F.pluck(p, 20)) * np.arange(1, 21)
    b[[6, 13]] = 0
    low.bar(np.arange(1, 21), b, color=BLUE, width=0.62)
    low.plot([7, 14], [0.02, 0.02], "x", color=RUST, ms=9, mew=2.6)
    low.set(xticks=[1, 7, 14, 20], yticks=[], xlabel="номер обертона")

    def draw(k):
        t = 2 * k / 120
        for ghost, back in zip(ghosts, (3, 2, 1), strict=True):
            ghost.set_data(x, F.string(x, t - back * 2 / 120, p, 160))
        line.set_data(x, F.string(x, t, p, 160))
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-tone",
    node=NODE,
    caption="Спектр запису, де є гучний тон і поруч тон у тисячу разів слабший (позначено стрілкою). Іржава крива — обрізаний запис як є: слабкий тон потонув у хвостах гучного. Синя — той самий запис, плавно зведений до нуля на кінцях.",
)
def tone(rng):
    n = 4096
    t = np.arange(n) / n
    signal = np.cos(TAU * 40.37 * t + 0.4) + 1e-3 * np.cos(TAU * 55.2 * t)
    pad = 16
    f = np.arange(n * pad // 2 + 1) / pad
    fig, ax = plt.subplots(figsize=(7.4, 3.3), layout="constrained")
    for weight, colour, name in (
        (np.ones(n), RUST, "різкий обрив"),
        (2 * np.sin(np.pi * t) ** 2, BLUE, "плавне вікно"),
    ):
        ax.semilogy(
            f,
            2 * np.abs(np.fft.rfft(signal * weight, n * pad)) / n + 1e-9,
            color=colour,
            lw=1.4,
            label=name,
        )
    ax.annotate(
        "",
        (55.2, 1.3e-3),
        (55.2, 1.5e-1),
        arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.6},
    )
    ax.set(xlim=(25, 75), ylim=(1e-6, 3), xlabel="частота", ylabel="амплітуда")
    ax.legend(frameon=False, loc="upper right")
    return fig


@figure(
    f"{NODE}-lebesgue",
    node=NODE,
    caption="Ліворуч — ядро Діріхле для $N=12$: площа зі знаком завжди одиниця, а сума модулів площ росте. Праворуч — ця сума залежно від $N$ (шкала логарифмічна). Пряма дуже полога: щоб похибка могла зрости вдесятеро, треба понад два мільярди членів.",
)
def lebesgue(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(8.0, 3.2), layout="constrained")
    t = np.linspace(-0.5, 0.5, 2001)
    r = F.dirichlet(12, t)
    left.fill_between(t, r, 0, where=r >= 0, color=BLUE, alpha=0.75, lw=0)
    left.fill_between(t, r, 0, where=r < 0, color=RUST, alpha=0.75, lw=0)
    left.set(xticks=[-0.5, 0, 0.5], yticks=[0], xlim=(-0.5, 0.5))
    orders = np.unique(np.geomspace(1, 1e5, 26).astype(int))
    right.semilogx(orders, [F.lebesgue_constant(int(n)) for n in orders], "o", color=BLUE, ms=6)
    far = np.geomspace(1, 1e11, 50)
    right.semilogx(far, 4 / np.pi**2 * np.log(far) + 1.2703, color=INK, lw=1.4)
    right.axhline(10, color=RUST, ls="--", lw=1.4)
    right.set(xlim=(1, 1e11), ylim=(0, 12), xlabel="$N$", yticks=[0, 5, 10])
    return fig
