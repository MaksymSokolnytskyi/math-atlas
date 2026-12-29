"""Шабат, ч. 2, §12 — застосування: вм'ятий полікруг, нулі на сфері, рівні Ландау, ґратка вихорів,
сигнал за нулями, острови."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.collections import PolyCollection

from mathkit.core import dbar_problem as D
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.09.12"
GREY = "#bbbbbb"
ISLANDS = (np.array([-1.6 + 0.3j, 1.5 - 0.5j]), np.array([0.7, 0.9]), (3.0, -2.0))
HEXAGONAL = np.exp(1j * np.pi / 3)


@figure(
    f"{NODE}-dent",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Полікруг у $\\mathbb C^3$ з вм'ятою гранню; осі — модулі $|z_1|$, $|z_2|$, $|z_3|$. Синя частина — $U_3$, де $|z_3|<\\frac12$, світліша — верхня половина $U_1\\cup U_2$. Перша проблема Кузена тут розв'язна, хоча це не область голоморфності.",
)
def dent(rng):
    blocks = [np.array(p) for p in np.ndindex(2, 2, 2) if p != (0, 0, 1)]
    fig, ax = plt.subplots(figsize=(4.4, 4.2))
    fig.subplots_adjust(0, 0, 1, 1)
    faces = PolyCollection([], edgecolors=INK, linewidths=0.7)
    ax.add_collection(faces)
    axes = [ax.plot([], [], color=INK, lw=1.1)[0] for _ in range(3)]
    names = [
        ax.text(
            0,
            0,
            f"$|z_{i + 1}|$",
            ha="center",
            va="center",
            fontsize=13,
            bbox={"facecolor": "#faf8f3", "lw": 0, "pad": 1.5, "alpha": 0.85},
        )
        for i in range(3)
    ]
    ax.set(xlim=(-2.3, 2.3), ylim=(-2, 2.6), aspect="equal")
    ax.set_axis_off()
    square = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], float)
    tones = {0: ("#5f87ab", "#476f95", "#7d9fbd"), 1: ("#d9c3b2", "#c7a992", "#ecdfd4")}

    def draw(n):
        a, b = np.radians(225 + 3.6 * n), np.radians(32)
        view = np.array([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)])
        side = np.array([-np.sin(a), np.cos(a), 0])
        up = np.cross(view, side)
        flat = lambda p: np.column_stack([(p - 1) @ side, (p - 1) @ up])  # noqa: E731
        shapes, colors = [], []
        for block in sorted(blocks, key=lambda p: p @ view):
            for i in range(3):
                face = np.insert(square, i, float(view[i] > 0), axis=1)
                shapes.append(flat(face + block))
                colors.append(tones[int(block[2])][i])
        faces.set_verts(shapes)
        faces.set_facecolors(colors)
        for i in range(3):
            tip = np.zeros(3)
            tip[i] = 1
            axes[i].set_data(*flat(np.array([tip * (2, 2, 1)[i], tip * 2.55])).T)
            spot = flat(tip[None] * 2.8)[0]
            names[i].set_position(spot)
            front = (
                view[i] > -0.2 or abs(spot[0]) > abs(side[0]) + abs(side[1])
                if i < 2
                else min(view[0], view[1]) < 0.2
            )
            axes[i].set_zorder(3 if front else 0)
            names[i].set_visible(front or i == 2)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-sphere",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Функція $z_2-iz_1$ на дійсній сфері $x_1^2+x_2^2+x_3^2=1$; колір — її аргумент. Нулі — на обох полюсах (чорні точки); якщо дивитися ззовні, кольори обходять їх у протилежних напрямках. Функції з *одним* простим нулем на сфері немає.",
)
def sphere(rng):
    u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 73), np.linspace(0, np.pi, 37))
    x, y, z = np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v)
    middle = (u[:-1, :-1] + u[1:, 1:]) / 2
    fig = plt.figure(figsize=(4.2, 4.2))
    fig.subplots_adjust(0, 0, 1, 1)
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    ax.plot_surface(
        x,
        y,
        z,
        facecolors=plt.cm.twilight(((middle - np.pi / 2) / (2 * np.pi)) % 1),
        rstride=1,
        cstride=1,
        shade=False,
        linewidth=0,
        antialiased=False,
    )
    poles = [
        ax.plot([0], [0], [s * 1.01], "o", color="black", ms=9, mec="white", zorder=5)[0]
        for s in (1, -1)
    ]
    ax.set_box_aspect((1, 1, 1), zoom=1.5)
    ax.set_axis_off()

    def draw(n):
        tilt = 55 * np.sin(2 * np.pi * n / 100)
        ax.view_init(elev=tilt, azim=3.6 * n)
        poles[0].set_visible(tilt > -4)
        poles[1].set_visible(tilt < 4)
        return []

    return FuncAnimation(fig, draw, frames=100)


def bumpy(r):
    return 1 + 1.5 * np.exp(-((r - 3) ** 2))


@figure(
    f"{NODE}-landau",
    node=NODE,
    caption="Електрон у площині. Ліворуч магнітне поле залежно від відстані до центра, найменше значення $1$. Праворуч дозволені енергії; кожна точка — стан, що живе на своїй відстані. Нижній рівень лишається рівно на нулі, хоч яке нерівне поле, а до наступного — щілина, не менша за найменше поле (сіре).",
)
def landau(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.5), layout="constrained", sharex=True)
    r = np.linspace(0, 6, 300)
    axes[0].plot(r, bumpy(r), color=RUST)
    axes[0].set(xlabel="відстань", ylabel="поле", ylim=(0, 2.8))
    axes[1].axhspan(0, 1, color=GREY, alpha=0.3, lw=0)
    for k, color in enumerate((RUST, GREEN, PURPLE)):
        found = [D.levels(bumpy, m) for m in range(40)]
        axes[1].plot([f[1][k] for f in found], [f[0][k] for f in found], "o", ms=4, color=color)
    axes[1].plot(np.sqrt(np.arange(0.5, 36)), np.zeros(36), "o", ms=4, color=BLUE)
    axes[1].set(xlabel="відстань", ylabel="енергія", xlim=(0, 6), ylim=(-0.3, 5))
    return fig


@figure(
    f"{NODE}-vortices",
    node=NODE,
    caption="Густина надпровідних електронів з одним вихором (темна точка) на комірку: квадратна ґратка й трикутна. Праворуч — множник енергії $\\beta(\\tau)$ для всіх форм комірки: темніше — вигідніше. Мінімум — у трикутній, і саме її бачать у мікроскоп; квадратна — сідло.",
)
def vortices(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.3), layout="constrained")
    g = np.linspace(-1.6, 1.6, 200)
    x, y = np.meshgrid(g, g)
    for ax, tau in zip(axes[:2], (1j, HEXAGONAL), strict=True):
        scale = np.sqrt(tau.imag)
        t = y * scale / tau.imag
        s = x * scale - t * tau.real
        ax.imshow(
            D.density((s + 0.5) % 1 - 0.5, (t + 0.5) % 1 - 0.5, tau),
            cmap="YlGnBu_r",
            origin="lower",
            extent=(-1.6, 1.6, -1.6, 1.6),
        )
        ax.set(xticks=[], yticks=[])
    a, b = np.meshgrid(np.linspace(-0.5, 1.5, 121), np.linspace(0.55, 1.8, 90))
    axes[2].contourf(
        a,
        b,
        D.crowding(a + 1j * b),
        levels=np.linspace(1.155, 1.45, 14),
        cmap="YlGnBu_r",
        extend="max",
    )
    axes[2].plot(HEXAGONAL.real, HEXAGONAL.imag, "o", color=RUST, ms=8)
    axes[2].plot([0, 1], [1, 1], "s", color=INK, ms=6)
    axes[2].set(
        aspect="equal", xlabel="$\\operatorname{Re}\\tau$", ylabel="$\\operatorname{Im}\\tau$"
    )
    return fig


def song(count=61):
    """Свист, що піднімається, і короткий клац: коефіцієнти Ерміта та сітка часу."""
    t = np.arange(-6, 6, 1 / 40)
    rise = np.exp(-(((t - 1.2) / 1.5) ** 2)) * np.cos(2 * np.pi * (1.2 * t + 0.3 * t**2))
    click = 0.9 * np.exp(-(((t + 2) / 0.7) ** 2)) * np.cos(2 * np.pi * 2.4 * t)
    h = D.hermite(count, t)
    return t, h, h @ (rise + click) / 40


@figure(
    f"{NODE}-zeros",
    node=NODE,
    caption="Ліворуч спектрограма короткого звуку (час і частота) та її нулі. Праворуч: синім звук, іржавим — звук, відновлений *лише за точками* ліворуч, з точністю до сталого множника.",
)
def zeros(rng):
    t, h, c = song()
    points = D.zeros(c)
    back = D.from_zeros(points)
    back = back * np.vdot(back, c) / np.vdot(back, back)
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.9), layout="constrained", width_ratios=(1, 1.25))
    g = np.linspace(-5, 5, 220)
    x, y = np.meshgrid(g, g)
    axes[0].imshow(
        np.abs(D.bargmann(c, x + 1j * y)), cmap="YlGnBu", origin="lower", extent=(-5, 5, -5, 5)
    )
    axes[0].plot(points.real, points.imag, "o", color=RUST, ms=4)
    axes[0].set(xlabel="час", ylabel="частота", xlim=(-5, 5), ylim=(-5, 5))
    axes[1].plot(t, np.real(c @ h), color=BLUE, lw=5, alpha=0.45)
    axes[1].plot(t, np.real(back @ h), color=RUST, lw=1.4)
    axes[1].set(xlabel="час", xlim=(-5, 5), yticks=[])
    return fig


def sea(n=70):
    """Течія між двома островами: сітка, маска моря, точні інтеграли вздовж ребер."""
    centres, radii, turns = ISLANDS
    coefficients = D.flow(centres, radii, turns)
    h = 8 / n
    x, y = np.meshgrid(-4 + h * np.arange(n + 1), -2.8 + h * np.arange(50))
    return (
        h,
        x,
        y,
        np.all([np.abs(x + 1j * y - a) > r for a, r in zip(centres, radii, strict=True)], axis=0),
        coefficients,
    )


@figure(
    f"{NODE}-islands",
    node=NODE,
    caption="Течія навколо двох островів без вирів у воді. Ліворуч сама течія. Праворуч — те, чого не може передати *жоден* потенціал, хоч би яка потужна була модель: рух по колу навколо островів, два числа на все море.",
)
def islands(rng):
    h, x, y, water, coefficients = sea()
    centres, radii, _ = ISLANDS
    w = lambda z: D.velocity(z, centres, coefficients)  # noqa: E731
    with np.errstate(all="ignore"):
        right, up = D.along_edges(w, x + 1j * y, h)
        _, _, (lost_x, lost_y) = D.potential(water, right, up)
        full = w(x + 1j * y)
    lost_x = np.nan_to_num((lost_x[:, 1:] + lost_x[:, :-1]) / 2 / h)[1:-1]
    lost_y = np.nan_to_num((lost_y[1:] + lost_y[:-1]) / 2 / h)[:, 1:-1]
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.6), layout="constrained")
    for ax, a, b, u, v in (
        (
            axes[0],
            x[0],
            y[:, 0],
            np.where(water, full.real, np.nan),
            np.where(water, -full.imag, np.nan),
        ),
        (
            axes[1],
            x[0, 1:-1],
            y[1:-1, 0],
            np.where(water[1:-1, 1:-1], lost_x, np.nan),
            np.where(water[1:-1, 1:-1], lost_y, np.nan),
        ),
    ):
        speed = np.hypot(u, v)
        ax.streamplot(
            a,
            b,
            u,
            v,
            color=speed,
            cmap="YlGnBu",
            norm=plt.Normalize(-0.4, 1.8),
            density=1.4,
            linewidth=1.2,
            arrowsize=0.8,
        )
        for centre, r in zip(centres, radii, strict=True):
            ax.add_patch(
                plt.Circle(
                    (centre.real, centre.imag),
                    r,
                    facecolor="#d9c3b2",
                    edgecolor=INK,
                    lw=1,
                    zorder=3,
                )
            )
        ax.set(aspect="equal", xlim=(-4, 4), ylim=(-2.8, 2.8), xticks=[], yticks=[])
    return fig
