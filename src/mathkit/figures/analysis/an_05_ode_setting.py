"""Гл. V §1 Шварца (т. 2, с. 5–7) — постановка задачі: поле напрямів і розв'язки (V, 1; 1)–(2),
рівняння другого порядку як крива в просторі (x, y, y') (V, 1; 6)–(8), фазовий портрет маятника,
що ламається без умов (розривне L, вибух, нерегулярне рівняння); задача — дві сім'ї кіл."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import ode as D
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "an.05.01"
GREY = "#bbbbbb"


def _spines(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)


@figure(
    f"{NODE}-direction-field",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Рівняння y' = L(x, y) як поле напрямів, L(x, y) = x − y. У кожній точці (x, y) рисочка має нахил L(x, y). Розв'язок — крива, що в кожній своїй точці дотикається до поля (f'(x) = L(x, f(x))). Умова Коші — точка, з якої стартуємо; руда крива росте з точки (−1, 1,5), дотична до неї щомиті збігається з рисочкою поля.",
)
def direction_field(rng):
    fig, ax = plt.subplots(figsize=(6.8, 5), layout="constrained")
    gx, gy = np.meshgrid(np.linspace(-2, 4, 25), np.linspace(-2.6, 3.4, 23))
    s = gx - gy
    n = np.hypot(1, s)
    ax.quiver(
        gx,
        gy,
        1 / n,
        s / n,
        color=GREY,
        angles="xy",
        pivot="mid",
        headwidth=1,
        headlength=0,
        headaxislength=0,
        scale=34,
        width=0.0028,
    )
    x = np.linspace(-2, 4, 300)
    for c in (-0.55, -0.25, 0.25, 0.7):
        ax.plot(x, x - 1 + c * np.exp(-x), color=BLUE, lw=1.1, alpha=0.7)
    ax.set(xlim=(-2, 4), ylim=(-2.6, 3.4), xlabel="$x$", ylabel="$y$", title=r"$y'=x-y$")
    _spines(ax)
    xs, ys = D.rk4(lambda a, b: a - b, -1, 1.5, 3.8, 70)
    ax.plot(-1, 1.5, "o", color=RUST, ms=7)
    (line,) = ax.plot([], [], color=RUST, lw=2.4)
    (tan,) = ax.plot([], [], color=INK, lw=1.8)

    def update(k):
        k = min(k, 70)
        line.set_data(xs[: k + 1], ys[: k + 1, 0])
        m = xs[k] - ys[k, 0]
        d = 0.55 / math.hypot(1, m)
        tan.set_data([xs[k] - d, xs[k] + d], [ys[k, 0] - d * m, ys[k, 0] + d * m])
        return line, tan

    return FuncAnimation(fig, update, frames=80)


@figure(
    f"{NODE}-lift",
    node=NODE,
    kind="webp",
    fps=14,
    caption="Навіщо для рівняння порядку 2 в умові Коші потрібна ще й похідна. Розв'язки y'' = −y, що проходять через точку (0, 1), різні (сірі тіні на підлозі перетинаються). У просторі (x, y, y') ті самі розв'язки — криві системи z' = (z₁, −z₀), і вони не перетинаються: через кожну точку проходить рівно одна.",
)
def lift(rng):
    fig = plt.figure(figsize=(6.4, 5.4))
    ax = fig.add_subplot(projection="3d")
    x = np.linspace(-1.2, 2.6, 160)
    for s, c in ((-1.4, BLUE), (-0.5, GREEN), (0.4, GOLD), (1.3, RUST)):
        y, v = np.cos(x) + s * np.sin(x), -np.sin(x) + s * np.cos(x)
        ax.plot(x, y, v, color=c, lw=2.4)
        ax.plot(x, y, -2.6 * np.ones_like(x), color=GREY, lw=1.3)
        ax.plot([0, 0], [1, 1], [-2.6, s], color=GREY, lw=0.8, ls=":")
        ax.plot([0], [1], [s], "o", color=c, ms=5)
    ax.plot([0], [1], [-2.6], "o", color=INK, ms=5)
    ax.set(xlabel="$x$", ylabel="$y$", zlabel="$y'$", zlim=(-2.6, 1.8))
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    ax.view_init(elev=22, azim=-60)
    ax.set_box_aspect((1.2, 1, 0.9), zoom=0.95)
    fig.subplots_adjust(0, 0, 1, 1)
    return spin(fig, frames=60, sweep=90, rock=True)


@figure(
    f"{NODE}-pendulum",
    node=NODE,
    kind="webp",
    fps=16,
    caption="Маятник θ'' = −sin θ. Праворуч — фазова площина (θ, θ'): рівняння другого порядку стало векторним полем, а розв'язок — рухом точки вздовж нього. Замкнені криві — коливання, хвилясті — обертання, руда межа між ними — сепаратриса енергії 1. Ліворуч той самий рух у фізичному просторі: положення самого маятника не визначає майбутнього, потрібна ще швидкість.",
)
def pendulum(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4), width_ratios=(1, 1.9), layout="constrained")
    th, v = np.meshgrid(np.linspace(-1.5 * math.pi, 1.5 * math.pi, 400), np.linspace(-3, 3, 300))
    e = D.pendulum_energy(np.stack([th, v], -1))
    b.contour(
        th, v, e, levels=[-0.8, -0.4, 0, 0.5], colors=[BLUE], linewidths=1.1, linestyles="solid"
    )
    b.contour(th, v, e, levels=[1], colors=[RUST], linewidths=1.8)
    b.contour(th, v, e, levels=[1.6, 2.6], colors=[GREEN], linewidths=1.1)
    gx, gy = np.meshgrid(np.linspace(-4.5, 4.5, 19), np.linspace(-2.7, 2.7, 11))
    b.quiver(gx, gy, gy, -np.sin(gx), color=GREY, width=0.0028, scale=55)
    b.set(
        xlabel=r"$\theta$", ylabel=r"$\theta'$", xlim=(-1.5 * math.pi, 1.5 * math.pi), ylim=(-3, 3)
    )
    b.set_xticks([-math.pi, 0, math.pi], [r"$-\pi$", "0", r"$\pi$"])
    _spines(b)
    amp, w = 2.2, None
    _, z = D.rk4(D.pendulum, 0, [amp, 0], 30, 6000)
    cross = np.flatnonzero((z[:-1, 1] > 0) & (z[1:, 1] <= 0))
    w = cross[0]
    idx = np.linspace(0, w, 72, endpoint=False).astype(int)
    a.add_patch(plt.Circle((0, 0), 1, fill=False, color=GREY, lw=0.8, ls=":"))
    (rod,) = a.plot([], [], color=INK, lw=2)
    (bob,) = a.plot([], [], "o", color=PURPLE, ms=16)
    (dot,) = b.plot([], [], "o", color=PURPLE, ms=8)
    b.plot(z[:w, 0], z[:w, 1], color=PURPLE, lw=2)
    a.plot(0, 0, "o", color=INK, ms=4)
    a.set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.25), aspect="equal")
    a.axis("off")

    def update(k):
        t, s = z[idx[k]]
        rod.set_data([0, math.sin(t)], [0, -math.cos(t)])
        bob.set_data([math.sin(t)], [-math.cos(t)])
        dot.set_data([t], [s])
        return rod, bob, dot

    return FuncAnimation(fig, update, frames=len(idx))


@figure(
    f"{NODE}-what-fails",
    node=NODE,
    caption="Три способи зіпсувати задачу. Ліворуч: L розривна (−1 при y ≥ 0, +1 при y < 0) — поле з обох боків тисне на вісь, розв'язку з y(0) = 0 немає. Посередині: y' = y², y(0) = 1 — L многочлен, але розв'язок 1/(1 − x) тікає на нескінченність при x = 1, і на всій прямій його немає. Праворуч: нерегулярне рівняння y'² = 4y — через (0, 1) проходять розв'язки з двома різними нахилами, а нижче осі їх немає зовсім.",
)
def what_fails(rng):
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(11.6, 3.7), layout="constrained")
    gx, gy = np.meshgrid(np.linspace(-1, 2, 13), np.linspace(-1.35, 1.35, 10))
    s = np.where(gy >= 0, -1.0, 1.0)
    a.quiver(
        gx,
        gy,
        0.7 * np.ones_like(s),
        0.7 * s,
        color=np.where(gy >= 0, BLUE, GREEN).ravel(),
        pivot="mid",
        width=0.005,
        scale=16,
    )
    a.axhline(0, color=RUST, lw=1.4)
    a.plot(0, 0, "o", color=RUST, ms=7)
    a.set(title="discontinuous $L$: no solution", ylim=(-1.6, 1.6))
    x = np.linspace(-3, 0.93, 300)
    b.plot(x, D.blow_up(x, 1.0), color=BLUE, lw=2)
    b.axvline(1, color=RUST, ls="--", lw=1.3)
    b.plot(0, 1, "o", color=RUST, ms=7)
    b.set(title=r"$y'=y^2$: blow-up at $x=1$", ylim=(-0.5, 9), xlim=(-3, 2))
    x = np.linspace(-3, 3, 500)
    c.axhspan(-1.5, 0, color=GREY, alpha=0.3, lw=0)
    for p, q, col in ((-4, -1, BLUE), (1, 4, GREEN)):
        c.plot(x, D.glued_parabola(x, p, q), color=col, lw=2)
    c.plot(x, 0 * x, color=PURPLE, lw=1.6)
    c.plot(0, 1, "o", color=RUST, ms=7)
    c.set(title=r"$y'^2=4y$", ylim=(-1.2, 5), xlim=(-3, 3))
    for ax in (a, b, c):
        _spines(ax)
    return fig


@figure(
    f"{NODE}-task-circles",
    node=NODE,
    caption="Задача 1. Кола x² + y² = 2cy (сині) — розв'язки y' = 2xy/(x² − y²), а кола x² + y² = 2cx (руді) — розв'язки рівняння з оберненим нахилом −1/L. Дві сім'ї перетинаються під прямим кутом: лінії поля й еквіпотенціалі плоского диполя. У початку координат права частина не визначена, і там сходяться всі криві.",
)
def task_circles(rng):
    fig, ax = plt.subplots(figsize=(5, 5), layout="constrained")
    t = np.linspace(0, 2 * math.pi, 300)
    for c in (0.4, 0.8, 1.4, 2.4):
        for s in (-1, 1):
            ax.plot(c * np.cos(t), s * c + c * np.sin(t), color=BLUE, lw=1.4)
            ax.plot(s * c + c * np.cos(t), c * np.sin(t), color=RUST, lw=1.4)
    ax.axhline(0, color=BLUE, lw=1.4)
    ax.axvline(0, color=RUST, lw=1.4)
    ax.plot(0, 0, "o", color=INK, ms=6)
    ax.set(xlim=(-2.6, 2.6), ylim=(-2.6, 2.6), aspect="equal", xticks=[], yticks=[])
    ax.spines[:].set_visible(False)
    return fig
