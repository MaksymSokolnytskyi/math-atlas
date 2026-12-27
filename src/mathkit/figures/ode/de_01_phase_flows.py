"""Арнольд, §4 — кіт у фазових потоках, маятниковий потік, три системи задачі 5, проєктивний потік;
кава, пів кроку, холодні атоми, ракета."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

from mathkit.core import phase_flows as W
from mathkit.figures import figure
from mathkit.viz.style import INK, PALETTE

BLUE, RUST, GREEN, PURPLE, GOLD = PALETTE
NODE = "de.01.04"
GREY = "#bbbbbb"
PALE_BLUE, PALE_RUST = "#8fb3d6", "#dc9a78"
TAU = 2 * np.pi


def _bare(ax):
    ax.set(xticks=[], yticks=[])


def _cat_artist(ax, tone, zorder=4):
    """Порожній кіт; повертає функцію, що перемальовує його за списком контурів."""
    face = ax.fill([0], [0], fc=tone, alpha=0.45, lw=0, zorder=zorder)[0]
    lines = [
        ax.plot([], [], color=INK, lw=1.6 if i == 0 else 1.2, zorder=zorder + 1)[0]
        for i in range(4)
    ]

    def place(parts):
        face.set_xy(parts[0].T)
        for line, part in zip(lines, parts, strict=True):
            line.set_data(*part)

    return place


@figure(
    f"{NODE}-cats",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Арнольдів кіт у двох потоках. Ліворуч $g^t(x,y)=(e^tx,e^{2t}y)$: точки їдуть половинами парабол, площа росте в $e^{3t}$ разів. Праворуч гіперболічний поворот $(e^tx,e^{-t}y)$: кота розплющує, але площа та сама.",
)
def cats(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 4.0), layout="constrained")
    s = np.linspace(-6, 4, 300)
    setups = (
        (
            W.stretch(1, 2),
            (0.62, 0.5),
            0.26,
            [(c, 1) for c in (0.35, 0.5, 0.72, 1.05, 1.6, 2.6)],
            (3.6, 3.6),
            GREEN,
        ),
        (
            W.stretch(1, -1),
            (0.7, 2.6),
            0.42,
            [(c, 1) for c in (0.4, 0.9, 1.5, 2.3, 3.4)],
            (3.6, 3.6),
            RUST,
        ),
    )
    places = []
    for ax, (flow, center, size, seeds, limit, tone) in zip(axes, setups, strict=True):
        for seed in seeds:
            ax.plot(
                *np.stack([flow(q, np.array(seed, dtype=float)) for q in s]).T,
                color="#cfcaba",
                lw=1.1,
            )
        ax.set(xlim=(0, limit[0]), ylim=(0, limit[1]), aspect="equal", xlabel="$x$", ylabel="$y$")
        _bare(ax)
        parts = [np.array(center)[:, None] + size * p for p in W.cat()]
        ax.plot(*parts[0], color=GREY, lw=1.2)
        places.append((flow, parts, _cat_artist(ax, tone)))

    def draw(k):
        phase = (1 - np.cos(TAU * k / 100)) / 2
        for (flow, parts, place), final in zip(places, (0.72, 1.05), strict=True):
            place([flow(final * phase, p) for p in parts])
        return []

    return FuncAnimation(fig, draw, frames=100)


@figure(
    f"{NODE}-pendulum",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Потік маятника $\\dot x=y$, $\\dot y=-\\sin x$. Далекі від центра рухи повільніші, тож кота закручує спіраллю. Площа його весь час однакова: на рисунку її пораховано для кожного кадру.",
)
def pendulum_cat(rng):
    fig, ax = plt.subplots(figsize=(6.4, 4.2), layout="constrained")
    x, y = np.meshgrid(np.linspace(-3.6, 3.6, 200), np.linspace(-2.6, 2.6, 160))
    ax.contour(
        x,
        y,
        y**2 / 2 - np.cos(x),
        levels=[-0.9, -0.5, 0, 0.5, 1, 1.7, 2.6],
        colors="#cfcaba",
        linewidths=1.1,
        linestyles="solid",
    )
    ax.set(
        xlim=(-3.6, 3.6), ylim=(-2.6, 2.6), aspect="equal", xlabel="кут $x$", ylabel="швидкість $y$"
    )
    _bare(ax)
    parts = [np.array([1.35, 0.1])[:, None] + 0.62 * p for p in W.cat(240)]
    place = _cat_artist(ax, BLUE)
    title = ax.set_title("")
    states = [parts]
    for _ in range(129):
        states.append(
            [
                W.push_through(lambda z: np.stack([z[1], -np.sin(z[0])]), p, 0.1, 4)
                for p in states[-1]
            ]
        )

    def draw(k):
        place(states[k])
        title.set_text(f"площа {abs(W.area(states[k][0])):.3f}".replace(".", ","))
        return []

    return FuncAnimation(fig, draw, frames=len(states))


@figure(
    f"{NODE}-shears",
    node=NODE,
    caption="Потоки трьох систем із задачі 5 за час $t=1$. Ліворуч вільна частинка: зсув. Посередині стала сила: той самий зсув і перенесення. Праворуч швидкість $\\sin y$: кожна горизонталь їде по-своєму. У всіх трьох площа зберігається.",
)
def shears(rng):
    fig, axes = plt.subplots(1, 3, figsize=(8.6, 3.2), layout="constrained")
    flows = (
        (W.drift, "$\\dot x=y,\\ \\dot y=0$", BLUE),
        (W.fall, "$\\dot x=y,\\ \\dot y=1$", GREEN),
        (W.sine_shear, "$\\dot x=\\sin y,\\ \\dot y=0$", RUST),
    )
    s = np.linspace(-1.2, 1.2, 60)
    for ax, (flow, name, tone) in zip(axes, flows, strict=True):
        scale = 2.4 if flow is W.sine_shear else 1
        for c in np.linspace(-1.2, 1.2, 9):
            for line in (np.stack([s, 0 * s + c]), np.stack([0 * s + c, s])):
                z = np.stack([line[0], scale * line[1]])
                ax.plot(*flow(1.0, z), color=tone, lw=0.7, alpha=0.6)
        parts = [np.stack([p[0], scale * p[1]]) for p in W.cat()]
        ax.plot(*parts[0], color=GREY, lw=1.6, zorder=2)
        _cat_artist(ax, tone)([flow(1.0, p) for p in parts])
        ax.set_title(name)
        ax.set(xlim=(-2.6, 3.0), ylim=(-3.0, 3.0) if scale > 1 else (-1.4, 2.4))
        if scale == 1:
            ax.set_aspect("equal")
        _bare(ax)
    return fig


@figure(
    f"{NODE}-projective",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Чому $\\dot x=x^2$ — все-таки потік. Точки прямої тікають праворуч за скінченний час. Але якщо додати до прямої одну нескінченно віддалену точку, вийде коло, і там рух нормальний: точки проходять крізь верхівку й повертаються ліворуч.",
)
def projective(rng):
    fig, ax = plt.subplots(figsize=(7.2, 3.6), layout="constrained")
    ring = np.linspace(0, TAU, 200)
    ax.plot(np.cos(ring), np.sin(ring), color=INK, lw=1.8)
    ax.plot([-4.6, 4.6], [0, 0], color=INK, lw=1.4)
    ax.plot([0], [1], "o", color=GOLD, ms=9, zorder=4)
    ax.text(0.12, 1.1, "$\\infty$", fontsize=13, va="bottom")
    ax.plot([0], [-1], "o", color=INK, ms=6, zorder=4)
    ax.set(xlim=(-4.6, 4.6), ylim=(-1.25, 1.45), aspect="equal")
    ax.set_axis_off()
    tones = (BLUE, RUST, GREEN, PURPLE)
    starts = 2 * np.arctan2(1, np.array([0.9, -0.6, -2.2, 3.0]))
    rays = [ax.plot([], [], color=tone, lw=1, zorder=2)[0] for tone in tones]
    balls = [ax.plot([], [], "o", color=tone, ms=9, zorder=5)[0] for tone in tones]
    marks = [
        ax.plot([], [], "o", color=tone, ms=9, mfc="white", mew=2, zorder=5)[0] for tone in tones
    ]

    def draw(k):
        # час −∞…∞ за один цикл ролика: t = tg(…)
        t = np.tan(np.pi * ((k + 0.5) / 150 - 0.5)) * 0.8
        angle = W.projective_on_circle(t, starts)
        for a, ray, ball, mark in zip(angle, rays, balls, marks, strict=True):
            spot = np.array([np.sin(a), np.cos(a)])
            x = 1 / np.tan(a / 2) if abs(np.sin(a / 2)) > 1e-9 else 1e9
            ball.set_data([spot[0]], [spot[1]])
            mark.set_data([x], [0])
            far = np.array([x, 0]) if abs(x) < 50 else np.array([50 * np.sign(x), 1 - 50 / abs(x)])
            ray.set_data([0, far[0]], [1, far[1]])
        return []

    return FuncAnimation(fig, draw, frames=150)


@figure(
    f"{NODE}-coffee",
    node=NODE,
    kind="webp",
    fps=4,
    caption="Краплина молока. Ліворуч рідину весь час тягнуть в один бік: смуга довшає рівномірно. Праворуч ті самі рухи по черзі вздовж і впоперек: за кілька раундів молоко всюди, бо довжина щоразу *множиться*.",
)
def coffee(rng):
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.8), layout="constrained")
    blob = np.array([3.1, 2.2])[:, None] + 0.55 * rng.uniform(0, 1, 9000) ** 0.5 * np.stack(
        [np.cos(q := rng.uniform(0, TAU, 9000)), np.sin(q)]
    )
    rounds = 6
    steady, mixed, steady_states, mixed_states = blob, blob, [blob], [blob]
    for _ in range(rounds):
        for half in range(2):
            for _ in range(2):
                steady = W.sine_shear(1.5, steady)
                mixed = (
                    W.sine_shear(1.5, mixed) if half == 0 else W.sine_shear(1.5, mixed[::-1])[::-1]
                )
                steady_states.append(steady)
                mixed_states.append(mixed)
    clouds = []
    for ax, tone in zip(axes, (RUST, BLUE), strict=True):
        clouds.append(ax.plot([], [], ",", color=tone, alpha=0.9)[0])
        ax.set(xlim=(0, TAU), ylim=(0, TAU), aspect="equal")
        ax.set_facecolor("#f1ede0")
        _bare(ax)

    def draw(k):
        k = min(k, len(steady_states) - 1)
        for cloud, states in zip(clouds, (steady_states, mixed_states), strict=True):
            cloud.set_data(*np.mod(states[k], TAU))
        return []

    return FuncAnimation(fig, draw, frames=len(steady_states) + 6)


@figure(
    f"{NODE}-half",
    node=NODE,
    caption="Перетворення за рік (золота пряма), за пів року (синя) й за місяць (іржава). Усі проходять через ту саму нерухому точку: борг, за якого виплата дорівнює відсоткам. Сходи з двох піврічних кроків приходять туди ж, куди один річний.",
)
def half(rng):
    fig, ax = plt.subplots(figsize=(4.8, 4.4), layout="constrained")
    x = np.array([0, 1400])
    ax.plot(x, x, color=GREY, lw=1)
    for t, tone in ((1, GOLD), (0.5, BLUE), (1 / 12, RUST)):
        ax.plot(x, W.affine_iterate(1.6, -360, t, x), color=tone, lw=2.3)
    start = 900.0
    mid = float(W.affine_iterate(1.6, -360, 0.5, start))
    end = float(W.affine_iterate(1.6, -360, 1, start))
    ax.plot([start, start, mid, mid], [0, mid, mid, end], color=BLUE, lw=1.2, ls="--")
    ax.plot([start, start], [mid, end], color=GOLD, lw=1.2, ls="--")
    ax.plot([start, mid], [end, end], "o", color=INK, ms=6)
    ax.plot([600], [600], "o", color=INK, ms=8, zorder=5)
    ax.set(
        xlim=(0, 1400),
        ylim=(0, 1400),
        aspect="equal",
        xlabel="борг зараз",
        ylabel="борг потім",
        xticks=[0, 600, 1200],
        yticks=[0, 600, 1200],
    )
    return fig


@figure(
    f"{NODE}-atoms",
    node=NODE,
    kind="webp",
    fps=15,
    caption="Хмара атомів у фазовій площині. Вільний розліт — зсув: коло витягується в тонку похилу смугу. Поштовх, пропорційний до відстані від центра, кладе смугу горизонтально. Площа не змінилася, а розкид швидкостей став у кілька разів меншим: атоми холодні.",
)
def atoms(rng):
    fig, ax = plt.subplots(figsize=(7.0, 3.6), layout="constrained")
    cloud = rng.normal(size=(2, 1800)) * 0.5
    ring = np.linspace(0, TAU, 200)
    edge = 1.0 * np.stack([np.cos(ring), np.sin(ring)])
    dots = ax.plot([], [], ".", color=PALE_BLUE, ms=2.4)[0]
    line = ax.plot([], [], color=BLUE, lw=2.2)[0]
    bar = ax.plot([], [], color=RUST, lw=5, solid_capstyle="butt")[0]
    grown = 5.0
    slope = grown / (1 + grown**2)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.axvline(0, color=GREY, lw=0.8)
    ax.set(xlim=(-6.4, 6.4), ylim=(-1.7, 1.7), xlabel="положення", ylabel="швидкість")
    _bare(ax)

    def state(k, z):
        if k < 15:
            return z
        if k < 75:
            return W.drift(grown * (k - 15) / 60, z)
        z = W.drift(grown, z)
        return np.stack([z[0], z[1] - slope * z[0] * min((k - 75) / 12, 1)])

    def draw(k):
        dots.set_data(*state(k, cloud))
        shape = state(k, edge)
        line.set_data(*shape)
        bar.set_data([-6.1, -6.1], [shape[1].min(), shape[1].max()])
        return []

    return FuncAnimation(fig, draw, frames=112)


@figure(
    f"{NODE}-rocket",
    node=NODE,
    caption="Скільки років мине на борту при розгоні $1g$ до середини шляху й такому самому гальмуванні. Шкала відстаней логарифмічна: до найближчої зорі три з половиною роки, до центра Галактики — двадцять, до іншої галактики — двадцять дев'ять.",
)
def rocket(rng):
    fig, ax = plt.subplots(figsize=(6.8, 3.7), layout="constrained")
    path = np.geomspace(0.1, 1e7, 200)
    ax.plot(path, [W.crew_time(d) for d in path], color=BLUE, lw=2.6)
    slow = path[path < 45]
    ax.plot(slow, slow, color=GREY, lw=1.6, ls="--")
    for d, name, way, shift in (
        (4.25, "Проксима", "left", 1.4),
        (26000, "центр Галактики", "right", 0.6),
        (2.5e6, "Андромеда", "right", 0.6),
    ):
        y = W.crew_time(d)
        ax.plot([d], [y], "o", color=RUST, ms=8, zorder=5)
        ax.text(d * shift, y - 1.6 if way == "left" else y + 1.1, name, ha=way, va="center")
    ax.set(
        xscale="log",
        xlim=(0.1, 1e7),
        ylim=(0, 34),
        xlabel="відстань, світлові роки",
        ylabel="роки на борту",
        xticks=[1, 100, 1e4, 1e6],
    )
    ax.minorticks_off()
    return fig
