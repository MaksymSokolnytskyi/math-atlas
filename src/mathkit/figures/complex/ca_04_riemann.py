"""Шабат, ч. 1, §11 — теорема Рімана: ітерація з доведення, мережі в різних областях, автоморфізми, компактність;
монети, квадратна лінія, задньокермовий велосипед, суміщення карт."""

from __future__ import annotations

import colorsys

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.collections import EllipseCollection
from matplotlib.path import Path

from mathkit.core import riemann_map as R
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.04.11"
GREY = "#bbbbbb"
PALE = "#e3e8e6"
CIRCLE = np.exp(1j * np.linspace(0, 2 * np.pi, 361))

ELL = np.array([-1 - 1j, 1 - 1j, 1, 0, 1j, -1 + 1j])
ELL_CENTRE = -0.45 - 0.45j
STAR = np.array(
    [(1.0 if k % 2 == 0 else 0.45) * np.exp(1j * np.pi * (k / 5 + 0.5)) for k in range(10)]
)


def _bare(ax, size, centre=0j):
    ax.set(
        xlim=(centre.real - size, centre.real + size), ylim=(centre.imag - size, centre.imag + size)
    )
    ax.set_aspect("equal")
    ax.set_axis_off()


def _ell_map() -> R.DiscMap:
    return R.DiscMap(R.polygon_edge(ELL), ELL_CENTRE, 30, R.corner_poles(0, 1 + 1j, 1.0, 30))


@figure(
    f"{NODE}-koebe",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Доведення в дії. Беремо найближчу до центра точку межі (іржава), якої образ не досягає, і робимо крок із доведення: дробово-лінійне перетворення, корінь, ще одне. Розтяг у центрі щоразу росте, а отже, росте й образ, поки не заповнить увесь круг.",
)
def koebe(rng):
    w = R.polygon_rays(ELL, ELL_CENTRE, 240, 121)
    w = w / (np.abs(w).max() * 1.0001)
    frames, bites = [w], []
    keep = [0, 1, 2, 3, 4, 5, 6, 8, 10, 13, 17, 22, 30, 40, 55, 80, 120, 200, 300]
    stretch, gains = 1.0, [1.0]
    for k in range(keep[-1] + 1):
        edge = w[:, -1]
        if k in keep:
            bites.append(edge[np.abs(edge).argmin()])
            if k:
                frames.append(w)
                gains.append(stretch)
        w, gain = R.koebe_step(w)
        stretch *= gain
    fig, ax = plt.subplots(figsize=(4.9, 5.1), layout="constrained")

    def draw(j):
        ax.clear()
        i = min(j // 4, len(frames) - 1)
        w = frames[i]
        ax.plot(CIRCLE.real, CIRCLE.imag, color=INK, lw=1.6)
        edge = np.append(w[:, -1], w[0, -1])
        ax.fill(edge.real, edge.imag, color=PALE, lw=0)
        for r in range(0, 240, 12):
            ax.plot(w[r].real, w[r].imag, color=GREEN, lw=0.8)
        for q in range(20, 120, 20):
            ring = np.append(w[:, q], w[0, q])
            ax.plot(ring.real, ring.imag, color=BLUE, lw=0.9)
        ax.plot(edge.real, edge.imag, color=INK, lw=2)
        ax.plot([bites[i].real], [bites[i].imag], "o", color=RUST, ms=8, mec=INK)
        ax.set_title(f"крок {keep[i]}, розтяг {gains[i]:.2f}".replace(".", ","))
        _bare(ax, 1.04)
        return []

    return FuncAnimation(fig, draw, frames=4 * len(frames) + 14)


@figure(
    f"{NODE}-nets",
    node=NODE,
    caption="Кожна з цих областей конформно така сама, як круг. Лінії — образи кіл $|w|=0{,}1;0{,}3;\\dots;0{,}9;0{,}97$ і радіусів. У гіперболічній відстані круга всі клітинки біля краю однаково великі: область «знає» про свою межу і розтягується, коли до неї наближаєшся.",
)
def nets(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.0, 3.2), layout="constrained")
    leaf = 1.05 * np.exp(1j * np.linspace(0, 2 * np.pi, 720, endpoint=False))
    leaf = leaf * (1 + 0.28 * np.cos(3 * np.angle(leaf))) * np.exp(0.4j)
    square = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j])
    cases = (
        (
            R.polygon_edge(square),
            np.append(square, square[0]),
            R.DiscMap(R.polygon_edge(square), 0.35 + 0.2j, 40),
        ),
        (R.polygon_edge(ELL), np.append(ELL, ELL[0]), _ell_map()),
        (leaf, np.append(leaf, leaf[0]), R.DiscMap(leaf, 0, 60)),
    )
    x, y = np.meshgrid(np.linspace(-1.42, 1.42, 700), np.linspace(-1.42, 1.42, 700))
    for ax, (_, border, f) in zip(axes, cases, strict=True):
        inside = (
            Path(np.c_[border.real, border.imag])
            .contains_points(np.c_[x.ravel(), y.ravel()])
            .reshape(x.shape)
        )
        w = np.where(inside, f(x + 1j * y), np.nan)
        ax.contour(
            x, y, np.abs(w), levels=[0.1, 0.3, 0.5, 0.7, 0.9, 0.97], colors=[BLUE], linewidths=1.0
        )
        for k in range(12):
            turned = w * np.exp(-1j * np.pi / 6 * k)
            line = np.where(
                (np.abs(np.angle(turned)) < 1) & (np.abs(w) > 0.02), np.angle(turned), np.nan
            )
            ax.contour(x, y, line, levels=[0], colors=[GREEN], linewidths=0.9)
        ax.plot(border.real, border.imag, color=INK, lw=2)
        ax.plot([f.centre.real], [f.centre.imag], "o", color=RUST, ms=6, mec=INK)
        _bare(ax, 1.42)
    return fig


