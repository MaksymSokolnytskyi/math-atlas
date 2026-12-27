"""Арнольд, §11 — поверхня з характеристик, задача Коші з колами, градієнтна катастрофа, пил у полі sin x,
гора з прямих; черга на світлофорі, глікований гемоглобін, звук удень і вночі, фреза."""

from __future__ import annotations

import itertools
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Polygon
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from mathkit.core import first_order_pde as P
from mathkit.core.rectification import transition
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.02.11"
GREY = "#bbbbbb"
PALE = "#cfcaba"
SAND = "#e6dfca"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


def _solid(zoom, box, size=(6.2, 4.8)):
    fig = plt.figure(figsize=size)
    ax = fig.add_axes([-0.15, -0.15, 1.3, 1.3], projection="3d", computed_zorder=False)
    ax.set_box_aspect(box, zoom=zoom)
    ax.set_axis_off()
    return fig, ax


@figure(
    f"{NODE}-carry",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Розв'язок $u=\\sin(e^xy)$ рівняння $u_x=yu_y$ з умовою $\\sin y$ при $x=0$ (іржава). Внизу — характеристики $y=Ce^{-x}$. Кожна несе своє значення $u$ на сталій висоті: поверхня складена з горизонтальних ниток.",
)
def carry(rng):
    fig, ax = _solid(1.0, (1.3, 1.3, 0.7))
    c, x = np.meshgrid(np.linspace(-np.pi, np.pi, 61), np.linspace(0, 1.1, 31))
    ax.plot_surface(
        x,
        c * np.exp(-x),
        np.sin(c),
        color=SAND,
        alpha=0.75,
        lw=0,
        rasterized=True,
        zorder=2,
        rstride=1,
        cstride=1,
        shade=False,
    )
    s = np.linspace(0, 1.1, 40)
    for q in np.linspace(-np.pi, np.pi, 17):
        ax.plot(s, q * np.exp(-s), 0 * s + math.sin(q), color=BLUE, lw=1.6, zorder=4)
        ax.plot(s, q * np.exp(-s), 0 * s - 2.0, color=GREY, lw=1.1, zorder=1)
    y = np.linspace(-np.pi, np.pi, 120)
    ax.plot(0 * y, y, np.sin(y), color=RUST, lw=3, zorder=5)
    ax.plot(0 * y, y, 0 * y - 2.0, color=RUST, lw=1.4, zorder=1)
    ax.set(xlim=(0, 1.1), ylim=(-3.2, 3.2), zlim=(-2, 1.05))

    def draw(k):
        ax.view_init(24, -150 + 40 * math.sin(TAU * k / 100))
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-cauchy",
    node=NODE,
    caption="Характеристики рівняння $yu_x=xu_y$ — кола, початкова пряма — $x=1$. Коло (іржаве) торкається її в характеристичній точці $y=0$. Більші кола перетинають пряму двічі, у точках $\\pm y$: умова $u=y^2$ узгоджена, $u=y$ була б суперечлива. До круга всередині умова не доходить — там розв'язок довільний.",
)
def cauchy(rng):
    fig, ax = plt.subplots(figsize=(4.8, 4.4), layout="constrained")
    ax.add_patch(Circle((0, 0), 1, fc=SAND, ec=RUST, lw=2.4))
    for r in (0.35, 0.7):
        ax.add_patch(Circle((0, 0), r, fc="none", ec=GREY, lw=1.2))
    for r in (1.3, 1.65, 2.0):
        ax.add_patch(Circle((0, 0), r, fc="none", ec=BLUE, lw=1.6))
        y = math.sqrt(r * r - 1)
        ax.plot([1, 1], [y, -y], "o", color=BLUE, ms=6, zorder=5)
    ax.plot([1, 1], [-2.2, 2.2], color=INK, lw=2.4)
    ax.plot(1, 0, "o", color=RUST, ms=9, zorder=6)
    ax.set(xlim=(-2.2, 2.2), ylim=(-2.2, 2.2), aspect="equal")
    ax.set_axis_off()
    return fig


def _u0(s):
    return np.pi / 2 - np.arctan(s)


