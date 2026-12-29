"""Шабат, ч. 1, §4 — інтеграл: поділ трикутника, первісна вздовж шляху, гомотопія, петля Похгаммера, розрізи,
квадрати біля кривої; роторне вітрило, кільце датчиків, хвіст затримок, робот на шнурі."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Polygon, Rectangle

from mathkit.core import path_integrals as P
from mathkit.core.cauchy import contour_integral, log_along
from mathkit.figures import figure
from mathkit.viz.spin import spin
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "ca.02.04"
GREY = "#bbbbbb"
PALE = "#e6e1d3"
LIGHT = "#fbfaf5"


def _bare(ax, x, y):
    ax.set(xlim=x, ylim=y)
    ax.set_aspect("equal")
    ax.set_axis_off()


def _ease(t: float) -> float:
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def _xy(z) -> np.ndarray:
    return np.stack([np.real(z), np.imag(z)], -1)


def _arrow(ax, z, k: int, tone, size: float = 16, zorder: int = 6):
    """Вістря стрілки на кривій у точці з номером k."""
    ax.annotate(
        "",
        xy=(z[k + 1].real, z[k + 1].imag),
        xytext=(z[k].real, z[k].imag),
        arrowprops={"arrowstyle": "-|>", "color": tone, "mutation_scale": size, "lw": 0},
        zorder=zorder,
    )


@figure(
    f"{NODE}-goursat",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Лема про трикутник. Якби інтеграл по межі дорівнював $M\\neq0$, одна з чвертей мала б принаймні $\\frac M4$, її чверть — $\\frac M{16}$ і так далі (іржава лінія). Але в малому масштабі голоморфна функція майже лінійна, а для лінійної інтеграл — нуль. Тому дозволене значення (синя) падає швидше, і лінії перетинаються: суперечність.",
)
def goursat(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.0, 4.0), layout="constrained")
    first = np.array([0, 1, 0.32 + 0.86j])
    depth = 9
    chain = [first]
    for k in (3, 1, 0, 3, 2, 1, 3, 0, 2):  # будь-який вибір чвертей: важливо лише, що вони вкладені
        chain.append(P.quarter(chain[-1])[k])
    heart = chain[-1].mean()
    tones = (LIGHT, PALE)
    for k, t in enumerate(chain[:-1]):
        a.add_patch(Polygon(_xy(t), facecolor=tones[k % 2], edgecolor=INK, lw=1.6, zorder=2 * k))
        for p in P.quarter(t):
            a.add_patch(
                Polygon(_xy(p), fill=False, edgecolor=BLUE, lw=1.0, ls="--", zorder=2 * k + 1)
            )
    a.set_axis_off()
    a.set_aspect("equal")
    n = np.arange(depth + 1)
    lower, upper = 0.08 / 4.0**n, 0.6 / 2.0**n / 4.0**n
    b.semilogy(n, lower, "o-", color=RUST, label="мало б бути не менше")
    b.semilogy(n, upper, "o-", color=BLUE, label="може бути не більше")
    spots = [b.plot([], [], "o", color=c, ms=11, mec=INK)[0] for c in (RUST, BLUE)]
    b.set(xlabel="крок поділу", ylabel="модуль інтеграла")
    b.legend(loc="upper right")
    b.set_xticks(n[::3])

    def draw(k):
        s = k / 90 * 6
        size = 0.62 / 2.0**s
        centre = heart + (0.5 + 0.42j - heart) * 0.5**s
        a.set(
            xlim=(centre.real - size, centre.real + size),
            ylim=(centre.imag - size, centre.imag + size),
        )
        m = int(s)
        spots[0].set_data([m], [lower[m]])
        spots[1].set_data([m], [upper[m]])
        return []

    return FuncAnimation(fig, draw, frames=90)


@figure(
    f"{NODE}-sheet",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Первісна для $\\frac1z$ уздовж шляху, показано уявну частину. Шлях (унизу) двічі обходить нуль. Над кожною його ділянкою є круг зі своєю первісною; сусідні підігнано за сталою. Шлях повертається в ту саму точку, а первісна — ні: щоразу вона вища на $2\\pi$.",
)
def sheet(rng):
    fig = plt.figure(figsize=(5.6, 5.4), layout="constrained")
    ax = fig.add_subplot(projection="3d")
    t = np.linspace(0, 1, 500)
    z = (1 + 0.28 * np.cos(4 * np.pi * t * 0.5)) * np.exp(4j * np.pi * t)
    height = log_along(z, 0).imag
    r, s = np.meshgrid(np.linspace(0, 0.42, 5), np.linspace(0, 2 * np.pi, 25))
    for k in range(0, 500, 24):
        w = z[k] + r * np.exp(1j * s)
        h = height[k] + np.angle(w / z[k])
        ax.plot_surface(w.real, w.imag, h, color=BLUE, alpha=0.22, lw=0, shade=False)
        ax.plot(w[:, -1].real, w[:, -1].imag, h[:, -1], color=BLUE, lw=0.6)
    ax.plot(z.real, z.imag, height, color=RUST, lw=2.6, zorder=9)
    floor = -3
    ax.plot(z.real, z.imag, floor, color=INK, lw=1.5)
    ax.plot([0, 0], [0, 0], [floor, 4 * np.pi], color=GREY, lw=1, ls="--")
    ax.plot([0], [0], [floor], "o", color=INK, ms=5)
    ends = [0, 250, 499]
    ax.plot([z[0].real] * 2, [z[0].imag] * 2, [floor, 4 * np.pi], color=GREEN, lw=1.2, ls=":")
    ax.plot(
        [z[k].real for k in ends],
        [z[k].imag for k in ends],
        height[ends],
        "o",
        color=GREEN,
        ms=6,
        zorder=10,
    )
    ax.set_box_aspect((1, 1, 1.15))
    ax.set(xticks=[], yticks=[], zticks=[])
    ax.set_zticks([0, 2 * np.pi, 4 * np.pi], ["0", "$2\\pi$", "$4\\pi$"])
    ax.view_init(20, -60)
    return spin(fig, frames=100)


@figure(
    f"{NODE}-homotopy",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Шлях деформується, кінці закріплено. Праворуч — значення інтеграла як точка площини. Для голоморфної $f$ (синє) точка стоїть, доки шлях не зачепить дірку, а тоді стрибає рівно на $2\\pi i\\cdot$лишок. Для $\\bar z$ (сіре) інтеграл пливе весь час: він залежить від кожної дрібниці шляху.",
)
def homotopy(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.0, 3.9), layout="constrained", width_ratios=(1.3, 1)
    )
    hole = 0.25 + 0.35j

    def f(z):
        return 1 / (z - hole) + 0.6 * z

    s = np.linspace(0, 1, 500)
    start, end = -2 + 0j, 2 + 0.2j
    bend = np.sin(np.pi * s) ** 1.0

    def path(h):
        return start + (end - start) * s + 1j * bend * h + 0.18j * np.sin(3 * np.pi * s) * bend

    a.add_patch(
        Circle((hole.real, hole.imag), 0.16, facecolor=PALE, edgecolor=INK, hatch="///", lw=1.2)
    )
    for h in np.linspace(-1.5, 1.7, 9):
        a.plot(path(h).real, path(h).imag, color=GREY, lw=0.7)
    line = a.plot([], [], color=BLUE, lw=2.8)[0]
    a.plot([start.real, end.real], [start.imag, end.imag], "o", color=INK, ms=7)
    _bare(a, (-2.2, 2.2), (-1.75, 2.1))
    heights = np.linspace(-1.5, 1.7, 100)
    values = np.array([contour_integral(f, path(h)) for h in heights])
    drift = np.array([contour_integral(np.conj, path(h)) for h in heights])
    b.axhline(0, color=GREY, lw=0.7)
    b.axvline(0, color=GREY, lw=0.7)
    trail = b.plot([], [], color=GREY, lw=2)[0]
    grey = b.plot([], [], "o", color="#888888", ms=9)[0]
    dots = b.plot([], [], "o", color=BLUE, ms=13, mec=INK, zorder=5)[0]
    b.plot(values[[0, -1]].real, values[[0, -1]].imag, "o", mfc="none", color=BLUE, ms=17)
    b.set(xlim=(-2.2, 2.2), ylim=(-6.2, 6.2), xlabel="дійсна частина", ylabel="уявна частина")

    def draw(k):
        i = min(k, 99) if k < 110 else max(209 - k, 0)
        z = path(heights[i])
        near = np.abs(z - hole).min() < 0.16
        line.set_data(z.real, z.imag)
        line.set_color(RUST if near else BLUE)
        dots.set_data([values[i].real], [values[i].imag])
        dots.set_alpha(0.0 if near else 1.0)
        trail.set_data(drift[: i + 1].real, drift[: i + 1].imag)
        grey.set_data([drift[i].real], [drift[i].imag])
        return []

    return FuncAnimation(fig, draw, frames=216)


@figure(
    f"{NODE}-pochhammer",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Петля Похгаммера: навколо $a$, навколо $b$, назад навколо $a$, назад навколо $b$. Праворуч сумарний поворот навколо кожної точки: обидва повертаються до нуля. Тому інтеграл будь-якої голоморфної поза $a,b$ функції по ній — нуль. А стягнути петлю в точку, не зачепивши $a$ чи $b$, неможливо.",
)
def pochhammer(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.0, 3.4), layout="constrained", width_ratios=(1.35, 1)
    )
    pa, pb = -1 + 0j, 1 + 0j
    parts = [
        P.loop(c * s, 0, 150, w)
        for c, s, w in ((pa, 1.0, 1), (pb, 1.0, 1), (pa, 0.78, -1), (pb, 0.78, -1))
    ]
    z = np.concatenate(parts)
    tones = (BLUE, RUST, BLUE, RUST)
    lines = [
        a.plot([], [], color=c, lw=2.6, ls=("-", "-", "--", "--")[k])[0]
        for k, c in enumerate(tones)
    ]
    a.plot([pa.real, pb.real], [0, 0], "o", color=INK, ms=8)
    a.text(-1, 0.14, "$a$", ha="center", fontsize=16)
    a.text(1, 0.14, "$b$", ha="center", fontsize=16)
    dot = a.plot([], [], "o", color=GOLD, ms=11, mec=INK, zorder=8)[0]
    _bare(a, (-2.15, 2.15), (-1.15, 1.15))
    turns = [
        np.concatenate([[0], np.cumsum(np.angle((z[1:] - c) / (z[:-1] - c)))]) / (2 * np.pi)
        for c in (pa, pb)
    ]
    x = np.linspace(0, 4, len(z))
    curves = [
        b.plot([], [], color=c, lw=2.4, label=n)[0]
        for c, n in ((BLUE, "навколо $a$"), (RUST, "навколо $b$"))
    ]
    b.set(xlim=(0, 4), ylim=(-0.15, 1.45), ylabel="обертів", xlabel="номер кола")
    b.set_yticks([0, 1])
    b.legend(loc="upper right", ncols=2)

    def draw(k):
        m = min(5 * k + 1, len(z))
        for j, line in enumerate(lines):
            line.set_data(*_xy(parts[j][: max(0, m - 150 * j)]).T)
        dot.set_data([z[m - 1].real], [z[m - 1].imag])
        for c, t in zip(curves, turns, strict=True):
            c.set_data(x[:m], t[:m])
        return []

    return FuncAnimation(fig, draw, frames=138)


@figure(
    f"{NODE}-cuts",
    node=NODE,
    caption="Область із двома дірками. Ліворуч її орієнтована межа: область завжди зліва від того, хто йде, тому дірки обходимо за годинниковою стрілкою. Праворуч два розрізи перетворюють межу на один контур, який обходить область без дірок. Береги розрізу проходимо туди й назад, тож їхні внески скорочуються.",
)
def cuts(rng):
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.4), layout="constrained")
    t = np.linspace(0, 2 * np.pi, 400)
    rim = 2.4 * np.cos(t) + 1j * (1.35 * np.sin(t) + 0.12 * np.sin(3 * t))
    holes = ((-0.9, 0.42), (0.95, 0.5))
    a, b = axes
    for ax in axes:
        _bare(ax, (-2.55, 2.55), (-1.5, 1.5))
    a.add_patch(Polygon(_xy(rim), facecolor=PALE, edgecolor=INK, lw=2.4))
    _arrow(a, rim, 60, INK, 22)
    _arrow(a, rim, 260, INK, 22)
    for c, r in holes:
        w = c + r * np.exp(-1j * t)
        a.add_patch(Polygon(_xy(w), facecolor=LIGHT, edgecolor=RUST, lw=2.4))
        _arrow(a, w, 100, RUST, 20)
        _arrow(a, w, 300, RUST, 20)
    gap = 0.07
    k = int(np.argmin(np.abs(rim.imag) + 9 * (rim.real > 0)))  # найлівіша точка межі
    outer = np.roll(rim[:-1], -k)
    outer = outer[(outer.real > 0) | (np.abs(outer.imag) > gap)]
    (c1, r1), (c2, r2) = holes
    s1, s2 = math.asin(gap / r1), math.asin(gap / r2)

    def arc(c, r, p, q):
        return c + r * np.exp(1j * np.linspace(p, q, 100))

    top1, low1 = arc(c1, r1, np.pi - s1, s1), arc(c1, r1, -s1, s1 - np.pi)
    around2 = arc(c2, r2, np.pi - s2, s2 - np.pi)  # остання дірка: обходимо повністю
    b.add_patch(
        Polygon(
            _xy(np.concatenate([outer, top1, around2, low1])), facecolor=PALE, edgecolor=INK, lw=1.8
        )
    )
    for curve, i in (
        (outer, 90),
        (outer, 290),
        (top1, 45),
        (around2, 25),
        (around2, 75),
        (low1, 45),
    ):
        _arrow(b, curve, i, INK, 20)
    return fig


@figure(
    f"{NODE}-squares",
    node=NODE,
    caption="Квадрати сітки, які зачіпає крива довжини $L$. Сітка дрібнішає, квадратів більшає, але сума їхніх діаметрів не перевищує $9\\sqrt2L$ (штрихова лінія), а насправді значно менша. Тому похибка на межі — «коливання функції в малому квадраті» $\\times$ стале число — прямує до нуля.",
)
def squares(rng):
    fig, axes = plt.subplots(
        1, 3, figsize=(10.4, 3.5), layout="constrained", width_ratios=(1, 1, 1.15)
    )
    t = np.linspace(0, 2 * np.pi, 60_001)
    z = (1 + 0.2 * np.cos(5 * t) + 0.07 * np.sin(13 * t)) * np.exp(1j * t)
    length = np.abs(np.diff(z)).sum()
    for ax, eps in zip(axes, (0.3, 0.1), strict=False):
        for x, y in P.met_squares(z, eps):
            ax.add_patch(
                Rectangle((x * eps, y * eps), eps, eps, facecolor=PALE, edgecolor=GREY, lw=0.7)
            )
        ax.plot(z.real, z.imag, color=BLUE, lw=1.8)
        _bare(ax, (-1.35, 1.45), (-1.35, 1.35))
        ax.set_title(f"$\\varepsilon={eps}$".replace(".", "{,}"), fontsize=12)
    sizes = np.geomspace(0.35, 0.004, 24)
    total = [len(P.met_squares(z, e)) * e * math.sqrt(2) / length for e in sizes]
    ax = axes[2]
    ax.semilogx(sizes, total, "o-", color=BLUE, ms=4)
    ax.axhline(9 * math.sqrt(2), color=RUST, ls="--")
    ax.set(xlabel="крок сітки $\\varepsilon$", ylabel="сума діаметрів / $L$", ylim=(0, 14))
    ax.invert_xaxis()
    return fig


@figure(
    f"{NODE}-rotor",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Роторне вітрило згори. Вітер дме зліва направо, циліндр розкручується за годинниковою стрілкою. Над ним лінії течії згущуються — там швидше й тиск менший. З'являється сила впоперек вітру (зелена), і вона росте разом з обертами. Точки застою (іржаві) сповзають униз, зливаються й сходять із поверхні.",
)
def rotor(rng):
    fig, ax = plt.subplots(figsize=(6.4, 4.8), layout="constrained")
    g = np.linspace(-3.4, 3.4, 260)
    h = np.linspace(-2.5, 2.7, 200)
    z = g + 1j * h[:, None]
    outside = np.abs(z) >= 1
    levels = np.arange(-6, 6.01, 0.36)
    _bare(ax, (-3.4, 3.4), (-2.5, 2.7))
    ax.add_patch(Circle((0, 0), 1, facecolor=PALE, edgecolor=INK, lw=2, zorder=4))
    mark = ax.plot([], [], color=INK, lw=2.4, zorder=5)[0]
    still = ax.plot([], [], "o", color=RUST, ms=8, zorder=6)[0]
    arrow = ax.quiver(
        [0],
        [0],
        [0],
        [0],
        color=GREEN,
        angles="xy",
        scale_units="xy",
        scale=1,
        width=0.014,
        zorder=7,
    )
    lines = []

    def draw(k):
        for c in lines:
            c.remove()
        ratio = 3.0 * (_ease((k - 6) / 70) - _ease((k - 104) / 36))  # швидкість поверхні / вітер
        turn = 2 * np.pi * ratio
        psi = P.rotor_stream(np.where(outside, z, 1), 1, -turn, 1)
        lines[:] = [
            ax.contour(
                g,
                h,
                np.where(outside, psi, np.nan),
                levels,
                colors=BLUE,
                linewidths=1.1,
                linestyles="-",
            )
        ]
        angle = -3 * np.pi * 2 * ratio * k / 140
        mark.set_data([0, 0.95 * math.cos(angle)], [0, 0.95 * math.sin(angle)])
        s = ratio / 2  # sin кута точки застою
        if s <= 1:
            w = np.array([1, -1]) * math.sqrt(1 - s * s) - 1j * s
        else:
            w = np.array([-1j * (s + math.sqrt(s * s - 1))])
        still.set_data(w.real, w.imag)
        arrow.set_UVC([0], [ratio * 0.8])
        return []

    return FuncAnimation(fig, draw, frames=140)


@figure(
    f"{NODE}-ring",
    node=NODE,
    caption="Ліворуч труба з двома дротами (розмір — струм), вісім датчиків поля і знайдені за їхніми показами місця (хрестики). Праворуч похибка найбільшого струму залежно від кількості датчиків: без сторонніх полів і з сусіднім кабелем $100$ А на відстані $90$ мм. Похибка падає як геометрична прогресія.",
)
def ring(rng):
    fig, (a, b) = plt.subplots(
        1, 2, figsize=(9.2, 3.9), layout="constrained", width_ratios=(1, 1.25)
    )
    currents, places = np.array([40.0, 25.0]), np.array([10, -6 + 8j])
    radius = 30.0
    g = np.linspace(-42, 42, 260)
    z = g + 1j * g[:, None]
    strength = np.log(np.abs(P.wire_field(z, currents, places)))
    a.contourf(g, g, np.clip(strength, -1.5, 3), 14, cmap="YlOrBr", alpha=0.65)
    a.add_patch(Circle((0, 0), radius, fill=False, edgecolor=INK, lw=2))
    nodes = radius * np.exp(2j * np.pi * np.arange(8) / 8)
    field = P.wire_field(nodes, currents, places)
    real = field.imag + 1j * field.real  # B_x + iB_y
    a.quiver(
        nodes.real, nodes.imag, real.real, real.imag, color=BLUE, scale=26, width=0.009, zorder=5
    )
    a.plot(nodes.real, nodes.imag, "s", color=INK, ms=7, zorder=6)
    a.scatter(places.real, places.imag, s=currents * 9, color=GOLD, edgecolor=INK, zorder=4)
    _, found = P.two_wires(P.moments(field, nodes))
    a.plot(found.real, found.imag, "x", color=INK, ms=9, mew=2, zorder=7)
    _bare(a, (-42, 42), (-42, 42))
    counts = np.arange(5, 25)
    for extra, tone, name in ((0.0, BLUE, "самі дроти"), (100.0, RUST, "поруч кабель 100 А")):
        errors = []
        for n in counts:
            w = radius * np.exp(2j * np.pi * np.arange(n) / n)
            v = P.wire_field(w, [*currents, extra], [*places, 90])
            i, _ = P.two_wires(P.moments(v, w))
            errors.append(abs(max(i, key=abs) - 40))
        b.semilogy(counts, errors, "o-", color=tone, ms=4, label=name)
    b.set(xlabel="кількість датчиків", ylabel="похибка струму, А")
    b.legend()
    return fig


@figure(
    f"{NODE}-tail",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Імовірність затримки понад $285$ мс як інтеграл уздовж вертикальної прямої. Ліворуч рельєф модуля в логарифмі: полюси в $0$ (чорна точка) і праворуч від $0{,}1$. Пряму зсуваємо, інтеграл не змінюється. Праворуч модуль підінтегральної функції на цій прямій: біля нуля він у сто мільярдів разів більший за відповідь (штрихова), а на перевалі — лише в кількасот.",
)
def tail(rng):
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.0), layout="constrained")
    means = np.arange(1, 11)
    time = 285.0
    x, y = np.meshgrid(np.linspace(-0.02, 0.13, 220), np.linspace(-0.12, 0.12, 200))
    value = np.log10(np.abs(P.tail_integrand(x + 1j * y, time, means)))
    a.contourf(x, y, np.clip(value, -14, 4), 24, cmap="YlOrBr", alpha=0.75)
    a.plot([0], [0], "o", color=INK, ms=6)
    a.plot(1 / means[means > 7], 0 * means[means > 7], "x", color=INK, ms=8, mew=2)
    best = P.saddle(time, means)
    a.plot([best], [0], "o", color=GREEN, ms=8, mec=INK, zorder=6)
    line = a.axvline(0.004, color=BLUE, lw=2.6)
    a.set(xlabel="$\\operatorname{Re}s$", ylabel="$\\operatorname{Im}s$", xlim=(-0.02, 0.13))
    v = np.linspace(-0.12, 0.12, 2001)
    exact = P.tail_exact(time, means)
    curve = b.semilogy([], [], color=BLUE, lw=1.6)[0]
    b.axhline(exact, color=RUST, ls="--")
    b.set(
        xlim=(-0.12, 0.12),
        ylim=(1e-13, 1e3),
        xlabel="$\\operatorname{Im}s$",
        ylabel="модуль підінтегральної функції",
    )
    text = b.text(0.02, 0.93, "", transform=b.transAxes, fontsize=11)

    def draw(k):
        s = _ease((k - 8) / 60) - _ease((k - 90) / 40)
        c = 0.004 + (best - 0.004) * s
        line.set_xdata([c, c])
        w = c + 1j * v
        curve.set_data(v, np.abs(P.tail_integrand(w, time, means)))
        total = P.tail(time, means, c, 2e-4, 20000)
        text.set_text(f"інтеграл$/2\\pi$: {total * 1e9:.3f}$\\cdot10^{{-9}}$".replace(".", ","))
        return []

    return FuncAnimation(fig, draw, frames=136)


OUTLET, NOW, GOAL, CORD = 1 + 3j, 5 + 1j, 8.5 + 1.5j, 8.0
BLOCKS = [(3, 4, 2, 4), (6.2, 7.2, 3, 5)]


@figure(
    f"{NODE}-robot",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Робот на шнурі завдовжки $8$ м (синє — натягнутий шнур). До мети праворуч лише $3{,}5$ м, але шнур огинає колону згори, і його забракне. Планувальник, який знає не тільки місце, а й бік обходу, веде робота назад навколо колони.",
)
def robot(rng):
    fig, ax = plt.subplots(figsize=(7.2, 4.9), layout="constrained")
    cover = P.Cover((10, 6), 0.1, BLOCKS)
    reach, before = cover.distances(cover.node(OUTLET))
    start = cover.node(NOW, (-1, 0))
    cost, back = cover.distances(start, reach <= CORD)
    goals = [cover.node(GOAL, (i, j)) for i in (-1, 0, 1) for j in (-1, 0, 1)]
    end = min(goals, key=lambda n: cost[n])
    way = [end]
    while way[-1] != start:
        way.append(back[way[-1]])
    way = np.array(way[::-1])
    place = cover.z[way % len(cover.z)]
    along = np.concatenate([[0], np.cumsum(np.abs(np.diff(place)))])
    steps = np.interp(np.linspace(0, along[-1], 110), along, np.arange(len(way)))
    ax.add_patch(Rectangle((0, 0), 10, 6, facecolor=LIGHT, edgecolor=INK, lw=2.4))
    for x0, x1, y0, y1 in BLOCKS:
        ax.add_patch(
            Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=PALE, edgecolor=INK, lw=1.4, hatch="//")
        )
    ax.plot([NOW.real, GOAL.real], [NOW.imag, GOAL.imag], color=RUST, lw=1.6, ls=":")
    neat = cover.tighten(place)
    ax.plot(neat.real, neat.imag, color=GREY, lw=1.6, ls="--")
    ax.plot(OUTLET.real, OUTLET.imag, "s", color=INK, ms=11)
    ax.plot(GOAL.real, GOAL.imag, "*", color=GOLD, ms=20, mec=INK)
    cord = ax.plot([], [], color=BLUE, lw=2.8)[0]
    body = ax.plot([], [], "o", color=RUST, ms=17, mec=INK, zorder=6)[0]
    text = ax.text(5, -0.5, "", ha="center", fontsize=13)
    _bare(ax, (-0.15, 10.15), (-0.8, 6.15))

    def draw(k):
        i = round(steps[min(max(k - 12, 0), 109)])
        z = cover.tighten(cover.path(before, int(way[i])))
        cord.set_data(z.real, z.imag)
        body.set_data([place[i].real], [place[i].imag])
        text.set_text(f"шнура розмотано {np.abs(np.diff(z)).sum():.1f} м".replace(".", ","))
        return []

    return FuncAnimation(fig, draw, frames=136)
