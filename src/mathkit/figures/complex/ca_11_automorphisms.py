"""Шабат, ч. 2, §16 — автоморфізми: зсуви, басейн Фату, простір швидкостей, поворот від розгонів, номери замовлень, спуск."""

from __future__ import annotations

from itertools import pairwise

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle

from mathkit.core import domain_automorphisms as D
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.11.16"
GREY = "#bbbbbb"


@figure(
    f"{NODE}-shears",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Нелінійні автоморфізми площини: три зсуви один за одним. Кожен рухає точки лише вздовж однієї осі на величину, що залежить від іншої, тож обернути його — відняти те саме. Сітка скручується довільно, а площа кожної клітинки не міняється.",
)
def shears(rng):
    fig, ax = plt.subplots(figsize=(4.6, 4.4))
    fig.subplots_adjust(0, 0, 1, 1)
    a = np.linspace(-1.6, 1.6, 17)
    fine = np.linspace(-1.6, 1.6, 120)
    lines = [np.array([np.full_like(fine, c), fine]) for c in a] + [
        np.array([fine, np.full_like(fine, c)]) for c in a
    ]
    drawn = [ax.plot([], [], color=BLUE if k < 17 else GREEN, lw=1.1)[0] for k in range(34)]
    (patch,) = ax.fill([0, 1, 1], [0, 0, 1], color=RUST, alpha=0.6)
    s = np.linspace(0, 1, 40)
    square = np.hstack(
        [
            [0.4 + 0.6 * s, 0 * s],
            [1 + 0 * s, 0.6 * s],
            [1 - 0.6 * s, 0.6 + 0 * s],
            [0.4 + 0 * s, 0.6 - 0.6 * s],
        ]
    )
    ax.set(xlim=(-3, 3), ylim=(-2.9, 2.9), aspect="equal")
    ax.set_axis_off()

    def move(p, time):
        x, y = p
        x = x + 1.1 * np.sin(1.6 * y) * np.clip(time, 0, 1)
        y = y + 0.9 * np.sin(1.4 * x) * np.clip(time - 1, 0, 1)
        x = x - 0.9 * np.cos(1.7 * y) * np.clip(time - 2, 0, 1)
        return x, y

    def draw(n):
        time = np.clip((n - 5) / 25, 0, 3)
        whole = np.floor(time)
        time = whole + 0.5 - 0.5 * np.cos(np.pi * (time - whole))
        for item, line in zip(drawn, lines, strict=True):
            item.set_data(*move(line, time))
        patch.set_xy(np.column_stack(move(square, time)))
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-basin",
    node=NODE,
    caption="Приклад Фату, дійсна частина. Світла область — точки, з яких ітерації згасають до нуля; тони за нею — як швидко розбігаються решта. Відображення $f$ вміщує в неї *всю* площину: лінії — образи прямих $z_1=\\mathrm{const}$ (сині) і $z_2=\\mathrm{const}$ (зелені). Іржава точка — $(1,1)$.",
)
def basin(rng):
    fig, ax = plt.subplots(figsize=(5.6, 5), layout="constrained")
    x, y = np.meshgrid(np.linspace(-3, 3, 500), np.linspace(-2.2, 2.2, 400))
    late = D.fate(x, y, 40)
    ax.imshow(
        np.where(late > 0, np.log(late), np.nan),
        extent=(-3, 3, -2.2, 2.2),
        origin="lower",
        cmap="YlOrBr_r",
        alpha=0.75,
        aspect="auto",
        interpolation="nearest",
    )
    t = np.linspace(-14, 14, 3000)
    for c in np.arange(-3, 3.1, 0.5):
        for z1, z2, color in ((c + 0 * t, t, BLUE), (t, c + 0 * t, GREEN)):
            u, v = D.fatou_map(z1, z2)
            far = (np.abs(u) > 5) | (np.abs(v) > 5)
            ax.plot(np.where(far, np.nan, u), np.where(far, np.nan, v), color=color, lw=0.8)
    ax.plot(1, 1, "o", color=RUST, ms=8)
    ax.set(xlim=(-3, 3), ylim=(-2.2, 2.2), xlabel="$x_{k-1}$", ylabel="$x_k$")
    return fig


