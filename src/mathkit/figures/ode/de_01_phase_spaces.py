"""Арнольд, §1 — вози в квадраті, поле напрямів, рівняння росту, вилов, сходи Ламерея,
фазовий циліндр маятника, кола Гопфа; рибальство на межі, вибух населення, нейтрони, годинник."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from mathkit.core import phase_space as P
from mathkit.core.ode import pendulum, rk4
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.01.01"
GREY = "#bbbbbb"
PALE_BLUE, PALE_RUST = "#8fb3d6", "#dc9a78"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


@figure(
    f"{NODE}-wagons",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Ліворуч — дві дороги й вози, що їдуть назустріч. Праворуч — та сама подія у фазовому квадраті. У рожевій смузі екіпажі ближче, ніж $2l$; машини весь час їхали всередині неї (синя крива). Вози рухаються між іншими двома кутами, тож мусять у смугу зайти — і зачепитися.",
)
def wagons(rng):
    fig, (road, square) = plt.subplots(
        1, 2, figsize=(7.8, 3.7), layout="constrained", width_ratios=(1.25, 1)
    )
    s = np.linspace(0, 1, 241)
    x1, x2 = np.meshgrid(s, s)
    distance = P.road_distance(x1.ravel(), x2.ravel()).reshape(x1.shape)
    # машини їдуть одна під одною; діаметр воза трохи більший за найбільшу відстань між ними
    follow = np.interp(s, P.second_road(s)[0], s)
    size = 1.12 * P.road_distance(s, follow).max()
    square.pcolormesh(
        x1,
        x2,
        np.where(distance < size, 1.0, np.nan),
        cmap=ListedColormap(["#f0d3c6"]),
        rasterized=True,
    )
    square.plot(s, follow, color=BLUE, lw=2.2)
    square.text(0.52, 0.93, "машини", color=BLUE, ha="right")
    square.set(
        xlim=(0, 1),
        ylim=(0, 1),
        aspect="equal",
        xlabel="$x_1$",
        ylabel="$x_2$",
        xticks=[0, 1],
        yticks=[0, 1],
    )
    u = np.linspace(0, 1, 90)
    path = np.stack([u + 0.08 * np.sin(TAU * u), 1 - u + 0.1 * np.sin(np.pi * u) ** 2], 1)
    stop = int(np.argmax(P.road_distance(*path.T) < size))
    for curve, tone in ((P.first_road(s), GREY), (P.second_road(s), GREY)):
        road.plot(*curve, color=tone, lw=2, zorder=1)
    road.plot([0, 1], [0, 0], "o", color=INK, ms=6, zorder=5)
    road.text(-0.03, -0.28, "$A$", ha="center", va="center")
    road.text(1.03, -0.28, "$B$", ha="center", va="center")
    road.set(xlim=(-0.2, 1.2), ylim=(-0.5, 0.5), aspect="equal")
    road.set_axis_off()
    carts = [
        plt.Circle((0, 0), size / 2, fc=PALE_RUST, ec=RUST, lw=1.4, alpha=0.75, zorder=3)
        for _ in range(2)
    ]
    for cart in carts:
        road.add_patch(cart)
    trail = square.plot([], [], color=RUST, lw=2.2)[0]
    dot = square.plot([], [], "o", color=RUST, ms=8, zorder=5)[0]

    def draw(k):
        k = min(k, stop)
        carts[0].center = P.first_road(path[k, 0])
        carts[1].center = P.second_road(path[k, 1])
        for cart in carts:
            cart.set_facecolor(RUST if k == stop else PALE_RUST)
        trail.set_data(*path[: k + 1].T)
        dot.set_data(path[k : k + 1, 0], path[k : k + 1, 1])
        return []

    return FuncAnimation(fig, draw, frames=stop + 25)


@figure(
    f"{NODE}-directions",
    node=NODE,
    caption="Поле напрямів рівняння $\\dot x=x^2-t$. Формули для інтегральних кривих немає (Ліувілль), але картину видно: одні криві тягнуться вниз уздовж параболи $x^2=t$, інші йдуть угору. Червона крива розділяє ці дві поведінки.",
)
def directions(rng):
    fig, ax = plt.subplots(figsize=(7.0, 4.0), layout="constrained")
    t, x = np.meshgrid(np.linspace(-2.2, 5.8, 41), np.linspace(-3, 3.4, 27))
    slope = x**2 - t
    size = np.hypot(1, slope)
    ax.quiver(
        t,
        x,
        1 / size,
        slope / size,
        color="#c9c5b8",
        headwidth=1,
        headlength=0,
        headaxislength=0,
        pivot="mid",
        width=0.0022,
        scale=46,
    )

    def curve(x0, tone, width):
        line = []
        for end in (-2.3, 6.0):
            grid = np.linspace(0, end, 2400)
            y, piece = x0, []
            for step in np.full(grid.size, grid[1]):
                piece.append(y)
                a = y**2 - grid[len(piece) - 1]
                b = (y + step * a) ** 2 - grid[len(piece) - 1] - step
                y += step * (a + b) / 2
                if abs(y) > 4:
                    break
            line.append((grid[: len(piece)], piece))
        for a, b in line:
            ax.plot(a, b, color=tone, lw=width, zorder=3 if tone == BLUE else 4)

    for x0 in (-2.4, -1.3, -0.5, 0.1, 0.5, 0.68, 0.78, 1.0, 1.5):
        curve(x0, BLUE, 1.4)
    curve(0.7290111, RUST, 2.4)
    p = np.linspace(-2.4, 2.4, 100)
    ax.plot(p**2, p, color=GOLD, lw=1.6, ls="--", zorder=2)
    ax.text(5.85, -2.62, "$x^2=t$", color=GOLD, ha="right", va="top")
    ax.set(xlim=(-2.2, 6.0), ylim=(-3, 3.4), xlabel="$t$", ylabel="$x$")
    return fig


@figure(
    f"{NODE}-growth",
    node=NODE,
    caption="Три закони росту. Угорі — швидкість $v(x)$ і рух уздовж осі $x$, унизу — розв'язки. При $v=x$ асимптот немає. При $v=x^2$ стрілки такі самі, а кривим не вистачає часу. При $v=(1-x)x$ усі йдуть до $x=1$.",
)
def growth(rng):
    fig, axes = plt.subplots(
        2, 3, figsize=(8.4, 4.9), layout="constrained", height_ratios=(1, 1.35)
    )
    t = np.linspace(-3, 3, 1200)
    x = np.linspace(0, 1.7, 100)
    cases = (
        ("$\\dot x=x$", lambda y: y, lambda a: np.exp(t - a), (-1.5, 0, 1.5), 0.55),
        (
            "$\\dot x=x^2$",
            lambda y: y**2,
            lambda a: np.where(t < a, 1 / np.maximum(a - t, 1e-9), np.nan),
            (-1.2, 0.6, 2.4),
            0.55,
        ),
        (
            "$\\dot x=(1-x)x$",
            lambda y: (1 - y) * y,
            lambda a: P.logistic(t - a, 0.5),
            (-1.5, 0, 1.5),
            1.0,
        ),
    )
    for (top, low), (name, speed, solution, shifts, _) in zip(axes.T, cases, strict=True):
        top.plot(x, speed(x), color=GOLD, lw=2)
        top.axhline(0, color=INK, lw=0.8)
        for spot in (0.4, 0.75, 1.3):
            way = np.sign(speed(spot)) * 0.2
            top.annotate(
                "",
                (spot + way, 0),
                (spot, 0),
                arrowprops={"arrowstyle": "-|>", "color": BLUE, "lw": 1.8},
            )
        for rest in (0, 1) if "1-x" in name else (0,):
            top.plot(
                [rest], [0], "o", color=RUST if rest == 0 else GREEN, ms=7, zorder=5, clip_on=False
            )
        top.set(title=name, xlim=(0, 1.7), ylim=(-0.75, 1.7), xlabel="$x$")
        _bare(top)
        for a in shifts:
            y = solution(a)
            low.plot(t, np.where(y < 4, y, np.nan), color=BLUE, lw=1.7)
            if "x^2" in name:
                low.axvline(a, color=GREY, lw=0.8, ls="--")
        low.set(xlim=(-3, 3), ylim=(0, 2.4), xlabel="$t$")
        _bare(low)
    for a in (-2.7, -1.0):
        axes[1, 2].plot(t[t > a + 0.05], 1 / (1 - np.exp(a - t[t > a + 0.05])), color=BLUE, lw=1.7)
    axes[1, 2].axhline(1, color=GREEN, lw=1, ls="--")
    axes[0, 0].set_ylabel("$v$")
    axes[1, 0].set_ylabel("$x$")
    return fig


@figure(
    f"{NODE}-harvest",
    node=NODE,
    kind="webp",
    fps=12,
    caption="Квота $c$ поволі зростає. Ліворуч: пряма квоти перетинає параболу приросту в порозі $A$ і режимі $B$. Праворуч: розв'язки. Точки зближуються, при $c=\\frac14$ зливаються, і далі вимирають усі.",
)
def harvest(rng):
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(7.6, 3.6), layout="constrained", width_ratios=(1, 1.35)
    )
    x = np.linspace(0, 1.15, 120)
    left.plot((1 - x) * x, x, color=GOLD, lw=2.2)
    quota_line = left.axvline(0, color=INK, lw=1.4)
    label = left.text(0, 1.17, "", ha="center", va="bottom", fontsize=10)
    marks = [left.plot([], [], "o", color=tone, ms=8, zorder=5)[0] for tone in (RUST, GREEN)]
    left.set(
        xlim=(-0.03, 0.33),
        ylim=(0, 1.15),
        xlabel="швидкість",
        ylabel="$x$",
        xticks=[0, 0.25],
        xticklabels=["0", "1/4"],
        yticks=[0, 0.5, 1],
    )
    starts = (0.12, 0.25, 0.38, 0.5, 0.62, 0.8, 1.0, 1.12)
    lines = [right.plot([], [], color=BLUE, lw=1.5)[0] for _ in starts]
    rests = [right.axhline(-1, color=tone, lw=1.6, ls="--") for tone in (RUST, GREEN)]
    right.set(xlim=(0, 25), ylim=(0, 1.15), xlabel="$t$", yticks=[])
    quotas = np.concatenate(
        [
            np.linspace(0.08, 0.25, 55),
            np.full(10, 0.25),
            np.linspace(0.25, 0.3, 25),
            np.full(12, 0.3),
        ]
    )

    def draw(k):
        c = quotas[k]
        quota_line.set_xdata([c, c])
        label.set_position((c, 1.17))
        label.set_text(f"$c={c:.2f}$".replace(".", "{,}"))
        rest = P.harvest_equilibria(c)
        rest = (rest * 2)[:2] if rest else (-1, -1)
        for mark, line, y in zip(marks, rests, rest, strict=True):
            mark.set_data([c], [y])
            line.set_ydata([y, y])
        y = np.array(starts)
        path = [y]
        for _ in range(250):
            mid = y + 0.05 * ((1 - y) * y - c)
            y = np.clip(y + 0.1 * ((1 - mid) * mid - c), -1, 2)
            y = np.where(path[-1] <= 0, -1, y)
            path.append(y)
        path = np.array(path)
        for line, column in zip(lines, path.T, strict=True):
            line.set_data(np.linspace(0, 25, 251), np.where(column > -0.02, column, np.nan))
        return []

    return FuncAnimation(fig, draw, frames=quotas.size)


@figure(
    f"{NODE}-poincare",
    node=NODE,
    caption="Чотири можливі картини навколо особливої точки. Угорі — фазові криві, унизу — графік функції послідовності $\\Phi$ і сходи Ламерея. Перетин графіка з діагоналлю — замкнена крива, нахил у точці перетину вирішує, чи вона притягує.",
)
def poincare(rng):
    fig, axes = plt.subplots(2, 4, figsize=(8.6, 4.5), layout="constrained")
    a = np.linspace(0, 1, 200)
    maps = (
        ("загасають", lambda r: 0.72 * r, (0.95,), 7),
        ("наростають", lambda r: r / 0.72, (0.12,), 6),
        ("періодичні", lambda r: r, (0.35, 0.6, 0.85), 1),
        ("автоколивання", lambda r: r + 1.1 * r * (0.6 - r), (0.1, 0.98), 9),
    )
    for (top, low), (name, step, starts, count) in zip(axes.T, maps, strict=True):
        for start, tone in zip(
            starts, (BLUE, RUST) if len(starts) == 2 else (BLUE,) * 3, strict=False
        ):
            radii = [start]
            for _ in range(count):
                radii.append(step(radii[-1]))
            turns = np.linspace(0, count, 90 * count + 1)
            r = np.interp(turns, np.arange(count + 1), radii)
            keep = r < 1.02
            top.plot(
                (r * np.cos(TAU * turns))[keep], (r * np.sin(TAU * turns))[keep], color=tone, lw=1.3
            )
            if name != "періодичні":
                corners = P.staircase(step, start, count)
                corners = corners[(corners < 1.02).all(1)]
                low.plot(*corners.T, color=tone, lw=1.2)
        if name == "автоколивання":
            top.plot(0.6 * np.cos(TAU * a), 0.6 * np.sin(TAU * a), color=INK, lw=2.4)
            low.plot([0.6], [0.6], "o", color=INK, ms=6, zorder=5)
        top.plot([0], [0], "o", color=INK, ms=4)
        top.set(xlim=(-1.08, 1.08), ylim=(-1.08, 1.08), aspect="equal", title=name)
        top.set_axis_off()
        low.plot(a, a, color=GREY, lw=1)
        low.plot(a, step(a), color=GOLD, lw=2.2, zorder=1.5)
        low.set(xlim=(0, 1), ylim=(0, 1), aspect="equal", xlabel="$A$")
        _bare(low)
    axes[1, 0].set_ylabel("$\\Phi(A)$")
    return fig


@figure(
    f"{NODE}-cylinder",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Фазовий простір маятника насправді циліндр: кут $\\theta$ замкнений, висота — швидкість. Сині криві обходять нижнє положення (гойдання), іржаві — сам циліндр (оберти). Чорна вісімка крізь верхнє положення їх розділяє.",
)
def cylinder(rng):
    fig = plt.figure(figsize=(5.4, 4.6))
    ax = fig.add_axes((-0.15, -0.15, 1.3, 1.3), projection="3d", computed_zorder=False)
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1.3), zoom=0.84)
    u, h = np.meshgrid(np.linspace(0, TAU, 49), np.linspace(-3, 3, 13))
    ax.plot_surface(
        np.cos(u),
        np.sin(u),
        h,
        color="#e9e4d4",
        alpha=0.55,
        shade=False,
        lw=0.2,
        edgecolor="#cfc9b6",
        zorder=1,
    )
    ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-3, 3))
    movers = []

    def add(theta, speed, tone, width, period):
        ax.plot(np.cos(theta), np.sin(theta), speed, color=tone, lw=width, zorder=2)
        if period:
            movers.append(
                (theta, speed, ax.plot([], [], [], "o", color=tone, ms=6, zorder=4)[0], period)
            )

    for top in (0.8, 1.6, 2.4):
        _, z = rk4(pendulum, 0, [top, 0], 20, 2000)
        half = int(np.argmax(z[:, 1] > 0)) if (z[:, 1] > 0).any() else 1000
        loop = z[: 2 * half + 1]
        add(loop[:, 0], loop[:, 1], BLUE, 2, 2 if top < 2 else 1)
    angle = np.linspace(-np.pi, np.pi, 400)
    for sign in (1, -1):
        add(angle, sign * 2 * np.cos(angle / 2), INK, 2.4, 0)
        for energy in (1.35, 2.4):
            speed = np.sqrt(2 * (energy + np.cos(angle)))
            moment = np.concatenate([[0], np.cumsum(np.diff(angle) / speed[:-1])])
            even = np.interp(np.linspace(0, moment[-1], 400), moment, angle)
            add(sign * even, sign * np.sqrt(2 * (energy + np.cos(even))), RUST, 1.8, 2)
    ax.plot([1], [0], [0], "o", color=GREEN, ms=8, zorder=5)
    ax.plot([-1], [0], [0], "o", color=INK, ms=8, zorder=5)

    def draw(k):
        ax.view_init(20, 360 * k / 120)
        for theta, speed, dot, period in movers:
            i = int((k / 120 * period) % 1 * (len(theta) - 1))
            dot.set_data_3d([np.cos(theta[i])], [np.sin(theta[i])], [speed[i]])
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-hopf",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Усі рухи сферичного маятника з однаковою енергією. Кожна крива — один рух; усі вони кола, і кожні два зчеплені, як ланки ланцюга. Чорні пряма й коло — два колові рухи в протилежні боки $\\,z=0$, $w=0$; решта лягає на вкладені тори.",
)
def hopf(rng):
    fig = plt.figure(figsize=(5.6, 4.4))
    ax = fig.add_axes((-0.2, -0.25, 1.4, 1.5), projection="3d", computed_zorder=False)
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 0.75), zoom=1.12)
    t = np.linspace(0, TAU, 121)
    curves = [
        (np.stack([np.cos(t), np.sin(t), 0 * t]), INK),
        (np.stack([0 * t, 0 * t, np.linspace(-1.6, 1.6, 121)]), INK),
    ]
    for latitude, tones, count in (
        (0.24, (BLUE, PALE_BLUE), 8),
        (0.62, (RUST, PALE_RUST, GOLD), 6),
    ):
        curves += [
            (P.hopf_circle(latitude, TAU * k / count, t), tones[k % len(tones)])
            for k in range(count)
        ]
    # усі відрізки — в одній колекції: вона сама впорядковує їх за глибиною
    pieces = np.concatenate([np.stack([c.T[:-1], c.T[1:]], 1) for c, _ in curves])
    colors = np.repeat([tone for _, tone in curves], len(t) - 1)
    ax.add_collection3d(Line3DCollection(pieces, colors=colors, linewidths=3.2, capstyle="round"))
    ax.set(xlim=(-1.9, 1.9), ylim=(-1.9, 1.9), zlim=(-1.42, 1.42))

    def draw(k):
        ax.view_init(24, 360 * k / 100)
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-bottleneck",
    node=NODE,
    caption="Квота лише на $4\\,\\%$ більша за граничну (іржава крива) і на $4\\,\\%$ менша (зелена). Перші півстоліття різницю майже не видно. Потім перша популяція зникає за двадцять років.",
)
def bottleneck(rng):
    fig, ax = plt.subplots(figsize=(7.0, 3.6), layout="constrained")
    for quota, tone in ((0.26, RUST), (0.24, GREEN)):
        _, x = rk4(lambda _, y, c=quota: (1 - y) * y - c, 0, 1, 36, 3600)
        years = np.linspace(0, 120, 3601)
        keep = x[:, 0] >= 0
        ax.plot(years[keep], x[keep, 0], color=tone, lw=2.4)
    ax.axhline(0.5, color=GREY, lw=1, ls="--")
    ax.text(119, 0.63, "$c=0{,}24$", color=GREEN, ha="right")
    ax.text(74, 0.2, "$c=0{,}26$", color=RUST, ha="right")
    ax.set(xlim=(0, 120), ylim=(0, 1.02), xlabel="роки", ylabel="популяція", yticks=[0, 0.5, 1])
    return fig


@figure(
    f"{NODE}-doomsday",
    node=NODE,
    caption="Обернене населення Землі $\\frac1x$ (точки, $x$ у мільярдах). Закон $\\dot x=kx^2$ дає пряму. Дані справді лежали на ній до 1960-х (синя пряма веде в нуль у 2032 році), а тоді звернули.",
)
def doomsday(rng):
    fig, ax = plt.subplots(figsize=(7.0, 3.7), layout="constrained")
    data = np.array(
        [
            (1800, 0.98),
            (1850, 1.26),
            (1900, 1.65),
            (1930, 2.07),
            (1950, 2.49),
            (1960, 3.02),
            (1970, 3.69),
            (1980, 4.44),
            (1990, 5.32),
            (2000, 6.15),
            (2010, 6.99),
            (2020, 7.84),
            (2026, 8.3),
        ]
    )
    end = P.blow_up_date(1900, 1.65, 1960, 3.02)
    years = np.array([1790, end])
    slope = 1 / 3.02 / (end - 1960)
    ax.plot(years, slope * (end - years), color=BLUE, lw=2)
    early = data[:, 0] <= 1960
    ax.plot(data[early, 0], 1 / data[early, 1], "o", color=INK, ms=7)
    ax.plot(data[~early, 0], 1 / data[~early, 1], "o", color=RUST, ms=7)
    ax.plot([end], [0], "o", color=BLUE, mfc="white", ms=9, clip_on=False, zorder=5)
    ax.set(xlim=(1790, 2045), ylim=(0, 1.15), xlabel="рік", ylabel="$1/x$")
    return fig


@figure(
    f"{NODE}-neutron",
    node=NODE,
    caption="Ліворуч — фазові криві м'яча над підлогою: параболи, які відбиття замикає. Квантова механіка дозволяє лише ті, що обмежують площу $(n-\\frac14)h$. Праворуч — відповідні висоти для нейтрона, у мікрометрах; ромби — вимірювання 2002 року.",
)
def neutron(rng):
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(7.4, 3.8), layout="constrained", width_ratios=(1.35, 1)
    )
    heights = [1e6 * P.neutron_height(n) for n in (1, 2, 3)]
    unit = np.sqrt(2 * P.GRAVITY * 1e-6) * 1e3
    for top, tone in zip(heights[::-1], (GREEN, RUST, BLUE), strict=True):
        z = np.linspace(0, top, 200)
        v = unit * np.sqrt(top - z)
        loop_z, loop_v = np.concatenate([z, z[::-1]]), np.concatenate([v, -v[::-1]])
        left.fill(loop_z, loop_v, color=tone, alpha=0.13, lw=0)
        left.plot(loop_z, loop_v, color=tone, lw=2.2)
        right.plot([0, 1], [top, top], color=tone, lw=2.6)
        right.text(1.06, top, f"{top:.1f}".replace(".", ","), color=tone, va="center")
    left.plot([0, 0], [-unit * heights[-1] ** 0.5, unit * heights[-1] ** 0.5], color=INK, lw=2.4)
    left.set(xlabel="висота, мкм", ylabel="швидкість, мм/с", xlim=(-1, 34))
    for x, measured, error in ((0.35, 12.2, 1.8), (0.35, 21.6, 2.2)):
        right.errorbar([x], [measured], [error], fmt="D", color=INK, ms=6, capsize=4)
    right.set(xlim=(0, 1.45), ylim=(0, 35), xticks=[], ylabel="висота, мкм")
    return fig


@figure(
    f"{NODE}-clock",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Маятник годинника: за кожне коливання тертя забирає частку енергії, а поштовх (чорний стрибок) додає сталу порцію. Хоч як запусти — слабко чи сильно — фазова крива намотується на той самий цикл. Праворуч — сходи Ламерея для цих двох запусків.",
)
def clock(rng):
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.4, 3.8), layout="constrained")
    kept, push = 0.7, 0.15
    turns, per = 8, 40
    tracks = []
    for start, tone in ((0.25, BLUE), (1.6, RUST)):
        v, pts = start, []
        for _ in range(turns):
            s = np.linspace(0, 1, per)
            r = v * kept ** (s / 2)
            pts.append(np.stack([r * np.sin(TAU * s), r * np.cos(TAU * s)], 1))
            v = float(P.clock_return(v, kept, push))
        tracks.append((np.concatenate(pts), tone))
        corners = P.staircase(lambda a: P.clock_return(a, kept, push), start, turns)
        right.plot(*corners.T, color=tone, lw=1.5)
    a = np.linspace(0, 1.7, 100)
    right.plot(a, a, color=GREY, lw=1)
    right.plot(a, P.clock_return(a, kept, push), color=GOLD, lw=2.4, zorder=1.5)
    right.plot([1], [1], "o", color=INK, ms=7, zorder=5)
    right.set(
        xlim=(0, 1.7),
        ylim=(0, 1.7),
        aspect="equal",
        xlabel="$v$",
        ylabel="$\\Phi(v)$",
        xticks=[0, 1],
        yticks=[0, 1],
    )
    s = np.linspace(0, 1, 200)
    r = kept ** (s / 2)
    left.plot(r * np.sin(TAU * s), r * np.cos(TAU * s), color=GREY, lw=5, alpha=0.7, zorder=1)
    left.plot([0, 0], [kept**0.5, 1], color=INK, lw=3.4, zorder=3)
    left.set(
        xlim=(-1.7, 1.7), ylim=(-1.7, 1.7), aspect="equal", xlabel="відхилення", ylabel="швидкість"
    )
    _bare(left)
    lines = [
        (
            left.plot([], [], color=tone, lw=1.4)[0],
            left.plot([], [], "o", color=tone, ms=7, zorder=5)[0],
            pts,
        )
        for pts, tone in tracks
    ]

    def draw(k):
        i = min(3 * k, turns * per - 1)
        for line, dot, pts in lines:
            line.set_data(*pts[: i + 1].T)
            dot.set_data(pts[i : i + 1, 0], pts[i : i + 1, 1])
        return []

    return FuncAnimation(fig, draw, frames=turns * per // 3 + 14)