@figure(
    f"{NODE}-steepen",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Частинки без взаємодії, $u_0=\\operatorname{arcctg}x$. Графік швидкості $u(t,x)$ (ліворуч) зсувається тим швидше, чим він вищий. При $t=1$ у точці $(\\frac\\pi2,\\frac\\pi2)$ він стає вертикальним (іржава мітка), далі одному $x$ відповідають три швидкості. Праворуч — рух самих частинок: прямі, що починають перетинатися.",
)
def steepen(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.7), layout="constrained")
    s = np.concatenate(
        [np.linspace(-40, -6, 100), np.linspace(-6, 6, 601), np.linspace(6, 40, 100)]
    )
    ax = axes[0]
    ax.plot(s, _u0(s), color=PALE, lw=1.6)
    curve = ax.plot([], [], color=BLUE, lw=2.6)[0]
    dots = ax.plot([], [], "o", color=INK, ms=4.5)[0]
    mark = ax.plot([], [], "o", color=RUST, ms=10, zorder=5)[0]
    wall = ax.plot([], [], color=RUST, lw=1.6)[0]
    label = ax.text(0.97, 0.93, "", transform=ax.transAxes, ha="right", va="top", fontsize=12)
    ax.set(xlim=(-4, 7), ylim=(0, 3.3), xlabel="$x$", ylabel="$u$")
    _bare(ax)
    ax = axes[1]
    starts = np.linspace(-5, 3, 33)
    ax.add_collection(
        plt.matplotlib.collections.LineCollection(
            [[(q, 0), (q + 2 * _u0(q), 2)] for q in starts], colors=GREY, linewidths=0.9
        )
    )
    # обвідна: x = s + t u₀, t = 1 + s²
    q = np.linspace(-1, 1, 101)
    ax.plot(q + (1 + q * q) * _u0(q), 1 + q * q, color=RUST, lw=2.4)
    now = ax.plot([], [], color=INK, lw=1)[0]
    front = ax.plot([], [], "o", color=BLUE, ms=5)[0]
    ax.set(xlim=(-4, 7), ylim=(0, 2), xlabel="$x$", ylabel="$t$")
    _bare(ax)
    few = np.linspace(-4, 4, 17)

    def draw(k):
        t = min(2.0, k / 45)
        curve.set_data(*P.free_stream(_u0, s, t))
        dots.set_data(*P.free_stream(_u0, few, t))
        shown = t >= 1
        mark.set_data([np.pi / 2] if shown else [], [np.pi / 2] if shown else [])
        wall.set_data([np.pi / 2] * 2 if shown else [], [0, 3.3] if shown else [])
        label.set_text(f"$t = {t:.2f}$".replace(".", "{,}"))
        now.set_data([-4, 7], [t, t])
        front.set_data(starts + t * _u0(starts), np.full(len(starts), t))
        return []

    return FuncAnimation(fig, draw, frames=105)


@figure(
    f"{NODE}-woven",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Той самий розв'язок як поверхня в просторі $(x,t,u)$: її заметають прямі $x=x_0+u_0t$, $u=u_0$ — характеристики. Сама поверхня гладка завжди. Псується не вона, а її проєкція на площину $(x,t)$: за іржавою складкою вона вже не графік.",
)
def woven(rng):
    fig, ax = _solid(1.0, (1.3, 1.0, 0.8))
    s, t = np.meshgrid(np.tan(np.linspace(-1.35, 1.35, 61)), np.linspace(0, 2.6, 27))
    ax.plot_surface(
        s + t * _u0(s),
        t,
        _u0(s),
        color=SAND,
        alpha=0.7,
        lw=0,
        rasterized=True,
        zorder=2,
        rstride=1,
        cstride=1,
    )
    lines = [
        [(q, 0, _u0(q)), (q + 2.6 * _u0(q), 2.6, _u0(q))]
        for q in np.tan(np.linspace(-1.35, 1.35, 23))
    ]
    ax.add_collection3d(Line3DCollection(lines, colors=BLUE, linewidths=1.4, zorder=3))
    q = np.linspace(-1.26, 1.26, 121)
    x, y = q + (1 + q * q) * _u0(q), 1 + q * q
    ax.plot(x, y, _u0(q), color=RUST, lw=3, zorder=5)
    ax.plot(x, y, 0 * q - 1.0, color=RUST, lw=1.8, zorder=1)
    ax.plot([-4.5, 8, 8, -4.5, -4.5], [0, 0, 2.6, 2.6, 0], [-1] * 5, color=GREY, lw=1, zorder=1)
    ax.set(xlim=(-4.5, 8), ylim=(0, 2.6), zlim=(-1, 3))

    def draw(k):
        ax.view_init(28, -90 + 55 * math.sin(TAU * k / 110))
        return []

    return FuncAnimation(fig, draw, frames=110)