@figure(
    f"{NODE}-freedom",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Три дійсні параметри свободи. Автоморфізми круга можуть перевести точку (іржава) куди завгодно — це два параметри — і повернути стрілку в ній — третій. Більше свободи немає: щойно вибрано образ точки й напрям, відображення визначено.",
)
def freedom(rng):
    fig, ax = plt.subplots(figsize=(4.6, 4.6), layout="constrained")
    r = np.linspace(0, 1, 60)

    def draw(k):
        ax.clear()
        s = 2 * np.pi * k / 120
        a = (
            0.62 * np.sin(s) * np.exp(0.8j * np.sin(s))
            if k < 60
            else 0.62 * np.sin(s) * np.exp(2.2j)
        )
        turn = np.exp(1j * (0.9 * np.sin(2 * s)))

        def move(z):
            return R.slide(turn * z, -a)

        for q in (0.2, 0.4, 0.6, 0.8):
            c = move(q * CIRCLE)
            ax.plot(c.real, c.imag, color=BLUE, lw=1.1)
        for t in range(16):
            c = move(r * np.exp(1j * np.pi * t / 8))
            ax.plot(c.real, c.imag, color=GREEN, lw=1.0)
        ax.plot(CIRCLE.real, CIRCLE.imag, color=INK, lw=2)
        p, d = move(0j), move(1e-4 + 0j) - move(0j)
        d = 0.24 * d / abs(d)
        ax.annotate(
            "",
            (p.real + d.real, p.imag + d.imag),
            (p.real, p.imag),
            arrowprops={"arrowstyle": "-|>", "color": RUST, "lw": 2.6},
        )
        ax.plot([p.real], [p.imag], "o", color=RUST, ms=8, mec=INK)
        _bare(ax, 1.03)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-coins",
    node=NODE,
    caption="Літеру Г заповнено однаковими монетами. Праворуч — *те саме* сусідство монет, але радіуси підібрано так, щоб крайні монети торкалися кола. Монета за монетою це наближене відображення Рімана. Колір однаковий у відповідних монет.",
)
def coins(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.3), layout="constrained")
    path = Path(np.c_[ELL.real, ELL.imag])
    c = R.Coins(lambda q: path.contains_point((q.real, q.imag)), 0.075, ELL_CENTRE, 2.5)
    centre, size = c.circles()
    shift = c.spots - ELL_CENTRE
    paint = [
        colorsys.hls_to_rgb(
            (np.angle(q) / (2 * np.pi)) % 1, 0.86 - 0.36 * min(abs(q) / 1.3, 1), 0.5
        )
        for q in shift
    ]
    for ax, spots, radii in (
        (axes[0], c.spots, np.full(len(c.spots), 0.0375)),
        (axes[1], centre, size),
    ):
        ax.add_collection(
            EllipseCollection(
                2 * radii,
                2 * radii,
                0 * radii,
                units="xy",
                offsets=np.c_[spots.real, spots.imag],
                transOffset=ax.transData,
                facecolors=paint,
                edgecolors=INK,
                linewidths=0.35,
            )
        )
        _bare(ax, 1.03)
    border = np.append(ELL, ELL[0])
    axes[0].plot(border.real, border.imag, color=INK, lw=2)
    axes[1].plot(CIRCLE.real, CIRCLE.imag, color=INK, lw=2)
    return fig


