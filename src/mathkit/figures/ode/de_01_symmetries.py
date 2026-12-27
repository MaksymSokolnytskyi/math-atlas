"""Арнольд, §6 — симетрії поля, самоподібна сім'я кривих, випрямлення групи, σ-процес, ваги, м'який маятник,
Кеплер; вибух, крок на Місяці, чирп, норма ваг."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from mathkit.core import symmetries as W
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.01.06"
GREY = "#bbbbbb"
PALE = "#cfcaba"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


@figure(
    f"{NODE}-field",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чи є поворот симетрією? Сірі стрілки — саме поле, кольорові повертаються разом із площиною. Ліворуч ейлерове поле: перенесені стрілки весь час лягають на поле. Праворуч стале поле: після повороту стрілки дивляться не туди, це не симетрія.",
)
def field(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 4.0), layout="constrained")
    grid = np.array([(a, b) for a in np.linspace(-2, 2, 9) for b in np.linspace(-2, 2, 9)]).T
    spots = np.concatenate(
        [
            r * np.stack([np.cos(q := np.linspace(0, TAU, n, endpoint=False)), np.sin(q)])
            for r, n in ((0.8, 6), (1.6, 10))
        ],
        1,
    )
    fields = (lambda z: 0.35 * z, lambda z: np.stack([0 * z[0] + 0.5, 0 * z[1]]))
    sets = []
    for ax, v, tone in zip(axes, fields, (BLUE, RUST), strict=True):
        ax.quiver(*grid, *v(grid), color=PALE, scale=1, scale_units="xy", angles="xy", width=0.007)
        sets.append(
            ax.quiver(
                *spots,
                *v(spots),
                color=tone,
                scale=1,
                scale_units="xy",
                angles="xy",
                width=0.011,
                zorder=4,
            )
        )
        ax.set(xlim=(-2.6, 2.7), ylim=(-2.6, 2.6), aspect="equal")
        _bare(ax)

    def draw(k):
        a = TAU / 2 * (1 - math.cos(TAU * k / 120)) / 2
        turn = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        for arrows, v in zip(sets, fields, strict=True):
            arrows.set_offsets((turn @ spots).T)
            arrows.set_UVC(*(turn @ v(spots)))
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-zoom",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Нескінченне наближення. Інтегральні криві рівняння $y'=\\frac{2y}x+\\frac{y^2}{x^2}$ під розтягом $e^s$ переходять одна в одну, тож ролик можна крутити вічно. Іржава крива проходить шлях від однієї сусідки до іншої: щоб знати всі, досить намалювати одну.",
)
def zoom(rng):
    fig, ax = plt.subplots(figsize=(5.0, 5.0), layout="constrained")
    ratio = 1.8
    levels = np.arange(-6, 7)
    # параметр v = y/x: три гілки, розділені значеннями 0 і −1
    q = np.geomspace(1e-5, 1e5, 900)
    v = np.concatenate([-1 - q, [np.nan], -1 / (1 + q), [np.nan], q])
    lines = {}
    for sign in (1, -1):
        for j in levels:
            hot = sign == 1 and j == 0
            lines[sign, j] = ax.plot(
                [], [], color=RUST if hot else BLUE, lw=2.6 if hot else 1.1, zorder=5 if hot else 3
            )[0]
    ax.plot([-3, 3], [3, -3], color=INK, lw=1)
    ax.axhline(0, color=INK, lw=1)
    ax.axvline(0, color=GREY, lw=1)
    ax.set(xlim=(-3, 3), ylim=(-3, 3), aspect="equal", xlabel="$x$", ylabel="$y$")
    _bare(ax)

    def draw(k):
        for (sign, j), line in lines.items():
            c = sign * 0.55 * ratio ** (j - k / 45)
            x = v / ((1 + v) * c)
            line.set_data(x, v * x)
        return []

    return FuncAnimation(fig, draw, frames=45)


@figure(
    f"{NODE}-chart",
    node=NODE,
    caption="Як симетрія розв'язує рівняння. Ліворуч: промені — орбіти групи розтягів, сині криві — розв'язки $y'=\\frac yx+\\frac{y^2}{x^2}$. Праворуч ті самі криві в координатах $u=\\ln x$, $v=\\frac yx$: усе це зсуви однієї кривої вздовж $u$, і рівняння $\\frac{dv}{du}=v^2$ розв'язує формула Барроу.",
)
def chart(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.7), layout="constrained")
    size = np.geomspace(0.05, 200, 500)
    for c in np.arange(-3, 4.1, 0.7):
        v = np.concatenate([size, [np.nan], -size])
        u = -1 / v - c
        x = np.exp(u)
        hot = abs(c + 0.2) < 0.01
        style = {"color": RUST if hot else BLUE, "lw": 2.4 if hot else 1.3, "zorder": 4}
        axes[0].plot(x, x * v, **style)
        axes[1].plot(u, v, **style)
    for v in (-2, -1, -0.4, 0, 0.4, 1, 2):
        axes[0].plot([0, 6], [0, 6 * v], color=PALE, lw=1)
        axes[1].plot([-3, 2], [v, v], color=PALE, lw=1)
    axes[0].set(xlim=(0, 3), ylim=(-3, 3), xlabel="$x$", ylabel="$y$")
    axes[1].set(xlim=(-3, 1.6), ylim=(-3, 3), xlabel="$u$", ylabel="$v$")
    for ax in axes:
        _bare(ax)
    return fig


@figure(
    f"{NODE}-blowup",
    node=NODE,
    kind="webp",
    fps=15,
    caption="σ-процес. Точку 0 замінено колом усіх напрямів (золоте), і площина біля неї стала листом Мебіуса. Прямі, що перетиналися в нулі, тепер не зустрічаються, а вістря $x^2=y^3$ (іржаве) стало гладкою кривою, що дотикається до золотого кола.",
)
def blowup(rng):
    fig = plt.figure(figsize=(8.0, 4.0))
    flat = fig.add_axes([0.02, 0.08, 0.36, 0.84])
    ax = fig.add_axes([0.3, -0.3, 0.8, 1.6], projection="3d", computed_zorder=False)
    s = np.linspace(-0.85, 0.85, 200)
    x, y = s**3, s**2
    lines = ((0.0, BLUE), (np.pi / 3, GREEN), (2 * np.pi / 3, PURPLE))
    for a, tone in lines:
        flat.plot([-math.cos(a), math.cos(a)], [-math.sin(a), math.sin(a)], color=tone, lw=1.8)
    flat.plot(x, y, color=RUST, lw=2.8)
    flat.plot([0], [0], "o", color=GOLD, ms=10, zorder=5)
    flat.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1), aspect="equal")
    _bare(flat)
    r, a = np.meshgrid(np.linspace(-1, 1, 15), np.linspace(0, np.pi, 121))
    sheet = W.moebius(r, a)
    ax.plot_surface(
        *sheet, color="#c8d6e2", alpha=0.6, lw=0, rasterized=True, rstride=1, cstride=1, zorder=1
    )
    ribs = [
        np.stack(W.moebius(np.array([-1.0, 1.0]), t), 1)
        for t in np.linspace(0, np.pi, 40, endpoint=False)
    ]
    ax.add_collection3d(Line3DCollection(ribs, colors="#9db2c4", linewidths=0.6, zorder=2))
    edge = np.linspace(0, TAU, 300)
    ax.plot(*W.moebius(np.ones(300), edge), color=INK, lw=1, zorder=2)
    for angle, tone in lines:
        ax.plot(*W.moebius(np.array([-1.0, 1.0]), angle), color=tone, lw=2.6, zorder=4)
    ax.plot(*W.moebius(0 * edge, edge / 2), color=GOLD, lw=2.8, zorder=3)
    angle = np.arctan2(1, s)
    ax.plot(*W.moebius(s**2 / np.sin(angle), angle), color=RUST, lw=3.2, zorder=5)
    ax.set(xlim=(-3, 3), ylim=(-3, 3), zlim=(-3, 3))
    ax.set_box_aspect((1, 1, 1), zoom=1.15)
    ax.set_axis_off()

    def draw(k):
        ax.view_init(38, 3 * k)
        return []

    return FuncAnimation(fig, draw, frames=120)


@figure(
    f"{NODE}-weights",
    node=NODE,
    caption="Ліворуч діаграма Ньютона: мономи $x^2y$ і $y^4$ лежать на прямій $\\frac38p+\\frac14q=1$, отже, їхня сума квазіоднорідна. Праворуч рівняння $y'=-x/y^3$ з вагами $2$ і $1$: орбіти групи — параболи, інтегральні криві $2x^2+y^4=C$ одержуються одна з одної нерівномірним розтягом.",
)
def weights(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.5), layout="constrained", width_ratios=(1, 1.5))
    ax = axes[0]
    for p in range(5):
        for q in range(6):
            ax.plot([p], [q], ".", color=GREY, ms=5)
    ax.plot([0, 8 / 3], [4, 0], color=BLUE, lw=2)
    ax.plot([2, 0], [1, 4], "o", color=RUST, ms=10, zorder=5)
    ax.text(2.2, 1.2, "$x^2y$", fontsize=13)
    ax.text(0.25, 4.15, "$y^4$", fontsize=13)
    ax.set(
        xlim=(-0.2, 4.2),
        ylim=(-0.2, 5.2),
        xlabel="$p$",
        ylabel="$q$",
        xticks=range(5),
        yticks=range(6),
    )
    ax = axes[1]
    a = np.linspace(0, TAU, 400)
    y = np.linspace(-2, 2, 200)
    for c in (0.25, 0.7, 2.0, -0.25, -0.7, -2.0):
        ax.plot(c * y**2, y, color=PALE, lw=1.1)
    for s in (-0.55, -0.2, 0.1, 0.4):
        ax.plot(
            math.exp(2 * s) / math.sqrt(2) * np.cos(a),
            math.exp(s) * np.sign(np.sin(a)) * np.sqrt(np.abs(np.sin(a))),
            color=RUST if s == 0.1 else BLUE,
            lw=2,
        )
    ax.set(xlim=(-2.2, 2.2), ylim=(-1.7, 1.7), xlabel="$x$", ylabel="$y$")
    _bare(ax)
    return fig


@figure(
    f"{NODE}-soft",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Період і розмах. Ліворуч звичайна пружина $\\ddot x=-x$: усі коливаються в ногу. Праворуч «м'яка» $\\ddot x=-x^3$: потрійний розмах — утричі коротший період. Це видно без розв'язування, з самих ваг.",
)
def soft(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.9), layout="constrained")
    period = W.power_period(1, 3)
    frames = 120
    dots = []
    for ax, power in zip(axes, (1, 3), strict=True):
        for amp, tone in ((1, BLUE), (2, GREEN), (3, RUST)):
            if power == 1:
                t = np.linspace(0, TAU, frames * 4 + 1)
                path = amp * np.stack([np.cos(t), -np.sin(t)])
            else:
                n = 12 * frames
                z = np.array([1.0, 0.0])
                h = period / n
                path = [z]

                def push(z):
                    return np.array([z[1], -(z[0] ** 3)])

                for _ in range(n):
                    a = push(z)
                    b = push(z + h / 2 * a)
                    c = push(z + h / 2 * b)
                    z = z + h / 6 * (a + 2 * b + 2 * c + push(z + h * c))
                    path.append(z)
                path = np.array(path).T * np.array([[amp], [amp**2]])
            ax.plot(*path, color=PALE, lw=1.3)
            dots.append(
                (
                    ax.plot([], [], "o", color=tone, ms=9, zorder=5)[0],
                    path,
                    amp if power == 3 else 1,
                )
            )
        ax.set(xlabel="$x$", ylabel="швидкість")
        ax.margins(0.08)
        _bare(ax)

    def draw(k):
        for dot, path, laps in dots:
            n = path.shape[1] - 1
            i = round(k / frames * laps * n) % n
            dot.set_data([path[0, i]], [path[1, i]])
        return []

    return FuncAnimation(fig, draw, frames=frames)


@figure(
    f"{NODE}-kepler",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Подібні орбіти в полі тяжіння. Друга більша за першу в $4^{2/3}\\approx2{,}5$ раза: поки зовнішня планета робить оберт, внутрішня робить чотири. Квадрати часів відносяться як куби розмірів.",
)
def kepler(rng):
    fig, ax = plt.subplots(figsize=(6.6, 4.2), layout="constrained")
    ecc = 0.55
    big = 4 ** (2 / 3)
    full = TAU * big**1.5
    t = np.linspace(0, full, 500)
    for size in (1, big):
        ax.plot(*W.orbit(size, ecc, t), color=PALE, lw=1.4)
    a = np.array([1.0, 0.45])
    for angle in np.linspace(0, TAU, 9)[:-1]:
        ray = np.array([math.cos(angle), math.sin(angle)])
        ax.plot([0, 4 * ray[0]], [0, 4 * ray[1]], color=PALE, lw=0.6, zorder=0)
    ax.plot([0], [0], "o", color=GOLD, ms=15, zorder=5)
    dots = [ax.plot([], [], "o", color=tone, ms=10, zorder=6)[0] for tone in (BLUE, RUST)]
    trails = [ax.plot([], [], color=tone, lw=2.4, zorder=4)[0] for tone in (BLUE, RUST)]
    ax.set(xlim=(-4.1, 1.6), ylim=(-2.3 * a[0], 2.3), aspect="equal")
    ax.set_axis_off()

    def draw(k):
        now = full * k / 160
        for dot, trail, size in zip(dots, trails, (1, big), strict=True):
            path = W.orbit(size, ecc, np.linspace(now - 0.12 * TAU * size**1.5, now, 40))
            trail.set_data(*path)
            dot.set_data([path[0, -1]], [path[1, -1]])
        return []

    return FuncAnimation(fig, draw, frames=160)


SHOTS = (
    (0.10, 11.1),
    (0.24, 19.9),
    (0.38, 25.4),
    (0.52, 28.8),
    (0.66, 31.9),
    (0.80, 34.2),
    (0.94, 36.3),
    (1.08, 38.9),
    (1.22, 41.0),
    (1.36, 42.8),
    (1.50, 44.4),
    (1.65, 46.0),
    (1.79, 46.9),
    (1.93, 48.7),
    (3.26, 59.0),
    (3.53, 61.1),
    (3.80, 62.9),
    (4.07, 64.3),
    (4.34, 65.6),
    (4.61, 67.3),
    (15.0, 106.5),
    (25.0, 130.0),
    (34.0, 145.0),
    (53.0, 175.0),
    (62.0, 185.0),
)


@figure(
    f"{NODE}-blast",
    node=NODE,
    caption="Радіус вогняної кулі «Триніті» за знімками, які опрацював Тейлор. Обидві шкали логарифмічні. Лінії — закон $R\\sim t^{2/5}$ для енергій $5$, $20$ і $80$ кілотонн: нахил підказали самі розмірності, а висоту — фотографії.",
)
def blast(rng):
    fig, ax = plt.subplots(figsize=(6.6, 4.0), layout="constrained")
    t = np.geomspace(0.07, 100, 50)
    for energy, tone, style in ((5, GREY, "--"), (20, BLUE, "-"), (80, GREY, "--")):
        radius = (energy * W.KILOTON * (t / 1000) ** 2 / 1.25) ** 0.2
        ax.plot(t, radius, color=tone, lw=2, ls=style)
        ax.text(110, radius[-1], f"{energy} кт", va="center")
    ax.plot(*np.array(SHOTS).T, "o", color=RUST, ms=6, zorder=5)
    ax.set(
        xscale="log",
        yscale="log",
        xlim=(0.07, 260),
        ylim=(7, 330),
        xlabel="час, мс",
        ylabel="радіус, м",
        xticks=[0.1, 1, 10, 100],
        yticks=[10, 30, 100, 300],
    )
    ax.set_xticklabels(["0,1", "1", "10", "100"])
    ax.set_yticklabels(["10", "30", "100", "300"])
    ax.minorticks_off()
    return fig


@figure(
    f"{NODE}-moon",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Хода — перевернутий маятник: тіло котиться через опорну ногу. Угорі Земля, унизу Місяць. Геометрія кроку однакова, але на Місяці все триває в $\\sqrt6\\approx2{,}5$ раза довше: поспішити не можна, нога відірветься від ґрунту.",
)
def moon(rng):
    fig, axes = plt.subplots(2, 1, figsize=(7.4, 3.9), layout="constrained")
    half = 0.36
    w2 = 1.0
    # один крок: φ від −half до half, φ̈ = sin φ, час кроку — T
    phi, rate = -half, 0.62
    step = [phi]
    h = 0.002
    while phi < half:
        rate += h * w2 * math.sin(phi)
        phi += h * rate
        step.append(phi)
    step = np.array(step)
    span = 2 * math.sin(half)
    legs = []
    for ax, tone in zip(axes, (GREEN, BLUE), strict=True):
        ax.axhline(0, color=INK, lw=1.4)
        parts = [
            ax.plot([], [], color=c, lw=w, solid_capstyle="round", zorder=z)[0]
            for c, w, z in ((GREY, 4, 3), (tone, 5, 4), (tone, 7, 5))
        ]
        parts.append(ax.plot([], [], "o", color=tone, ms=15, zorder=6)[0])
        legs.append(parts)
        ax.set(xlim=(-0.6, 7.4), ylim=(-0.08, 2.05), aspect="equal")
        ax.set_axis_off()
    frames = 150
    speed = 10.0

    def draw(k):
        for parts, slow in zip(legs, (1.0, math.sqrt(6)), strict=True):
            tau = speed * k / frames / slow
            n = int(tau)
            now = float(np.interp(tau - n, np.linspace(0, 1, len(step)), step))
            foot = n * span
            hip = np.array([foot + math.sin(now), math.cos(now)])
            free = 2 * hip[0] - foot
            lift = 0.07 * math.sin(math.pi * (tau - n))
            parts[0].set_data([hip[0], free], [hip[1], lift])
            parts[1].set_data([foot, hip[0]], [0, hip[1]])
            parts[2].set_data([hip[0], hip[0] + 0.04], [hip[1], hip[1] + 0.55])
            parts[3].set_data([hip[0] + 0.05], [hip[1] + 0.78])
        return []

    return FuncAnimation(fig, draw, frames=frames)


@figure(
    f"{NODE}-chirp",
    node=NODE,
    caption="Останні чверть секунди двох чорних дір. Угорі хвиля: коливання частішають і сильнішають. Унизу та сама частота, але в правильних координатах: $f^{-8/3}$ спадає по прямій, і з нахилу читають масу.",
)
def chirp(rng):
    fig, axes = plt.subplots(2, 1, figsize=(7.0, 4.4), layout="constrained", height_ratios=(1.2, 1))
    mass = 27
    tau = np.linspace(0.25, 0.0035, 8000)
    f = W.chirp_frequency(tau, mass)
    cycles = np.cumsum(f) * (tau[0] - tau[1])
    axes[0].plot(-tau, f ** (2 / 3) * np.sin(TAU * cycles), color=BLUE, lw=1.6)
    axes[0].set(xlim=(-0.25, 0.005))
    _bare(axes[0])
    axes[1].plot(-tau, f ** (-8 / 3) * 1e5, color=RUST, lw=2.4)
    for mark in (35, 150):
        when = np.interp(mark, f, tau)
        axes[1].plot([-when], [mark ** (-8 / 3) * 1e5], "o", color=INK, ms=7, zorder=5)
        axes[1].text(-when + 0.003, mark ** (-8 / 3) * 1e5 + 1.1, f"{mark} Гц")
    axes[1].set(
        xlim=(-0.25, 0.005),
        ylim=(-0.4, 11),
        xlabel="секунди до злиття",
        ylabel="$f^{-8/3}$",
        yticks=[],
        xticks=[-0.2, -0.1, 0],
    )
    axes[1].set_xticklabels(["0,2", "0,1", "0"])
    return fig


@figure(
    f"{NODE}-norm",
    node=NODE,
    caption="Навчання шару, чий вихід не залежить від довжини вектора ваг. Ліворуч: хоч би з якої довжини почати, вона приходить до $\\sqrt[4]{\\eta/2\\lambda}$. Праворуч: кут, на який вектор повертається за крок, — до $\\sqrt{2\\eta\\lambda}$. Weight decay тут не зменшує мережу, а задає швидкість навчання.",
)
def norm(rng):
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.5), layout="constrained")
    rate, decay = 0.1, 0.01
    for start, tone in ((0.4, BLUE), (1.5, GREEN), (4.0, RUST)):
        norms, turns = W.normalized_training(rate, decay, start, 2500, rng)
        axes[0].plot(norms, color=tone, lw=2.2)
        axes[1].plot(turns, color=tone, lw=1.3, alpha=0.9)
    axes[0].axhline((rate / 2 / decay) ** 0.25, color=INK, lw=1, ls="--")
    axes[1].axhline(math.sqrt(2 * rate * decay), color=INK, lw=1, ls="--")
    axes[0].set(
        xlabel="крок", ylabel="довжина ваг", ylim=(0, 4.2), xlim=(0, 2500), xticks=[0, 1000, 2000]
    )
    axes[1].set(
        xlabel="крок",
        ylabel="поворот за крок, рад",
        yscale="log",
        ylim=(0.004, 0.8),
        xlim=(0, 2500),
        xticks=[0, 1000, 2000],
        yticks=[0.01, 0.1],
    )
    axes[1].set_yticklabels(["0,01", "0,1"])
    axes[1].minorticks_off()
    return fig