@figure(
    f"{NODE}-dust",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Пил у силовому полі $\\sin x$: спершу все стоїть ($u=0$). Графік $u(t,\\cdot)$ — це образ осі $x$ під дією фазового потоку маятника. Першим вертикальним він стає при $t=\\frac\\pi2$ над точкою $x=\\pi$, куди всіх стягує. Далі розв'язку рівняння немає, хоча крива й далі собі крутиться.",
)
def dust(rng):
    fig, ax = plt.subplots(figsize=(6.8, 3.8), layout="constrained")
    s = np.linspace(0, TAU, 801)
    z = np.stack([s, 0 * s])

    def field(_, z):
        return np.stack([z[1], np.sin(z[0])])

    times = np.linspace(0, 1.25 * np.pi, 106)
    frames = [z]
    for a, b in itertools.pairwise(times):
        frames.append(transition(field, frames[-1], a, b, 8))
    x, y = np.meshgrid(np.linspace(0, TAU, 200), np.linspace(-2.3, 2.3, 120))
    ax.contour(
        x,
        y,
        y**2 / 2 + np.cos(x),
        levels=np.linspace(-0.8, 2, 8),
        colors=PALE,
        linewidths=0.9,
        linestyles="solid",
    )
    ax.axhline(0, color=GREY, lw=1)
    ax.axvline(np.pi, color=GREY, lw=1, ls=":")
    line = ax.plot([], [], lw=2.8)[0]
    dots = ax.plot([], [], "o", color=INK, ms=4.5, zorder=4)[0]
    ax.set(
        xlim=(0, TAU),
        ylim=(-2.3, 2.3),
        xlabel="$x$",
        ylabel="$u$",
        yticks=[],
        xticks=[0, np.pi, TAU],
        xticklabels=["$0$", "$\\pi$", "$2\\pi$"],
    )

    def draw(k):
        line.set_data(*frames[k])
        line.set_color(BLUE if times[k] < np.pi / 2 else RUST)
        dots.set_data(*frames[k][:, ::40])
        return []

    return FuncAnimation(fig, draw, frames=len(times))