@figure(
    f"{NODE}-line",
    node=NODE,
    caption="Хвильовий опір лінії «стрижень у квадратній трубі $20\\times20$ мм». Синя крива — через конформний радіус, смуга — те, що відомо без обчислень: труба не гірша за вписане коло й не краща за описане. Кружечок — $50$ Ом.",
)
def line(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(8.6, 3.4), layout="constrained", width_ratios=(1, 1.5)
    )
    square = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j]) * 10
    f = R.DiscMap(R.polygon_edge(square), 0, 40)
    x, y = np.meshgrid(np.linspace(-10, 10, 400), np.linspace(-10, 10, 400))
    level = np.abs(f(x + 1j * y))
    rod = 4.69
    a.contour(
        x,
        y,
        level,
        levels=np.exp(np.linspace(np.log(rod / f.radius), 0, 7))[1:-1],
        colors=[BLUE],
        linewidths=1.1,
    )
    a.add_patch(plt.Circle((0, 0), rod, facecolor=GOLD, edgecolor=INK, lw=1.4))
    a.plot([-10, 10, 10, -10, -10], [-10, -10, 10, 10, -10], color=INK, lw=3)
    _bare(a, 10.6)
    d = np.linspace(1, 14, 200)
    b.fill_between(
        d, 60 * np.log(20 / d), 60 * np.log(20 * np.sqrt(2) / d), color=BLUE, alpha=0.16, lw=0
    )
    b.plot(d, 60 * np.log(2 * f.radius / d), color=BLUE, lw=2.4)
    b.plot([2 * rod], [50], "o", color=RUST, ms=8, mec=INK, zorder=5)
    b.plot([0, 2 * rod, 2 * rod], [50, 50, 0], color=GREY, lw=1, ls="--")
    b.set(xlim=(1, 14), ylim=(0, 180), xlabel="діаметр стрижня, мм", ylabel="хвильовий опір, Ом")
    return fig


@figure(
    f"{NODE}-bicycle",
    node=NODE,
    caption="Найкраще можливе підсилення збурень для велосипеда із заднім кермом. Біля $1{,}6$ м/с воно необмежене: нуль системи збігається з її нестійким полюсом. Ліворуч від пунктира не допоможе жоден регулятор, який сам є стійким. Синя пряма — звичайний велосипед: нижня межа одиниця.",
)
def bicycle(rng):
    fig, ax = plt.subplots(figsize=(7.4, 3.6), layout="constrained")
    v = np.linspace(0.02, 12, 1500)
    pole = np.sqrt(9.81 / 1.0)
    ax.axvspan(0, pole * 0.5, color=RUST, alpha=0.12, lw=0)
    ax.plot(v, np.clip([R.sensitivity_floor(pole, q / 0.5) for q in v], 0, 60), color=RUST, lw=2.6)
    ax.axhline(1, color=BLUE, lw=2.4)
    ax.axvline(pole * 0.5, color=INK, lw=1.2, ls="--")
    ax.set(
        xlim=(0, 12), ylim=(0, 10), xlabel="швидкість, м/с", ylabel="підсилення збурень, не менше"
    )
    return fig


@figure(
    f"{NODE}-maps",
    node=NODE,
    caption="Дві карти однієї поверхні, зроблені незалежно. Ліворуч: сім спільних міток на першій карті (кружечки) і на другій (хрестики). Праворуч: після одного автоморфізму круга, тобто трьох чисел, мітки збіглися. Сітка показує, як довелося зсунути першу карту.",
)
def maps(rng):
    rng = np.random.default_rng(6)
    z = np.sqrt(rng.uniform(0.02, 0.75, 7)) * np.exp(2j * np.pi * rng.uniform(0, 1, 7))
    a, turn = 0.45 - 0.35j, 1.9
    w = np.exp(1j * turn) * R.slide(z, a) + 0.02 * (
        rng.standard_normal(7) + 1j * rng.standard_normal(7)
    )
    a1, turn1 = R.fit_automorphism(z, w)
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.8), layout="constrained")
    s = np.linspace(-1, 1, 200)
    for ax, move in (
        (axes[0], lambda q: q),
        (axes[1], lambda q: np.exp(1j * turn1) * R.slide(q, a1)),
    ):
        for c in np.linspace(-0.8, 0.8, 9):
            reach = np.sqrt(1 - c * c)
            for q in (c + 1j * s * reach, s * reach + 1j * c):
                q = move(q)
                ax.plot(q.real, q.imag, color=GREY, lw=0.9)
        p = move(z)
        for i in range(7):
            ax.plot([p[i].real, w[i].real], [p[i].imag, w[i].imag], color=GOLD, lw=1.3)
        ax.plot(p.real, p.imag, "o", color=BLUE, ms=8, mec=INK)
        ax.plot(w.real, w.imag, "x", color=RUST, ms=8, mew=2.6)
        ax.plot(CIRCLE.real, CIRCLE.imag, color=INK, lw=2)
        _bare(ax, 1.04)
    return fig
