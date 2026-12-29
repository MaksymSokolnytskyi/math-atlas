"""Шабат, ч. 2, §2 — голоморфність кількох змінних: розрив при нарізній гладкості, ядро на остові, кроки теореми Гартогса,
квадранти частот; розподіл місць, форми ліній двовимірного спектра, відновлення таблиці, два регулятори."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap

from mathkit.core import several as S
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.06.02"
GREY = "#bbbbbb"
PALE = "#e3e8e6"
TURN = np.linspace(0, 2 * np.pi, 181)


def _space(fig, spot, x, z, zoom=1.35):
    ax = fig.add_subplot(spot, projection="3d", computed_zorder=False)
    ax.set(xlim=(-x, x), ylim=(-x, x), zlim=(-z, z))
    ax.set_box_aspect((x, x, z), zoom=zoom)
    ax.set_axis_off()
    return ax


@figure(
    f"{NODE}-separate",
    node=NODE,
    kind="webp",
    fps=15,
    caption="$\\frac{xy}{x^2+y^2}$: уздовж кожної прямої, паралельної осі, функція гладка, а на самих осях (іржава) тотожно нуль. Проте в нулі поверхня рветься: на кожному промені своя висота, від $-\\frac12$ до $\\frac12$. Для голоморфних функцій таке неможливе.",
)
def separate(rng):
    r, a = np.meshgrid(np.linspace(0.02, 1, 16), np.linspace(0, 2 * np.pi, 121))
    fig = plt.figure(figsize=(5.4, 4.0))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = _space(fig, 111, 1.0, 0.72, 1.35)
    ax.plot_surface(
        r * np.cos(a),
        r * np.sin(a),
        np.sin(2 * a) / 2,
        cmap="YlGnBu_r",
        rcount=121,
        ccount=16,
        linewidth=0.25,
        edgecolor="#33333355",
        alpha=0.95,
    )
    for x, y in ((1, 0), (0, 1)):
        ax.plot([-x, x], [-y, y], [0.01, 0.01], color=RUST, lw=3)
    ax.plot([0, 0], [0, 0], [-0.5, 0.5], color=INK, lw=3)

    def draw(k):
        ax.view_init(elev=32, azim=3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-kernel",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Значення в точці бікруга — зважене середнє по остову, тобто по тору. Ліворуч точки $z_1$ і $z_2$ у своїх кругах, праворуч вага $P(\\zeta_1,z_1)P(\\zeta_2,z_2)$ на торі: чим ближче обидві до межі, тим вужча пляма. Уся решта тривимірної межі не бере участі.",
)
def kernel(rng):
    fig = plt.figure(figsize=(8.0, 3.8))
    fig.subplots_adjust(0, 0, 1, 1, 0, 0)
    ax = _space(fig, 122, 1.55, 0.75, 1.45)
    discs = [fig.add_axes((0.02 + 0.235 * i, 0.22, 0.22, 0.56)) for i in range(2)]
    s, t = np.meshgrid(np.linspace(0, 2 * np.pi, 73), np.linspace(0, 2 * np.pi, 37))
    torus = (
        (1.05 + 0.45 * np.cos(t)) * np.cos(s),
        (1.05 + 0.45 * np.cos(t)) * np.sin(s),
        0.45 * np.sin(t),
    )
    cmap = plt.get_cmap("YlOrRd")

    def draw(k):
        q = 2 * np.pi * k / 100
        z = (
            0.75 * (0.5 - 0.5 * np.cos(q)) * np.exp(1j * (0.6 + q)),
            0.7 * (0.5 - 0.5 * np.cos(2 * q)) * np.exp(1j * (1 + 2 * q)),
        )
        weight = 1.0
        for angle, w in zip((s, t), z, strict=True):
            weight = weight * (1 - abs(w) ** 2) / np.abs(np.exp(1j * angle) - w) ** 2
        for art in list(ax.collections):
            art.remove()
        ax.plot_surface(
            *torus,
            facecolors=cmap(np.clip(np.log1p(weight) / np.log(20), 0.03, 1)),
            rcount=37,
            ccount=73,
            linewidth=0.2,
            edgecolor="#55555533",
            shade=False,
        )
        ax.view_init(elev=48, azim=-60)
        for spot, w, color, name in zip(discs, z, (BLUE, GREEN), ("$z_1$", "$z_2$"), strict=True):
            spot.clear()
            spot.fill(np.cos(TURN), np.sin(TURN), color=PALE, lw=0)
            spot.plot(np.cos(TURN), np.sin(TURN), color=INK, lw=1.4)
            spot.plot([w.real], [w.imag], "o", color=color, ms=10, mec=INK)
            spot.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), aspect="equal", title=name)
            spot.set_axis_off()
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-steps",
    node=NODE,
    caption="Теорема Гартогса за три кроки, вигляд згори на простір $'z$. Ліворуч: лема Осґуда дає обмеженість над *якимось* маленьким кругом $'W$. Посередині: навколо його центра беремо великий круг $'V$, що накриває нуль. Праворуч: лема Гартогса переносить голоморфність з $'W$ на $'V$.",
)
def steps(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.0, 3.1), layout="constrained")
    circle = np.exp(1j * TURN)
    a = 0.17 + 0.2j
    for i, ax in enumerate(axes):
        ax.fill(circle.real, circle.imag, color=PALE, lw=0)
        ax.plot(circle.real, circle.imag, color=INK, lw=1.4)
        c = circle / 3
        ax.plot(c.real, c.imag, color=INK, lw=1, ls="--")
        v = a + 2 / 3 * circle
        if i:
            ax.fill(v.real, v.imag, color=BLUE, alpha=0.45 if i == 2 else 0.0, lw=0)
            ax.plot(v.real, v.imag, color=BLUE, lw=2.4)
        w = a + 0.09 * circle
        ax.fill(w.real, w.imag, color=RUST, alpha=0.85, lw=0)
        ax.plot([0], [0], "o", color=INK, ms=5)
        ax.set(xlim=(-1.05, 1.05), ylim=(-1.05, 1.05), aspect="equal")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-quadrants",
    node=NODE,
    caption="Гармоніки $e^{i(k_1t_1+k_2t_2)}$ на остові бікруга. Дійсна частина голоморфної функції містить лише сині частоти (однакові знаки). Довільні дійсні дані на торі містять ще й іржаві, і саме вони заважають бути плюригармонічною. В одній змінній (вісь) зайвих немає.",
)
def quadrants(rng):
    fig, ax = plt.subplots(figsize=(4.3, 4.0), layout="constrained")
    k = np.arange(-5, 6)
    x, y = np.meshgrid(k, k)
    good = x * y >= 0
    ax.axhline(0, color=GREY, lw=1, zorder=0)
    ax.axvline(0, color=GREY, lw=1, zorder=0)
    ax.scatter(x[good], y[good], s=70, color=BLUE, edgecolors=INK, linewidths=0.6)
    ax.scatter(x[~good], y[~good], s=70, facecolors="none", edgecolors=RUST, linewidths=1.8)
    ax.set(xlabel="$k_1$", ylabel="$k_2$", aspect="equal", xticks=[-5, 0, 5], yticks=[-5, 0, 5])
    return fig


@figure(
    f"{NODE}-seats",
    node=NODE,
    caption="Спільний розподіл мандатів двох партій у $199$ округах. Ліворуч округи незалежні: купка вузька, прогноз майже певний. Праворуч додано спільне для всієї країни відхилення: розподіл витягнувся вздовж прямої. Пунктир — більшість у $100$ місць.",
)
def seats(rng):
    margins = _margins()
    alone = S.seats(*S.district_chances(margins))
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.9), layout="constrained")
    for ax, table in zip(axes, (alone, S.with_swing(margins, 0.3)), strict=True):
        ax.imshow(
            np.sqrt(np.clip(table.T, 0, None)),
            origin="lower",
            cmap="YlGnBu",
            extent=(-0.5, 199.5, -0.5, 199.5),
        )
        ax.axvline(99.5, color=RUST, lw=1.6, ls="--")
        ax.axhline(99.5, color=RUST, lw=1.6, ls="--")
        ax.set(xlim=(50, 150), ylim=(30, 125), xlabel="місця першої партії")
    axes[0].set_ylabel("місця другої")
    return fig


def _margins():
    return np.random.default_rng(7).normal(0.32, 1.1, 199)


@figure(
    f"{NODE}-spectra",
    node=NODE,
    caption="Чотири резонанси у двовимірному спектрі. Ліворуч виміряно лише дійсну частину: кожен пік — хрест із від'ємними пелюстками (іржаві), хвости накладаються, слабкий пік потонув. Праворуч чотири вимірювання на точку: форма чиста, всі чотири піки видно.",
)
def spectra(rng):
    x, y = np.meshgrid(np.linspace(-14, 14, 500), np.linspace(-14, 14, 500))
    peaks = ((-5, 4, 1.0), (2.5, 4.5, 1.0), (-4.5, -5, 1.0), (2.5, -4.6, 0.12))
    level = np.array([0.02, 0.04, 0.08, 0.16, 0.32, 0.64])
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.1), layout="constrained")
    for ax, shape in zip(axes, (S.twisted, S.absorption), strict=True):
        z = sum(h * shape(x - a, y - b) for a, b, h in peaks)
        ax.contour(x, y, z, levels=level, colors=[BLUE], linewidths=1.1)
        ax.contour(x, y, z, levels=-level[::-1], colors=[RUST], linewidths=1.1, linestyles="solid")
        ax.set(aspect="equal", xticks=[], yticks=[])
    return fig


@figure(
    f"{NODE}-square",
    node=NODE,
    kind="webp",
    fps=4,
    caption="Таблиця $32\\times32$: рядки й стовпці — значення многочленів степеня менше $16$. Синє відомо. Щойно в рядку чи стовпці відомо $16$ клітинок, решта обчислюється (золоте). Ліворуч вціліло $45\\,\\%$ випадкових клітинок, праворуч зловмисник сховав квадрат $17\\times17$, і процес стоїть.",
)
def square(rng):
    k = 16
    first = rng.uniform(size=(2 * k, 2 * k)) < 0.45
    second = np.ones((2 * k, 2 * k), dtype=bool)
    second[7 : 7 + k + 1, 9 : 9 + k + 1] = False
    stages = []
    for known in (first, second):
        path, now = [known], known
        for step in range(12):
            new = now.copy()
            if step % 2 == 0:
                new[new.sum(1) >= k] = True
            else:
                new[:, new.sum(0) >= k] = True
            path.append(new)
            now = new
        stages.append(path)
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.8), layout="constrained")
    cmap = ListedColormap(["#f4f1e8", GOLD, BLUE])

    def draw(n):
        for ax, path in zip(axes, stages, strict=True):
            ax.clear()
            now = path[min(max(n - 3, 0), len(path) - 1)]
            ax.imshow(now.astype(int) + path[0], cmap=cmap, vmin=0, vmax=2)
            ax.set_xticks(np.arange(-0.5, 2 * k), [])
            ax.set_yticks(np.arange(-0.5, 2 * k), [])
            ax.grid(color="white", lw=0.6)
            ax.tick_params(length=0)
        return []

    return FuncAnimation(fig, draw, frames=20)


@figure(
    f"{NODE}-knobs",
    node=NODE,
    caption="Вихід реакції залежно від температури й часу. Іржаве: крутимо регулятори по черзі, кожен до найкращого, і повземо до вершини дрібними сходинками. Зелене: дев'ять дослідів сіткою навколо старту, їх підігнано *разом*, і вершину (зірка) вгадано одразу.",
)
def knobs(rng):
    fig, ax = plt.subplots(figsize=(6.6, 4.0), layout="constrained")
    u, v = np.meshgrid(np.linspace(-3.6, 2.2, 300), np.linspace(-2.2, 3.6, 300))
    temp, time = (lambda q: 180 + 10 * q), (lambda q: 40 + 10 * q)
    ax.contourf(
        temp(u),
        time(v),
        S.response(u, v),
        levels=[0, 60, 70, 78, 84, 88, 90, 91.5, 92.1],
        cmap="YlGnBu",
        alpha=0.75,
    )
    p = S.one_at_a_time((-2, 2), 5)
    ax.plot(temp(p[:, 0]), time(p[:, 1]), "-", color=RUST, lw=2.4)
    ax.plot(temp(p[::2, 0]), time(p[::2, 1]), "o", color=RUST, ms=6, mec=INK)
    grid = np.array([(-2 + a, 2 + b) for a in (-1, 0, 1) for b in (-1, 0, 1)])
    ax.plot(temp(grid[:, 0]), time(grid[:, 1]), "s", color=GREEN, ms=8, mec=INK)
    ax.plot([180], [40], "*", color=GOLD, ms=20, mec=INK)
    ax.set(xlabel="температура, °C", ylabel="час, хв")
    return fig