@figure(
    f"{NODE}-distance",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Відстань до еліпса як висота. Характеристики рівняння $|\\nabla u|=1$ — прямі, перпендикулярні до кривої, і всі піднімаються під $45^\\circ$. Зовні вони розходяться, а всередині зустрічаються на гребені (іржава): там відстань уже не гладка. Так лежить купа сухого піску на еліптичному столі.",
)
def distance(rng):
    fig, ax = _solid(1.05, (1.5, 1.1, 0.5))
    a, b = 1.5, 1.0
    s = np.linspace(0, TAU, 121)
    n = np.hypot(b * np.cos(s), a * np.sin(s))
    curve = np.array([a * np.cos(s), b * np.sin(s)])
    inner = np.array([-b * np.cos(s) / n, -a * np.sin(s) / n])
    # до гребеня y = 0: шлях уздовж нормалі
    reach = b * n / a
    ridge = curve + reach * inner
    ax.plot_surface(
        np.stack([curve[0], ridge[0]]),
        np.stack([curve[1], ridge[1]]),
        np.stack([0 * s, reach]),
        color=SAND,
        alpha=0.8,
        lw=0,
        rasterized=True,
        zorder=2,
        rstride=1,
        cstride=1,
        shade=False,
    )
    out = curve - 0.6 * inner
    ax.plot_surface(
        np.stack([curve[0], out[0]]),
        np.stack([curve[1], out[1]]),
        np.stack([0 * s, 0 * s + 0.6]),
        color=SAND,
        alpha=0.25,
        lw=0,
        rasterized=True,
        zorder=1,
        rstride=1,
        cstride=1,
    )
    pick = slice(0, 120, 4)
    up = [
        [(*p, 0), (*q, h)]
        for p, q, h in zip(curve.T[pick], ridge.T[pick], reach[pick], strict=True)
    ]
    away = [[(*p, 0), (*q, 0.6)] for p, q in zip(curve.T[pick], out.T[pick], strict=True)]
    ax.add_collection3d(Line3DCollection(up, colors=BLUE, linewidths=1.4, zorder=3))
    ax.add_collection3d(Line3DCollection(away, colors=GREEN, linewidths=1.0, zorder=3))
    ax.plot(*curve, 0 * s, color=INK, lw=2.6, zorder=4)
    half = slice(0, 61)
    ax.plot(ridge[0][half], ridge[1][half], reach[half], color=RUST, lw=3.4, zorder=5)
    ax.set(xlim=(-1.9, 1.9), ylim=(-1.4, 1.4), zlim=(0, 1.0))

    def draw(k):
        ax.view_init(34, 3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-queue",
    node=NODE,
    caption="Кожна тонка лінія — машина: час іде праворуч, відстань угору, світлофор на пунктирі. Червоне триває хвилину. Іржава — хвіст черги: він росте зі швидкістю $3$ м/с, і хвиля «поїхали» наздоганяє його лише через $15$ с, на $225$-му метрі. Хвіст дістається світлофора на $107$-й секунді зеленого.",
)
def queue(rng):
    fig, ax = plt.subplots(figsize=(8.0, 4.2), layout="constrained")
    red, load, speed = 60.0, 0.2, 15.0
    free = speed * (1 - load)
    h = 0.05
    clock = np.arange(-red, 150 + h, h)
    tail = P.queue_tail(clock, red, load, speed)
    for start in np.arange(-2705, 900, 35.0):
        x = np.empty(len(clock))
        x[0] = start
        for i, t in enumerate(clock[:-1]):
            q = x[i]
            if q > 0 and t < 0:
                v = free
            elif t < 0:
                v = 0.0 if q >= tail[i] else free
            elif q < tail[i]:
                v = free
            elif q < -speed * t:
                v = 0.0
            else:
                v = min(speed, max(0.0, speed * 0.5 * (1 + q / (speed * t)))) if t > 0 else 0.0
                if q > 0:
                    v = max(v, 0.5 * speed)
            x[i + 1] = q + h * v
        ax.plot(clock[::10], x[::10], color="#8f8a7c", lw=0.8)
    last = P.recovery(red, 4 * load * (1 - load))
    ok = clock <= last
    ax.plot(clock[ok], tail[ok], color=RUST, lw=3)
    ax.plot([0, 15], [0, -225], color=GREEN, lw=2.4)
    ax.plot([-red, 0], [0, 0], color=RUST, lw=6, solid_capstyle="butt")
    ax.plot([0, 150], [0, 0], color=GREEN, lw=2, ls=":")
    ax.set(
        xlim=(-red, 150),
        ylim=(-330, 90),
        xlabel="секунди від зеленого",
        ylabel="метри",
        xticks=[-60, 0, 15, 107, 150],
        yticks=[-225, 0],
    )
    return fig


@figure(
    f"{NODE}-blood",
    node=NODE,
    caption="Ліворуч характеристики: клітина народжується на осі часу й старіє під кутом $45^\\circ$. Глюкоза впала в день $0$: заштриховане — життя клітин уже за нової глюкози. Праворуч: HbA1c повільно йде від $9{,}2\\%$ до $6\\%$; через місяць видно менше половини зміни.",
)
def blood(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.6), layout="constrained")
    ax = axes[0]
    for born in range(-120, 130, 20):
        ax.plot([born, born + 120], [0, 120], color=GREY, lw=1.1)
    ax.add_patch(Polygon([(0, 0), (30, 0), (30, 120), (0, 120)], fc=GREEN, ec="none", alpha=0.28))
    ax.plot([30, 30], [0, 120], color=RUST, lw=3)
    ax.plot([0, 0], [0, 120], color=INK, lw=1.6)
    ax.set(
        xlim=(-60, 120),
        ylim=(0, 120),
        xticks=[0, 30, 120],
        yticks=[0, 120],
        xlabel="дні",
        ylabel="вік клітини, дні",
    )
    ax = axes[1]
    d = np.linspace(0, 140, 281)
    old, new = P.hba1c(12), P.hba1c(7)
    ax.plot(d, old + P.seen_share(d) * (new - old), color=BLUE, lw=2.8)
    ax.axhline(new, color=GREY, lw=1.2, ls=":")
    y = old + P.seen_share(30) * (new - old)
    ax.plot([30, 30, 0], [5.6, y, y], color=RUST, lw=1.4)
    ax.plot(30, y, "o", color=RUST, ms=9)
    ax.set(
        xlim=(0, 140),
        ylim=(5.6, 9.6),
        xticks=[0, 30, 120],
        yticks=[6.03, 7.8, 9.18],
        yticklabels=["$6{,}0$", "$7{,}8$", "$9{,}2$"],
        xlabel="дні після зміни",
        ylabel="HbA1c, %",
    )
    return fig


