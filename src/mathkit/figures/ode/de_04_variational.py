"""Арнольд, §32 — вектор, що їде вздовж розв'язку, квадрат і паралелограм, випрямлення; Лоренц, вісімка трьох тіл,
черга, перемішування."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from scipy.integrate import solve_ivp

from mathkit.core import variational as V
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.04.32"
GREY = "#bbbbbb"
PALE = "#cfcaba"


def _pendulum(t, x):
    return np.array([x[1], -np.sin(x[0])])


def _pendulum_slope(t, x):
    return np.array([[0, 1.0], [-math.cos(x[0]), 0]])


@figure(
    f"{NODE}-carried",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Розв'язок рівняння у варіаціях. Синя крива — рух $x(t)$ у розширеному фазовому просторі, іржаві стрілки — вектор $y(t)=g_*y_0$, який їде разом з нею. Сіра крива — справжній сусідній розв'язок із початку $x_0+\\varepsilon y_0$: стрілка показує, куди він відхилиться в першому наближенні.",
)
def carried(rng):
    t = np.linspace(0, 11, 331)
    x, z = V.with_variations(_pendulum, _pendulum_slope, [2.1, 0.0], t)
    y = z @ np.array([0.25, 0.3])
    near, _ = V.with_variations(
        _pendulum, _pendulum_slope, np.array([2.1, 0.0]) + 0.6 * np.array([0.25, 0.3]), t
    )
    fig = plt.figure(figsize=(7.6, 4.0))
    ax = fig.add_axes([-0.12, -0.36, 1.24, 1.72], projection="3d", computed_zorder=False)
    ax.plot(t, x[:, 0], x[:, 1], color=BLUE, lw=2.4)
    ax.plot(t, near[:, 0], near[:, 1], color=GREY, lw=1.4)
    ax.plot([0, 11.5], [0, 0], [0, 0], color=INK, lw=1)
    for j in range(0, 331, 33):
        ax.plot(
            [t[j]] * 2,
            [x[j, 0], x[j, 0] + y[j, 0]],
            [x[j, 1], x[j, 1] + y[j, 1]],
            color=RUST,
            lw=1.2,
            alpha=0.5,
        )
    ray = ax.plot([], [], [], color=RUST, lw=3, zorder=8)[0]
    dot = ax.plot([], [], [], "o", color=BLUE, ms=8, zorder=9)[0]
    ax.set(xlim=(0, 11), ylim=(-2.8, 2.8), zlim=(-2.8, 2.8))
    ax.set_box_aspect((2.6, 1, 1), zoom=1.2)
    ax.set_axis_off()

    def draw(k):
        j = round(330 * (0.5 - 0.5 * math.cos(2 * np.pi * k / 150)))
        ray.set_data_3d([t[j]] * 2, [x[j, 0], x[j, 0] + y[j, 0]], [x[j, 1], x[j, 1] + y[j, 1]])
        dot.set_data_3d([t[j]], [x[j, 0]], [x[j, 1]])
        ax.view_init(20, -62 + 18 * math.sin(2 * np.pi * k / 150))
        return []

    return FuncAnimation(fig, draw, frames=150)


@figure(
    f"{NODE}-square",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Потік маятника несе квадрат (заповнений). Контур — паралелограм $x(t)+g_*(t)(\\cdot)$: образ того самого квадрата під дією похідної. Чим менший квадрат, тим точніший збіг: ліворуч великий, праворуч утричі менший (і втричі збільшений).",
)
def square(rng):
    t = np.linspace(0, 7, 141)
    x0 = np.array([1.2, 0.0])
    x, z = V.with_variations(_pendulum, _pendulum_slope, x0, t)
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.0), layout="constrained")
    s = np.linspace(-1, 1, 21)
    edge = np.concatenate(
        [
            np.stack([s, -1 + 0 * s]),
            np.stack([1 + 0 * s, s]),
            np.stack([-s, 1 + 0 * s]),
            np.stack([-1 + 0 * s, -s]),
        ],
        axis=1,
    )
    parts = []
    for ax, size in zip(axes, (0.45, 0.15), strict=True):
        start = (x0[:, None] + size * edge).ravel()
        n = edge.shape[1]

        def rate(_, w, n=n):
            return np.concatenate([w[n:], -np.sin(w[:n])])

        real = solve_ivp(rate, (0, 7), start, t_eval=t, rtol=1e-9, atol=1e-10).y.T.reshape(-1, 2, n)
        body = ax.fill([0], [0], color=BLUE, alpha=0.45, lw=0)[0]
        hull = ax.plot([], [], color=RUST, lw=2)[0]
        top = 3.4 * size
        ax.set(xlim=(-top, top), ylim=(-top, top), xticks=[], yticks=[])
        ax.set_aspect("equal")
        parts.append((real, size, body, hull))

    def draw(k):
        for real, size, body, hull in parts:
            body.set_xy((real[k] - x[k][:, None]).T)
            hull.set_data(*(size * z[k] @ edge))
        return []

    return FuncAnimation(fig, draw, frames=141)


@figure(
    f"{NODE}-box",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Доведення теореми про випрямлення. Беремо відрізок $\\xi$, трансверсальний до поля, і випускаємо з нього розв'язки: $G(t,\\xi)=g(t,\\xi)$. Пряма сітка $(t,\\xi)$ (ліворуч) стає сіткою з фазових кривих (праворуч); оборотність $G$ — це трансверсальність плюс рівняння у варіаціях.",
)
def box(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.9), layout="constrained")

    def field(_, w):
        n = len(w) // 2
        a, b = w[:n], w[n:]
        return np.concatenate([1 + 0.5 * b, 0.9 * np.sin(1.4 * a) - 0.2 * b])

    xi = np.linspace(-0.8, 0.8, 9)
    t = np.linspace(-1.6, 1.8, 69)
    start = np.concatenate([0.25 * xi, xi])
    fwd = solve_ivp(field, (0, 1.8), start, t_eval=t[32:], rtol=1e-9).y
    bwd = solve_ivp(field, (0, -1.6), start, t_eval=t[32::-1], rtol=1e-9).y[:, ::-1]
    g = np.concatenate([bwd[:, :-1], fwd], axis=1).reshape(2, 9, -1)
    left = [axes[0].plot([], [], color=BLUE, lw=1.6)[0] for _ in xi]
    right = [axes[1].plot([], [], color=BLUE, lw=1.6)[0] for _ in xi]
    axes[0].plot([0, 0], [-0.8, 0.8], color=RUST, lw=3)
    axes[1].plot(0.25 * xi, xi, color=RUST, lw=3)
    levels = range(0, 69, 8)
    cl = [axes[0].plot([], [], color=GREY, lw=1)[0] for _ in levels]
    cr = [axes[1].plot([], [], color=GREY, lw=1)[0] for _ in levels]
    axes[0].set(
        xlim=(-1.8, 2), ylim=(-1.4, 1.6), xticks=[0], yticks=[0], xlabel="$t$", ylabel="$\\xi$"
    )
    axes[1].set(xlim=(-2, 2.7), ylim=(-1.6, 2.1), xticks=[], yticks=[])

    def draw(k):
        s = min(1.0, (k + 1) / 70)
        lo, hi = round(32 * (1 - s)), round(32 + 36 * s)
        for j, (a, b) in enumerate(zip(left, right, strict=True)):
            a.set_data(t[lo : hi + 1], np.full(hi + 1 - lo, xi[j]))
            b.set_data(g[0, j, lo : hi + 1], g[1, j, lo : hi + 1])
        for m, a, b in zip(levels, cl, cr, strict=True):
            on = lo <= m <= hi
            a.set_data(([t[m]] * 9, xi) if on else ([], []))
            b.set_data((g[0, :, m], g[1, :, m]) if on else ([], []))
        return []

    return FuncAnimation(fig, draw, frames=95)


@figure(
    f"{NODE}-lorenz",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Атрактор Лоренца: два розв'язки, що спочатку різняться на $10^{-4}$. Перші $10$ одиниць часу їх не розрізнити, потім один іде ліворуч, другий праворуч. Унизу логарифм відстані: росте в середньому з нахилом $0{,}91$, доки не сягне розміру атрактора.",
)
def lorenz(rng):
    t = np.linspace(0, 20, 2401)

    def pair(_, w):
        return np.concatenate([V.lorenz(0, w[:3]), V.lorenz(0, w[3:])])

    p = solve_ivp(V.lorenz, (0, 30), [1.0, 1.0, 20.0], rtol=1e-9).y[:, -1]
    s = solve_ivp(
        pair,
        (0, 20),
        np.concatenate([p, p + np.array([1e-4, 0, 0])]),
        t_eval=t,
        rtol=1e-11,
        atol=1e-12,
        method="DOP853",
    ).y
    gap = np.log10(np.linalg.norm(s[:3] - s[3:], axis=0))
    fig = plt.figure(figsize=(6.4, 5.4))
    ax = fig.add_axes([-0.08, 0.12, 1.16, 1.0], projection="3d", computed_zorder=False)
    low = fig.add_axes([0.1, 0.09, 0.86, 0.2])
    ax.plot(*s[:3], color=PALE, lw=0.5, alpha=0.7)
    a = ax.plot([], [], [], color=BLUE, lw=1.4)[0]
    b = ax.plot([], [], [], color=RUST, lw=1.4)[0]
    da = ax.plot([], [], [], "o", color=BLUE, ms=8)[0]
    db = ax.plot([], [], [], "o", color=RUST, ms=8)[0]
    ax.set(xlim=(-20, 20), ylim=(-26, 26), zlim=(2, 46))
    ax.set_box_aspect((1, 1.2, 1), zoom=0.95)
    ax.set_axis_off()
    low.plot(t, gap, color=INK, lw=1.4)
    low.plot(t, -4 + 0.906 / math.log(10) * t, color=GREY, lw=1.2, ls="--")
    now = low.axvline(0, color=RUST, lw=1.4)
    low.set(
        xlim=(0, 20),
        ylim=(-5.5, 2.5),
        xticks=[0, 10, 20],
        yticks=[-4, 0],
        yticklabels=["$10^{-4}$", "$1$"],
    )

    def draw(k):
        j = round(2400 * k / 239)
        i = max(0, j - 150)
        a.set_data_3d(*s[:3, i : j + 1])
        b.set_data_3d(*s[3:, i : j + 1])
        da.set_data_3d(*s[:3, j : j + 1])
        db.set_data_3d(*s[3:, j : j + 1])
        now.set_xdata([t[j]] * 2)
        ax.view_init(14, -60 + 50 * k / 239)
        return []

    return FuncAnimation(fig, draw, frames=240)


@figure(
    f"{NODE}-eight",
    node=NODE,
    kind="webp",
    fps=20,
    caption="Три однакові тіла ганяються одне за одним по вісімці. Ліворуч рух із грубого початку (дві цифри): за кілька обертів танець розвалюється. Праворуч після шести кроків методу Ньютона: орбіта замкнена з точністю $10^{-12}$.",
)
def eight(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.2), layout="constrained")
    fixed, _ = V.close_orbit([0.97, -0.24, 0.47, 0.43], 6.3, 6)
    t = np.linspace(0, 3 * fixed[4], 1201)
    parts = []
    for ax, shape in zip(axes, ([0.9, -0.25, 0.45, 0.42], fixed[:4]), strict=True):
        s = solve_ivp(
            V.bodies,
            (0, t[-1]),
            V.eight_start(shape),
            t_eval=t,
            rtol=1e-11,
            atol=1e-12,
            method="DOP853",
        ).y
        tails = [ax.plot([], [], color=c, lw=1.6)[0] for c in (BLUE, RUST, GREEN)]
        dots = [ax.plot([], [], "o", color=c, ms=11)[0] for c in (BLUE, RUST, GREEN)]
        ax.set(xlim=(-1.45, 1.45), ylim=(-0.75, 0.75))
        ax.set_aspect("equal")
        ax.set_axis_off()
        parts.append((s, tails, dots))

    def draw(k):
        j = 5 * k
        for s, tails, dots in parts:
            i = max(0, j - 260)
            for m in range(3):
                tails[m].set_data(s[2 * m, i : j + 1], s[2 * m + 1, i : j + 1])
                dots[m].set_data(s[2 * m, j : j + 1], s[2 * m + 1, j : j + 1])
        return []

    return FuncAnimation(fig, draw, frames=241)


@figure(
    f"{NODE}-capacity",
    node=NODE,
    caption="Черга запитів упродовж доби. Ліворуч надходження (сіре) і чотири потужності; посередині черги (логарифмічно). Праворуч найбільша черга як функція потужності: біля пікового навантаження $900$ крива майже прямовисна, і дотична (з рівняння у варіаціях) веде метод Ньютона прямо до відповіді.",
)
def capacity(rng):
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.1), layout="constrained")
    t = np.linspace(12, 24, 200)
    axes[0].fill_between(t, 0, [V.arrivals(s) for s in t], color=PALE, lw=0)
    for c, tone in ((850, RUST), (888, PURPLE), (950, GREEN), (1000, BLUE)):
        axes[0].axhline(c, color=tone, lw=1.8)
        h, x, _ = V.queue(c)
        axes[1].plot(h, x, color=tone, lw=2)
    axes[0].set(
        xlim=(12, 24),
        ylim=(0, 1100),
        xticks=[12, 18, 24],
        yticks=[0, 400, 900],
        xlabel="година",
        ylabel="запитів за секунду",
    )
    axes[1].set(
        yscale="log",
        xlim=(12, 24),
        ylim=(10, 4e5),
        xticks=[12, 18, 24],
        yticks=[1e2, 1e3, 1e4, 1e5],
        xlabel="година",
        ylabel="черга",
    )
    c = np.linspace(840, 960, 40)
    axes[2].plot(c, [V.peak(v)[0] for v in c], color=INK, lw=2)
    way = V.enough(25_000, 900, 3)
    axes[2].plot(way, [V.peak(v)[0] for v in way], "o", color=RUST, ms=6)
    axes[2].axhline(25_000, color=RUST, lw=1, ls="--")
    axes[2].set(
        yscale="log",
        xlim=(840, 960),
        ylim=(200, 3e5),
        xticks=[850, 900, 950],
        yticks=[1e3, 1e4, 1e5],
        xlabel="потужність",
    )
    return fig


@figure(
    f"{NODE}-gyre",
    node=NODE,
    caption="Течія з двох вирів, межа між якими гойдається. Угорі показник розтягу $\\frac{\\ln\\|g_*\\|}{T}$ за $T=15$: темні хребти — невидимі стіни. Унизу дві плями фарби (пунктир — початок): іржава лежала на хребті, синя — у світлому місці. Через $15$ одиниць часу синя лишилася плямою, а іржаву розтягло в довгу нитку вздовж стінки.",
)
def gyre(rng):
    fig, axes = plt.subplots(2, 1, figsize=(7.2, 7.0), layout="constrained")
    x, y = np.meshgrid(np.linspace(0, 2, 440), np.linspace(0, 1, 220))
    s = V.stretching(x, y, 0.0, 15.0, 110)
    axes[0].pcolormesh(
        x, y, s, cmap="bone_r", vmin=0, vmax=0.55, shading="gouraud", rasterized=True
    )
    axes[1].contour(x, y, s, levels=[0.33], colors=[PALE], linewidths=0.7)
    a, r = np.linspace(0, 2 * np.pi, 160), np.sqrt(np.linspace(0, 1, 40))
    a, r = np.meshgrid(a, r)
    for (cx, cy), tone in (((0.55, 0.5), RUST), ((1.02, 0.42), BLUE)):
        px, py = cx + 0.05 * r * np.cos(a), cy + 0.05 * r * np.sin(a)
        axes[0].plot(px[-1], py[-1], color=tone, lw=2.4)
        end = V.carry(px.ravel(), py.ravel(), 0.0, 15.0)
        axes[1].plot(px[-1], py[-1], color=tone, lw=1.2, ls="--")
        axes[1].plot(end[0], end[1], ".", color=tone, ms=1.8, rasterized=True)
    for ax in axes:
        ax.set(xlim=(0, 2), ylim=(0, 1), xticks=[], yticks=[])
        ax.set_aspect("equal")
    return fig
