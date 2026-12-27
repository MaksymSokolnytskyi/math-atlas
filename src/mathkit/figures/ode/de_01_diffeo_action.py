"""Арнольд, §5 — образ вектора, збірка Уїтні, полярні координати, випрямлення й перешкоди до нього,
спряжені потоки; фаза осцилятора, світло на дні басейну, потік Ньютона, комета."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from mathkit.core import pushforward as W
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.01.05"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


def _warp(z):
    """Гладка заміна змінних для рисунка образу вектора."""
    x, y = z
    return np.stack([x + 0.45 * np.sin(1.3 * y), y + 0.35 * np.sin(1.5 * x) + 0.12 * x**2])


@figure(
    f"{NODE}-image",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Точка їде ліворуч по колу, її образ — праворуч по викривленій лінії. Синя стрілка — швидкість, іржава — швидкість образу. Маленьке коло всіх векторів однієї довжини переходить в еліпс: похідна $f_{*x}$ лінійна, але в кожній точці своя.",
)
def image(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 4.0), layout="constrained")
    s = np.linspace(-2.1, 2.1, 80)
    for c in np.linspace(-2, 2, 11):
        for line in (np.stack([s, 0 * s + c]), np.stack([0 * s + c, s])):
            axes[0].plot(*line, color=PALE, lw=0.8)
            axes[1].plot(*_warp(line), color=PALE, lw=0.8)
    ring = np.linspace(0, TAU, 200)
    path = 1.3 * np.stack([np.cos(ring), np.sin(ring)])
    axes[0].plot(*path, color=INK, lw=1)
    axes[1].plot(*_warp(path), color=INK, lw=1)
    tones = (BLUE, RUST)
    balls = [ax.plot([], [], "o", color=INK, ms=6, zorder=6)[0] for ax in axes]
    rings = [ax.plot([], [], color=tone, lw=1.6)[0] for ax, tone in zip(axes, tones, strict=True)]
    arrows = [
        ax.quiver(
            [0],
            [0],
            [1],
            [0],
            color=tone,
            scale=1,
            scale_units="xy",
            angles="xy",
            width=0.014,
            zorder=5,
        )
        for ax, tone in zip(axes, tones, strict=True)
    ]
    axes[0].set(xlim=(-2.2, 2.2), ylim=(-2.2, 2.2), aspect="equal", title="$x$, $v$")
    axes[1].set(xlim=(-2.6, 2.6), ylim=(-2.3, 2.9), aspect="equal", title="$f(x)$, $f_{*x}v$")
    for ax in axes:
        _bare(ax)

    def draw(k):
        a = TAU * k / 90
        x = 1.3 * np.array([math.cos(a), math.sin(a)])
        v = 0.75 * np.array([-math.sin(a), math.cos(a)])
        der = W.jacobian(_warp, x)
        circle = 0.75 * np.stack([np.cos(ring), np.sin(ring)])
        for spot, vec, oval, ball, loop, arrow in zip(
            (x, _warp(x)), (v, der @ v), (circle, der @ circle), balls, rings, arrows, strict=True
        ):
            ball.set_data([spot[0]], [spot[1]])
            loop.set_data(*(spot[:, None] + oval))
            arrow.set_offsets([spot])
            arrow.set_UVC([vec[0]], [vec[1]])
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-cusp",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Збірка Уїтні. Тканину складено, а внизу — її тінь. Іржава лінія — точки, де похідна вироджена: там тканина повертає назад. Її тінь — крива з вістрям; усередині кожну точку закрито тричі, зовні — один раз.",
)
def cusp(rng):
    fig = plt.figure(figsize=(5.6, 5.0))
    ax = fig.add_axes([-0.12, -0.14, 1.24, 1.28], projection="3d", computed_zorder=False)
    u, s = np.meshgrid(np.linspace(-1.2, 1.2, 61), np.linspace(-1.6, 0.6, 41))
    y1 = u**3 + u * s
    base = -2.6
    grid = [np.stack([s[i], y1[i], u[i]], 1) for i in range(0, 41, 4)] + [
        np.stack([s[:, j], y1[:, j], u[:, j]], 1) for j in range(0, 61, 5)
    ]
    ax.plot_surface(
        s, y1, u, color="#a9c3dc", alpha=0.75, lw=0, rasterized=True, zorder=3, rstride=1, cstride=1
    )
    ax.add_collection3d(Line3DCollection(grid, colors="#5d7fa3", linewidths=0.6, zorder=4))
    q = np.linspace(-math.sqrt(1.6 / 3), math.sqrt(1.6 / 3), 80)
    ax.plot(-3 * q**2, -2 * q**3, q, color=RUST, lw=3, zorder=6)
    ax.plot(-3 * q**2, -2 * q**3, 0 * q + base, color=RUST, lw=2.6, zorder=2)
    frame = np.array([[-1.6, -2.2], [0.6, -2.2], [0.6, 2.2], [-1.6, 2.2], [-1.6, -2.2]])
    ax.plot(*frame.T, base, color=GREY, lw=1, zorder=1)
    ax.plot([0, 0], [0, 0], [0, base], color=GREY, lw=1, ls="--", zorder=2)
    ax.set(xlim=(-1.7, 0.8), ylim=(-2.4, 2.4), zlim=(base, 1.3))
    ax.set_box_aspect((1, 1.35, 1.25), zoom=0.72)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(24, -65 + 40 * math.sin(TAU * k / 90))
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-polar",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Одне рівняння у двох системах координат. Ліворуч заплутане поле, усі рухи намотуються на коло. Праворуч ті самі точки в координатах (кут, радіус): радіус живе сам по собі за законом $\\dot r=r(1-r^2)$, а кут просто цокає.",
)
def polar(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.9), layout="constrained", width_ratios=(1, 1.15))
    r0 = np.array([0.08, 0.08, 0.08, 2.1, 2.1, 2.1])
    a0 = np.array([0, 2.1, 4.2, 1.0, 3.1, 5.2]) + TAU
    tones = (BLUE, GREEN, PURPLE) * 2
    ring = np.linspace(0, TAU, 200)
    axes[0].plot(np.cos(ring), np.sin(ring), color=RUST, lw=2.4)
    axes[1].axhline(1, color=RUST, lw=2.4)
    trails, balls = [], []
    for ax in axes:
        trails.append([ax.plot([], [], color=tone, lw=1.4)[0] for tone in tones])
        balls.append([ax.plot([], [], "o", color=tone, ms=7, zorder=5)[0] for tone in tones])
    axes[0].set(xlim=(-2.2, 2.2), ylim=(-2.2, 2.2), aspect="equal", xlabel="$x_1$", ylabel="$x_2$")
    axes[1].set(xlim=(0, TAU), ylim=(0, 2.2), xlabel="кут $\\theta$", ylabel="радіус $r$")
    for ax in axes:
        _bare(ax)

    def draw(k):
        s = np.linspace(0, max(k, 1) * 0.07, 300)
        for i in range(6):
            r, a = W.cycle_flow(s, r0[i], a0[i])
            trails[0][i].set_data(r * np.cos(a), r * np.sin(a))
            balls[0][i].set_data([r[-1] * math.cos(a[-1])], [r[-1] * math.sin(a[-1])])
            wrapped = np.mod(a, TAU)
            jump = np.append(np.abs(np.diff(wrapped)) > 3, False)
            trails[1][i].set_data(np.where(jump, np.nan, wrapped), r)
            balls[1][i].set_data([wrapped[-1]], [r[-1]])
        return []

    return FuncAnimation(fig, draw, frames=110)


@figure(
    f"{NODE}-straighten",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Випрямлення $\\dot x=x^2$. Розв'язки вибухають за скінченний час, та все одно всю площину можна гладко переробити так, щоб вони стали паралельними прямими. Іржава лінія $x=-t$ перетинає кожен розв'язок рівно раз: по ній їх і нумерують.",
)
def straight(rng):
    fig, ax = plt.subplots(figsize=(6.0, 4.4), layout="constrained")
    curves = []
    for s in (-3.2, -2, -1.2, -0.65, -0.3, 0, 0.3, 0.65, 1.2, 2, 3.2):
        if s == 0:
            t = np.linspace(-9, 9, 400)
            curves.append(np.stack([t, 0 * t]))
            continue
        x = np.sign(s) * np.geomspace(1e-2, 60, 900)
        curves.append(np.stack([1 / s - s - 1 / x, x]))
    line = np.stack([-(q := np.linspace(-4, 4, 200)), q])
    arts = [ax.plot([], [], color=BLUE, lw=1.7)[0] for _ in curves]
    cross = ax.plot([], [], color=RUST, lw=2.2)[0]
    ax.set(xlim=(-5, 5), ylim=(-3.8, 3.8), xlabel="$t$", ylabel="$x$")
    _bare(ax)

    def draw(k):
        part = (
            min(1, max(0, (k - 12) / 60))
            if k < 90
            else max(0, 1 - (k - 100) / 30)
            if k > 100
            else 1
        )
        part = part * part * (3 - 2 * part)
        for art, curve in zip([*arts, cross], [*curves, line], strict=True):
            art.set_data(*((1 - part) * curve + part * np.stack(W.straighten(*curve))))
        return []

    return FuncAnimation(fig, draw, frames=132)


@figure(
    f"{NODE}-obstacles",
    node=NODE,
    caption="Два поля напрямів, які не виходить зробити простими. Ліворуч у кільці напрям повертається на пів оберту за один обхід: стрілки не розставити узгоджено. Праворуч дужки притискаються водночас до двох прямих, тому паралельними всі ці лінії не стануть.",
)
def obstacles(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.8), layout="constrained")
    ax = axes[0]
    for radius in (0.75, 1.1, 1.45):
        for a in np.linspace(0, TAU, 28, endpoint=False):
            c = radius * np.array([math.cos(a), math.sin(a)])
            d = 0.12 * np.array([math.cos(a / 2), math.sin(a / 2)])
            ax.plot([c[0] - d[0], c[0] + d[0]], [c[1] - d[1], c[1] + d[1]], color=BLUE, lw=1.8)
    ring = np.linspace(0, TAU, 200)
    for radius in (0.55, 1.65):
        ax.plot(radius * np.cos(ring), radius * np.sin(ring), color=INK, lw=1)
    ax.set(aspect="equal")
    ax.set_axis_off()
    ax = axes[1]
    y = np.linspace(1e-4, np.pi - 1e-4, 1500)
    for k in (-1, 0, 1):
        for c in np.arange(-10, 8, 1.3):
            ax.plot(c - np.log(np.sin(y)), k * np.pi + y, color=BLUE, lw=1.2)
    for k in range(-1, 3):
        ax.axhline(k * np.pi, color=RUST, lw=2.4)
    ax.set(xlim=(-1, 6.5), ylim=(-np.pi - 0.4, 2 * np.pi + 0.4))
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-conjugate",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Угорі точки рухаються за законом $\\dot x=2\\sin x$, унизу — за законом $\\dot y=2\\sin y+\\sin^2y$. Нитки з'єднують $x$ з $h(x)$. Рухи різні, але нитки ніколи не рвуться: та сама картина, записана в іншій координаті.",
)
def conjugate(rng):
    fig, ax = plt.subplots(figsize=(7.4, 3.0), layout="constrained")
    starts = np.concatenate(
        [
            [1e-3 * 3**j for j in range(6)],
            np.pi + np.array([-1e-3 * 1.0, 0.7, 1.5]),
            2 * np.pi - np.array([1e-3 * 3**j for j in range(6)]),
        ]
    )
    ax.plot([0, TAU], [1, 1], color=INK, lw=1.2)
    ax.plot([0, TAU], [0, 0], color=INK, lw=1.2)
    for y in (0, 1):
        ax.plot([0, np.pi, TAU], [y] * 3, "o", color=INK, ms=7, zorder=6)
    links = [ax.plot([], [], color=GREY, lw=1.1)[0] for _ in starts]
    top = ax.plot([], [], "o", color=BLUE, ms=8, zorder=5)[0]
    low = ax.plot([], [], "o", color=RUST, ms=8, zorder=5)[0]
    ax.set(xlim=(-0.2, TAU + 0.2), ylim=(-0.25, 1.25), xticks=[0, np.pi, TAU], yticks=[])
    ax.set_xticklabels(["$0$", "$\\pi$", "$2\\pi$"])

    def draw(k):
        x = np.mod(2 * np.arctan(np.exp(2 * 0.05 * k) * np.tan(starts / 2)), TAU)
        y = np.array([W.conjugate(float(q)) for q in x])
        top.set_data(x, 1 + 0 * x)
        low.set_data(y, 0 * y)
        for link, a, b in zip(links, x, y, strict=True):
            link.set_data([a, b], [1, 0])
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-phase",
    node=NODE,
    caption="Ліворуч: коло — усі фази добового ритму, поштовх зсуває його праворуч. Слабкий поштовх (синє коло) все ще охоплює центр, сильний (іржаве) — ні. Праворуч: нова фаза залежно від старої. Після слабкого вона пробігає всю добу, після сильного тримається біля полудня, хоч коли його дали.",
)
def phase(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.8), layout="constrained")
    ring = np.linspace(-np.pi, np.pi, 1201)
    ax = axes[0]
    ax.plot(np.cos(ring), np.sin(ring), color=GREY, lw=1.6)
    for push, tone in ((0.5, BLUE), (2.0, RUST)):
        ax.plot(np.cos(ring) + push, np.sin(ring), color=tone, lw=2.2)
    ax.plot([0], [0], "o", color=INK, ms=7)
    for a in np.linspace(0, TAU, 12, endpoint=False):
        ax.plot([0, 3.2 * math.cos(a)], [0, 3.2 * math.sin(a)], color=PALE, lw=0.7, zorder=0)
    ax.set(xlim=(-1.3, 3.2), ylim=(-1.6, 1.6), aspect="equal")
    ax.set_axis_off()
    ax = axes[1]
    for push, tone in ((0.5, BLUE), (1.0, GOLD), (2.0, RUST)):
        new = W.new_phase(ring, push) * 12 / np.pi
        ax.plot(ring * 12 / np.pi, new, color=tone, lw=2.3)
    ax.plot([-12, 12], [-12, 12], color=GREY, lw=1, ls="--")
    ax.set(
        xlim=(-12, 12),
        ylim=(-12, 12),
        aspect="equal",
        xticks=[-12, -6, 0, 6, 12],
        yticks=[-12, -6, 0, 6, 12],
        xlabel="фаза до поштовху, год",
        ylabel="фаза після, год",
    )
    return fig


@figure(
    f"{NODE}-pool",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Світло на дні. Поверхня води ледь хвилюється, кожен промінь трохи заломлюється, і дно вкриває жива сітка. Найяскравіші лінії — там, де відображення «поверхня → дно» складається й похідна вироджена.",
)
def pool(rng):
    fig = plt.figure(figsize=(4.6, 4.6))
    ax = fig.add_axes([0, 0, 1, 1])
    n = 1500
    g = np.linspace(-0.35, 1.65, n)
    x, y = np.meshgrid(g, g)
    from matplotlib.colors import LinearSegmentedColormap

    tint = LinearSegmentedColormap.from_list("water", ["#1d5673", "#3f8fae", "#8fcbd8", "#f4fbf6"])
    pic = ax.imshow(
        np.zeros((230, 230)),
        cmap=tint,
        vmin=0.2,
        vmax=3.6,
        extent=(0, 1.3, 0, 1.3),
        origin="lower",
        interpolation="bilinear",
    )
    ax.set_axis_off()

    def draw(k):
        px, py = W.floor_light(x, y, 0.045 * k, 1.9)
        hist, _, _ = np.histogram2d(py.ravel(), px.ravel(), bins=230, range=[[0, 1.3], [0, 1.3]])
        pic.set_data(hist / (n / 2.0 * 1.3 / 230) ** 2)
        return []

    return FuncAnimation(fig, draw, frames=60)


@figure(
    f"{NODE}-newton",
    node=NODE,
    caption="Спуск у вузькій долині. Ліворуч градієнтний потік (синій) спершу падає на дно, а тоді ледь повзе; потік Ньютона (іржавий) іде майже прямо. Праворуч ті самі рухи Ньютона в координатах $p=\\nabla f$: прості промені до нуля, однакові для будь-якої опуклої функції.",
)
def newton(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.7), layout="constrained")
    ax = axes[0]
    gx, gy = np.meshgrid(np.linspace(-2.1, 2.1, 200), np.linspace(-1.1, 1.1, 160))
    stiff = 12.0
    f = gx**2 / 2 + gx**4 / 12 + stiff * gy**2 / 2 + gy**4 / 4
    ax.contour(gx, gy, np.sqrt(f), levels=10, colors=PALE, linewidths=1)
    for a in np.linspace(0, TAU, 8, endpoint=False) + 0.35:
        z = np.array([1.9 * math.cos(a), 0.95 * math.sin(a)])
        path, near = [z], [z]
        for _ in range(900):
            z = z - 0.008 * W.bowl_gradient(z, stiff)
            path.append(z)
        for t in np.linspace(0, 6, 80):
            p = W.bowl_gradient(near[0], stiff) * math.exp(-t)
            qx = next(r.real for r in np.roots([1 / 3, 0, 1, -p[0]]) if abs(r.imag) < 1e-9)
            qy = next(r.real for r in np.roots([1, 0, stiff, -p[1]]) if abs(r.imag) < 1e-9)
            near.append(np.array([qx, qy]))
        ax.plot(*np.array(path).T, color=BLUE, lw=1.4)
        ax.plot(*np.array(near).T, color=RUST, lw=1.9)
        ax.plot(*near[0], "o", color=INK, ms=5, zorder=5)
        p = W.bowl_gradient(near[0], stiff)
        axes[1].plot([p[0], 0], [p[1], 0], color=RUST, lw=1.9)
        axes[1].plot([p[0]], [p[1]], "o", color=INK, ms=5, zorder=5)
    ax.set(xlabel="$x$", ylabel="$y$")
    axes[1].set(xlabel="$p_x$", ylabel="$p_y$")
    for ax in axes:
        _bare(ax)
    return fig


@figure(
    f"{NODE}-comet",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Комета повз Сонце. Ліворуч справжня орбіта з рівним кроком нового часу $s$, праворуч — те саме в координаті $w=\\sqrt z$: еліпс із центром у нулі, звичайне гармонічне коливання. Жодного різкого повороту там немає.",
)
def comet(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.4), layout="constrained", width_ratios=(1.5, 1))
    near, far = 0.05, 3.0
    omega = 1 / math.sqrt(2 * (near + far))
    s = np.linspace(0, TAU / omega, 121)
    fine = np.linspace(0, TAU / omega, 800)
    wf, zf, _ = W.comet(near, far, fine)
    axes[0].plot(zf.real, zf.imag, color=PALE, lw=1.4)
    axes[1].plot(wf.real, wf.imag, color=PALE, lw=1.4)
    w, z, _ = W.comet(near, far, s)
    axes[0].plot(z.real, z.imag, ".", color=BLUE, ms=5)
    axes[1].plot(w.real, w.imag, ".", color=RUST, ms=5)
    for ax in axes:
        ax.plot([0], [0], "o", color=GOLD, ms=13, zorder=4)
        _bare(ax)
    axes[0].set(xlim=(-3.25, 0.35), ylim=(-1.0, 1.0), aspect="equal", title="$z$")
    axes[1].set(xlim=(-1.4, 1.4), ylim=(-1.9, 1.9), aspect="equal", title="$w=\\sqrt{z}$")
    balls = [ax.plot([], [], "o", color=INK, ms=8, zorder=6)[0] for ax in axes]

    def draw(k):
        for ball, spot in zip(balls, (z[k], w[k]), strict=True):
            ball.set_data([spot.real], [spot.imag])
        return []

    return FuncAnimation(fig, draw, frames=120)
