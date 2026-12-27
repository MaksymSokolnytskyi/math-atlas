"""Арнольд, §10 — рибалка, чотирикутник потоків, енергетичний рельєф, промені й гіперболи,
підкова, закон площ; астероїд, магнітний щит, дискретні схеми, перекид телефона."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Polygon, Rectangle
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from mathkit.core import first_integrals as F
from mathkit.core.ode import kepler
from mathkit.core.rectification import transition
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.02.10"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


@figure(
    f"{NODE}-fisher",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Похідна Лі як «похідна рибалки». Річка несе візерунок повз нерухому точку; рибалка записує колір під поплавком. Швидкість зміни запису — це $L_vf$: пісок не рухався б, але вода несе функцію.",
)
def fisher(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.6), layout="constrained", width_ratios=(1.15, 1))
    x, y = np.meshgrid(np.linspace(-1.6, 1.6, 120), np.linspace(-1.6, 1.6, 120))

    def f(a, b):
        return np.sin(2.2 * a + 0.4) * np.cos(1.7 * b) + 0.35 * a

    def seen(a, b, t):
        c, s = np.cos(t), np.sin(t)
        return f(c * a - s * b, s * a + c * b)

    spot = (1.0, 0.35)
    t = np.linspace(0, TAU, 181)
    record = seen(*spot, t)
    ax = axes[0]
    image = ax.imshow(
        seen(x, y, 0),
        extent=(-1.6, 1.6, -1.6, 1.6),
        origin="lower",
        cmap="cividis",
        vmin=-1.5,
        vmax=1.5,
        alpha=0.85,
    )
    a = np.linspace(0, TAU, 12, endpoint=False)
    for r in (0.65, 1.3):
        ax.quiver(
            r * np.cos(a),
            r * np.sin(a),
            -r * np.sin(a),
            r * np.cos(a),
            color="white",
            scale=9,
            width=0.006,
        )
    ax.plot(*spot, "o", color=RUST, ms=12, mec="white", mew=1.5)
    ax.set_axis_off()
    ax = axes[1]
    ax.plot(t, record, color=PALE, lw=1.6)
    line = ax.plot([], [], color=BLUE, lw=2.4)[0]
    tangent = ax.plot([], [], color=RUST, lw=2)[0]
    dot = ax.plot([], [], "o", color=RUST, ms=8, zorder=5)[0]
    ax.set(
        xlim=(0, TAU),
        ylim=(record.min() - 0.3, record.max() + 0.3),
        xlabel="$t$",
        ylabel="запис рибалки",
    )
    _bare(ax)
    slope = np.gradient(record, t)

    def draw(k):
        n = int(1.5 * k)
        image.set_data(seen(x, y, t[n]))
        line.set_data(t[: n + 1], record[: n + 1])
        s = np.array([-0.6, 0.6])
        tangent.set_data(t[n] + s, record[n] + slope[n] * s)
        dot.set_data([t[n]], [record[n]])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-loop",
    node=NODE,
    caption="Ідемо вздовж $a$, вздовж $b$, назад уздовж $a$, назад уздовж $b$. Ліворуч потоки комутують, і чотирикутник замикається. Праворуч $a=\\partial_x$, $b=x\\partial_y$: лишається щілина $\\varepsilon^2[a,b]$ (іржава); удвічі менший крок — учетверо менша щілина.",
)
def loop(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.5), layout="constrained")

    def shift(t, p):
        return np.array([p[0] + t, p[1]])

    def scale(t, p):
        return np.array([p[0], p[1] * math.exp(t)])

    def shear(t, p):
        return np.array([p[0], p[1] + t * p[0]])

    for ax, (other, start, size) in zip(
        axes, ((scale, (0.2, 0.7), 0.9), (shear, (0.35, 0.2), 1.0)), strict=True
    ):
        for eps, tone, w in ((size, BLUE, 2.4), (size / 2, GREEN, 2.0)):
            p = np.array(start)
            points = [p]
            for move, t in ((shift, eps), (other, eps), (shift, -eps), (other, -eps)):
                points.append(move(t, points[-1]))
            for a, b in itertools.pairwise(points):
                ax.annotate(
                    "",
                    b,
                    a,
                    arrowprops={
                        "arrowstyle": "-|>",
                        "color": tone,
                        "lw": w,
                        "shrinkA": 0,
                        "shrinkB": 0,
                    },
                )
            if np.abs(points[-1] - p).max() > 1e-9:
                ax.plot(
                    *np.array([p, points[-1]]).T,
                    color=RUST,
                    lw=4.5,
                    zorder=6,
                    solid_capstyle="butt",
                )
        ax.plot(*start, "o", color=INK, ms=8, zorder=7)
        _bare(ax)
    axes[0].set(xlim=(0, 1.3), ylim=(0.5, 1.95))
    axes[1].set(xlim=(0, 1.6), ylim=(0, 1.75))
    return fig


@figure(
    f"{NODE}-levels",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Перший інтеграл — це рельєф, у якому рух іде лише по горизонталях. Тут висота — енергія маятника $\\frac{\\dot x^2}2-\\cos x$; внизу ті самі лінії як фазові криві. Іржава — сепаратриса, через перевал.",
)
def levels(rng):
    fig = plt.figure(figsize=(6.4, 5.0))
    ax = fig.add_axes([-0.14, -0.14, 1.28, 1.3], projection="3d", computed_zorder=False)
    x, y = np.meshgrid(np.linspace(-np.pi, np.pi, 61), np.linspace(-2.3, 2.3, 47))
    ax.plot_surface(
        x,
        y,
        y**2 / 2 - np.cos(x),
        color="#e6dfca",
        alpha=0.6,
        lw=0,
        rasterized=True,
        zorder=2,
        rstride=1,
        cstride=1,
    )
    floor = -3.4
    for e in (-0.8, -0.3, 0.4, 1.0, 1.5):
        edge = np.pi if e >= 1 else math.acos(-e)
        s = edge * np.sin(np.linspace(-np.pi / 2, np.pi / 2, 401))
        k = np.maximum(2 * (e + np.cos(s)), 0)
        tone, w = (RUST, 2.8) if e == 1.0 else (BLUE, 1.8)
        for sign in (1, -1):
            v = sign * np.sqrt(k)
            ax.plot(s, v, 0 * v + e, color=tone, lw=w, zorder=4)
            ax.plot(s, v, 0 * v + floor, color=tone, lw=w * 0.7, zorder=1)
    ax.plot([0, 0], [0, 0], [-1, floor], color=GREY, lw=1, ls=":", zorder=1)
    ax.set(xlim=(-np.pi, np.pi), ylim=(-2.3, 2.3), zlim=(floor, 1.8))
    ax.set_box_aspect((1.3, 1, 1.1), zoom=0.95)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(26, 3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-none",
    node=NODE,
    caption="Ліворуч усі криві виходять з однієї точки, і неперервна функція, стала на кожній, мусить бути сталою. Праворуч гіперболи $x_1x_2=C$: кожна має своє значення (колір), тож перший інтеграл є.",
)
def none(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.6), layout="constrained")
    for a in np.linspace(0, TAU, 16, endpoint=False):
        axes[0].annotate(
            "",
            (np.cos(a), np.sin(a)),
            (0.08 * np.cos(a), 0.08 * np.sin(a)),
            arrowprops={"arrowstyle": "-|>", "color": BLUE, "lw": 1.5},
        )
    axes[0].plot(0, 0, "o", color=INK, ms=8)
    axes[0].set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1))
    x, y = np.meshgrid(np.linspace(-1.1, 1.1, 200), np.linspace(-1.1, 1.1, 200))
    axes[1].contour(
        x,
        y,
        x * y,
        levels=np.linspace(-0.75, 0.75, 13),
        cmap="cividis",
        linestyles="solid",
        linewidths=2,
    )
    axes[1].axhline(0, color=INK, lw=1.2)
    axes[1].axvline(0, color=INK, lw=1.2)
    for ax in axes:
        ax.set_aspect("equal")
        ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-horseshoe",
    node=NODE,
    caption="Область-підкова, рух — уздовж горизонталей. Одна горизонталь потрапляє в обидва зубці, але це *дві різні* фазові криві. Тому функція, що дорівнює $0$ на лівому зубці, $1$ на правому й плавно змінюється лише внизу, — перший інтеграл, який не є функцією від $y_2$.",
)
def horseshoe(rng):
    fig, ax = plt.subplots(figsize=(5.6, 3.7), layout="constrained")
    y, x = np.mgrid[0:3:301j, 0:4:401j]
    inside = (y < 1) | (x < 1.3) | (x > 2.7)
    s = np.clip((y - 1.15) / 0.9, 0, 1)
    ramp = s * s * (3 - 2 * s)
    value = np.where(x < 2, -ramp, ramp)
    ax.imshow(
        np.where(inside, value, np.nan),
        extent=(0, 4, 0, 3),
        origin="lower",
        cmap="cividis",
        vmin=-1.6,
        vmax=1.6,
        alpha=0.75,
        aspect="auto",
    )
    for q in np.arange(0.2, 3, 0.25):
        for a, b in ((0.0, 4.0),) if q < 1 else ((0.0, 1.3), (2.7, 4.0)):
            ax.annotate(
                "",
                (b - 0.04, q),
                (a + 0.04, q),
                arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.1},
            )
    ax.plot([0, 4, 4, 2.7, 2.7, 1.3, 1.3, 0, 0], [0, 0, 3, 3, 1, 1, 3, 3, 0], color=INK, lw=2.2)
    ax.set(xlim=(-0.05, 4.05), ylim=(-0.05, 3.05))
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-area",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Другий закон Кеплера. За рівні проміжки часу радіус-вектор замітає рівні площі: вузький довгий сектор удалині й короткий широкий поблизу. Перший інтеграл видно, хоч формули орбіти ми не знаємо.",
)
def area(rng):
    fig, ax = plt.subplots(figsize=(6.4, 4.2), layout="constrained")
    z = np.array([1.0, 0.0, 0.0, 1.27])
    e = 1.27**2 - 1
    period = TAU / (1 - e) ** 1.5
    path = [z]
    for _ in range(240):
        path.append(transition(kepler, path[-1], 0, period / 240, 10))
    path = np.array(path).T
    ax.plot(path[0], path[1], color=INK, lw=1.4)
    tones = [BLUE, RUST, GREEN, GOLD, PURPLE, BLUE, RUST, GREEN, GOLD, PURPLE]
    wedges = [ax.add_patch(Polygon(np.zeros((3, 2)), fc=c, ec="none", alpha=0.35)) for c in tones]
    ray = ax.plot([], [], color=INK, lw=1.2)[0]
    planet = ax.plot([], [], "o", color=INK, ms=9, zorder=5)[0]
    ax.plot(0, 0, "o", color=GOLD, ms=16, mec=INK, zorder=6)
    ax.set_aspect("equal")
    ax.set_axis_off()

    def draw(k):
        n = 2 * k
        for i, w in enumerate(wedges):
            a, b = 24 * i, min(n, 24 * (i + 1))
            pts = [(0, 0)] + (
                [tuple(p) for p in path[:2, a : b + 1].T] if b > a else [(0, 0), (0, 0)]
            )
            w.set_xy(np.array(pts))
        ray.set_data([0, path[0, n]], [0, path[1, n]])
        planet.set_data([path[0, n]], [path[1, n]])
        return []

    return FuncAnimation(fig, draw, frames=121)


@figure(
    f"{NODE}-asteroid",
    node=NODE,
    caption="Астероїди з паралельних курсів ($10$ км/с). Тяжіння згинає шляхи: у Землю влучають усі, хто націлений ближче $9560$ км від центра, а не $6371$. Синій, націлений на $10\\,000$ км, проходить за $400$ км над поверхнею.",
)
def asteroid(rng):
    fig, ax = plt.subplots(figsize=(8.0, 3.9), layout="constrained")
    unit = 398600 / 100
    ax.add_patch(Circle((0, 0), 6371, fc="#dfe6da", ec=INK, lw=1.4))
    edge = F.capture_distance(6371, 10)
    for b in (*np.linspace(-14000, 14000, 15), -edge, edge, 10000):
        z = np.array([-60.0, b / unit, math.sqrt(1 + 2 / 60), 0.0])
        out = [z[:2] * unit]
        for _ in range(2600):
            z = transition(kepler, z, 0, 0.004 * np.hypot(z[0], z[1]) ** 1.3 + 0.004, 1)
            out.append(z[:2] * unit)
            if np.hypot(*out[-1]) < 6371 or z[0] > 12:
                break
        out = np.array(out).T
        tone, w = (
            (RUST, 2.4) if abs(abs(b) - edge) < 1 else (BLUE, 2.6) if b == 10000 else (PALE, 1.1)
        )
        ax.plot(*out, color=tone, lw=w, zorder=3 if tone != PALE else 1)
    ax.set(xlim=(-42000, 26000), ylim=(-17000, 17000), aspect="equal")
    ax.set_axis_off()
    return fig


@figure(
    f"{NODE}-shield",
    node=NODE,
    caption="Протон енергії $1$ ГеВ і магнітний шар $5$ Тл (смуга; картинка в масштабі). Що далі зайшов, то дужче повернувся: кут визначає лише глибина. Синій входить прямо й розвертається за $1{,}13$ м, іржавий назустріч повороту заходить глибше, зелений — менше.",
)
def shield(rng):
    fig, ax = plt.subplots(figsize=(4.2, 4.6), layout="constrained")
    k = 5 / F.rigidity(1.0)
    width = 2 / k
    ax.add_patch(Rectangle((0, -3), width, 7, fc="#e6dfca", ec=INK, lw=1.2, zorder=0))
    for angle, tone in ((0, BLUE), (math.radians(-40), RUST), (math.radians(30), GREEN)):
        x, y = F.layer_path(angle, k, width)
        ax.plot(x, y, color=tone, lw=2.4)
        depth = (1 - math.sin(angle)) / k
        ax.plot([depth, depth], [-2.4, 3.4], color=tone, lw=1, ls=":")
        i = 120
        ax.annotate(
            "",
            (x[i + 20], y[i + 20]),
            (x[i], y[i]),
            arrowprops={"arrowstyle": "-|>", "color": tone, "lw": 2},
        )
    ax.set(
        xlim=(-0.45, width + 0.3),
        ylim=(-2.4, 3.4),
        aspect="equal",
        xlabel="глибина, м",
        xticks=[0, 1, 2],
        yticks=[],
    )
    return fig


@figure(
    f"{NODE}-schemes",
    node=NODE,
    caption="Осцилятор на комп'ютері, $100$ кроків на період. Ліворуч: Ейлер (іржавий) розкручується, друга схема (синя) лишається на своєму еліпсі $x^2+p^2-hxp=1$. Праворуч енергія: за десять періодів Ейлер збільшує її в $51$ раз.",
)
def schemes(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.6), layout="constrained", width_ratios=(1, 1.3))
    h = TAU / 100
    bad, good = F.discrete_oscillator(h, 1000, False), F.discrete_oscillator(h, 1000, True)
    axes[0].plot(*bad[:, :460], color=RUST, lw=1.4)
    axes[0].plot(*good[:, :101], color=BLUE, lw=2.6)
    axes[0].set(aspect="equal", xlabel="$x$", ylabel="$p$")
    _bare(axes[0])
    t = np.arange(1001) / 100
    axes[1].plot(t, (bad**2).sum(axis=0), color=RUST, lw=2.4)
    axes[1].plot(t, (good**2).sum(axis=0), color=BLUE, lw=2.4)
    axes[1].set(
        yscale="log",
        ylim=(0.6, 80),
        xlim=(0, 10),
        xlabel="періоди",
        ylabel="енергія",
        yticks=[1, 10],
        yticklabels=["$1$", "$10$"],
        xticks=[0, 5, 10],
    )
    axes[1].minorticks_off()
    return fig


@figure(
    f"{NODE}-phone",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Сфера $|M|=\\text{const}$ у просторі моментів і лінії рівня енергії на ній. Біля довгої осі та біля осі, перпендикулярної до екрана, — кола; біля середньої — перевал. Точка, що стартувала поруч із ним, тікає на протилежний бік: телефон перекинувся.",
)
def phone(rng):
    fig = plt.figure(figsize=(5.6, 5.2))
    ax = fig.add_axes([-0.12, -0.12, 1.24, 1.24], projection="3d", computed_zorder=False)
    inertia = F.box_inertia(150, 72, 8)
    field = F.euler_top(inertia)
    u, w = np.meshgrid(np.linspace(0, TAU, 60), np.linspace(0, np.pi, 30))
    ax.plot_surface(
        0.985 * np.cos(u) * np.sin(w),
        0.985 * np.sin(u) * np.sin(w),
        0.985 * np.cos(w),
        color="#e6dfca",
        lw=0,
        rasterized=True,
        zorder=1,
        rstride=1,
        cstride=1,
        shade=False,
    )

    def curve(m0, count, dt):
        z = np.asarray(m0, dtype=float) / np.linalg.norm(m0) / inertia
        size = np.linalg.norm(z)
        out = [z]
        for _ in range(count):
            out.append(transition(field, out[-1], 0, dt / size, 6))
        return np.array(out) * inertia

    curves, tones = [], []
    for s in (0.25, 0.5, 0.72, 0.9):
        for sign in (1, -1):
            curves.append(curve((sign, s, 0), 220, 0.12))
            tones.append(BLUE)
            curves.append(curve((0, s, sign), 220, 0.12))
            tones.append(GREEN)
    art = Line3DCollection(curves, linewidths=1.5, zorder=3)
    ax.add_collection3d(art)
    run = curve((0.012, 1, 0.0), 620, 0.08)
    trail = ax.plot([], [], [], color=RUST, lw=3, zorder=4)[0]
    dot = ax.plot([], [], [], "o", color=RUST, ms=10, zorder=6)[0]
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
    ax.set_box_aspect((1, 1, 1), zoom=1.15)
    ax.set_axis_off()

    def visible(c, eye):
        return np.where((c @ eye > 0.02)[:, None], c, np.nan)

    def draw(k):
        elev, azim = 18, 62 + 1.5 * k
        ax.view_init(elev, azim)
        a, b = math.radians(elev), math.radians(azim)
        eye = np.array([math.cos(a) * math.cos(b), math.cos(a) * math.sin(b), math.sin(a)])
        art.set_segments([visible(c, eye) for c in curves])
        art.set_color(tones)
        n = 5 * k + 5
        trail.set_data_3d(*visible(run[: n + 1], eye).T)
        dot.set_data_3d(*visible(run[n : n + 1], eye).T)
        return []

    return FuncAnimation(fig, draw, frames=120)