@figure(
    f"{NODE}-velocities",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Простір швидкостей — круг, край якого — швидкість світла. Анімація показує його з корабля, що розганяється вправо до $0{,}8$ швидкості світла. Це автоморфізм (6) для дійсних $a$: прямі лишаються прямими, край — на місці, а все всередині зсувається назад.",
)
def velocities(rng):
    fig, ax = plt.subplots(figsize=(4.4, 4.4))
    fig.subplots_adjust(0, 0, 1, 1)
    ax.add_patch(Circle((0, 0), 1, facecolor="none", edgecolor=INK, lw=1.6))
    lines = []
    for c in np.linspace(-0.9, 0.9, 13):
        reach = np.sqrt(1 - c**2)
        s = np.linspace(-reach, reach, 40)
        lines += [(np.column_stack([c + 0 * s, s]), BLUE), (np.column_stack([s, c + 0 * s]), GREEN)]
    drawn = [ax.plot([], [], color=color, lw=1)[0] for _, color in lines]
    t = np.linspace(0, 2 * np.pi, 80)
    ring = 0.3 * np.column_stack([np.cos(t), np.sin(t)])
    (disc,) = ax.fill(*ring.T, color=RUST, alpha=0.5)
    ax.set(xlim=(-1.05, 1.05), ylim=(-1.05, 1.05), aspect="equal")
    ax.set_axis_off()

    def draw(n):
        speed = 0.8 * (0.5 - 0.5 * np.cos(2 * np.pi * n / 90))
        a = np.array([speed, 0.0])
        for item, (line, _) in zip(drawn, lines, strict=True):
            item.set_data(*D.ball_map(line, a).T)
        disc.set_xy(D.ball_map(ring, a))
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-turn",
    node=NODE,
    caption="Три розгони, після яких корабель знову стоїть: $0\\to a\\to b\\to0$. Ліворуч — трикутник у просторі швидкостей. Праворуч — на який кут повернувся корабель; крапки — дефект трикутника ($180^\\circ$ мінус сума кутів, тобто його площа в геометрії Лобачевського).",
)
def turn(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.6), layout="constrained", width_ratios=(1, 1.5))
    ax = axes[0]
    ax.add_patch(Circle((0, 0), 1, facecolor="none", edgecolor=INK, lw=1.4))
    corners = np.array([[0, 0], [0.8, 0], [0, 0.8], [0, 0]])
    ax.fill(*corners.T, color=GOLD, alpha=0.35)
    for p, q in pairwise(corners):
        ax.annotate("", q, p, arrowprops={"arrowstyle": "->", "color": BLUE, "lw": 1.8})
    ax.text(0.83, -0.12, "$a$")
    ax.text(-0.14, 0.82, "$b$")
    ax.set(xlim=(-1.05, 1.05), ylim=(-1.05, 1.05), aspect="equal")
    ax.set_axis_off()
    speed = np.linspace(0.01, 0.995, 120)
    axes[1].plot(speed, [np.degrees(D.turn([v, 0], [0, v])) for v in speed], color=BLUE)
    some = np.linspace(0.1, 0.95, 12)
    axes[1].plot(
        some,
        [90 - 2 * np.degrees(np.arctan(np.sqrt(1 - v**2))) for v in some],
        "o",
        color=RUST,
        ms=5,
    )
    axes[1].set(
        xlabel="швидкість у частках швидкості світла",
        ylabel="поворот, градусів",
        xlim=(0, 1),
        ylim=(0, 90),
    )
    return fig


@figure(
    f"{NODE}-orders",
    node=NODE,
    caption="Номери замовлень від $0$ до $4095$: по горизонталі справжній, по вертикалі замаскований. Після одного зсуву і після двох структуру видно, після чотирьох — ні. Усі чотири картинки — перестановки: у кожному стовпці й рядку рівно одна точка.",
)
def orders(rng):
    fig, axes = plt.subplots(1, 4, figsize=(10, 2.7), layout="constrained")
    n = np.arange(4096)
    for ax, count in zip(axes, (1, 2, 3, 4), strict=True):
        ax.plot(n, D.disguise(n, 4096, (11, 22, 33, 44)[:count]), ".", color=BLUE, ms=1.6)
        ax.set(
            xticks=[],
            yticks=[],
            title=f"зсувів: {count}",
            aspect="equal",
            xlim=(0, 4096),
            ylim=(0, 4096),
        )
    return fig


@figure(
    f"{NODE}-descent",
    node=NODE,
    caption="Та сама задача в трьох системах координат, повернутих на $0^\\circ$, $23^\\circ$ і $45^\\circ$ (траєкторії повернуто назад). Звичайний спуск (ліворуч) іде однаково: три криві збіглися. Adam (праворуч) — щоразу інакше.",
)
def descent(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), layout="constrained", sharey=True)
    matrix, start = np.diag([25.0, 1.0]), np.array([1.0, 1.0])
    x, y = np.meshgrid(np.linspace(-1.1, 1.25, 200), np.linspace(-0.45, 1.15, 160))
    for ax, method, rate, name in (
        (axes[0], "plain", 0.03, "спуск"),
        (axes[1], "adam", 0.05, "Adam"),
    ):
        ax.contour(
            x,
            y,
            12.5 * x**2 + 0.5 * y**2,
            levels=[0.03, 0.2, 0.7, 2, 5, 11],
            colors=GREY,
            linewidths=0.8,
        )
        for angle, color, width in ((0, BLUE, 4), (0.4, GREEN, 2.4), (np.pi / 4, RUST, 1.1)):
            path = D.rotated_descent(matrix, start, angle, 60, rate, method)
            ax.plot(*path.T, color=color, lw=width, label=f"{np.degrees(angle):.0f}°")
        ax.set(title=name, xticks=[], yticks=[], xlim=(-1.1, 1.25), ylim=(-0.45, 1.15))
    axes[1].legend(frameon=False, loc="lower left")
    return fig