@figure(
    f"{NODE}-sound",
    node=NODE,
    caption="Характеристики $|\\nabla u|=\\frac1{c(z)}$ — звукові промені (вертикаль розтягнуто). Угорі день: біля землі тепло, промені вигинаються вгору, і за іржавим променем — тиша. Унизу ніч: холод біля землі повертає промені назад, вони відскакують від поверхні й долітають далеко.",
)
def sound(rng):
    fig, axes = plt.subplots(2, 1, figsize=(8.0, 4.6), layout="constrained", sharex=True)
    ax = axes[0]
    g = 0.12
    edge = -math.sqrt(2 * 3 * g / 340)
    for a in (*np.radians(np.linspace(-6, 4, 21)), edge):
        x, z = P.sound_ray(3, a, -g, 640, steps=1600)
        hit = np.flatnonzero(z < 0)
        k = hit[0] if len(hit) and a != edge else len(z)
        ax.plot(
            x[:k],
            z[:k],
            color=RUST if a == edge else BLUE,
            lw=2.8 if a == edge else 1.0,
            zorder=4 if a == edge else 2,
        )
    x, z = P.sound_ray(3, edge, -g, 640, steps=1600)
    k = np.argmin(z)
    ax.fill_between(x[k:], 0, z[k:], color=PALE, alpha=0.7, lw=0)
    ax.plot([P.shadow_distance(3, 1.7, g)], [1.7], "o", color=INK, ms=7, zorder=6)
    ax = axes[1]
    for a in np.radians(np.linspace(-6, 6, 25)):
        x0, z0, angle, left = 0.0, 3.0, a, 640.0
        while left > 5:
            x, z = P.sound_ray(max(z0, 1e-6), angle, g, left, steps=1600)
            hit = np.flatnonzero(z < 0)
            k = hit[0] if len(hit) else len(z)
            ax.plot(x0 + x[:k], z[:k], color=BLUE, lw=0.9)
            if k == len(z) or k < 3:
                break
            slope = math.atan2(z[k] - z[k - 1], x[k] - x[k - 1])
            x0, z0, angle, left = x0 + x[k - 1], 0.0, -slope, left * (1 - k / len(x))
    for ax in axes:
        ax.plot(0, 3, "o", color=GOLD, mec=INK, ms=11, zorder=6)
        ax.axhline(0, color=INK, lw=2.4)
        ax.set(xlim=(-6, 630), ylim=(-0.4, 26), yticks=[])
        ax.set_ylabel("висота")
    axes[1].set(xlabel="метри", xticks=[0, 228, 600])
    return fig


@figure(
    f"{NODE}-cutter",
    node=NODE,
    caption="Еліптична кишеня $120\\times80$ мм; лінії — шляхи центра фрези при радіусах $10$, $20$, $26{,}7$ і $32$ мм. До $26{,}7$ зсув гладкий; далі він сам себе перетинає «ластівчиним хвостом» (іржава). Фреза на $32$ мм у вершину не дістає: лишається $1{,}2$ мм.",
)
def cutter(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.6), layout="constrained", width_ratios=(1.45, 1))
    a, b = 60.0, 40.0
    s = np.linspace(0, TAU, 1601)
    wall = np.array([a * np.cos(s), b * np.sin(s)])
    c = a - 32 - P.left_at_tip(a, b, 32)
    for ax in axes:
        ax.plot(*wall, color=INK, lw=2.6)
        for r, tone, w in (
            (10, GREEN, 1.4),
            (20, GREEN, 1.4),
            (80 / 3, BLUE, 2.4),
            (32, RUST, 2.0),
        ):
            ax.plot(*P.ellipse_offset(a, b, r, s), color=tone, lw=w)
        ax.add_patch(Circle((c, 0), 32, fc=SAND, ec=INK, lw=1.2, alpha=0.7, zorder=0))
        ax.plot(c, 0, "o", color=INK, ms=5, zorder=5)
        ax.set_aspect("equal")
        ax.set_axis_off()
    axes[0].set(xlim=(-62, 62), ylim=(-42, 42))
    axes[1].set(xlim=(24, 62), ylim=(-19, 19))
    return fig
